# fastforks/dinov2-vitl14-fp16

## Resumen

`dinov2-vitl14-fp16` es una conversión a float16 de los pesos preentrenados de DINOv2 ViT-L/14, el modelo de visión auto-supervisado desarrollado por Meta AI (Facebook Research). DINOv2 produce representaciones visuales densas de propósito general que sirven como backbone para tareas de visión por computador sin ajuste fino: clasificación, segmentación semántica, detección, recuperación de imágenes y estimación de profundidad. El modelo original se distribuye como checkpoint torch pickle en float32; esta ficha corresponde a una versión cuantizada a float16 publicada por el proyecto fastforks, que reduce el tamaño del archivo de 1217,6 MB a 612,3 MB sin reentrenamiento.

La arquitectura es un Vision Transformer (ViT-Large) con parches de 14x14 píxeles, entrenado con un objetivo auto-supervisado que combina destilación de características (self-distillation) con pérdidas de imagen aumentada. El contexto de este lanzamiento es la distribución de pesos en un formato más ligero y cargable (safetensors en lugar de pickle de torch), orientado a reducir el uso de VRAM en inferencia y a eliminar la dependencia de `torch.load` sobre ficheros pickle.

Es relevante para desarrolladores que necesitan un extractor de características visuales de alta calidad con licencia Apache-2.0 y que quieren ahorrar memoria en GPU sin sacrificar precisión numérica de forma apreciable: la verificación del autor muestra que la salida de esta versión float16 es idéntica a la del original float32 en los modos portable y kernels.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-L/14), auto-supervisado (DINOv2) |
| Parámetros totales | no disponible (ViT-L, aproximadamente 300 M según la familia DINOv2; no confirmado en la información proporcionada) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; resolución de entrada por parches de 14x14, valor concreto no disponible) |
| Tipos de cuantización | float16 (conversión desde float32; 98 de 343 tensores en float16, el resto permanece en float32) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (float16 y float32 mixto); el original es torch pickle float32 |

## Arquitectura y entrenamiento

El modelo base es un Vision Transformer de tamaño Large con parches de 14x14, integrante de la familia DINOv2 de Meta AI. El entrenamiento de DINOv2 es auto-supervisado y combina destilación de conocimiento entre vistas aumentadas de la misma imagen con objetivos de consistencia de características; no requiere etiquetas. La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de ajuste supervisado adicionales. El checkpoint distribuido es el de preentrenamiento (`dinov2_vitl14_pretrain.pth`).

La innovación de esta ficha concreta no está en el modelo sino en el proceso de conversión: el checkpoint original en pickle de torch se lee con `torch.load(weights_only=True)`, se aplana a safetensors float32 y después se convierte de forma determinista a float16 mediante `convert_fp16.py`. Solo 98 de los 343 tensores flotantes pasan a float16; se mantienen en float32 las estadísticas de normalización, los embeddings de posición y de tokens, los tensores 0-d y 1-d, y cualquier matriz que float16 alteraría de forma notable (|x| > 65504 o error relativo > 1e-3). Los nombres de claves, las formas y los tensores enteros no cambian.

## Capacidades

- Extracción de características visuales densas de propósito general (embeddings por parche y representación global de la imagen).
- Backbone para clasificación de imágenes, segmentación semántica, detección de objetos y estimación de profundidad mediante cabezas ligeras o ajuste fino.
- Recuperación de imágenes por similitud (image retrieval) usando los embeddings globales.
- Base para tareas de correspondencia visual y transferencia a dominios especializados con pocos datos.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente visual, sin componente de lenguaje.
- No dispone de modo thinking, visión-lenguaje ni audio.
- Soporte multilingüe: no aplica.

## Casos de uso

- Búsqueda visual en catálogos de producto: extraer embeddings globales de las imágenes del catálogo y de la consulta del usuario, y ordenar por similitud coseno. El modelo es adecuado porque sus representaciones están entrenadas para ser discriminativas sin ajuste fino.
- Segmentación semántica en pipelines de imágenes médicas o industriales: usar los embeddings por parche como entrada a una cabeza de segmentación ligera, reduciendo el coste de entrenamiento frente a un backbone desde cero.
- Detección de duplicados y near-duplicates en grandes repositorios de imágenes: comparar embeddings globales para agrupar imágenes visualmente similares con un umbral de distancia.
- Preprocesado para sistemas de moderación de contenido: clasificar imágenes por similitud con conjuntos de referencia etiquetados, usando el modelo como extractor congelado.
- Control de calidad en líneas de producción: estimación de profundidad o segmentación de defectos con cabezas entrenadas sobre las características del backbone.
- Indexación y clustering no supervisado de datasets visuales: agrupar millones de imágenes por similitud de embedding para curación de datos o análisis exploratorio.
- Base para ajuste fino con pocos ejemplos en dominios de nicho (satélite, microscopía): el preentrenamiento auto-supervisado a gran escala facilita la transferencia con datasets pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única verificación numérica aportada es la comparación de salidas entre esta versión float16 y el original float32, con el golden test del runner de fastforks:

| Modo | Este fichero: error medio / máximo | Original: error medio / máximo | Salida frente al original | Resultado |
|---|---|---|---|---|
| portable | last_hidden_state: 0,00615 / 0,02916 (límite 0,025 / 0,12) | last_hidden_state: 0,00615 / 0,02916 (límite 0,025 / 0,12) | idéntica | PASS |
| kernels | last_hidden_state: 0,01558 / 0,08667 (límite 0,025 / 0,12) | last_hidden_state: 0,01558 / 0,08667 (límite 0,025 / 0,12) | idéntica | PASS |

La verificación se realizó el 2026-12-08 en una NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de pesos ocupa 612,3 MB; con activaciones y buffers de inferencia en float16, un presupuesto de 2-4 GB de VRAM es suficiente para lotes pequeños.
- GPU recomendadas: cualquier GPU con soporte float16, incluidas RTX 4090, RTX 3090, A100, H100 y tarjetas consumer de gama media como la RTX 5060 Ti usada en la verificación.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con al menos 4 GB de VRAM.
- Opciones de despliegue: el fichero es safetensors estándar y se puede cargar con `load_state_dict` (que castea los tensores float16 al dtype del modelo) o con el runner de fastforks en modo portable o kernels. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de visión de este tipo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| dinov2-vitl14-fp16 (esta ficha) | no disponible (ViT-L) | parches 14x14 | Apache-2.0 | safetensors float16/float32 | Conversión float16, salida idéntica al original |
| DINOv2 ViT-L/14 original (Meta AI) | no disponible (ViT-L) | parches 14x14 | Apache-2.0 | torch pickle float32 | 1217,6 MB, referencia de precisión |
| Otros backbones visuales auto-supervisados (p. ej. CLIP ViT-L/14, SigLIP) | no disponible | no disponible | variable | variable | No se dispone de datos comparativos en la información proporcionada |

No se dispone de resultados de benchmarks comparativos en la información proporcionada para establecer diferencias de rendimiento con alternativas.

## Limitaciones y advertencias

- Es un modelo exclusivamente visual: no procesa texto, no genera lenguaje y no soporta tool calling ni agentes.
- No se han documentado sesgos específicos en la información proporcionada; como modelo entrenado con datos web a gran escala, puede heredar sesgos de representación de la familia DINOv2.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las representaciones pueden ser poco fiables en dominios muy alejados de la distribución de entrenamiento.
- La conversión float16 mantiene en float32 los tensores sensibles, pero el autor advierte que la precisión numérica puede diferir del original en casos límite; la verificación cubre solo el golden test del runner.
- Licencia Apache-2.0 permite uso comercial, pero la autoría y el copyright de los pesos originales permanecen en Meta AI; fastforks no está afiliado a los autores.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-08: es un artefacto reciente y sin adopción verificada por la comunidad.
- La librería `fastforks` es necesaria para usar el modo kernels; sin ella, el fichero se carga como safetensors estándar con `load_state_dict`.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/dinov2-vitl14-fp16
- Pesos originales: https://dl.fbaipublicfiles.com/dinov2/dinov2_vitl14/dinov2_vitl14_pretrain.pth
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Repositorio DINOv2 (Meta AI): https://github.com/facebookresearch/dinov2
- Licencia upstream: https://github.com/facebookresearch/dinov2/blob/HEAD/LICENSE
