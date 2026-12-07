# AXERA-TECH/FG-CLIP

## Resumen

FG-CLIP es una conversión del codificador de imagen y texto FG-CLIP2 (modelo base de Qihoo360) para su despliegue en la NPU Axera AX650. El repositorio, publicado por AXERA-TECH, incluye los grafos ONNX en FP32 para el host de desarrollo, los modelos `.axmodel` cuantizados en U16 para la placa y los pesos originales en PyTorch. Se trata, por tanto, de un artefacto de despliegue orientado a hardware embebido, no de un modelo entrenado desde cero.

El modelo subyacente es un codificador imagen-texto de tipo CLIP con dos variantes: base (dimensión de features 768) y large (1024). Resuelve tareas de similitud imagen-texto, clasificación zero-shot y búsqueda multimodal, con una innovación relevante: la entrada del codificador de imagen es "patchified" (parches de 16×16×3 = 768 valores), lo que permite exportar grafos con distintos números de tokens (196, 256, 784) y reutilizarlos en la NPU.

Su relevancia actual radica en que demuestra un pipeline completo de despliegue de un modelo multimodal en silicio dedicado de bajo consumo (AX650), con latencias medidas de ~60 ms por inferencia del codificador de imagen base a 448×448, lo que lo hace útil para visión embebida en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer CLIP (codificadores de imagen y texto separados); entrada de imagen patchified |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Texto: 64 tokens (rama short) o 196 tokens (rama long); imagen: 196, 256 o 784 parches |
| Tipos de cuantizacion | U16 (axmodel para NPU); FP32 (ONNX en host) |
| Idiomas soportados | en (ingles; los ejemplos de la model card usan texto en chino, pero el tag de idioma declara solo ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (FP32), axmodel (U16), PyTorch (pesos originales) |
| Dimension de features | 768 (base) / 1024 (large) |
| Tamano de parche | 16×16×3 = 768 valores por parche |
| Tokenizer | Gemma BPE (`tokenizer.json`) |
| Hardware objetivo | NPU Axera AX650 |
| Modelo base | qihoo360/fg-clip2-base, qihoo360/fg-clip2-large |

## Arquitectura y entrenamiento

FG-CLIP2 sigue la arquitectura CLIP clásica de dos torres: un codificador de imagen tipo Vision Transformer y un codificador de texto transformer, entrenados de forma contrastiva para alinear representaciones imagen-texto. La particularidad del despliegue es que el codificador de imagen no recibe imágenes NCHW, sino parches ya tokenizados (`pixel_values: [1, N, 768]`), lo que traslada el preprocesado al host y simplifica el grafo exportado. Los grafos se exportan para rejillas concretas (14×14 = 196 parches, 16×16 = 256, 28×28 = 784) y para longitudes de texto fijas (64 o 196 tokens).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; la model card del repositorio de AXERA-TECH se centra exclusivamente en la conversión y el despliegue, no en el entrenamiento. La innovación técnica destacable es la doble rama de texto (short de 64 tokens y long de 196 tokens) y la posibilidad de exportar variantes con y sin máscara de parches (`nomask`), además de la cuantización U16 específica para la NPU.

## Capacidades

- Codificación de imágenes en vectores de features (768 o 1024 dimensiones) y de texto en el mismo espacio latente.
- Similitud imagen-texto mediante producto escalar o coseno (las salidas `norm_*` ya vienen normalizadas).
- Clasificación zero-shot de imágenes usando descripciones textuales como etiquetas.
- Búsqueda y recuperación imagen-texto en ambos sentidos.
- Procesamiento de texto en dos longitudes: frases cortas (64 tokens) y descripciones largas (196 tokens).
- Procesamiento de imágenes a varias resoluciones mediante rejillas de parches (224×224, 448×448, etc.).
- Inferencia en host vía ONNX y en placa vía axmodel.
- No soporta generación de texto, tool calling ni razonamiento multi-paso: es un codificador, no un modelo generativo.

## Casos de uso

- Búsqueda semántica de imágenes en catálogos: indexar las features de imagen de un corpus y consultar con texto, usando la rama long para descripciones detalladas y la short para consultas rápidas.
- Etiquetado automático zero-shot: comparar la features de una imagen contra un conjunto de descripciones de clases sin reentrenar, útil para triaje en pipelines de datos.
- Moderación de contenido visual: calcular similitud entre imágenes y descripciones de políticas para marcar coincidencias en un servicio de publicación.
- Visión embebida en dispositivos AX650: desplegar el codificador base en cámaras o gateways con NPU de bajo consumo, con latencias de ~60 ms por imagen a 448×448.
- Filtrado y deduplicación de datasets multimodales: comparar pares imagen-texto para descartar alineaciones débiles antes del entrenamiento de otros modelos.
- Recomendación visual: generar embeddings de producto e imagen de usuario y resolver la similitud en el mismo espacio latente.
- Control de calidad en retail: verificar que la imagen de un producto coincide con su descripción textual mediante umbrales de similitud coseno.

## Benchmarks y rendimiento

La model card solo publica latencias medidas en la NPU AX650, no resultados de benchmarks de calidad (MMLU, ImageNet zero-shot, etc.).

| Metrica (base, imagen 448×448, 784 parches) | Valor |
|---|---|
| Tamano cmm | 112.003.730 bytes (~106,8 MiB) |
| Latencia minima | 59,831 ms |
| Latencia media | 59,902 ms |
| Latencia mediana | 59,895 ms |
| Percentil 90 | 59,952 ms |

Medición con `ax_run_model -m <model> -w 3 -r 500`, 3 núcleos, 3 warmups, 500 repeticiones, `batch={auto:0}`, `parallel=false`, Pulsar2 8.0 `e9a1aa15`, engine 2.13.0sp, tool 2.5.1a. No se han publicado resultados de benchmarks de calidad en la información disponible.

## Requisitos de hardware

- NPU objetivo: Axera AX650 (los `.axmodel` U16 están compilados para esta placa).
- Host de desarrollo: cualquier máquina capaz de ejecutar ONNX Runtime; el repositorio ocupa 17,8 GB por incluir pesos, ONNX y axmodels de ambas variantes.
- Memoria en placa: el cmm del codificador de imagen base a 448×448 ocupa ~106,8 MiB; el resto de grafos no publica su tamaño cmm.
- GPU consumer: no aplica para axmodel; para la ruta ONNX basta CPU, aunque una GPU acelera las pruebas.
- Despliegue: scripts `fgclip2_infer_onnx.py` (host) y `fgclip2_infer_axmodel.py` (placa); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un codificador).
- Throughput estimado: ~16,7 inferencias/s por núcleo de NPU en el codificador base a 448×448 según la latencia media medida; el resto de combinaciones requiere medición propia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | Features | Licencia | Despliegue NPU |
|---|---|---|---|---|---|
| FG-CLIP (este repo) | no disponible | 64 / 196 tokens | 768 / 1024 | Apache 2.0 | AX650 (U16) |
| CLIP ViT-B/32 (OpenAI) | ~151 M | 77 tokens | 512 | MIT | no nativo |
| SigLIP base | ~203 M | 64 tokens | 768 | Apache 2.0 | no nativo |
| qihoo360/fg-clip2-base (original) | no disponible | no disponible | 768 | Apache 2.0 | no (solo PyTorch) |

La comparativa con CLIP y SigLIP es orientativa: no se dispone de resultados de benchmarks de FG-CLIP2 en la información proporcionada para comparar calidad. La ventaja diferencial de este repositorio frente a los originales es la disponibilidad de grafos ONNX y axmodel listos para NPU.

## Limitaciones y advertencias

- Es un codificador, no un modelo generativo: no produce texto ni razona; cualquier caso de uso generativo requiere otro modelo.
- El tag de idioma declara solo inglés, aunque los ejemplos de la model card usan chino; el soporte multilingüe real no está verificado en la información disponible.
- Longitud de texto limitada a 64 o 196 tokens según la rama; descripciones más largas se truncan.
- La entrada de imagen debe preprocesarse en el host (redimensionado, normalización y patchificado); un error en la rejilla o en el padding degrada las features sin aviso.
- Los axmodels están compilados para AX650 con una versión concreta de Pulsar2; otras versiones o placas requieren recompilar.
- Riesgo de alucinación no aplica en sentido generativo, pero la similitud puede producir falsos positivos en zero-shot con descripciones ambiguas.
- Sesgos: no se documentan en la información disponible; al heredar el modelo base de Qihoo360, arrastra los sesgos de su dataset, no especificado.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base original.
- El repositorio pesa 17,8 GB; conviene descargar solo la variante necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AXERA-TECH/FG-CLIP
- Modelo base: https://huggingface.co/qihoo360/fg-clip2-base
- Modelo base large: https://huggingface.co/qihoo360/fg-clip2-large
- No se han encontrado en la información disponible papers, blogs, repos de código ni demos adicionales.
