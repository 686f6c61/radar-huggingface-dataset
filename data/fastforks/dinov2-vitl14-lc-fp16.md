# fastforks/dinov2-vitl14-lc-fp16

## Resumen

`fastforks/dinov2-vitl14-lc-fp16` es una conversión a FP16 del backbone DINOv2 ViT-L/14 de Meta, publicada por el proyecto FastForks para su uso como extractor de características en el clasificador lineal `dinov2_vitl14_lc`. No es un modelo nuevo ni un fine-tuning: se trata del mismo checkpoint de `timm/vit_large_patch14_dinov2.lvd142m` con los pesos redondeados a media precisión, sin reentrenamiento alguno, según declara el autor.

El propósito es reducir el peso del fichero de 1217,50 MB a 612,32 MB para acelerar las descargas en CUDA FP16 dentro de FastForks. Las embeddings posicionales, el token de clase y los vectores mantienen su precisión original. El autor reporta que los 342 tensores del origen coinciden con la release original de Meta antes del redondeo y que las salidas de referencia coinciden bit a bit con el backbone sin convertir en cada modo CUDA probado en una RTX 5060 Ti.

Su relevancia es acotada: es un artefacto de infraestructura para un pipeline concreto (FastForks), no un modelo de propósito general. Para cualquier otro uso de DINOv2 ViT-L/14 conviene partir del checkpoint original de `timm` o de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-L/14, DINOv2) |
| Parametros totales | no disponible (repo de 0,6 GB en FP16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | FP16 (unica precision distribuida en este repo) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ViT-Large con parches de 14x14, la arquitectura DINOv2 descrita por Oquab et al. (Meta). DINOv2 se entrena con auto-supervision combinando objetivos de destilación y discriminación (self-distillation con teacher-student, masking de imagen y pérdidas de consistencia entre vistas), lo que produce representaciones visuales genéricas reutilizables sin etiquetas. El checkpoint de `timm` corresponde a la variante `vit_large_patch14_dinov2.lvd142m`, preentrenada en ImageNet-22k y ajustada en ImageNet-1k a resolución 142m (1424 px de lado mayor en la configuración de `timm`).

Esta conversión concreta no introduce cambios de arquitectura ni entrenamiento adicional: el autor aplica un script (`convert_fp16.py`) que redondea los tensores a FP16 y conserva en precisión original las embeddings posicionales, el token de clase y los vectores. El checkpoint de `timm` omite el token de máscara de entrenamiento presente en la release original de Meta. La validación reportada compara 342 tensores contra la release de Meta y verifica coincidencia bit a bit de las salidas de referencia en dos modos CUDA (portable, 344 tensores y 1 llamada de referencia; kernels, 512 tensores y 2 llamadas).

## Capacidades

- Extracción de características visuales densas y globales (embeddings de imagen) para clasificación, recuperación y segmentación.
- Clasificación de imágenes mediante cabezal lineal entrenado aparte (el cabezal de ImageNet se descarga por separado en FastForks).
- Representaciones auto-supervisadas útiles para transferencia a tareas downstream con pocas etiquetas.
- No es un modelo generativo: no produce texto, código ni razonamiento.
- No soporta tool calling, agentes ni multi-step reasoning.
- No tiene capacidades multilingües ni de audio.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificación de imágenes en producción dentro de FastForks: el modelo se carga en el primer slot de pesos de `dinov2_vitl14_lc` y el cabezal lineal de ImageNet se descarga aparte; FastForks lo selecciona automáticamente para descargas CUDA FP16 nuevas.
- Extracción de embeddings para búsqueda visual: usar el backbone para generar vectores de imagen y construir un índice de similitud coseno para recuperación de imágenes similares.
- Etiquetado y filtrado de datasets: generar embeddings de un corpus de imágenes para detectar duplicados, agrupar por similitud o seleccionar subconjuntos representativos antes de entrenar otros modelos.
- Transferencia a tareas con pocas etiquetas: congelar el backbone y entrenar un clasificador lineal o una cabeza ligera sobre las características extraídas para dominios específicos (por ejemplo, inspección visual o clasificación de productos).
- Segmentación semántica con cabezales ligeros: las características densas de DINOv2 se usan habitualmente como entrada a decodificadores de segmentación; este checkpoint sirve como extractor congelado.
- Reducción de huella de descarga en entornos CUDA FP16: al pasar de 1217,50 MB a 612,32 MB, el artefacto es adecuado para despliegues donde el ancho de banda o el almacenamiento son limitados y se opera en FP16.
- Validación de pipelines de conversión: el script y los hashes publicados permiten reproducir la conversión y verificar la integridad del checkpoint en un flujo de CI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor solo reporta validación de equivalencia numérica: los 342 tensores del origen coinciden con la release de Meta antes del redondeo y las salidas de referencia coinciden bit a bit en los modos portable y kernels sobre una RTX 5060 Ti. No hay cifras de precisión (ImageNet top-1, etc.) ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el fichero de pesos ocupa 612,32 MB en FP16, por lo que la VRAM necesaria será del orden de 1-2 GB incluyendo activaciones, según resolución de entrada.
- GPU recomendadas: el autor valida en una RTX 5060 Ti; por tamaño, el modelo cabe en GPUs consumer con al menos 4 GB de VRAM.
- Cabe en GPU consumer: sí, incluidas RTX 3060, RTX 4060, RTX 4090 y RTX 5060 Ti.
- Opciones de despliegue: el repo está pensado para la librería `fastforks`; para uso general, el checkpoint original de `timm` es la vía estándar (PyTorch/timm). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un backbone de visión.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fastforks/dinov2-vitl14-lc-fp16` | no disponible (repo 0,6 GB FP16) | no aplica | validación de equivalencia bit a bit; sin benchmarks | Apache-2.0 | Hugging Face, librería fastforks |
| `timm/vit_large_patch14_dinov2.lvd142m` | ViT-L/14 (checkpoint original) | no aplica | checkpoint de referencia de DINOv2 en timm | Apache-2.0 | Hugging Face, timm |
| DINOv2 ViT-L/14 original de Meta (`dinov2_vitl14_pretrain.pth`) | ViT-L/14 | no aplica | release oficial de Oquab et al. | Apache-2.0 | GitHub facebookresearch/dinov2 |

La diferencia entre las tres entradas es de empaquetado y precisión, no de capacidad: este repo es una conversión FP16 del checkpoint de `timm`, que a su vez deriva de la release de Meta.

## Limitaciones y advertencias

- Es un artefacto de conversión, no un modelo entrenado: no aporta mejoras de precisión y el redondeo a FP16 puede introducir diferencias numéricas mínimas frente al original en FP32.
- El autor recomienda usar el fichero original de DINOv2 para precisión completa.
- El checkpoint de `timm` omite el token de máscara de entrenamiento presente en la release de Meta; no afecta a la inferencia estándar, pero debe tenerse en cuenta si se reproduce el pipeline de preentrenamiento.
- El cabezal de clasificación de ImageNet no está incluido: se descarga por separado en FastForks.
- Al ser un backbone de visión, no tiene capacidades de texto, código, tool calling ni multilingües; no debe evaluarse como modelo de lenguaje.
- Licencia Apache-2.0: uso comercial permitido con las obligaciones de atribución y aviso de licencia correspondientes; el autor incluye un fichero NOTICE.
- Sin benchmarks publicados: no hay evidencia en este repo de rendimiento downstream más allá de la equivalencia numérica con el original.
- Dependencia de la librería `fastforks`: fuera de ese ecosistema, el formato y la integración no están documentados.
- Descargas y likes a cero en el momento de la consulta: es un artefacto recién publicado (creado el 2026-12-17) sin adopción verificable.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/dinov2-vitl14-lc-fp16
- Checkpoint base en timm: https://huggingface.co/timm/vit_large_patch14_dinov2.lvd142m
- Pesos originales de DINOv2 (Meta): https://dl.fbaipublicfiles.com/dinov2/dinov2_vitl14/dinov2_vitl14_pretrain.pth
- Repositorio DINOv2 de Meta: https://github.com/facebookresearch/dinov2
- Herramientas de conversión de FastForks: https://github.com/kleinicke/fastforks/tree/ed6e3e82d4ce172c798fbc005f6f2a19da0cc6f0/tools
