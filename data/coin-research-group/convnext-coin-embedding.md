# COIN-Research-Group/convnext-coin-embedding

## Resumen

ConvNeXt Coin Embedding es un modelo de extracción de características visuales desarrollado por COIN-Research-Group, orientado específicamente a la identificación y recuperación de monedas antiguas (numismática). Se trata de un ConvNeXt-Tiny truncado y entrenado con metric learning (ArcFace) que transforma una imagen de una moneda en un vector de 512 dimensiones L2-normalizado, de forma que dos imágenes de la misma cara de una misma moneda física quedan próximas en espacio coseno y monedas distintas quedan alejadas.

El modelo aborda un problema concreto: la verificación y recuperación de especímenes numismáticos a partir de imágenes, incluyendo el salto de dominio entre escaneos de catálogo de cuños y fotografías o reproducciones impresas. Para ello se entrenó sobre datos de monedas romanas republicanas con procedencia documentada y emplea una aumentación de dominio calibrada (Provenance-calibrated MixStyle).

Es relevante por su especialización: no es un modelo genérico de visión, sino un extractor de embeddings afinado para una tarea de similitud fina donde el relieve, el desgaste y la inscripción importan. El checkpoint publicado (0,1 GB) contiene únicamente los pesos del extractor, sin la cabeza clasificadora ArcFace usada en entrenamiento. La licencia es Apache 2.0 y el pipeline declarado es image-feature-extraction.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Tiny truncado (features hasta la etapa 14×14×384, índice 6) + cabeza de embedding |
| Parametros totales | no disponible (repo de 0,1 GB; backbone ConvNeXt-Tiny truncado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224×224 píxeles) |
| Tipos de cuantizacion | no disponible (pesos PyTorch float32; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | no aplica (modelo de imagen; sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `state_dict` (`.pth`) + `config.json` |

## Arquitectura y entrenamiento

El modelo parte de `torchvision.models.convnext_tiny` y trunca la red tras la etapa de 14×14×384 (índice 6 de `.features`), de modo que se preserva el detalle de relieve, desgaste e inscripción que un pooling global destruiría. Sobre esa salida aplica una convolución 1×1 de 384→32 canales, un aplanado a 6272 dimensiones, una capa `Linear(6272, 512)` y una `BatchNorm1d(512)`. La salida es un vector de 512 dimensiones escalado por BatchNorm; es necesario aplicar normalización L2 antes de comparar (la clase de referencia incluida en la model card ya lo hace). La cabeza clasificadora no forma parte del checkpoint publicado.

El entrenamiento usó metric learning con pérdida ArcFace (softmax de margen angular aditivo), con una clase por identidad de moneda. Los datos provienen de imágenes escaneadas de catálogos de cuños de monedas romanas republicanas con procedencia documentada, e incorporan una aumentación de dominio denominada Provenance-calibrated MixStyle, calibrada sobre monedas de procedencia conocida. La evaluación se realizó cruzando el salto de dominio hacia fotografías y reproducciones de impresión-escaneo. El preprocesado es estricto: redimensionado cuadrado a 224×224 sin preservar relación de aspecto, conversión a RGB y normalización con media y desviación de ImageNet; opcionalmente, limpieza de píxeles casi blancos (todos los canales > 250) a blanco puro. No se emplea test-time augmentation ni volteos.

## Capacidades

- Extracción de embeddings visuales de 512 dimensiones L2-normalizados a partir de imágenes de monedas.
- Recuperación de imágenes (image retrieval) por similitud coseno en un espacio métrico entrenado.
- Verificación por pares ("¿es la misma moneda?") comparando la distancia coseno entre dos embeddings.
- Robustez parcial al salto de dominio entre escaneos de catálogo, fotografías y reproducciones impresas.
- Procesamiento por lotes (batch) de imágenes con un único pase hacia delante.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un extractor de características puramente visual.
- No dispone de modo thinking, visión generativa, audio ni generación de texto.

## Casos de uso

- Catalogación automática de colecciones numismáticas: indexar un conjunto de monedas y recuperar candidatos por similitud para asignar identidad o tipo, usando los embeddings de 512 dimensiones como clave de búsqueda.
- Verificación de autenticidad y emparejamiento de especímenes: dado un par de imágenes, decidir si corresponden a la misma cara de la misma moneda física mediante umbral sobre la distancia coseno.
- Búsqueda visual en archivos de subastas o museos: construir un índice vectorial de fotografías y permitir consultas por imagen para localizar piezas coincidentes en catálogos.
- Detección de duplicados en bases de datos de colecciones: agrupar imágenes del mismo ejemplar tomadas en condiciones distintas (escaneo, fotografía, reproducción impresa) gracias a la aumentación de dominio calibrada.
- Asistencia a investigadores en numismática: vincular hallazgos fotografiados en campo con escaneos de cuños de referencia para identificar emisiones romanas republicanas.
- Enriquecimiento de pipelines de digitalización: generar embeddings en lote para alimentar sistemas de recomendación o búsqueda por similitud en plataformas de patrimonio cultural.
- Control de calidad en digitalización: detectar imágenes mal capturadas comparando su embedding con el de una referencia conocida del mismo ejemplar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que `config.json` contiene números de benchmark en formato legible por máquina y que se evaluó cruzando el salto de dominio hacia fotografías y reproducciones impresión-escaneo, pero no se proporcionan las cifras concretas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; al tratarse de un ConvNeXt-Tiny truncado con pesos en float32 y repo de 0,1 GB, es esperable que quepa holgadamente en GPU de consumo, aunque no se documenta la cifra exacta.
- GPU recomendadas: no disponible. Por tamaño del backbone, cualquier GPU con suficiente memoria para un lote de imágenes 224×224 debería ser viable; no se especifican modelos concretos.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del checkpoint, aunque no se confirma en la documentación.
- Opciones de despliegue: PyTorch + torchvision con `huggingface_hub` para descargar los pesos; la model card no menciona vLLM, llama.cpp, Ollama, TGI ni exportaciones ONNX/TensorRT.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto/entrada | Licencia | Especialización |
|---|---|---|---|---|---|
| ConvNeXt Coin Embedding | ConvNeXt-Tiny truncado + ArcFace | no disponible (repo 0,1 GB) | 224×224 píxeles | Apache 2.0 | Recuperación y verificación de monedas antiguas |
| ConvNeXt-Tiny (ImageNet, torchvision) | CNN | ~28 M | 224×224 píxeles | BSD-3-Clause | Características visuales genéricas |
| DINOv2 (ViT) | Transformer visual auto-supervisado | ~86 M a ~1,1 B según variante | 224×224 píxeles | Apache 2.0 (variantes) | Embeddings visuales genéricos |
| CLIP (ViT-B/32) | Transformer multimodal | ~151 M | 224×224 píxeles | MIT (variantes) | Alineación imagen-texto genérica |

No se dispone de comparativas de rendimiento específicas frente a estos modelos en la información proporcionada. La ventaja diferencial del modelo es su especialización en similitud fina de monedas, no su rendimiento genérico.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento se centra en monedas romanas republicanas con procedencia documentada; el rendimiento puede degradarse en otras tradiciones numismáticas, épocas o materiales no representados.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos en la verificación por pares si se elige un umbral de distancia coseno inadecuado.
- Limitaciones de contexto o idioma: no procesa texto ni lenguaje; solo imágenes. El preprocesado es estricto (redimensionado cuadrado 224×224 sin preservar aspecto) y desviarse de él degrada los resultados.
- La salida bruta está escalada por BatchNorm y no es de norma unitaria; es imprescindible normalizar L2 antes de comparar.
- La limpieza de píxeles casi blancos es un denoise para escaneos de catálogo, no un segmentador de primer plano; no elimina fondos oscuros o texturados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento originales, no detalladas en la información disponible.
- El checkpoint no incluye la cabeza clasificadora ArcFace, por lo que no puede usarse directamente para clasificación cerrada sin reentrenar una cabeza.
- No se documentan cifras de benchmark ni latencia, lo que dificulta estimar su comportamiento en producción sin una evaluación propia.

## Enlaces

- Hugging Face: https://huggingface.co/COIN-Research-Group/convnext-coin-embedding
- Blog del proyecto (ICMLA paper accepted): https://www.recoveringsawhill.com/blog/2026/icmla-paper-accepted/
- Paper (IEEE Xplore): https://ieeexplore.ieee.org/abstract/document/11760826
- DOI: 10.1109/ICMLA69890.2026.00082
