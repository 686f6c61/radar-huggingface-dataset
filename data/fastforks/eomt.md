# fastforks/eomt

## Resumen

EoMT (encoder-only mask transformer) es un modelo de segmentación semántica presentado por Kerssies et al. en 2025. Se trata de un ViT-L/16 "plano" en el que los últimos bloques del encoder incorporan además las consultas de máscara, de modo que la arquitectura prescinde del decodificador separado típico de los mask transformers clásicos. Los checkpoints publicados están preentrenados con DINOv2 o DINOv3 y afinados sobre ADE20K (SceneParsing, 150 clases), por lo que la tarea concreta es la segmentación semántica por píxel.

El repositorio `fastforks/eomt` no aloja pesos: es únicamente una model card de integración. La librería fastforks descarga los pesos de los repositorios de los autores (`tue-mps/...`) y los verifica contra hashes SHA-256 registrados en su `card.toml`. Existen dos variantes: `eomt-l-dinov2-ade20k@1` (licencia MIT) y `eomt-l-dinov3-ade20k@1` (MIT AND LicenseRef-DINOv3-License).

Su relevancia práctica está en el rendimiento y el consumo: con entrada de 1024x2048 y el backend de kernels propietario alcanza 35,1 ms por imagen en una RTX 5060 Ti de 16 GB, con picos de memoria en torno a 1,3 GiB, y admite entradas de hasta 3000x4000 (12 MP) en esa misma GPU. Es, por tanto, una opción orientada a despliegue de segmentación de alta resolución en hardware de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ViT-L/16 encoder-only mask transformer (consultas de máscara en los últimos bloques) |
| Parámetros totales | no disponible (ViT-L/16, ~300 M típicos de la familia, no confirmado en la información) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de cualquier H x W >= 1, probado hasta 3000x4000) |
| Tipos de cuantización | fp32 (original), fp16 (portable y kernels), TensorRT fp16; no se documentan otras |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT (variante DINOv2); MIT AND LicenseRef-DINOv3-License (variante DINOv3) |
| Formato de pesos | safetensors + config.json (pesos alojados en repos de los autores) |
| Pipeline | image-segmentation |
| Salida | logits por píxel (etiquetas de clase con `logits=True`) |
| Backends | `portable`, `kernels` |
| Preentrenamiento | DINOv2 / DINOv3 |
| Dataset de afinado | ADE20K SceneParsing (150 clases) |

## Arquitectura y entrenamiento

EoMT es un transformer de visión tipo ViT-L/16 con parche de 16x16 en el que los últimos bloques del encoder portan también las consultas de máscara, eliminando el decodificador independiente de los mask transformers convencionales. El resultado es una arquitectura encoder-only que produce directamente logits de segmentación por píxel. El preentrenamiento proviene de DINOv2 (variante `eomt-l-dinov2-ade20k`) o DINOv3 (variante `eomt-l-dinov3-ade20k`), y el afinado se realiza sobre ADE20K SceneParsing con 150 clases semánticas.

Los datos de preentrenamiento citados son LVD-142M, el conjunto de imágenes web curado de DINOv2, que no está liberado públicamente, más ADE20K para la fase supervisada. La información disponible no detalla el número de tokens de imagen, la composición exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables en un modelo de segmentación). La innovación técnica destacable es la fusión de consultas de máscara dentro del encoder, que reduce la profundidad efectiva de la red y explica los tiempos de inferencia medidos.

## Capacidades

- Segmentación semántica densa por píxel sobre 150 clases de ADE20K.
- Entrada de una única imagen RGB de cualquier resolución H x W >= 1, con redimensionado o padding interno.
- Salida de logits por píxel (no probabilidades calibradas por defecto).
- Procesamiento de imágenes de alta resolución: probado hasta 3000x4000 (12 MP) en fp16 en una RTX 5060 Ti de 16 GB.
- Dos backends de ejecución: `portable` (PyTorch) y `kernels` (kernels optimizados de fastforks).
- Compatibilidad con `torch.compile` y exportación a ONNX + TensorRT (fp16).
- Verificación de integridad de pesos mediante SHA-256 contra el `card.toml` de fastforks.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo generativo de texto.

## Casos de uso

- Segmentación semántica de imágenes aéreas o de satélite: el modelo admite entradas de hasta 12 MP (3000x4000) con un pico de 14,5 GiB en fp16, lo que permite procesar ortofotos de alta resolución sin trocear en exceso y clasificar suelo, vegetación, edificios y agua por píxel.
- Preprocesado en pipelines de conducción autónoma o robótica: con 35-39 ms por frame a 1024x2048 en el backend `kernels`, encaja en presupuestos de tiempo real moderado para segmentar escenas urbanas (carretera, acera, vehículos, peatones) antes de etapas de planificación.
- Edición de imagen y vídeo asistida: la máscara semántica por clase permite aislar regiones (cielo, vegetación, suelo) para sustitución de fondos, corrección de color selectiva o composición, con la ventaja de una sola pasada y sin modelo generativo adicional.
- Análisis de imágenes médicas o microscopía (con reentrenamiento): la arquitectura encoder-only facilita el afinado sobre datasets propios de 150 clases o menos; la licencia MIT de la variante DINOv2 permite uso comercial sin restricciones adicionales.
- Control de calidad industrial: segmentar piezas, defectos o superficies en líneas de inspección a 1080x1920 (63,2 ms portable / 51,5 ms kernels) en una GPU de consumo, integrable vía ONNX Runtime o TensorRT en el pipeline de visión existente.
- Investigación en visión por computador: servir de baseline reproducible para comparar variantes DINOv2 frente a DINOv3 sobre ADE20K, con pesos verificados por hash y métricas de latencia y memoria publicadas en la model card.
- Despliegue en edge con GPU de consumo: la variante `portable` a 480x640 consume 50,3 ms y unos 1,9 GiB pico, lo que permite ejecutarla en tarjetas de 8 GB o incluso en GPUs integradas con suficiente memoria compartida.

## Benchmarks y rendimiento

Los datos disponibles son de latencia y memoria, no de métricas de calidad de segmentación (mIoU no publicada en la información proporcionada).

Segmentación sintética, entrada 1024x2048, RTX 5060 Ti 16 GB (sm_120):

| Modelo | Original fp32 | Original | Portable | Kernels | Aceleración kernels vs original | Pico MiB (portable) |
|---|---|---|---|---|---|---|
| `eomt-l-dinov2-ade20k` | 178 ms | 63,7 ms | 51,2 ms | 35,1 ms | 1,8x | 1357 / 1504 |
| `eomt-l-dinov3-ade20k` | 186 ms | 72,1 ms | 55,0 ms | 38,9 ms | 1,9x | 1355 / 1484 |

Velocidad y memoria a tamaño fijo (tiempo ms / pico asignado / reservado MiB):

| Modelo | Modo | 480x640 | 720x1280 | 1080x1920 | 3000x4000 (12 MP) |
|---|---|---|---|---|---|
| `eomt-l-dinov2-ade20k` | portable | 50,3 / 1917 / 2484 | 55,4 / 2412 / 3506 | 63,2 / 3417 / 4834 | 129,2 / 14890 / 15016 |
| `eomt-l-dinov2-ade20k` | kernels | 38,5 / 1917 / 2484 | 43,8 / 2412 / 3506 | 51,5 / 3417 / 4834 | 117,4 / 14890 / 15016 |
| `eomt-l-dinov3-ade20k` | portable | 54,2 / 1916 / 2486 | 59,2 / 2411 / 3502 | 67,0 / 3415 / 4836 | 133,1 / 14889 / 15016 |
| `eomt-l-dinov3-ade20k` | kernels | 42,5 / 1916 / 2486 | 47,7 / 2411 / 3502 | 55,3 / 3415 / 4836 | 121,2 / 14889 / 15016 |

Arranque y primera llamada (512x512):

| Modelo | Carga original | Carga portable | Carga kernels | Primera llamada original | Primera llamada portable | Primera llamada kernels |
|---|---|---|---|---|---|---|
| `eomt-l-dinov2-ade20k` | 4,80 s | 3,13 s | 2,83 s | 0,54 s | 0,05 s | 0,25 s |
| `eomt-l-dinov3-ade20k` | 1,83 s | 3,20 s | 2,92 s | 0,07 s | 0,08 s | 0,23 s |

`torch.compile` y TensorRT (entrada 1024x2048):

| Modelo | Portable | Compile | TensorRT fp16 | Kernels | Compilación en frío | Build ONNX + engine |
|---|---|---|---|---|---|---|
| `eomt-l-dinov2-ade20k` | 51,2 ms | 49,4 ms | 54,3 ms | 35,1 ms | 16,5 s | 52,9 s |
| `eomt-l-dinov3-ade20k` | 55,0 ms | 50,0 ms | 61,9 ms | 38,9 ms | 22,1 s | 57,5 s |

## Requisitos de hardware

- VRAM estimada: unos 1,9 GiB pico a 480x640, 3,4 GiB a 1080x1920 y 14,5 GiB a 3000x4000 (12 MP), en fp16 con backend `portable` o `kernels` (valores medidos en RTX 5060 Ti 16 GB).
- GPU recomendadas: RTX 5060 Ti 16 GB (hardware de referencia de los benchmarks), RTX 4090 / 4080 para mayor margen, A100 o H100 para lotes grandes o servicio concurrente. Para 12 MP se necesita al menos 16 GB de VRAM.
- Cabe en GPU de consumo: sí, desde tarjetas de 8 GB para resoluciones de hasta 1080x1920; para 12 MP se requiere una GPU de 16 GB o más.
- Opciones de despliegue: librería fastforks (backends `portable` y `kernels`), PyTorch con `torch.compile`, exportación a ONNX y TensorRT fp16 (`onnxruntime`/TensorRT), y el código original de Hugging Face Transformers en el commit `c4c4605f9618`.
- Latencia y throughput: 35,1 ms (DINOv2) y 38,9 ms (DINOv3) por imagen a 1024x2048 con `kernels`; 117,4 y 121,2 ms a 12 MP. El backend `kernels` es entre 1,4x y 1,9x más rápido que el código original. La primera llamada con `portable` es de 0,05-0,08 s, frente a 0,23-0,25 s con `kernels`.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto / entrada | Licencia | Comercial | Disponibilidad |
|---|---|---|---|---|---|---|
| EoMT (este repo) | ViT-L/16 encoder-only mask transformer | no disponible | cualquier H x W, probado 12 MP | MIT / MIT + DINOv3 | sí | pesos en repos de `tue-mps`, verificación por hash |
| Segment Anything (SAM) | ViT + prompt encoder + mask decoder | no disponible en la información | imágenes de alta resolución | Apache-2.0 (SAM) | sí | pesos públicos en Meta AI |
| Mask2Former | Transformer con decodificador de máscaras | no disponible en la información | resolución variable | MIT/Apache según checkpoint | depende del checkpoint | pesos públicos en Hugging Face |
| SegFormer | Transformer jerárquico con MLP decoder | no disponible en la información | resolución variable | Apache-2.0 / NVIDIA Source Code | depende del checkpoint | pesos públicos en Hugging Face |

La comparación cuantitativa de mIoU con SAM, Mask2Former o SegFormer no está disponible en la información proporcionada. EoMT destaca por su latencia medida (35-39 ms a 1024x2048 en una GPU de consumo) y por la verificación de integridad de pesos, no por métricas de calidad publicadas en esta ficha.

## Limitaciones y advertencias

- El repositorio `fastforks/eomt` no contiene pesos: es solo una model card. La descarga real se hace desde los repos de `tue-mps` y debe verificarse el SHA-256 contra el `card.toml` de fastforks.
- La licencia es mixta y depende de la variante: la de DINOv3 incorpora LicenseRef-DINOv3-License, que exige redistribuir su texto; aunque no excluye el uso comercial, conviene revisarla antes de producción.
- El código original se distribuye como paquete de uso en investigación (Apache-2.0); la model card advierte de que se revise la licencia antes de cualquier otro uso.
- No hay métricas de calidad de segmentación (mIoU, pixel accuracy) publicadas en la información disponible; no se puede afirmar su precisión frente a alternativas sin evaluarla sobre el dataset objetivo.
- El modelo está afinado sobre ADE20K (150 clases); su comportamiento en dominios fuera de distribución (imágenes médicas, satelitales, industriales) requiere reentrenamiento o validación específica.
- Los datos de preentrenamiento LVD-142M no están liberados, lo que limita la reproducibilidad completa del entrenamiento.
- El rendimiento medido corresponde a una RTX 5060 Ti 16 GB con sm_120; en otras GPU los tiempos y el consumo de memoria pueden variar.
- El backend `kernels` es específico de fastforks y no está disponible en el ecosistema estándar de PyTorch; su uso ata el despliegue a esa librería.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni capacidades multilingües; no debe evaluarse con benchmarks tipo MMLU o HumanEval.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de errores de clasificación por píxel en clases poco representadas de ADE20K.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/eomt
- Pesos DINOv2 (autores): https://huggingface.co/tue-mps/ade20k_semantic_eomt_large_512
- Pesos DINOv3 (autores): https://huggingface.co/tue-mps/eomt-dinov3-ade-semantic-large-512
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels de fastforks: https://huggingface.co/fastforks/kernels
- `card.toml` con hashes SHA-256: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/segmentation/models/eomt/card.toml
- Benchmarks y protocolo: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Código original (Hugging Face Transformers, commit `c4c4605f9618`): https://github.com/huggingface/transformers
- Evidencia de licencia: https://huggingface.co/tue-mps/ade20k_semantic_eomt_large_512/blob/aeb262f5a0bc609236d27f1277c3173ce57aeb27/README.md
