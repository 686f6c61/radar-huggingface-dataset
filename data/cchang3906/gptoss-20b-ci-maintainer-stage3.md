# cchang3906/gptoss-20b-ci-maintainer-stage3

## Resumen

CI-Agent, Round 1, es un ajuste fino del modelo abierto de OpenAI `openai/gpt-oss-20b` (20.914.757.184 parametros, licencia Apache 2.0) publicado por el usuario cchang3906. El modelo esta especializado en una tarea muy concreta: revisar pull requests de proyectos Python y proponer pruebas con pytest que detecten regresiones historicas. Se entrenó para la White Circle Halo Competition y sirve como checkpoint de arranque en caliente del modelo de segunda ronda del mismo autor.

El problema que aborda es la deteccion automatica de regresiones no cubiertas por la suite de tests existente: dado un PR, el modelo genera revisiones y pruebas que deberian fallar si la regresion se reintroduce. Sobre el modelo base consigue pasar de 16/126 a 40/126 pull requests con credito en la evaluacion del autor, un salto de 12,7% a 31,7%.

Es relevante ahora porque demuestra un patron de especializacion estrecha sobre un modelo MoE abierto de 20B con un unico B200 y LoRA, y porque publica tanto los datos de entrenamiento como las reglas de evaluacion, lo que permite reproducir y auditar el resultado. No es un modelo de proposito general: su utilidad esta acotada al mantenimiento de CI en Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de gpt-oss-20b; detalles de capas y expertos no disponibles en la informacion proporcionada) |
| Parametros totales | 20.914.757.184 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (maximo usado en entrenamiento) |
| Tipos de cuantizacion | no disponible (repo en safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de los pesos de `openai/gpt-oss-20b` en la revision `6cee5e81ee83917806bbde320786a8fb61efebee` y aplica un ajuste fino con LoRA de rango 64 y alpha 128 sobre las proyecciones de atencion y de expertos. El entrenamiento se ejecuto con Halo 1.3.0 durante una epoca, semilla 42, learning rate 1e-4 con decaimiento coseno, sobre una unica GPU B200 en Modal, con checkpoint en el paso 529. Los pesos de bajo rango se fusionaron en el checkpoint final.

Los datos proceden de revisiones de tests Python exitosas generadas por DeepSeek-V4-Pro-0813 a traves de Nebius Token Factory, recogidas en el dataset `cchang3906/ci-agent-training`. Se usaron 4.232 filas de entrenamiento y 113 de monitorizacion de la perdida, aplicando la perdida unicamente a la respuesta del asistente seleccionada en cada fila. No se menciona RLHF ni DPO; el ajuste es supervisado sobre trayectorias de agente. La innovacion principal no es arquitectonica sino de proceso: el autor publica el checkpoint intermedio para que la segunda ronda pueda reproducirse por separado, junto con las definiciones de tarea y las reglas de puntuacion.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base.
- Uso de herramientas (tool calling) orientado a un entorno de agente de CI: el modelo intenta invocar herramientas del launcher Halo.
- Razonamiento multi-paso dentro de una sesion de agente para inspeccionar un PR, ejecutar tests y proponer cambios.
- Generacion de codigo Python y de pruebas con pytest.
- Revision de pull requests: identificar regresiones historicas no cubiertas y proponer tests que las detecten.
- Plantilla Harmony original de Halo 1.3.0 para el formateo de mensajes y turnos.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Revision automatica de PRs en Python: el modelo recibe el diff y el contexto del repositorio y propone tests de regresion; encaja en flujos donde la suite existente no cubre el cambio.
- Generacion de pruebas pytest para regresiones historicas: dado un bug ya corregido, el modelo redacta una prueba que fallaria si el bug reaparece, lo que permite blindar el codigo frente a reincidencias.
- Agente de CI en un entorno aislado: integrado con el launcher Halo, ejecuta la suite, inspecciona fallos y propone parches, siempre con revision humana antes del merge.
- Asistente para mantenedores de proyectos pequenos: sugiere que tests anadir a un PR antes de la revision manual, reduciendo el tiempo de triaje.
- Pipeline de evaluacion de agentes de codigo: sirve como checkpoint de referencia para comparar estrategias de entrenamiento (por ejemplo, frente a la ronda 2 selectiva del mismo autor).
- Reproduccion de experimentos: al publicarse datos, recetas y reglas de puntuacion, se puede reentrenar y medir el efecto de cambios en el dataset o en el rango de LoRA.
- Filtrado previo de PRs de bajo riesgo: el modelo puede clasificar que PRs merecen atencion prioritaria segun si detecta o no regresiones potenciales.

## Benchmarks y rendimiento

Evaluacion del autor sobre 126 pull requests, una sesion por PR con semilla 0 y los mismos ajustes para ambos modelos:

| Metrica | Base (gpt-oss-20b) | Round 1 |
|---|---:|---:|
| PRs con credito (regresion historica no cubierta por tests existentes) | 16/97 | 31/97 |
| PRs con credito (regresion ya cubierta) | 0/29 | 9/29 |
| Total | 16/126 (12,7%) | 40/126 (31,7%) |

Prueba adicional de capacidad general, con la plantilla original de Halo:

| Metrica | Base | Round 1 |
|---|---:|---:|
| Preguntas generales respondidas correctamente | 83/100 | 62/100 |
| Preguntas con intento de llamar a herramientas no disponibles | no disponible | 21/100 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16): alrededor de 42 GB solo para pesos, mas cache KV; requiere GPU de 80 GB o mas.
- Cuantizacion a 8 bits: aproximadamente 21 GB de pesos, viable en una A100 40 GB o H100.
- Cuantizacion a 4 bits: aproximadamente 11-12 GB de pesos, cabe en RTX 4090 (24 GB) y en GPUs consumer de 16 GB con contexto moderado.
- GPU recomendadas: B200 o H100 para entrenamiento e inferencia en BF16; A100 40/80 GB para servicio; RTX 4090 para pruebas locales cuantizado.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles segun los tags del repo; vLLM, llama.cpp u Ollama no estan confirmados en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CI-Agent Round 1 (este) | 20,9B | 32.768 | Ajuste fino para revision de PRs en Python | Apache 2.0 | Hugging Face |
| openai/gpt-oss-20b | 20,9B | no disponible | Modelo generalista MoE | Apache 2.0 | Hugging Face |
| CI-Agent Round 2 selective | no disponible | no disponible | Segunda ronda del mismo autor, mas selectiva | Apache 2.0 (presumible) | Hugging Face |

Frente al modelo base, este checkpoint mejora claramente en la tarea de CI (31,7% frente a 12,7%) pero empeora en conocimiento general (62/100 frente a 83/100), lo que refleja el coste del ajuste estrecho. La comparacion con modelos de codigo de proposito general no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: solo se probo con proyectos Python y pytest; un revisor exitoso no garantiza cobertura completa ni un CI mas rapido, segun el propio autor.
- Degradacion en capacidad general: responde 62 de 100 preguntas generales frente a 83 del base, y en 21 de ellas intenta llamar a herramientas no disponibles.
- Riesgo de alucinacion en la propuesta de tests y parches: requiere revision humana antes de fusionar cambios.
- Idioma: solo ingles declarado; el rendimiento en castellano no esta documentado.
- Seguridad: el autor advierte de ejecutar codigo no confiable unicamente en un entorno aislado.
- Contexto limitado a 32.768 tokens en entrenamiento; PRs o repositorios grandes pueden excederlo.
- Procedencia de los datos: las trayectorias de entrenamiento se generaron con DeepSeek-V4-Pro-0813, por lo que hereda posibles sesgos y errores de ese generador.
- Licencia Apache 2.0 permite uso comercial, pero no hay garantias ni soporte del autor.
- Modelo de investigacion con 16 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cchang3906/gptoss-20b-ci-maintainer-stage3
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Revision del modelo base usada: https://huggingface.co/openai/gpt-oss-20b/tree/6cee5e81ee83917806bbde320786a8fb61efebee
- Licencia del modelo base: https://huggingface.co/openai/gpt-oss-20b/blob/main/LICENSE
- Write-up del CI-Agent: https://huggingface.co/spaces/cchang3906/ci-agent
- Checkpoint de segunda ronda: https://huggingface.co/cchang3906/gptoss-20b-ci-maintainer-stage3-round2-selective
- Dataset de entrenamiento: https://huggingface.co/datasets/cchang3906/ci-agent-training
- Dataset de evaluacion y reglas de puntuacion: https://huggingface.co/datasets/cchang3906/ci-agent-eval
- Repositorio Halo (recetas de competicion): https://github.com/cchang3906/halo/tree/work
- Instrucciones de envio: https://github.com/cchang3906/halo/blob/work/competition/SUBMISSION.md
- Resultados agregados: https://github.com/cchang3906/halo/blob/work/competition/measurements.json
- Codigo de recogida de datos: https://github.com/cchang3906/halo/blob/e2bced27b22dfd1283fbdfe1a131f0202e7c4a3f/ci_maintainer/collection/runner.py#L479-L496
- Nebius Token Factory: https://github.com/cchang3906/halo
