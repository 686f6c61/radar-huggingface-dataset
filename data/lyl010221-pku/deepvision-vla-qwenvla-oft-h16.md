# lyl010221-pku/deepvision-vla-qwenvla-oft-h16

## Resumen

DeepVision-VLA QwenVLA-OFT H16 es un checkpoint de vision-language-action (VLA) para robotica, exportado como runtime portable por el autor `lyl010221-pku` como parte del proyecto DeepVision-VLA ("Look Before Acting: Enhancing Vision Foundation Representations for Vision-Language-Action Models", ACM MM 2026). El modelo toma un unico fotograma RGB y una instruccion en lenguaje natural, y predice un chunk de 16 pasos de acciones de 7 canales (posicion, orientacion y estado de pinza), orientado a la reproduccion diagnostica sobre BridgeData V2.

Su backbone es Qwen3-VL-4B-Instruct (4B parametros, licencia Apache 2.0), sobre el que se anade una cabeza de accion compartida. El checkpoint exportado corresponde a `checkpoint-5-10000` del preentrenamiento encarnado, y se distribuye junto con estadisticas de normalizacion, configuracion de entrenamiento, procesadores y checksums SHA256. Es relevante porque permite reproducir el diagnostico de "drop-curve" con enmascarado de regiones de interes (ROI) sobre predicciones base sin enmascarar, una pieza del analisis del paper.

El modelo no es un asistente conversacional general: es un artefacto de investigacion para evaluar como las representaciones visuales de un VLM fundacional afectan al control robotico de corto horizonte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM transformer (Qwen3-VL-4B-Instruct) + cabeza de accion compartida para prediccion de chunks |
| Parametros totales | 4B (backbone Qwen3-VL-4B-Instruct); parametros de la cabeza de accion no disponibles |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (backbone `model.safetensors`, cabeza `action_head.safetensors`) |

Otros datos del repositorio: tamano 8.9 GB, pipeline `robotics`, creado el 2026-11-22 y actualizado el 2026-12-06, 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo combina un backbone vision-language Qwen3-VL-4B-Instruct con una cabeza de accion compartida que emite un chunk de 16 pasos x 7 canales. La entrada es una imagen RGB y una instruccion textual; la salida es el chunk de acciones normalizado mediante las estadisticas incluidas en `action_statistics.json` (que tambien contiene la mascara de pinza). El export portable separa explicitamente backbone (`portable/qwen_backbone/`), cabeza (`portable/shared_action_head/`) y procesadores (`processor/`), con manifiestos y `SHA256SUMS` para verificacion de integridad.

El entrenamiento se realizo sobre BridgeData V2 en el marco del preentrenamiento encarnado de DeepVision-VLA, y el checkpoint liberado es `checkpoint-5-10000`. El paper propone una mejora de las representaciones visuales fundacionales para VLA ("Look Before Acting") y evalua su efecto mediante un diagnostico de enmascarado de ROI que compara predicciones enmascaradas frente al baseline sin enmascarar (este checkpoint). No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, composicion completa del dataset, ni si se aplico RLHF/DPO.

## Capacidades

- Prediccion de acciones roboticas en chunks de 16 pasos y 7 canales a partir de una unica imagen RGB y una instruccion en lenguaje natural.
- Comprension visual y linguistica heredada del backbone Qwen3-VL-4B-Instruct (escena, objetos, instrucciones textuales).
- Soporte de diagnosticos de grounding visual mediante enmascarado de regiones de interes (ROI) sobre la entrada visual.
- Integracion con un loader de inferencia verificado y con el codigo de diagnostico del proyecto (no se distribuye un servidor de inferencia generico).
- Capacidades conversacionales, tool calling, agentes multi-paso o modo thinking: no documentadas para este checkpoint (el backbone las tiene, pero el export esta orientado a control robotico).
- Capacidades multilingues: no disponibles.

## Casos de uso

- Reproduccion del diagnostico BridgeData V2: ejecutar el checkpoint sin enmascarar como baseline y comparar frente a predicciones con ROI enmascarada usando el codigo del repositorio, para medir la dependencia del control respecto a regiones visuales concretas.
- Investigacion en representaciones visuales para VLA: usar el par backbone + cabeza como referencia controlada al evaluar nuevas tecnicas de preentrenamiento encarnado sobre el mismo protocolo y dataset.
- Control de manipulacion de corto horizonte en simulacion: el chunk de 16 acciones permite ejecutar politicas de rebanada abierta (open-loop) durante 16 pasos antes de re-planificar, adecuado para tareas tipo BridgeData V2 (empujar, agarrar, colocar).
- Evaluacion comparativa de backbones: sustituir el backbone Qwen3-VL-4B-Instruct por otro VLM manteniendo la cabeza y las estadisticas de accion, para aislar el efecto del modelo visual en el rendimiento de la politica.
- Analisis de sensibilidad a la instruccion: variar el texto de la tarea manteniendo la imagen para estudiar la fidelidad del condicionamiento linguistico en las acciones predichas.
- Docencia y formacion en VLA: el export portable con manifiestos, checksums y configuracion de entrenamiento sirve como ejemplo reproducible de como empaquetar un checkpoint VLA para evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El paper asociado (arXiv:2603.15618, ACM MM 2026) reporta el diagnostico de drop-curve, pero las cifras concretas no aparecen en la model card ni en los metadatos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-9 GB en bf16/fp16 para el backbone de 4B mas la cabeza de accion y overhead de activaciones; el repo ocupa 8.9 GB en disco.
- GPU recomendadas: A100, H100 o L40S para evaluacion por lotes; tambien cabe en GPUs consumer de 16 GB o mas.
- Cabe en consumer GPU: si, en RTX 4090 (24 GB), RTX 4080 (16 GB) y RTX 3090 (24 GB) con margen; en GPUs de 8-12 GB requeriria cuantizacion, no documentada para este export.
- Opciones de despliegue: el autor indica usar el codigo de diagnostico de DeepVision-VLA con su loader verificado; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI (el formato de salida es un chunk de acciones, no texto generativo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este checkpoint ni de alternativas comparables en la informacion proporcionada. Como referencia estructural, el backbone es Qwen3-VL-4B-Instruct (4B, Apache 2.0), y el modelo se situa en la categoria de VLA de manipulacion sobre BridgeData V2, donde otros exponentes habituales son OpenVLA y Octo; no obstante, no se aportan cifras para comparar parametros, contexto, rendimiento ni disponibilidad de forma fiable.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepVision-VLA QwenVLA-OFT H16 | 4B (backbone) + cabeza | no disponible | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen3-VL-4B-Instruct (backbone) | 4B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Alternativas VLA (OpenVLA, Octo) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un checkpoint de investigacion para reproduccion diagnostica, no un modelo listo para produccion: no incluye servidor de inferencia ni API.
- El horizonte de prediccion es fijo (16 pasos, 7 canales) y esta condicionado a la normalizacion de `action_statistics.json`; usar otras estadisticas invalida las salidas.
- Entrenado sobre BridgeData V2, por lo que el dominio visual y de tareas esta acotado a ese dataset; la generalizacion fuera de el no esta documentada.
- Riesgo de alucinacion visual y de instruccion heredado del backbone VLM; en control robotico esto se traduce en acciones incorrectas o inseguras.
- Idiomas soportados no disponibles; no se garantiza el comportamiento multilingue de la instruccion.
- Licencia Apache 2.0 permite uso comercial, pero el autor remite a `UPSTREAM-QWEN3-VL-LICENSE` para el backbone; conviene revisar ambas.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de validacion independiente.
- No se documentan cuantizaciones ni soporte para runtimes estandar (vLLM, llama.cpp, Ollama), lo que limita el despliegue fuera del codigo del proyecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lyl010221-pku/deepvision-vla-qwenvla-oft-h16
- Backbone base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Project page: https://deepvision-vla.github.io/
- Paper (arXiv): https://arxiv.org/abs/2603.15618
- DOI ACM MM 2026: https://dl.acm.org/doi/10.1145/3767308.3835774
- Codigo de diagnostico: https://github.com/yulin-luo/deepvision-vla
- Dataset BridgeV2 ROI: https://huggingface.co/datasets/lyl010221-pku/deepvision-vla-bridgev2-roi
- Coleccion en Hugging Face: https://huggingface.co/collections/lyl010221-pku/deepvision-vla-6b030965d2acd95487d39617
