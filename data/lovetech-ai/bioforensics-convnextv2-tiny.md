# lovetech-ai/bioforensics-convnextv2-tiny

## Resumen

BioForensics ConvNeXtV2-Tiny es un modelo de extracción de características de imagen desarrollado por lovetech-ai, especializado en la detección de reutilización de figuras biomédicas y la verificación de integridad científica. Parte del backbone ConvNeXtV2-Tiny con 29,02 millones de parámetros y se distribuye con pesos en safetensors y ONNX, lo que permite ejecución tanto en GPU como en CPU.

El modelo resuelve un problema concreto: detectar cuándo una figura de un artículo científico (blots, geles, imágenes de tejido, inmunofluorescencias) ha sido reutilizada, editada o disfrazada en otro trabajo. Para ello extrae un embedding global de 256 dimensiones con soporte Matryoshka (recortable a 64 y 128 dimensiones), descriptores densos de 128 dimensiones y mapas de keypoints con offsets, todo en una sola pasada sobre imágenes RGB de 256×256.

Su relevancia radica en que ofrece una licencia MIT plenamente permisiva y entrenamiento sobre datos CC-BY/CC0, a diferencia de alternativas como SSCD de Meta, con restricciones no comerciales, y con rendimiento superior en benchmarks de recuperación entre artículos, edición controlada y desacoplamiento estilo-contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXtV2-Tiny (CNN) |
| Parametros totales | 29.015.652 (29,02 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 256×256 RGB) |
| Tipos de cuantizacion | FP32 (safetensors FP32 con EMA); ONNX FP32 |
| Idiomas soportados | no disponible (modelo de imagen, sin componente de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (110,72 MB), ONNX (110,87 MB) |

## Arquitectura y entrenamiento

El modelo se basa en el backbone ConvNeXtV2-Tiny, una red convolucional moderna que incorpora capas convolucionales con kernel grande y normalización de capa, y produce una salida multi-cabeza en una sola pasada: un embedding global de 256 dimensiones con estructura Matryoshka (recortable a 64 y 128 d), un descriptor denso de 128 dimensiones a resolución H/4 × W/4, y mapas de keypoints con logits y offsets de 2 canales. La entrada es un tensor RGB float32 de tamaño (B, 3, 256, 256) en rango [0, 1].

Según la model card, el entrenamiento se realizó estrictamente sobre datos CC-BY/CC0 separados por artículo (paper-disjoint), con los pesos distribuidos en su versión EMA-only en FP32 con paridad 0.0 respecto al checkpoint de entrenamiento. No se detalla en la información disponible el número de tokens o imágenes de entrenamiento, ni el uso de RLHF/DPO (no aplica en un modelo de visión). El modelo está diseñado para disentanglear estilo de contenido y ofrecer invariancia al color, como muestran los resultados en TissueQuartets y en ediciones controladas.

## Capacidades

- Extracción de características de imagen en una sola pasada: embedding global de 256 dimensiones (recortable a 64/128) más descriptores densos de 128 dimensiones.
- Detección de keypoints con logits y offsets para alineamiento geométrico y matching entre figuras.
- Invariancia al color y a la polaridad: rendimiento del 96,6% en Recolour y del 100% en Invert.
- Desacoplamiento estilo-contenido (99,55% de precisión de ordenación en TissueQuartets).
- Robustez a rotación (hasta 45°), espejado y cambios de resolución y compresión.
- Recuperación de figuras a gran escala (23.547 paneles en el benchmark Controlled 19k).
- Ejecución dual: PyTorch (CUDA) y ONNX Runtime (CPU).
- Sin soporte de texto, tool calling, agentes ni capacidades multilingües (no aplica a un extractor de características).

## Casos de uso

- Detección de integridad en editoriales científicas: al indexar los paneles de figuras de artículos enviados frente a la base de artículos publicados, el modelo devuelve los candidatos más similares con Recall@20 del 95,73% en BioFors, lo que permite revisar reutilizaciones sospechosas antes de publicar.
- Recuperación entre artículos: usar el embedding global de 256 d (o versión de 64 d) para buscar figuras biomédicas en grandes corpus; con Query Any-Hit@20 del 97,2% en SPP-v2 es adecuado para búsqueda de duplicados en bases de datos editoriales.
- Verificación con pocos falsos positivos en pipelines de auditoría: las métricas de la etapa 3 (TPR positivos del 90,67%, ROC-AUC 0,9396 y 0 falsos positivos ante superposiciones adversarias) permiten integrar el modelo como filtro final tras una etapa de recuperación.
- Búsqueda en portátiles sin GPU: con ONNX Runtime y 4 hilos de CPU procesa un panel en 90,9 ms (11 paneles/s), útil para inspección sobre corpus de tamaño moderado en un portátil.
- Indexado masivo en servidor: a 447,4 paneles/s en una RTX 3090 (9,3 GB de VRAM con batch 256) se pueden indexar cientos de miles de figuras en horas, lo que cubre bases editoriales de gran escala.
- Alineamiento geométrico de recortes con solapamiento parcial: los keypoints y descriptores densos permiten emparejar dos figuras que comparten una franja pequeña (por ejemplo, un 10% de solapamiento) en el proceso de revisión de duplicados.
- Monitorización de repositorios de preprints: ejecutar periódicamente la extracción de embeddings y comparar contra un índice histórico para detectar rellamados de figuras antes de la revisión por pares.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados independientemente).

| Tarea | Dataset | Metrica | Valor |
|---|---|---:|---:|
| Recuperación y verificación de figuras biomédicas | BioFors EDD (17.269 paneles) | Recall@20 | 95,73 |
| Recuperación y verificación de figuras biomédicas | BioFors EDD (17.269 paneles) | PQ8 64-d Recall@20 (8 B/panel) | 91,9 |
| Recuperación entre artículos | SPP-v2 Cross-Paper (47.379 paneles) | Directed Recall@20 | 61,46 |
| Recuperación entre artículos | SPP-v2 Cross-Paper (47.379 paneles) | Query Any-Hit@20 | 97,2 |
| Recuperación con 19 ediciones controladas | Controlled 19k (23.547 galería) | Overall Recall@20 | 93,6 |
| Recuperación con 19 ediciones controladas | Controlled 19k (23.547 galería) | Recolour Recall@20 | 96,6 |
| Recuperación con 19 ediciones controladas | Controlled 19k (23.547 galería) | Invert Recall@20 | 100 |
| Desacoplamiento estilo-contenido | Held-Out TissueQuartets (500 conjuntos) | Ordering Accuracy | 99,55 |
| Verificación de etapa 3 (5 puertas) | Stage 3 Forensics Benchmark (1.400 pares) | 5-Gate Pos TPR | 90,67 |
| Verificación de etapa 3 (5 puertas) | Stage 3 Forensics Benchmark (1.400 pares) | ROC-AUC | 0,9396 |

El autor además indica en la model card comparaciones declaradas frente a SSCD-R50 de Meta y a matchers genéricos (LoFTR, EfficientLoFTR, LightGlue): SSCD-R50 obtiene 95,06% en BioFors, 52,17% en SPP-v2, 81,51% en Controlled 19k, 6,9% en Invert y 14,30% en TissueQuartets. Estos datos son declaraciones del autor y no constan como verificados.

## Requisitos de hardware

- Pesos: safetensors FP32 de 110,72 MB y ONNX FP32 de 110,87 MB; el repositorio completo ocupa 0,2 GB.
- VRAM en GPU: 9,3 GB en una RTX 3090 con batch 256 y precisión bf16; para batch 1 o batches pequeños el consumo es mucho menor y el modelo cabe holgadamente en GPUs de consumo con 4-8 GB de VRAM.
- GPU recomendadas: RTX 3090 (447,4 paneles/s), H100 y A100 para mayor throughput; RTX 4090 es compatible para cargas de indexado.
- CPU: ONNX Runtime con 4 hilos procesa un panel en 90,9 ms medianos (11 paneles/s), por lo que funciona en portátiles sin GPU.
- Opciones de despliegue: PyTorch (CUDA/CPU) y ONNX Runtime; no se publican scripts para vLLM, TGI, llama.cpp ni Ollama (no aplica a un modelo de visión sin componente de texto).
- Latencia y throughput: 2,24 ms/panel (447,4 paneles/s) en RTX 3090 bf16 con batch 256; 90,9 ms/panel en CPU ONNX a 4 hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Rendimiento en BioFors Recall@20 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bioforensics-convnextv2-tiny (este) | 29,02 M | Recuperación biomédica de figuras | 95,73% (declarado por el autor) | MIT | Hugging Face |
| SSCD-R50 (Meta) | no disponible en la información | Recuperación de copias | 95,06% (según el autor) | no comercial | no disponible en la información |
| Matching genérico (LoFTR / EfficientLoFTR / LightGlue) | no disponible | Matching de imagen local | no disponible en la información | no disponible | no disponible |
| DINOv2-B zero-shot (citado por el autor) | no disponible | Descriptor visual general | 30,00% en TissueQuartets frente a 99,55% del modelo | no disponible en la información | no disponible |

No se dispone de datos de benchmarks independientes ni de comparativas con otros extractores biomédicos en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks proceden del model-index del autor con el campo verified a false y no constan verificados de forma independiente; conviene reproducirlos con los propios datos antes de usarlos en producción.
- El modelo está orientado a figuras biomédicas; su rendimiento fuera de ese dominio (imágenes naturales, satélite, documentos) no está documentado.
- Riesgo de falsos positivos y negativos en figuras muy editadas, comprimidas o con recortes extremos: el Recall@20 en SPP-v2 (61,46%) indica que la recuperación directa entre artículos tiene margen de mejora.
- La entrada está fijada a 256×256 RGB en [0, 1]; figuras de alta resolución deben redimensionarse, lo que puede afectar a detalles finos.
- Aunque la licencia es MIT y el entrenamiento se declara sobre datos CC-BY/CC0 paper-disjoint, no se detalla la composición exacta del dataset ni los procedimientos de limpieza, por lo que conviene auditar la procedencia de los datos para aplicaciones reguladas.
- No es un modelo de texto ni multimodal: no puede generar explicaciones, etiquetas en lenguaje natural ni interactuar por conversación; requiere un pipeline externo para búsqueda, umbralización y verificación final.
- Los tiempos de latencia y throughput declarados dependen de hardware concreto (RTX 3090, CPU de 4 hilos) y pueden variar en otras configuraciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lovetech-ai/bioforensics-convnextv2-tiny
- No se han encontrado en la información disponible enlaces adicionales a papers, blogs, repositorios o demos.
