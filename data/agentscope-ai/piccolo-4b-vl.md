# agentscope-ai/Piccolo-4B-VL

## Resumen

Piccolo-4B-VL es un checkpoint de modelo vision-lenguaje publicado por agentscope-ai bajo licencia Apache 2.0. Utiliza la arquitectura `Qwen3_5ForConditionalGeneration` con una configuración de visión asociada, e incorpora código personalizado (`trust_remote_code`) para su carga mediante Transformers. El repositorio ocupa 9,3 GB y se distribuye en tres ficheros de pesos: dos shards principales y un fichero adicional denominado `model-frozen-mtp.safetensors`, todos referenciados por `model.safetensors.index.json`.

El modelo está orientado a tareas de extracción de características y conversión imagen-texto a texto, con un pipeline declarado de `image-text-to-text`. Su uso de ejemplo en la model card muestra un flujo de trabajo estructurado basado en peticiones JSON con preguntas tipadas y activos multimodales (imágenes codificadas en base64), lo que sugiere un diseño pensado para evaluación de documentos e imágenes con respuestas en forma de probabilidades sobre opciones predefinidas.

Un dato relevante para la evaluación es la discrepancia entre el nombre comercial ("4B") y el recuento real de parámetros en los ficheros safetensors: 736.175.168 parámetros (aproximadamente 0,74 mil millones). Esta cifra debe tenerse en cuenta al planificar el despliegue, ya que el tamaño efectivo del modelo es notablemente inferior al que sugiere su denominación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` con configuración de visión (código personalizado) |
| Parametros totales | 736.175.168 (según safetensors); la denominación comercial indica "4B" |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (2 shards principales + `model-frozen-mtp.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura declarada es `Qwen3_5ForConditionalGeneration`, un modelo condicional multimodal que combina un codificador visual con un decodificador de lenguaje. La presencia de dependencias como `causal-conv1d` y `flash-linear-attention` en los requisitos sugiere la integración de capas de atención lineal o convolutionales causales, habituales en arquitecturas híbridas que buscan reducir el coste computacional en contextos largos. El fichero adicional `model-frozen-mtp.safetensors` apunta a la inclusión de un módulo de predicción multi-token (MTP) congelado, técnica empleada para decodificación especulativa o entrenamiento auxiliar.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO. La model card no detalla el proceso de alineación ni las etapas de preentrenamiento y ajuste supervisado. Tampoco se especifican innovaciones técnicas adicionales más allá de las inferidas por las dependencias declaradas.

## Capacidades

- Procesamiento conjunto de imagen y texto (`image-text-to-text`), con soporte para preguntas estructuradas sobre el contenido visual.
- Extracción de características (`feature-extraction`) a partir de entradas multimodales.
- Evaluación de documentos e imágenes mediante preguntas tipadas con respuestas en forma de distribución de probabilidades sobre opciones (`option_keys` y `probabilities`).
- Integración con OCR: el procesador permite cargar detectores y reconocedores de PaddleOCR (`PP-OCRv5`) para enriquecer la entrada visual.
- Flujo conversacional declarado en los tags del repositorio.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo de razonamiento explícito (thinking): no disponible.

## Casos de uso

- Verificación documental automatizada: el modelo puede responder preguntas booleanas o de opción múltiple sobre imágenes de facturas, formularios o recibos, devolviendo probabilidades calibradas por opción, lo que facilita umbrales de confianza en pipelines de validación.
- Extracción de campos en documentos escaneados: combinado con el OCR integrado (PaddleOCR), permite localizar y confirmar la presencia de campos concretos ("Invoice", importes, fechas) en imágenes de alta resolución.
- Clasificación visual con incertidumbre: al devolver distribuciones de probabilidad sobre opciones predefinidas, es adecuado para tareas de triaje donde se requiere conocer la confianza del modelo antes de escalar a revisión humana.
- Enriquecimiento de pipelines RAG multimodales: puede actuar como extractor de características o generador de descripciones sobre imágenes recuperadas, alimentando índices vectoriales.
- Automatización de control de calidad en digitalización: verificación de que las imágenes capturadas contienen los elementos esperados antes de procesarlas con sistemas downstream.
- Prototipado rápido de asistentes visuales: su tamaño contenido (0,74B parámetros reales) y licencia Apache 2.0 permiten desplegarlo en entornos de desarrollo y pruebas sin costes de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 1,5 GB solo para pesos (0,74B parámetros × 2 bytes), más overhead de activaciones, codificador visual y caché KV. En la práctica, se recomienda reservar al menos 4-6 GB de VRAM para operar con comodidad.
- GPU recomendadas: cualquier GPU con soporte CUDA y al menos 8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090, A100, H100). El modelo cabe holgadamente en GPUs de consumo.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 8 GB o más.
- Opciones de despliegue: Transformers (versión 5.19.0 o superior, con `trust_remote_code=True`), con `attn_implementation="sdpa"` según el ejemplo oficial. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Dependencias específicas: `torch>=2.11`, `causal-conv1d==1.7.0`, `flash-linear-attention>=0.6.0`, `opencv-python-headless`, `pyclipper`, `Pillow>=11.3.0`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Piccolo-4B-VL | 736 M (según safetensors) | no disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente sobre modelos comparables de la misma categoría (VL de menos de 1B parámetros con licencia permisiva) en la documentación proporcionada para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Discrepancia entre el nombre comercial ("4B") y el recuento real de parámetros (736 M): verificar el tamaño efectivo antes de dimensionar la infraestructura.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor del modelo; auditar el código antes de usarlo en producción.
- Dependencias muy específicas y versionadas (`transformers==5.19.0`, `torch>=2.11`, `causal-conv1d==1.7.0`) que pueden complicar la integración con stacks existentes.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinación.
- El ejemplo de la model card referencia una ruta local `models/Piccolo-9B-VL`, lo que sugiere confusión con otra variante del modelo; verificar la ruta correcta al desplegar.
- El uso de OCR externo (PaddleOCR) añade una dependencia adicional y un paso de preprocesado que puede afectar a la latencia.
- Aunque la licencia Apache 2.0 permite uso comercial, la ausencia de documentación sobre procedencia de datos y alineación limita la evaluación de riesgos en entornos regulados.
- Solo 798 descargas y 1 like en el momento de la consulta: ecosistema de validación muy reducido, con escasa evidencia comunitaria sobre su comportamiento real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agentscope-ai/Piccolo-4B-VL
- PaddleOCR PP-OCRv5 detector: https://huggingface.co/PaddlePaddle/PP-OCRv5_mobile_det_safetensors
- PaddleOCR PP-OCRv5 recognizer (inglés): https://huggingface.co/PaddlePaddle/en_PP-OCRv5_mobile_rec_safetensors
