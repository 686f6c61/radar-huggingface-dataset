# fastforks/coatnet-rmlp-2-rw-224-sw-in12k-ft-in1k-fp16

## Resumen

`coatnet-rmlp-2-rw-224-sw-in12k-ft-in1k-fp16` es una conversión a precisión float16 del modelo de clasificación de imágenes `timm/coatnet_rmlp_2_rw_224.sw_in12k_ft_in1k`, publicada por el usuario `fastforks`. No se trata de un modelo nuevo ni de un reentrenamiento: es exactamente el mismo conjunto de pesos que el original de la librería `timm`, pero con 37 de sus 455 tensores de coma flotante almacenados en float16 en lugar de float32, lo que reduce el tamaño del fichero de 295,7 MB a 233,7 MB. La conversión es determinista y se ha verificado que la inferencia en CUDA produce resultados byte a byte idénticos a los del modelo original.

El modelo subyacente es una red CoAtNet (convolution + attention) con bloques de atención relativa y MLP, entrenada originalmente en ImageNet-12k y afinada en ImageNet-1k, con resolución de entrada de 224×224 píxeles. La relevancia de esta ficha es acotada: se trata de un artefacto de cuantización orientado a reducir el peso en disco y el consumo de memoria de un clasificador de imágenes ya existente, no de un modelo de lenguaje ni de un sistema generativo.

Conviene subrayar que esta publicación no incluye model card descriptiva del comportamiento del modelo, ni datos de entrenamiento propios, ni benchmarks. Toda la información técnica disponible procede de la model card del repositorio, que se limita a documentar el proceso de conversión y su verificación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CoAtNet (convolution + attention, con atención relativa y MLP), variante `coatnet_rmlp_2_rw_224` |
| Parámetros totales | no disponible (el tamaño del fichero es de 233,7 MB en float16) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de 224×224 píxeles) |
| Tipos de cuantización | float16 (37 de 455 tensores en float16; el resto se mantiene en float32) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`coatnet-rmlp-2-rw-224-sw-in12k-ft-in1k-fp16.safetensors`, 233.683.728 bytes) |

## Arquitectura y entrenamiento

La arquitectura es CoAtNet, un híbrido que combina bloques convolucionales y bloques de atención en una jerarquía de stages. La variante `rmlp_2_rw_224` incorpora atención relativa (`rw`), MLP con conexiones residuales (`rmlp`) y opera con imágenes de 224×224. El modelo base fue entrenado primero en ImageNet-12k y posteriormente afinado en ImageNet-1k, según indica el propio nombre del checkpoint original de `timm`.

Esta publicación concreta no aporta información sobre el entrenamiento: no se documentan el número de tokens, la composición del dataset, ni si hubo RLHF, DPO o técnicas de alineación (no aplican a un clasificador). La única innovación técnica documentada es el propio proceso de conversión a float16: cada valor float16 es el redondeo del float32 original, y se mantienen deliberadamente en float32 los tensores de normalización, embeddings de posición y token, tensores 0-d y 1-d, matrices que float16 alteraría de forma apreciable (|x| > 65504 o error relativo > 1e-3) y todos los tensores bajo los prefijos `stages.0.blocks.*`, `stages.1.blocks.*`, `stages.2.blocks.*`, `stages.3.blocks.*` y `stem.` que el runner de `fastforks` computa en float32. Los nombres de claves, las formas y los tensores enteros se mantienen sin cambios.

## Capacidades

- Clasificación de imágenes: el modelo predice una clase (etiqueta de ImageNet-1k) a partir de una imagen de entrada de 224×224 píxeles.
- Extracción de características: al ser un backbone CoAtNet, puede emplearse como extractor de representaciones visuales para tareas posteriores.
- Inferencia en float16 en CUDA: la conversión está verificada para cargarse en float16 en CUDA exactamente igual que el original float32.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión generativa, audio ni ninguna capacidad generativa.

## Casos de uso

- Clasificación de imágenes en producción: el modelo puede etiquetar imágenes de 224×224 en pipelines de visión por computador, con la ventaja de que el fichero float16 ocupa un 21 % menos en disco que el original.
- Despliegue con memoria limitada: al reducir el peso del checkpoint a 233,7 MB, encaja con más holgura en entornos con restricciones de VRAM o de almacenamiento, siempre que se cargue en CUDA con soporte float16.
- Extracción de features para búsqueda visual: usar las activaciones intermedias del backbone CoAtNet como embeddings para indexar y recuperar imágenes similares.
- Filtrado y moderación de contenido visual: clasificar imágenes entrantes en categorías predefinidas antes de un análisis más profundo.
- Etiquetado automático de datasets: preanotar imágenes con clases de ImageNet-1k para acelerar la curación de conjuntos de datos.
- Prototipado e investigación en visión: servir como baseline reproducible y ligero para comparar arquitecturas híbridas conv-attention en experimentos académicos.
- Verificación de pipelines de cuantización: el propio proceso de conversión y su script determinista lo convierten en un caso de referencia para validar flujos de trabajo de float16 en `fastforks`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente documenta la verificación de equivalencia numérica entre el fichero float16 y el original float32 (comparación byte a byte de los tensores y paso del test golden), pero no incluye métricas de precisión como top-1 o top-5 en ImageNet.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el fichero de pesos ocupa 233,7 MB, por lo que la huella en memoria es reducida en comparación con modelos generativos.
- GPU recomendadas: la verificación se realizó en una NVIDIA GeForce RTX 5060 Ti con torch 2.14.1+cu130, lo que confirma su funcionamiento en GPU de consumo.
- Cabe en GPU de consumo: sí, según la verificación documentada en una RTX 5060 Ti.
- Opciones de despliegue: el modelo está pensado para el runner de `fastforks` (modos portable y kernels), con soporte de carga en float16 en CUDA. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fastforks/coatnet-rmlp-2-rw-224-sw-in12k-ft-in1k-fp16` | no disponible | 224×224 píxeles | no disponible (sin benchmarks publicados) | Apache-2.0 | Hugging Face |
| `timm/coatnet_rmlp_2_rw_224.sw_in12k_ft_in1k` (original float32) | no disponible | 224×224 píxeles | no disponible en esta ficha | Apache-2.0 | Hugging Face |
| Otras variantes CoAtNet de `timm` | no disponible | 224×224 píxeles | no disponible en esta ficha | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta conversación ni agentes.
- Solo clasifica imágenes de 224×224 píxeles; no se documenta soporte para otras resoluciones.
- No se han publicado métricas de precisión (top-1/top-5) en esta publicación, por lo que no se puede evaluar su calidad a partir de la información disponible.
- La conversión a float16 mantiene 418 de 455 tensores en float32; no es una cuantización completa y el ahorro de memoria es parcial (de 295,7 MB a 233,7 MB).
- La verificación de equivalencia se realizó en una única GPU (RTX 5060 Ti) y con una versión concreta de torch (2.14.1+cu130); no se documenta su comportamiento en otros entornos.
- El autor de la conversión (`fastforks`) no está afiliado a los autores del modelo original.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base de `timm` por si hubiera restricciones adicionales.
- Riesgo de sesgos y alucinación: no aplica en el sentido generativo, pero un clasificador de imágenes puede heredar sesgos del dataset de entrenamiento (ImageNet), no documentados aquí.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/coatnet-rmlp-2-rw-224-sw-in12k-ft-in1k-fp16
- Modelo base en Hugging Face: https://huggingface.co/timm/coatnet_rmlp_2_rw_224.sw_in12k_ft_in1k/tree/50b0fc810164980f0e494198ed3da32f5abf6dbe
- Repositorio de `fastforks`: https://github.com/kleinicke/fastforks
- Script de conversión: `tools/convert_fp16.py` del repositorio de `fastforks` (commit `ab4505eba`)
