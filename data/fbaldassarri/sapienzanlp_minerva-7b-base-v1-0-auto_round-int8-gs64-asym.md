# fbaldassarri/sapienzanlp_Minerva-7B-base-v1.0-auto_round-int8-gs64-asym

## Resumen

Minerva-7B-base-v1.0 es un modelo de lenguaje causal de tipo base (completion) desarrollado por el grupo SapienzaNLP de la Universidad de La Sapienza (Roma), especializado en italiano e ingles. La ficha que nos ocupa no es el modelo original, sino una version cuantizada a INT8 del mismo, publicada por el usuario fbaldassarri mediante la herramienta Intel AutoRound v0.16.1. El artefacto resultante esta pensado para inferencia en hardware Intel: CPU, iGPU Arc (via intel-extension-for-pytorch) y NPU AI Boost de la serie Core Ultra (via OpenVINO).

La cuantizacion aplicada es de tipo weights-only (WoQ) con el algoritmo SignRound de AutoRound, 8 bits, tamano de grupo 64 y esquema asimetrico. El proceso de calibracion se ejecuto sobre CPU con 128 muestras, 200 iteraciones de ajuste, longitud de secuencia 512 y batch de 4, invirtiendo un total de 24.198 segundos (unas 6,7 horas). El repo ocupa 9,0 GB y declara 2.300.841.984 parametros en los safetensors, un dato que resulta llamativamente bajo para un modelo etiquetado como "7B" y que conviene tratar con cautela.

El interes de esta ficha radica en que documenta una receta reproducible de cuantizacion INT8 para un modelo base italiano, un nicho con pocas alternativas publicas. No obstante, la informacion disponible sobre el modelo original (arquitectura exacta, datos de entrenamiento, benchmarks) es muy limitada dentro de la informacion proporcionada, por lo que muchos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (model_type: mistral) |
| Parametros totales | 2.300.841.984 segun safetensors; el nombre del modelo indica 7B (dato no verificado) |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 weights-only (WoQ), group size 64, asimetrico, algoritmo SignRound (AutoRound) |
| Idiomas soportados | Italiano (it) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato auto_round de Intel AutoRound) |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura transformer causal con `model_type: mistral`, lo que sugiere una estructura de decoder-only con atencion de tipo Mistral, aunque la informacion proporcionada no detalla numero de capas, dimensiones ocultas ni mecanismos de atencion concretos. El modelo original fue desarrollado por SapienzaNLP; los detalles sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset y si hubo fases de RLHF o DPO no estan disponibles en la informacion consultada.

La innovacion tecnica de esta ficha es la cuantizacion. Intel AutoRound aplica un ajuste de los parametros de redondeo mediante SignSGD sobre bloques del modelo, minimizando la perdida de reconstruccion capa a capa frente al redondeo naive (round-to-nearest). Segun la telemetria del autor, la optimizacion redujo la perdida media por bloque en un factor de 1,68x, con un maximo de 7,48x en el bloque 1 y un peor caso de 1,18x en el bloque 31. El proceso se ejecuto en `torch.bfloat16` sobre CPU con `transformers` 4.55.3 y `torch` 2.15.0+cpu. Los valores absolutos de perdida reportados aparecen como 0.00000 en la tabla, lo que impide evaluar la magnitud real de la reconstruccion; solo los factores de mejora son interpretables.

## Capacidades

- Generacion de texto autoregresiva en italiano e ingles, en modalidad de completion sin plantilla de instrucciones (el propio autor indica `prompt_template: '{prompt}'`).
- Modelo base: no incluye alineamiento instruccional, por lo que no se espera un comportamiento fiable de seguimiento de instrucciones ni de dialogo por defecto.
- Soporte de tool calling / function calling: no disponible (no declarado en la informacion proporcionada).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues limitadas a italiano e ingles segun los metadatos de idioma.
- Capacidad especial de "thinking mode", vision o audio: no disponible.
- Inferencia optimizada para hardware Intel: CPU, iGPU Arc y NPU AI Boost.

## Casos de uso

- Completado de texto en italiano para asistentes de redaccion: al ser un modelo base, encaja en tareas de continuacion de texto donde se proporciona un prefijo y se espera una continuacion coherente, sin necesidad de instrucciones formateadas.
- Generacion aumentada por recuperacion (RAG) en corpus italianos: puede emplearse como generador final en pipelines donde el contexto se inyecta en el prompt; su naturaleza base exige construir el formato de prompt manualmente.
- Prototipado en estaciones de trabajo Intel sin GPU dedicada: la version INT8 esta pensada para ejecutarse en CPU e iGPU Arc via intel-extension-for-pytorch, lo que permite desplegar el modelo en portatiles Core Ultra sin acelerador NVIDIA.
- Inferencia en el borde (edge) sobre NPU: la compatibilidad con OpenVINO y AI Boost de la serie Core Ultra habilita escenarios de generacion de texto local con bajo consumo energetico.
- Investigacion en cuantizacion: el repo documenta la receta completa (setup.sh, runner.py, llamada directa a AutoRound) y las condiciones exactas de ejecucion, lo que lo convierte en material de referencia para reproducir cuantizaciones INT8 con AutoRound.
- Filtrado y clasificacion de texto italiano mediante scoring de probabilidad: un modelo base permite calcular verosimilitud de secuencias para tareas de deteccion de texto anomalo o ranking de candidatos.
- Fine-tuning posterior sobre dominio especifico: al estar bajo licencia Apache 2.0 y en formato safetensors compatible con transformers, puede servir como punto de partida para ajuste supervisado en tareas italianas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica cuantitativa es la telemetria de reconstruccion por bloque de AutoRound (mejora media de 1,68x frente a round-to-nearest), que mide fidelidad de la cuantizacion, no calidad de la tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: en INT8 con group size 64, el peso teorico ronda los 2,3 GB para 2.300.841.984 parametros, mas overhead de escalas y zeros; el repo completo ocupa 9,0 GB, por lo que conviene reservar al menos 4-6 GB de memoria para pesos y buffers.
- GPU recomendadas: el artefacto esta optimizado para CPU Intel, iGPU Arc (via intel-extension-for-pytorch) y NPU AI Boost (via OpenVINO). No se declaran requisitos para GPU NVIDIA o AMD en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el autor no menciona soporte CUDA en la model card.
- Opciones de despliegue: `transformers` con `device_map="auto"` (ejemplo oficial de la model card), intel-extension-for-pytorch para CPU/iGPU Arc y OpenVINO para NPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card incluye `inference: false`, lo que indica que el autor no valido el artefacto para inferencia estandar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Cuantizacion | Disponibilidad |
|---|---|---|---|---|---|---|
| Minerva-7B-base-v1.0 (original) | 7B (segun nombre) | no disponible | it, en | Apache 2.0 | bfloat16 | Hugging Face |
| Esta version INT8 AutoRound | 2.300.841.984 segun safetensors | no disponible | it, en | Apache 2.0 | INT8 WoQ gs64 asim | Hugging Face |
| Alternativas italianas comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la informacion proporcionada que permitan una comparativa de rendimiento rigurosa.

## Limitaciones y advertencias

- Modelo base sin alineamiento: no sigue instrucciones de forma fiable y puede producir contenido inapropiado; no debe desplegarse directamente en atencion al cliente sin ajuste previo.
- Discrepancia de parametros: los safetensors declaran 2.300.841.984 parametros mientras el nombre indica 7B; conviene verificar el checkpoint antes de dimensionar infraestructura.
- Telemetria de calidad incompleta: los valores de perdida aparecen como 0.00000 en la tabla del autor, por lo que la mejora real de la cuantizacion no puede auditarse numericamente.
- `inference: false` en la model card: el autor no garantiza el funcionamiento del artefacto en pipelines de inferencia estandar.
- Soporte limitado a italiano e ingles; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; en tareas factuales requiere verificacion externa.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible.
- Dependencia de hardware Intel para el rendimiento declarado; en otras plataformas la cuantizacion puede no ofrecer ventajas.
- Repositorio de terceros: el cuantizador es un usuario individual (fbaldassarri), no el equipo de SapienzaNLP, y el repo tiene muy pocas descargas (32) y ningun "like", lo que reduce la validacion comunitaria.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y atribucion.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/fbaldassarri/sapienzanlp_Minerva-7B-base-v1.0-auto_round-int8-gs64-asym
- Modelo base original: https://huggingface.co/sapienzanlp/Minerva-7B-base-v1.0
- Repositorio de Intel AutoRound: https://github.com/intel/auto-round
- Pipeline de cuantizacion referenciado por el autor: https://git.epicdynamic.com/auto-round-pipeline
- Licencia Apache 2.0: https://choosealicense.com/licenses/apache-2.0/
