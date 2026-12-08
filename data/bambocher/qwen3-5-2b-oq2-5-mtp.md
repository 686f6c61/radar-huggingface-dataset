# bambocher/Qwen3.5-2B-oQ2.5-mtp

## Resumen

Qwen3.5-2B-oQ2.5-mtp es una cuantización mixta del modelo Qwen3.5-2B de Alibaba Qwen, publicada por el usuario independiente bambocher en Hugging Face. El checkpoint original es un modelo multimodal (lenguaje más visión) de 2.274 millones de parámetros, y esta versión lo comprime mediante la herramienta oQ de oMLX (v0.7.3) hasta un tamaño de almacenamiento de 1,404 GiB, con una media efectiva de 5,302 bits por peso. La distribución de bits es heterogénea: la mayoría de los pesos del modelo de lenguaje se almacenan en 3 bits, mientras que la torre de visión se conserva en BF16 y el cabezal MTP en 3 bits.

La relevancia de esta ficha es doble. Por un lado, permite ejecutar un modelo Qwen3.5 de 2B con capacidades de visión y decodificación especulativa (MTP, multi-token prediction) en hardware Apple Silicon mediante el framework MLX, con un peso en disco de apenas 1,5 GB. Por otro, ilustra el estado del arte en cuantización mixta: en lugar de aplicar un único esquema uniforme, oQ asigna precisión según la sensibilidad de cada capa, manteniendo en BF16 el 15 % de los pesos (fundamentalmente componentes de visión) para preservar calidad.

El modelo está pensado para inferencia local en Macs con chip M-series, no para despliegue en GPUs NVIDIA ni para servidores convencionales, ya que los pesos están en formato MLX safetensors. La licencia, los idiomas y los benchmarks no están declarados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (lenguaje + vision) con cabezal MTP; pesos en formato MLX |
| Parametros totales | 2.274.069.824 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cuantizacion mixta oQ: affine 2/3/4/5/8 bits con grupos de 64 y 128, mas BF16; media efectiva 5,302 bits/peso |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (MLX, libreria `mlx`) |
| Tamano de almacenamiento | 1,404 GiB (1,507 GB) en total; repositorio de 3,0 GB |
| Desglose por componente | Lenguaje: 1,882B pesos / 0,743 GiB; Vision: 0,331B / 0,617 GiB; MTP: 0,061B / 0,043 GiB |

## Arquitectura y entrenamiento

El checkpoint subyacente es Qwen3.5-2B, un transformer denso de 2.274 millones de parámetros con dos componentes diferenciados: un modelo de lenguaje de 1,882B parámetros y una torre de visión de 0,331B, lo que confirma su naturaleza multimodal (entrada de imagen además de texto). Incorpora además un cabezal MTP (multi-token prediction) de 0,061B parámetros, una técnica de decodificación especulativa que permite predecir varios tokens por paso y acelerar la generación en inferencia autoregresiva.

Sobre el entrenamiento original (número de tokens, composición del dataset, uso de RLHF o DPO) no hay información en la documentación proporcionada. Lo que sí está documentado es el proceso de cuantización posterior: oMLX v0.7.3 aplicó una política de precisión mixta capa a capa. El 54,8 % de los pesos lógicos (1,246B) quedó en affine 3-bit con grupo 128, y otro 22,4 % (0,509B) en affine 3-bit con grupo 64; el 15,0 % (0,340B) se mantuvo en BF16, presumiblemente por su sensibilidad a la cuantización (componentes de visión y algunas capas críticas). Solo un 2,2 % se comprimió a 2 bits. El resultado es un checkpoint que ocupa aproximadamente una cuarta parte de lo que ocuparía en BF16 (que rondaría los 4,5 GB) manteniendo una media de 5,3 bits por peso. El autor actualizó el checkpoint el 12 de noviembre de 2026 con la versión oMLX v0.7.3, por lo que las copias anteriores deben descargarse de nuevo.

## Capacidades

- Generación de texto y razonamiento en lenguaje natural, heredadas del modelo base Qwen3.5-2B.
- Procesamiento de imágenes: la torre de visión de 0,331B parámetros, conservada en BF16, habilita tareas de comprensión visual (descripción de imágenes, VQA, OCR básico).
- Decodificación especulativa mediante el cabezal MTP, que puede acelerar la generación de tokens en MLX.
- Generación de código y matemáticas: capacidades típicas de la familia Qwen3.5, aunque no hay benchmarks publicados para esta cuantización concreta.
- Soporte multilingüe: no declarado en la información disponible; se desconoce qué idiomas cubre esta versión.
- Tool calling y function calling: no confirmado en la documentación proporcionada.
- Modo de razonamiento extendido (thinking): no confirmado; si el modelo base lo soporta, la cuantización podría degradarlo.

## Casos de uso

- Inferencia local en Mac Apple Silicon: el checkpoint de 1,4 GiB cabe holgadamente en la memoria unificada de cualquier Mac con chip M1 o superior, permitiendo ejecutar un modelo multimodal de 2B sin conexión a internet y con latencia baja mediante MLX.
- Asistente de escritorio con entrada visual: la torre de visión permite construir aplicaciones que respondan a capturas de pantalla, fotografías o documentos escaneados, integrándolas en flujos de trabajo locales (por ejemplo, un atajo que describa el contenido de una imagen).
- Prototipado rápido de pipelines multimodales: investigadores que necesiten iterar sobre tareas de VQA o captioning pueden usar este checkpoint como sustituto ligero de modelos mayores, con un coste de almacenamiento y memoria mínimo.
- Procesamiento de documentos en el dispositivo: combinando OCR y comprensión visual, el modelo puede extraer información de facturas o formularios sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Evaluación de técnicas de cuantización: este checkpoint sirve como caso de estudio para comparar la calidad de la cuantización mixta oQ frente a alternativas uniformes de 4 bits o GGUF, midiendo la degradación en tareas de lenguaje y visión.
- Generación asistida con decodificación especulativa: el cabezal MTP permite experimentar con técnicas de aceleración de inferencia en MLX, útil para desarrolladores que investiguen throughput en hardware Apple.
- Educación y demos: su reducido tamaño (1,5 GB) facilita distribuirlo en entornos docentes o incluirlo en repositorios de ejemplo sin sobrecargar el ancho de banda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: en torno a 1,5-2 GB para cargar los pesos en memoria (1,404 GiB de almacenamiento más overhead de MLX y caché KV). Con contexto largo, la memoria adicional dependerá de la longitud de contexto, que no está documentada.
- GPU recomendadas: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra), dado que el formato es MLX. No es compatible de forma nativa con CUDA.
- ¿Cabe en GPU de consumo? Sí, en cualquier Mac con chip M-series; también cabría en GPUs NVIDIA con 4 GB o más de VRAM si se convirtiera el formato, pero no hay pesos GGUF publicados en este repositorio.
- Opciones de despliegue: `mlx-lm` y el ecosistema oMLX (https://github.com/jundot/omlx) son las vías previstas. No hay soporte declarado para vLLM, llama.cpp, Ollama o TGI con estos pesos.
- Latencia y throughput: no disponibles. La presencia del cabezal MTP sugiere que el autor prioriza la velocidad de decodificación, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-2B-oQ2.5-mtp (este) | 2,274B | No disponible | Si | No disponible | MLX safetensors (mixto ~5,3 bits) | Hugging Face, 43 descargas |
| Qwen3.5-2B (original) | 2,274B | No disponible | Si | No disponible | safetensors BF16 | Hugging Face (repo oficial de Qwen) |
| Qwen2.5-VL-3B | ~3B | 32k (tipico en la familia) | Si | Apache 2.0 (familia Qwen2.5) | safetensors, GGUF | Amplia |
| Gemma 3 4B | ~4B | 128k | Si | Gemma license | safetensors, GGUF | Amplia |

La comparación con el modelo original es la más directa: esta versión reduce el peso de 4,5 GB (BF16) a 1,5 GB, a costa de una posible degradación de calidad no cuantificada. Frente a alternativas multimodales de tamaño similar, la ventaja es el reducido footprint y la integración con MLX; la desventaja es la falta de pesos GGUF y de licencia declarada, lo que limita su uso comercial sin verificación adicional.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar si el uso comercial está permitido; es imprescindible verificar la licencia del modelo base Qwen3.5-2B antes de desplegarlo en producción.
- Idiomas no declarados: se desconoce qué lenguas cubre esta versión; el rendimiento en castellano no está verificado.
- Cuantización agresiva: con una media de 5,3 bits y un 2,2 % de pesos en 2 bits, es esperable cierta degradación en tareas sensibles (matemáticas, código, razonamiento de varios pasos), aunque no hay mediciones publicadas.
- La torre de visión se mantiene en BF16, pero el resto del modelo en 3 bits puede afectar a la coherencia entre modalidades en tareas complejas de VQA.
- Riesgo de alucinación: inherente a los modelos de 2B, especialmente en dominios especializados y con contexto largo.
- Longitud de contexto desconocida: no se puede planificar su uso en conversaciones multi-turno largas o en análisis de documentos extensos sin datos del modelo base.
- Formato exclusivo MLX: no hay pesos GGUF ni safetensors estándar para PyTorch, lo que impide usarlo en GPUs NVIDIA o en servidores Linux convencionales sin conversión manual.
- Repositorio con solo 43 descargas y 0 likes: no hay evidencia de comunidad que valide la calidad del checkpoint; el autor actualizó los pesos en noviembre de 2026, por lo que versiones anteriores pueden estar defectuosas.
- No hay información sobre tool calling ni modo thinking: si el modelo base los soporta, la cuantización podría haberlos degradado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bambocher/Qwen3.5-2B-oQ2.5-mtp
- Repositorio de oQ / oMLX: https://github.com/jundot/omlx
- Modelo base Qwen3.5-2B: no disponible en la información proporcionada (se recomienda buscar en la organización Qwen de Hugging Face)
- Paper o documentación de oQ: no disponible
- Demos: no disponibles
