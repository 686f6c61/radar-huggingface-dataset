# DevMortimer/Omen-REM-0.6B

## Resumen

Omen-REM-0.6B es un checkpoint experimental publicado por DevMortimer (Ryan Joshua Z. Gapac) sobre la base de Qwen/Qwen3-0.6B, orientado a la deteccion de regresiones entre ficheros en un repositorio de codigo. Su tesis es que los linters y el analisis estatico revisan los ficheros modificados, pero el fallo mas costoso aparece cuando una edicion en el fichero A rompe silenciosamente un fichero B que no aparece en el `git diff`. El modelo aborda ese problema prediciendo, a partir de un diff en bruto, que ficheros no tocados tienen riesgo de romperse.

La propuesta tecnica combina un adaptador de unos 8 MB sobre el modelo base de 0,6B con una memoria de pesos rapidos de 0,63 MB que se actualiza en tiempo de ejecucion. El autor reporta tres operaciones diferenciadas: una comprobacion rapida de 67 ms y sin tokens extra de prompt, un aprendizaje instantaneo de nuevas reglas cruzadas en 1,04 ms mediante una actualizacion lineal en forma cerrada (Sherman-Morrison) y un olvido instantaneo en 2,71 ms mediante proyeccion ortogonal (QR fina) para eliminar reglas obsoletas tras un refactor. Una consolidacion nocturna pliega las reglas supervivientes en el adaptador y reinicia la matriz de pesos rapidos.

El interes del checkpoint es metodologico mas que de rendimiento bruto: demuestra un mecanismo de memoria persistente y borrable en pesos, con metricas publicadas en un benchmark propio (GhostLocus-Bench v2, 80 ficheros, 3 semillas). El propio autor acota el alcance: no es un sustituto general de RAG y la evaluacion se limita a 80 ficheros candidatos por repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3-0.6B con adaptador PEFT y matriz de pesos rapidos (fast-weights) |
| Parametros totales | 0,6B en el modelo base; adaptador adicional de ~8 MB y matriz fast-weight de 0,63 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles y codigo |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer de 0,6B parametros, y le superpone un adaptador de aproximadamente 8 MB entrenado para puntuar diffs de git y clasificar ficheros no modificados por riesgo de regresion. Sobre esa base se anade una capa de memoria de pesos rapidos de 0,63 MB que actua como almacen temporal de reglas cruzadas aprendidas en caliente.

El mecanismo de aprendizaje en caliente se describe como una actualizacion lineal en forma cerrada basada en Sherman-Morrison, con un coste reportado de 1,04 ms y sin reentrenamiento. El borrado de reglas obsoletas, por ejemplo tras un refactor que invalida una regla, se realiza mediante proyeccion ortogonal con una QR fina en 2,71 ms, con una retencion reportada del 98,9% de las reglas activas y una reduccion de falsas alarmas obsoletas del 71,7% al 1,7%. La consolidacion nocturna, de menos de 5 minutos, integra las reglas supervivientes en el adaptador de 8 MB, suprime las retiradas y reinicia la matriz de pesos rapidos a cero. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Puntuacion de riesgo de regresion cruzada entre ficheros a partir de un diff de git en bruto, en una sola pasada forward sin generacion de texto.
- Prediccion de los ficheros no modificados con mayor probabilidad de verse afectados (`top_ghost_files`), con un parametro `top_k` configurable.
- Aprendizaje en caliente de nuevas reglas cruzadas en aproximadamente 1 ms, sin reentrenamiento.
- Olvido en caliente de reglas obsoletas tras un refactor en aproximadamente 2,71 ms.
- Consolidacion diferida de reglas mediante un comando `sleep` con ventana configurable en dias.
- Interfaz de linea de comandos (`omen_cli.py`) con subcomandos `check`, `learn` y `sleep`.
- Interfaz programatica mediante la clase `OmenMemory` con `from_pretrained` y `check_diff`.
- No dispone de generacion de texto libre, tool calling, vision, audio ni capacidades de agente multi-paso.

## Casos de uso

- Revision de pull requests en CI: invocar `check_diff` sobre el diff de cada PR y usar `alarm_prob` con un umbral (el ejemplo de la model card usa 0,5) para bloquear o marcar la revision cuando se detecte riesgo sobre ficheros no tocados, sin anadir tokens al prompt.
- Pre-filtrado de revisiones humanas: ordenar los ficheros candidatos por riesgo y dirigir la atencion del revisor a los tres primeros, reduciendo el tiempo dedicado a ficheros con baja probabilidad de regresion.
- Aprendizaje de reglas especificas del repositorio: registrar en caliente, mediante `learn`, reglas como que un cambio en un esquema de Pydantic obliga a revisar un fichero concreto de serializacion, con un coste de aproximadamente 1 ms por regla.
- Eliminacion de reglas tras refactor: cuando un refactor invalida una regla, ejecutar el olvido en 2,71 ms para evitar falsas alarmas obsoletas, que en la evaluacion del autor bajaron del 71,7% al 1,7%.
- Mantenimiento nocturno en un pipeline programado: lanzar `sleep --days 7` para consolidar las reglas supervivientes en el adaptador y reiniciar la matriz de pesos rapidos, con un coste inferior a 5 minutos.
- Deteccion de acoplamientos implicitos en monorepos pequenos y medianos: con catalogos de hasta 80 ficheros candidatos por repositorio, el modelo puntua diffs en 67 ms en una T4, adecuado para ejecutarse en el mismo runner que los tests.

## Benchmarks y rendimiento

Resultados reportados por el autor en GhostLocus-Bench v2 (80 ficheros, 3 semillas, 60 familias de reglas cruzadas sobre FastAPI, Hono, Pydantic, Vite y Zod, 260 ediciones de test reservadas, Tesla T4):

| Metodo | Top-1 Recall | Top-3 Recall | Alarm AUROC | Falsas alarmas obsoletas | Latencia de comprobacion | Tokens extra de prompt |
|---|---:|---:|---:|---:|---:|---:|
| Zero-Shot Base | 5,0% | 10,8% | 0,448 | 50,0% | 38,4 ms | 0 |
| Append-Only RAG (top-8) | 26,4% | 54,7% | 0,617 | 37,8% | 115,0 ms | +747 |
| Naive Replay SFT | 91,4% | 98,3% | 0,718 | 36,1% | 71,0 ms | 0 |
| Omen-REM | 97,5% | 99,2% | 0,906 | 0,6% | 67,0 ms | 0 |

Flujo continuo de 24 horas reportado por el autor: 100,0% de recall a mitad de dia (1,04 ms), 1,7% de falsas alarmas tras refactor (2,71 ms, 98,9% de retencion previa) y 94,7% de Top-1 con 2,2% de falsas alarmas obsoletas tras el reinicio nocturno.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base tiene 0,6B parametros, por lo que en fp16 ocuparia del orden de 1,2 GB de pesos, mas el adaptador de 8 MB y la matriz de 0,63 MB.
- GPU recomendadas: el autor reporta mediciones en una Tesla T4; por tamano, el modelo cabe en GPUs consumer como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU consumer: si, dado el tamano del modelo base.
- Opciones de despliegue: el flujo documentado usa `torch`, `transformers`, `peft`, `safetensors` y `huggingface_hub` a traves de `omen_cli.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 67 ms por comprobacion de diff, 1,04 ms por aprendizaje de regla, 2,71 ms por olvido y menos de 5 minutos para la consolidacion nocturna, segun el autor en Tesla T4.

## Comparativa con modelos similares

No se dispone de comparativas con modelos de la misma categoria en la informacion proporcionada. La model card compara el metodo contra Zero-Shot Base (Qwen/Qwen3-0.6B sin adaptar), Append-Only RAG con top-8 y Naive Replay SFT, con los resultados de la tabla de benchmarks anterior. No se han publicado comparaciones frente a otros adaptadores de memoria o modelos de analisis de impacto entre ficheros.

## Limitaciones y advertencias

- El autor indica explicitamente que no es un sustituto general de RAG: predice riesgo y nombres de ficheros no tocados sobre un catalogo de ficheros del repositorio, y no almacena documentacion libre ni altera la generacion de codigo.
- La evaluacion se limita a 80 ficheros candidatos por repositorio; el escalado a 1.000 o mas ficheros queda fuera del alcance de esta version y se pospone a Omen v2.
- El benchmark es propio (GhostLocus-Bench v2) y no se ha validado de forma independiente en la informacion disponible.
- El modelo solo soporta ingles y codigo; no se reporta soporte multilingue.
- No se dispone de informacion sobre sesgos, tasas de alucinacion en generacion (el modelo no genera texto libre en su flujo principal) ni sobre el dataset de entrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero el modelo depende de Qwen/Qwen3-0.6B, cuya licencia debe verificarse por separado.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; es un artefacto de investigacion reciente, sin adopcion ni soporte comunitario documentados.
- El codigo de despliegue (`omen_cli.py`) se descarga directamente desde el repositorio del modelo, lo que implica ejecutar codigo de terceros en el entorno de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DevMortimer/Omen-REM-0.6B
- Dataset de benchmark: https://huggingface.co/datasets/DevMortimer/GhostLocus-Bench
- Paper (Zenodo): https://doi.org/10.5281/zenodo.24607074
- Demo y write-up: https://ryanjoshuagapac.com/writing/omen-rem
- Perfil del autor: https://ryanjoshuagapac.com
- ORCID: https://orcid.org/0009-0004-2591-0219
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
