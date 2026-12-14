# mistyeye2088/PinPoint-175M

## Resumen

PinPoint-175M es un modelo de localización de elementos de interfaz gráfica (GUI grounding) desarrollado por el usuario mistyeye2088 a partir de `microsoft/Florence-2-base`. Su propósito es resolver una tarea concreta dentro de los agentes de computer-use: dada una captura de pantalla y una instrucción en lenguaje natural, devolver las coordenadas del elemento objetivo en un único pase hacia delante, sin decodificación autorregresiva.

La innovación principal consiste en eliminar el decodificador BART de 6 capas de Florence-2-base y sustituirlo por una cabeza espacial de tipo Stage-2 FPN (48×48) con pointer espacial, offset local por patch, regresión de caja y una cabeza de "groundability" que permite rechazar peticiones cuando el elemento no existe en pantalla. El modelo exporta a un único archivo ONNX INT8 de 178,9 MB pensado para ejecutarse en CPU en equipos corporativos sin GPU.

Con 175 millones de parámetros, PinPoint-175M v2 reporta un 77,6 % en ScreenSpot-v2 (83,0 % en escritorio) y hasta un 30,4 % en OSWorld-G 1080p con zoom de dos pases, cifras competitivas frente a modelos autorregresivos de 2B a 7B parámetros, con un coste de inferencia drásticamente menor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Florence-2-base sin decodificador BART: backbone DaViT + encoder BART de 6 capas + cabeza FPN Stage-2 (48×48) con pointer espacial, offset local, caja y groundability |
| Parametros totales | 175M (0,175B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de un solo pase sin decodificación autorregresiva) |
| Tipos de cuantizacion | INT8 (ONNX); pesos FP32 para el checkpoint PyTorch |
| Idiomas soportados | en, zh (limitado en texto chino según el autor) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (INT8, 178,9 MB), PyTorch `.pt` |
| Modelo base | microsoft/Florence-2-base |
| Tamano del repositorio | 45,5 GB |
| Fecha de creacion | 2026-12-12 |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/Florence-2-base`, que combina un backbone visual DaViT con un encoder BART de 6 capas. Se eliminan el decodificador BART de 6 capas y el `lm_head`, y se añade una cabeza espacial que fusiona las características de Stage-2 del DaViT (resolución 48×48) con las del encoder (24×24) mediante una FPN ligera. La salida es un mapa de logits de pointer espacial a 48×48, un offset local `(dx, dy)` por patch, una regresión de caja `(w, h)` y un `presence_logit` que actúa como cabeza de rechazo. Toda la predicción se produce en un solo forward pass, sin caché KV ni tokens autorregresivos.

El entrenamiento de v2 se realizó sobre 105.000 muestras limpias y verificadas contra fugas de los benchmarks de evaluación (deduplicación por hash RGB 64×64). El recetario incluye un 35 % de recortes aleatorios 1:1 a 768×768 para soportar resoluciones 2K, y un esquema de rechazo "shortcut-free" con un 15 % de negativos duros entre imágenes y un 5 % de negativos con el objetivo eliminado mediante LaMa o relleno de bordes, de modo que el modelo no pueda apoyarse en artefactos visuales. Se entrenó 5 épocas con batch efectivo 32, AdamW (lr 1e-4 en cabeza, 3e-5 en backbone), decaimiento coseno y BF16. Los datos provienen de `easyr1-grounding-dataset-30k`, `IntentLoc-Grounding-Data`, `wave-ui`, `gui-grounding-gta1-3200-filtered` y `ShowUI-desktop`.

## Capacidades

- Localización de elementos de interfaz (GUI grounding) en un solo pase: devuelve caja `(x1, y1, x2, y2)` y probabilidad de presencia.
- Rechazo de peticiones ("refusal") cuando el elemento solicitado no está presente en la captura, con TNR 67,2 % y TPR 98,8 % en v2.
- Soporte de resoluciones 2K mediante recorte-zoom nativo y estrategia coarse-to-fine de dos pases en inferencia.
- Inferencia en CPU sin GPU mediante ONNX INT8, con paridad FP32 (diferencia máxima 1,79e-7).
- Buen rendimiento en texto en inglés e iconos independientes del idioma.
- Capacidad multilingüe limitada: el tokenizador BART de Florence-2-base es solo inglés, por lo que el texto en chino se maneja mal.
- No es un modelo generativo de texto: no produce respuestas en lenguaje natural ni razonamiento multi-paso, solo coordenadas.

## Casos de uso

- Automatización de escritorio corporativo en CPU: en equipos sin GPU (por ejemplo, Intel Ultra 7 265 con OpenVINO), PinPoint-175M ejecuta la localización de un elemento en un único pase ONNX de 178,9 MB, lo que permite agentes de computer-use en flotas de escritorios empresariales.
- Agentes RPA de clics y relleno de formularios: dado un comando como "pulsa el botón Enviar", el modelo devuelve la caja del botón y el agente ejecuta la acción; la cabeza de rechazo evita clics erróneos cuando el control no existe.
- Automatización de pruebas de interfaz: integrado en pipelines de QA, localiza controles por descripción semántica en lugar de por selectores frágiles, con la ventaja de que la inferencia cabe en CPU y no requiere GPU en los runners.
- Asistentes de accesibilidad: convierte instrucciones en lenguaje natural en coordenadas sobre la pantalla para usuarios con dificultades motoras, con latencia baja al evitar decodificación autorregresiva.
- Grounding de iconos en interfaces multilingües: los iconos son independientes del idioma, por lo que el modelo es útil en escritorios con texto mixto; el autor recomienda combinarlo con RapidOCR (~50 ms en CPU) para el texto chino.
- Preprocesado para agentes de computer-use de mayor tamaño: usar PinPoint-175M como etapa rápida de localización coarse y delegar en un modelo mayor (o en el zoom de dos pases) las tareas que requieran mayor precisión en 2K.
- Detección de elementos ausentes en pantalla: la cabeza de groundability permite filtrar peticiones inválidas antes de invocar un modelo más costoso, reduciendo falsos positivos en pipelines de agentes.

## Benchmarks y rendimiento

| Modelo | Parametros | Decodificacion | ScreenSpot-v2 | OSWorld-G (1080p) | Notas |
|---|---:|---|---:|---:|---|
| PinPoint-175M v2 | 0,175B | Single-pass ONNX | 77,6 % (Desktop 83,0 %) | 30,4 % (2-pass zoom) | 178,9 MB INT8, CPU-first |
| PinPoint-175M v2 (Ep 3) | 0,175B | Single-pass | 76,9 % (Desktop 80,4 %) | 24,7 % → 30,4 % | Checkpoint intermedio |
| PinPoint-175M v1 | 0,175B | Single-pass | 75,5 % (Desktop 78,8 %) | 18,2 % | Archivado |
| OS-Atlas-Base-4B | 4B | Autorregresivo | 68,5 % | 27,7 % | 23× más grande |
| UGround-V1-7B | 7B | Autorregresivo | 76,3 % | 36,4 % | 40× más grande |
| ShowUI-2B | 2B | Autorregresivo | 77,3 % | no disponible | 11× más grande |
| Qwen2.5-VL-3B | 3B | Autorregresivo | ~80 % | 27,3 % | 17× más grande |
| Qwen2.5-VL-7B | 7B | Autorregresivo | 84,7 % | 31,4 % | 40× más grande |
| UI-TARS-1.5-7B | 7B | Autorregresivo | ~90 % | 49,6 % | Baseline frontier 7B GPU |

Datos adicionales de v2: ScreenSpot v1 78,1 % (DT 89,7 % / DI 68,6 %); rechazo TNR 67,2 % / TPR 98,8 %; paridad FP32 del ONNX INT8 con diferencia máxima de 1,79e-7.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el archivo ONNX INT8 ocupa 178,9 MB, por lo que la inferencia en CPU necesita del orden de unos cientos de MB de RAM.
- GPU recomendadas: no aplica para el flujo principal; el modelo está diseñado para CPU. Puede ejecutarse en GPU si se desea, pero no es el objetivo del autor.
- Cabe en cualquier CPU de escritorio moderna; el autor cita como referencia un Intel Ultra 7 265 con OpenVINO.
- Opciones de despliegue: ONNX Runtime (CPU), OpenVINO; el checkpoint `.pt` puede cargarse con PyTorch.
- Latencia y throughput: no se han publicado cifras concretas de latencia o throughput en la información disponible; el autor menciona ~50 ms en CPU para el OCR complementario (RapidOCR), no para el propio modelo.

## Comparativa con modelos similares

| Aspecto | PinPoint-175M v2 | ShowUI-2B | Qwen2.5-VL-3B | UI-TARS-1.5-7B |
|---|---|---|---|---|
| Parametros | 0,175B | 2B | 3B | 7B |
| Decodificacion | Single-pass | Autorregresiva | Autorregresiva | Autorregresiva |
| ScreenSpot-v2 | 77,6 % | 77,3 % | ~80 % | ~90 % |
| OSWorld-G 1080p | 30,4 % | no disponible | 27,3 % | 49,6 % |
| Licencia | Apache 2.0 | no disponible | no disponible | no disponible |
| Despliegue | ONNX INT8 en CPU | GPU recomendada | GPU recomendada | GPU recomendada |

La ventaja de PinPoint-175M es la relación rendimiento/tamaño: iguala o supera a modelos 11× a 40× mayores en ScreenSpot-v2 con una fracción del coste computacional y sin necesidad de GPU. Su desventaja clara es OSWorld-G, donde los modelos frontier de 7B siguen siendo superiores.

## Limitaciones y advertencias

- Texto en chino: el tokenizador BART de Florence-2-base es solo inglés; el modelo es débil en texto chino y el autor recomienda emparejarlo con RapidOCR para escritorios en chino.
- Sesgos: no se han documentado sesgos específicos, pero al entrenarse sobre datasets de grounding de escritorio, puede tener menor cobertura en interfaces móviles o dominios poco representados.
- Alucinación de coordenadas: aunque la cabeza de rechazo reduce falsos positivos (TNR 67,2 %), un 32,8 % de los casos sin objetivo pueden producir una localización espuria; conviene validar en producción.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Florence-2-base también es Apache 2.0; verificar el cumplimiento de las licencias de los datasets de entrenamiento si se redistribuye.
- Contexto y modalidad: no es un modelo de lenguaje; no genera texto ni razonamiento, solo cajas y probabilidad de presencia.
- Repositorio de 45,5 GB: incluye checkpoints archivados (v0, v1) que no son necesarios para el despliegue; descargar solo los archivos de `v2/`.
- Estado del proyecto: v3 está en I+D y v2 es la versión "shipped"; el proyecto tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/mistyeye2088/PinPoint-175M
- Modelo base: https://huggingface.co/microsoft/Florence-2-base
- Dataset de entrenamiento: https://huggingface.co/datasets/mlfoundations-cua-dev/easyr1-grounding-dataset-30k-not_grounded-SE-GUI-3B-2MP
- Dataset de entrenamiento: https://huggingface.co/datasets/fansunqi/IntentLoc-Grounding-Data
- Dataset de entrenamiento: https://huggingface.co/datasets/agentsea/wave-ui
- Dataset de entrenamiento: https://huggingface.co/datasets/jwaters8978/gui-grounding-gta1-3200-filtered
- Dataset de entrenamiento: https://huggingface.co/datasets/showlab/ShowUI-desktop
- Benchmark: https://huggingface.co/datasets/bevaya/ScreenSpot
- Benchmark: https://huggingface.co/datasets/OS-Copilot/ScreenSpot-v2
- Benchmark: https://huggingface.co/datasets/MMInstruction/OSWorld-G
