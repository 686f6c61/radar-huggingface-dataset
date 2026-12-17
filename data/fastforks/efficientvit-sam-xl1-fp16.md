# fastforks/efficientvit-sam-xl1-fp16

## Resumen

`fastforks/efficientvit-sam-xl1-fp16` es una conversión en FP16 del checkpoint `efficientvit_sam_xl1` desarrollado por MIT HAN Lab, publicada por el usuario fastforks el 17 de diciembre de 2026. No se trata de un modelo de lenguaje, sino de un modelo de segmentación de imágenes basado en SAM (Segment Anything Model) con un image encoder EfficientViT de la variante XL1. El proceso de conversión pliega 78 capas BatchNorm y mantiene en FP32 el prompt encoder, el mask decoder y un subconjunto de parámetros del image encoder seleccionados explícitamente, sin reentrenamiento alguno.

El objetivo de esta versión es reducir el tamaño de descarga de 814,02 MB a 450,06 MB (un 44,7 % menos) manteniendo la fidelidad numérica respecto al checkpoint original en FP16. Según la model card, en una RTX 5060 Ti cada modo CUDA (portable y kernels) coincidió bit a bit con su ejecución original en FP16, incluyendo tensores materializados y salidas de referencia. Es relevante porque permite desplegar segmentación de alta calidad en GPUs de consumo con menor huella de memoria y disco, siempre que se use el loader específico de FastForks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | EfficientViT-SAM (image encoder EfficientViT + prompt encoder + mask decoder) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantización | FP16 con capas seleccionadas en FP32; el checkpoint original está en precisión completa |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (archivo convertido); el original es `.pt` |
| Tamaño del repo | 0,5 GB (450,06 MB el archivo de inferencia) |
| Modelo base | mit-han-lab/efficientvit-sam |
| Librería | fastforks |
| Fecha de creación | 2026-12-17 |

## Arquitectura y entrenamiento

EfficientViT-SAM es una variante de SAM que sustituye el image encoder ViT pesado por un backbone EfficientViT, diseñado para reducir el coste computacional manteniendo la calidad de segmentación. El modelo completo consta de tres componentes: image encoder (EfficientViT en configuración XL1), prompt encoder (que codifica puntos, cajas o máscaras de entrada) y mask decoder (que produce las máscaras finales). La conversión de fastforks no modifica la arquitectura ni reentrena pesos: aplica plegado de 78 capas BatchNorm en el checkpoint, convierte a FP16 la mayor parte de los tensores y deja en FP32 el prompt encoder, el mask decoder y una lista explícita de capas del image encoder (bloques de las etapas 4 y 5, incluyendo depth convolutions, context modules, local modules y proyecciones).

El proceso de conversión está documentado en el repositorio de herramientas de FastForks (commit `cf3bb54a530193e03fc0da5afdb8e0993e8979d7`), con scripts `flatten_checkpoint.py` y `fp16_autokeep.py`. Se verificó el SHA-256 del checkpoint original (`10f42277679427c1183dcff19758e536aa86bcc4304e4b387ff48865784be05c`) y el del safetensors resultante (`007d400f42955c0008d8b93760b5281f818433309ec10ac64ffcd2d744d72274`). No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de ajuste como RLHF o DPO, ya que el modelo base es de visión y la model card no los detalla.

## Capacidades

- Segmentación de imágenes a partir de prompts: puntos, cajas o máscaras de entrada, mediante el prompt encoder y el mask decoder de SAM.
- Segmentación zero-shot de objetos no vistos durante el entrenamiento, heredada de la formulación SAM.
- Generación de máscaras de alta calidad con el image encoder EfficientViT-XL1, orientado a un equilibrio entre precisión y coste computacional.
- Inferencia en FP16 con capas críticas en FP32 para preservar estabilidad numérica en el prompt encoder y el mask decoder.
- Ejecución en dos modos CUDA documentados: `portable` (401 tensores, 1 llamada de referencia) y `kernels` (404 tensores, 1 llamada de referencia), ambos con coincidencia bit a bit respecto al original en FP16.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo exclusivamente de visión.

## Casos de uso

- Segmentación interactiva en herramientas de edición de imagen: el usuario hace clic en un punto o dibuja una caja y el modelo devuelve la máscara del objeto; el prompt encoder y el mask decoder en FP32 garantizan respuestas estables en cada iteración.
- Anotación automática de datasets de visión por computador: se usa el modelo para preetiquetar objetos en lotes de imágenes y luego se revisan manualmente, reduciendo el coste de etiquetado respecto a anotación desde cero.
- Segmentación en pipelines de producción con GPUs de consumo: al ocupar 450 MB en disco y ejecutarse en FP16, cabe en tarjetas como la RTX 5060 Ti citada en la model card, lo que facilita despliegues en edge o estaciones de trabajo.
- Recorte y extracción de regiones de interés en flujos de análisis de imagen médica o industrial: el modelo genera máscaras precisas a partir de prompts simples, que luego se pasan a etapas posteriores de medición o clasificación.
- Segmentación de objetos en vídeo fotograma a fotograma: al ser un modelo ligero comparado con SAM ViT-H, permite procesar secuencias en tiempo casi real en hardware modesto, usando la máscara anterior como prompt.
- Integración en aplicaciones web de retoque fotográfico: el modelo se carga una vez y responde a peticiones de segmentación por punto o caja, con latencia baja gracias al backbone EfficientViT y a la inferencia FP16.
- Evaluación comparativa de backbones de segmentación: investigadores pueden usar esta versión FP16 como referencia reproducible (SHA-256 documentado) para medir impacto de cuantización y plegado de BatchNorm frente al checkpoint original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta validación de fidelidad numérica: en una RTX 5060 Ti, los modos `portable` (401 tensores, 1 llamada de referencia) y `kernels` (404 tensores, 1 llamada de referencia) coincidieron bit a bit con sus ejecuciones originales en FP16. No hay métricas de mIoU, latencia ni throughput publicadas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo de pesos ocupa 450,06 MB en FP16, por lo que la VRAM necesaria será del orden de 1-2 GB incluyendo activaciones, aunque no se confirma en la model card.
- GPU recomendadas: la model card cita una RTX 5060 Ti como hardware de validación; no se especifican otras GPU.
- Cabe en GPU de consumo: sí, según la validación en RTX 5060 Ti; no se detallan otros modelos.
- Opciones de despliegue: requiere el loader de FastForks que lee los metadatos de plegado; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponibles.
- Requisitos de software: PyTorch 2.14.1+cu130, CUDA kernels y las dependencias Python de las herramientas de FastForks (commit `cf3bb54a530193e03fc0da5afdb8e0993e8979d7`).
- Para precisión completa debe usarse el checkpoint original `efficientvit_sam_xl1.pt`.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|
| fastforks/efficientvit-sam-xl1-fp16 | EfficientViT-SAM XL1 en FP16 | 450,06 MB | Apache-2.0 | Hugging Face (fastforks) |
| mit-han-lab/efficientvit-sam (original) | EfficientViT-SAM XL1 en precisión completa | 814,02 MB | Apache-2.0 | Hugging Face (mit-han-lab) |
| SAM ViT-H (Meta) | Segment Anything con backbone ViT-H | no disponible en esta información | Apache-2.0 (según información pública de SAM) | Repositorio de Meta |

La comparativa se limita a estos tres por la información disponible. Frente al original de MIT HAN Lab, esta versión reduce el tamaño un 44,7 % y mantiene fidelidad bit a bit en FP16, pero exige un loader específico de FastForks. Frente a SAM ViT-H, EfficientViT-SAM está diseñado para un coste computacional menor, aunque no se aportan métricas comparativas en la información proporcionada.

## Limitaciones y advertencias

- Requiere un loader de FastForks que lea los metadatos de plegado; no es un safetensors estándar cargable con cualquier pipeline de Hugging Face.
- No se ha reentrenado: cualquier limitación del checkpoint original de EfficientViT-SAM XL1 se hereda íntegramente.
- La conversión deja capas seleccionadas en FP32; usar el archivo con un loader que ignore esa selección puede degradar la fidelidad numérica.
- Para precisión completa hay que usar el checkpoint original; esta versión está pensada para inferencia en FP16.
- No hay información sobre sesgos, tasas de alucinación de máscaras ni comportamiento en dominios específicos (médico, satelital, etc.) en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero debe conservarse la atribución indicada en el archivo NOTICE.
- El modelo es exclusivamente de visión: no procesa texto ni idiomas, y no debe evaluarse con benchmarks de lenguaje.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/efficientvit-sam-xl1-fp16
- Modelo base: https://huggingface.co/mit-han-lab/efficientvit-sam
- Checkpoint original: https://huggingface.co/mit-han-lab/efficientvit-sam/resolve/a2f0c5929196a13ef1ffc9338d3f9e482e1e0e68/efficientvit_sam_xl1.pt
- README del modelo base: https://huggingface.co/mit-han-lab/efficientvit-sam/blob/a2f0c5929196a13ef1ffc9338d3f9e482e1e0e68/README.md
- Herramientas de conversión de FastForks: https://github.com/kleinicke/fastforks/tree/cf3bb54a530193e03fc0da5afdb8e0993e8979d7/tools
- Repositorio FastForks: https://github.com/kleinicke/fastforks
