# baidu/Unlimited-OCR

## Resumen

Unlimited-OCR es un modelo de visión-lenguaje especializado en extracción de texto y parseo estructurado de documentos, desarrollado por Baidu. Se presenta como una evolución de DeepSeek-OCR y está orientado a lo que el autor denomina "parseo de largo horizonte en un solo paso" (*one-shot long-horizon parsing*): procesar documentos completos, incluyendo PDF multipágina, en una única pasada de inferencia sin fragmentar el contenido. El modelo tiene 3.336.106.240 parámetros (aproximadamente 3,3 mil millones) y se distribuye bajo licencia MIT, lo que permite uso comercial sin restricciones adicionales.

La relevancia del modelo radica en su adopción temprana: acumula más de 5 millones de descargas y casi 5.000 likes en Hugging Face en pocos meses desde su publicación en junio de 2026, y cuenta con soporte de los principales ecosistemas de inferencia (Transformers, vLLM, SGLang, ModelScope y ms-swift para entrenamiento). Está etiquetado como multilingüe y su pipeline es `image-text-to-text`, con soporte de contexto de hasta 32.768 tokens según los ejemplos de inferencia de la model card.

El modelo se publicó junto con un artículo en arXiv y una demo en Hugging Face Spaces, y Baidu lo ofrece también como servicio en Baidu Cloud. Su enfoque en OCR de documentos largos lo posiciona como alternativa práctica a pipelines tradicionales de OCR por página, al tiempo que mantiene un tamaño lo bastante contenido como para desplegarse en hardware relativamente modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (detalles internos no disponibles) |
| Parametros totales | 3.336.106.240 (~3,3 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens en los ejemplos de inferencia (`max_length=32768`) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, `torch_dtype=torch.bfloat16` en el ejemplo oficial) |
| Idiomas soportados | multilingüe (lista concreta no disponible) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 6,8 GB) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de clasificarlo como modelo de visión-lenguaje con pipeline `image-text-to-text`, código personalizado (`trust_remote_code=True`) y una interfaz de inferencia propia (`model.infer` e `model.infer_multi`). La model card describe dos configuraciones de procesamiento de imagen para una sola página: `gundam` (`base_size=1024`, `image_size=640`, `crop_mode=True`) y `base` (`base_size=1024`, `image_size=1024`, `crop_mode=False`), mientras que el procesamiento multipágina y de PDF utiliza únicamente `base` con `image_size=1024`. Esta separación sugiere un mecanismo de recorte (*crop*) para imágenes de alta resolución y una ruta de resolución fija para lotes de páginas.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal. El autor sitúa el modelo como un paso más allá de DeepSeek-OCR y menciona como línea de trabajo relacionada Unlimited-SVG, un modelo multimodal que redibuja imágenes como SVG editable con 0,5 mil millones de parámetros activos. Para los detalles técnicos completos es necesario consultar el artículo de arXiv referenciado (2606.23050).

## Capacidades

- Extracción de texto y parseo estructurado de documentos a partir de imágenes (`prompt='<image>document parsing.'`).
- Parseo multipágina en una sola invocación mediante `infer_multi`, con soporte de listas de imágenes.
- Procesamiento de PDF completo convirtiendo páginas a imágenes con PyMuPDF (300 DPI en el ejemplo oficial) y pasándolas al modo multipágina.
- Generación de resultados guardables en disco (`save_results=True`, `output_path`).
- Control de repeticiones mediante `no_repeat_ngram_size` y `ngram_window`, ajustable según el modo (ventana de 128 para una página, 1024 para multipágina).
- Soporte multilingüe según la etiqueta `multilingual` de la model card.
- Integración con tooling de despliegue: Transformers, vLLM (con receta e imágenes Docker oficiales), SGLang y Baidu Cloud.
- Entrenamiento y ajuste fino mediante ms-swift.
- Capacidades de agente, function calling, visión general, audio o modo de razonamiento explícito: no disponibles en la información proporcionada.

## Casos de uso

- Digitalización masiva de archivos PDF: el modelo procesa documentos completos página a página en una sola llamada (`infer_multi`), lo que reduce la orquestación necesaria frente a pipelines que invocan un OCR por página. Adecuado para fondos documentales, expedientes y archivos históricos escaneados.
- Extracción de datos de facturas y albaranes: con el modo `gundam` (`image_size=640`, `crop_mode=True`) se puede priorizar velocidad en documentos de estructura conocida, generando texto estructurado que después se parsea a JSON en el backend.
- Procesamiento de documentación técnica y manuales: la ventana de 32.768 tokens permite cubrir documentos de varias páginas manteniendo coherencia entre secciones, útil para bases de conocimiento internas.
- Automatización de back office en banca y seguros: extracción de contratos y formularios escaneados con licencia MIT, sin coste de licencia por uso comercial, integrable en flujos internos.
- Indexación para búsqueda y RAG: el texto extraído de PDFs puede alimentar un pipeline de recuperación aumentada; el modelo actúa como etapa de conversión documento-a-texto antes del chunking y la vectorización.
- Digitalización de documentación multilingüe: al estar etiquetado como multilingüe, encaja en organizaciones con corpus en varios idiomas, aunque la lista exacta de idiomas no está publicada y conviene validarla empíricamente.
- Despliegue en infraestructura propia con vLLM o SGLang: las imágenes Docker oficiales (`vllm/vllm-openai:unlimited-ocr` y la variante `cu129` para Hopper) permiten servir el modelo como endpoint compatible con la API de OpenAI para integrarlo en aplicaciones existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 3,3 mil millones de parámetros en bfloat16, los pesos ocupan aproximadamente 6,7 GB; el repo completo pesa 6,8 GB. A ello hay que sumar la caché KV para contextos de hasta 32.768 tokens y las activaciones de imagen, por lo que se recomienda un margen adicional. No se dispone de cifras oficiales de VRAM pico.
- GPU recomendadas: el ejemplo oficial se ha probado con CUDA 12.9 y las imágenes Docker de vLLM cubren CUDA 13.0 (por defecto) y CUDA 12.9 para GPUs Hopper. No se especifican modelos de GPU concretos en la documentación disponible.
- GPU de consumo: por tamaño de pesos, el modelo debería caber en GPUs de consumo con 16 GB o más de VRAM en bfloat16, y con menos margen si se cuantiza, aunque no hay confirmación oficial de estos escenarios.
- Opciones de despliegue: Transformers (versión 4.57.1 en el ejemplo), vLLM (receta oficial e imágenes Docker), SGLang (rueda local y `kernels==0.9.0`), ModelScope y Baidu Cloud. También es compatible con entrenamiento vía ms-swift.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Baidu Unlimited-OCR | ~3,3 mil millones | 32.768 tokens (en ejemplos) | MIT | OCR y parseo de documentos multipágina; soporte vLLM, SGLang y Transformers |
| DeepSeek-OCR | no disponible en la información proporcionada | no disponible | no disponible | Referencia directa que Unlimited-OCR dice superar; datos no verificados en esta ficha |
| Unlimited-SVG (Baidu) | 0,5 mil millones activos | no disponible | no disponible | Modelo relacionado de Baidu para redibujar imágenes como SVG editable; tarea distinta |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La model card no publica la lista concreta de idiomas soportados; la etiqueta `multilingual` es genérica y debe validarse con muestras reales antes de usarla en producción con idiomas específicos.
- No hay información sobre sesgos del modelo ni sobre la composición del dataset de entrenamiento, lo que impide evaluar riesgos de sesgo documental o lingüístico.
- Como todo modelo generativo aplicado a OCR, existe riesgo de alucinación: puede generar texto plausible que no aparece en la imagen, especialmente en documentos degradados o con tablas complejas. Se recomienda validación posterior en flujos críticos.
- El modo multipágina y PDF solo admite `image_size=1024`; el modo `gundam` con recorte está limitado a una sola imagen.
- La decodificación requiere parámetros anti-repetición (`no_repeat_ngram_size=35`) con ventanas distintas según el caso; una configuración incorrecta puede degradar la salida.
- El uso requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio; conviene revisar y fijar la revisión del modelo.
- La licencia MIT permite uso comercial, pero no se documentan garantías ni condiciones adicionales más allá de las estándar de dicha licencia.
- No se dispone de cifras oficiales de latencia, throughput ni VRAM pico, por lo que el dimensionamiento de infraestructura debe hacerse con pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/baidu/Unlimited-OCR
- Repositorio GitHub: https://github.com/baidu/Unlimited-OCR
- Artículo arXiv: https://arxiv.org/abs/2606.23050
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/baidu/Unlimited-OCR
- Receta de vLLM: https://recipes.vllm.ai/baidu/Unlimited-OCR
- Modelo en ModelScope: https://modelscope.cn/models/PaddlePaddle/Unlimited-OCR
- Documentación en Baidu Cloud: https://cloud.baidu.com/doc/OCR/s/fmr1p39gb
- Proyecto relacionado Unlimited-SVG: https://github.com/baidu/Unlimited-SVG/
- Repositorio de referencia DeepSeek-OCR: https://github.com/deepseek-ai/DeepSeek-OCR
- Comunidad ms-swift: https://github.com/modelscope/ms-swift
- Comunidad vLLM: https://github.com/vllm-project/vllm
- Cuenta de X de Baidu: https://x.com/Baidu_Inc
