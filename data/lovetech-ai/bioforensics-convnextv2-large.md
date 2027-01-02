# lovetech-ai/bioforensics-convnextv2-large

## Resumen

`bioforensics-convnextv2-large` es un modelo de extracción de características visuales desarrollado por lovetech-ai, especializado en la detección de reutilización de figuras biomédicas y en la verificación de alineamiento geométrico en publicaciones científicas. Se basa en una red convolucional ConvNeXtV2-Large con 199,04 millones de parámetros y opera sobre imágenes RGB de 384×384 píxeles, produciendo un embedding global Matryoshka de 64, 128 o 256 dimensiones, un descriptor denso, y mapas de keypoints y offsets en una sola pasada.

El modelo aborda un problema de integridad científica: detectar figuras duplicadas o manipuladas entre artículos, incluyendo ediciones controladas como recoloreado, inversión o recortes parciales. Su relevancia radica en que ofrece pesos abiertos bajo licencia MIT (a diferencia de alternativas como SSCD, de uso no comercial), lo que facilita su integración en pipelines de revisión editorial y auditoría de publicaciones.

Forma parte de una suite junto a `bioforensics-dinov2-large`, con el que se combina en un ensamblado de 505 millones de parámetros para tareas de verificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXtV2-Large (CNN con convoluciones depthwise 7×7 y Global Response Normalization, fusionada con un Bio Side-Stem de polaridad antisimétrica 4×) |
| Parametros totales | 199.042.708 (199,04 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada fija de 384×384 RGB) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32 EMA; el autor menciona un descriptivo PQ8 de 64 dimensiones para recuperación, pero no cuantizaciones del modelo) |
| Idiomas soportados | No disponible (modelo de visión, sin capacidades de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, 759,34 MB, FP32 EMA) |

## Arquitectura y entrenamiento

El modelo emplea una columna vertebral ConvNeXtV2-Large con convoluciones depthwise de kernel grande (7×7) y Global Response Normalization (GRN), a la que se añade un Bio Side-Stem de polaridad antisimétrica con un factor 4×. En una única pasada genera cuatro salidas: un embedding global de 256 dimensiones con estructura Matryoshka (utilizable a 64, 128 o 256 dimensiones), un descriptor denso de forma `(B, 128, H/4, W/4)`, un mapa de logits de keypoints `(B, 1, H/4, W/4)` y un mapa de offsets de keypoints `(B, 2, H/4, W/4)`. Esta combinación permite realizar verificación geométrica densa sin depender de detectores de keypoints externos.

Según la model card, el entrenamiento se realizó estrictamente sobre datos CC-BY y CC0 con particiones disjuntas por artículo (paper-disjoint). No se especifican en la información disponible el número total de tokens o imágenes de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO. El modelo destaca especialmente en blots de Western suaves y tiras estrechas de menos de 60 píxeles, escenarios donde los detectores de keypoints convencionales rinden peor.

## Capacidades

- Extracción de características de imágenes biomédicas y figuras científicas, con embedding global Matryoshka de 64, 128 o 256 dimensiones.
- Recuperación de figuras reutilizadas mediante búsqueda por similitud (Recall@20) sobre grandes galerías.
- Verificación geométrica densa mediante mapas de keypoints y offsets generados en una única pasada.
- Detección de ediciones controladas: recoloreado, inversión de polaridad y recortes parciales con solapamiento mínimo (documentado hasta un 10 % de solapamiento).
- Invariación a rotaciones (documentada hasta 45 grados en la correspondencia de características densas).
- Disentanglement entre estilo y contenido, evaluado en el conjunto TissueQuartets.
- Descriptores comprimidos: el autor reporta un modo PQ8 de 64 dimensiones (8 bytes por panel) con Recall@20 del 92,3 % en BioFors.
- No dispone de capacidades de generación de texto, tool calling, razonamiento multi-paso, visión generativa ni procesamiento de audio.

## Casos de uso

- Auditoría de integridad en editoriales científicas: integrar el modelo en el flujo de revisión de manuscritos para comparar automáticamente cada figura contra una galería histórica de paneles publicados y detectar duplicados o reutilizaciones entre artículos.
- Detección de manipulación de blots y geles: su rendimiento del 97,0 % de TPR en blots reales permite priorizar revisiones manuales de figuras de Western blot que presenten ediciones de inversión o recoloreado.
- Revisión de tesis doctorales y preprints: búsqueda de figuras reutilizadas en repositorios como arXiv o servidores institucionales usando el índice de embeddings de 64 dimensiones para mantener un coste de almacenamiento de 8 bytes por panel.
- Verificación de agrupaciones en figuras con múltiples paneles: la puntuación de desambiguación estilo/contenido (99,9 % de precisión en TissueQuartets) permite comprobar si dos paneles pertenecen a la misma muestra o experimento.
- Construcción de índices de búsqueda visual en repositorios biomédicos: despliegue del modelo en GPU para generar embeddings de miles de paneles (hasta 79,4 paneles/s en una RTX 3090 en bf16) y alimentar un motor de recuperación vectorial.
- Sistemas de alertas en revistas y plataformas de revisión por pares: predicción de pares sospechosos mediante el clasificador de gates de verificación con ROC-AUC de 0,9464 y 0 falsos positivos documentados en superposiciones adversariales.
- Combinación con `bioforensics-dinov2-large` como ensamblado: usar ambos modelos para tareas de verificación con mayor exigencia de precisión (96,88 % en BioFors y 98,8 % en blots y geles según la model card).

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados por un tercero, según el model-index):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Recuperación y verificación de figuras biomédicas | BioFors EDD (17.269 paneles) | Recall@20 | 95,49 |
| Recuperación y verificación de figuras biomédicas | BioFors EDD (17.269 paneles) | PQ8 64-d Recall@20 (8 B/panel) | 92,3 |
| Recuperación de reutilización entre artículos | SPP-v2 Cross-Paper (47.379 paneles) | Directed Recall@20 | 60,89 |
| Recuperación de reutilización entre artículos | SPP-v2 Cross-Paper (47.379 paneles) | Query Any-Hit@20 | 97,3 |
| Recuperación con 19 ediciones controladas | Controlled 19k (galería de 23.547 paneles) | Overall Recall@20 | 92,55 |
| Recuperación con 19 ediciones controladas | Controlled 19k (galería de 23.547 paneles) | Recolour Recall@20 | 86,1 |
| Recuperación con 19 ediciones controladas | Controlled 19k (galería de 23.547 paneles) | Invert Recall@20 | 100 |
| Disentanglement estilo-contenido | Held-Out TissueQuartets (500 conjuntos) | Ordering Accuracy | 99,9 |
| Verificación con 5 gates (etapa 3) | Stage 3 Forensics Benchmark (1.400 pares) | 5-Gate Pos TPR | 92,5 |
| Verificación con 5 gates (etapa 3) | Stage 3 Forensics Benchmark (1.400 pares) | ROC-AUC | 0,9464 |

La model card añade además desgloses no incluidos en el model-index, como 97,0 % de TPR en blots reales, 95,2 % en tiras estrechas de menos de 60 píxeles y 0 falsos positivos adversariales en overlays, así como comparaciones con LoFTR-Rot4 (79,2 % en real) y EfficientLoFTR (77,9 % en real). No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K, etc.), ya que el modelo no es de texto.

## Requisitos de hardware

- VRAM estimada: la model card indica 8,0 GB de VRAM con tamaño de lote B=64 en RTX 3090 en bf16, lo que sitúa el uso de memoria en el entorno de los 8 GB para inferencia por lotes.
- GPUs recomendadas: RTX 3090 (79,4 paneles/s, 12,60 ms por panel en bf16); GPUs de gama superior como A100 o H100 no están documentadas, pero deberían rendir de forma proporcional.
- ¿Cabe en GPU de consumo? Sí: los 8,0 GB en RTX 3090 sugieren compatibilidad con GPUs de consumo con 8 GB o más de VRAM. El autor señala que para CPU se utilice la variante `bioforensics-convnextv2-tiny` (90,9 ms en ONNX con 4 hilos), lo que implica que esta variante large está orientada a GPU.
- Opciones de despliegue: el autor menciona ONNX para CPU (variante tiny); para la variante large no se detallan frameworks de servicio como vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo de visión. El uso previsto es inferencia con PyTorch o safetensors.
- Latencia y throughput: 12,60 ms por panel y 79,4 paneles/s en RTX 3090 en bf16 a B=64.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bioforensics-convnextv2-large` | 199,04 M | Imagen RGB 384×384 | Stage 3 5-Gate TPR 92,5 % (86,7 % Real BioFors, 97,0 % Real Blot), ROC-AUC 0,9464, BioFors Recall@20 95,49 % | MIT | Pesos abiertos en Hugging Face |
| `bioforensics-dinov2-large` (mismo autor) | No disponible | Imagen (ViT) | Se combina con el anterior en ensamblado: 96,88 % BioFors y 98,8 % Blot/Gel | No disponible en la información | Pesos abiertos en Hugging Face |
| SSCD (Meta) | No disponible | Imagen | Inferior según la model card (comparación cualitativa, sin cifras en la información) | No comercial | Pesos abiertos bajo licencia no comercial |
| LoFTR-Rot4 | No disponible | Imagen | 79,2 % TPR en escenarios reales según la model card | No disponible en la información | Disponible como matcher geométrico |
| EfficientLoFTR | No disponible | Imagen | 77,9 % TPR en escenarios reales según la model card | No disponible en la información | Disponible como matcher geométrico |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; el entrenamiento se restringió a datos CC-BY/CC0 con particiones disjuntas por artículo, lo que mitiga la fuga de datos, pero no garantiza ausencia de sesgos de dominio en figuras no biomédicas.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la recuperación por similitud puede devolver falsos positivos; el autor reporta 0 falsos positivos adversariales en su benchmark de etapas 3, aunque no se garantiza en dominios fuera del entrenamiento.
- Limitaciones de entrada: el modelo trabaja con imágenes RGB de 384×384; se desconocen rendimientos en imágenes de mayor resolución o modalidades no científicas.
- Restricciones de licencia: licencia MIT, sin restricciones de uso comercial documentadas. La model card menciona explícitamente que SSCD es de uso no comercial.
- Caveats para producción: los benchmarks son declarados por el autor y no han sido verificados por un tercero (el model-index indica `verified: false` en todas las métricas). El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria. La model card está en inglés y el autor recomienda usar la variante `bioforensics-convnextv2-tiny` para inferencia en CPU.
- Advertencia de licencia en documentación: la model card habla de "Apache-2.0 / MIT" en la descripción textual, mientras que el campo de licencia del repositorio es MIT; conviene verificar cuál aplica al uso de la variante concreta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lovetech-ai/bioforensics-convnextv2-large
- Modelo complementario: https://huggingface.co/lovetech-ai/bioforensics-dinov2-large
- No se han encontrado otros enlaces (papers, blogs, demos o repositorios) en la información proporcionada.
