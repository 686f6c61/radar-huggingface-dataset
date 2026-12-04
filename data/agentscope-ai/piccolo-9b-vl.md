# agentscope-ai/Piccolo-9B-VL

## Resumen

Piccolo-9B-VL es un modelo de vision-lenguaje publicado por agentscope-ai bajo licencia Apache 2.0. El checkpoint emplea la arquitectura `Qwen3_5ForConditionalGeneration` con configuración de vision, lo que lo sitúa en la familia de modelos multimodales derivados de Qwen 3.5. Cuenta con 9.653.104.368 parámetros totales (aproximadamente 9,65 mil millones) y un repositorio de 38,1 GB en formato Safetensors.

El modelo está orientado a tareas de extracción de características (`feature-extraction`) y conversión imagen-texto (`image-text-to-text`), con pipeline declarado `image-text-to-text`. La model card describe un uso peculiar: en lugar de generación libre de texto, el ejemplo de inferencia devuelve probabilidades sobre opciones predefinidas (`option_keys`) para preguntas cerradas sobre una imagen, lo que sugiere un diseño orientado a clasificación visual y respuesta a preguntas de tipo sí/no o de opción múltiple.

La relevancia de este lanzamiento radica en su integración con OCR (PaddleOCR PP-OCRv5) a través del procesador y en el uso de atención lineal (`flash-linear-attention`, `causal-conv1d`), lo que indica una arquitectura híbrida que combina atención estándar con mecanismos lineales para reducir coste computacional en contextos largos. Es un modelo reciente (creado en noviembre de 2026) con muy poca tracción pública (356 descargas, 0 likes), por lo que debe evaluarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (transformer multimodal con vision; atención lineal vía `flash-linear-attention` y `causal-conv1d`) |
| Parametros totales | 9.653.104.368 (~9,65 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16/Safetensors; no se listan GGUF ni otras variantes) |
| Idiomas soportados | no disponible (la model card no declara idiomas; el ejemplo de OCR usa reconocedor en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (4 shards principales + `model-frozen-mtp.safetensors`, indexados por `model.safetensors.index.json`) |

## Arquitectura y entrenamiento

La arquitectura declarada es `Qwen3_5ForConditionalGeneration` con configuración de vision, es decir, un transformer multimodal que combina un codificador visual con un decodificador de lenguaje. La presencia de dependencias como `flash-linear-attention` y `causal-conv1d` apunta a un diseño híbrido en el que parte de las capas emplean atención lineal (probablemente en el estilo de los modelos Qwen con atención lineal o mecanismos de convolución causal), lo que reduce el coste cuadrático en secuencias largas. El checkpoint incluye además un fichero `model-frozen-mtp.safetensors`, que sugiere la presencia de un módulo de predicción multi-token (multi-token prediction, MTP) congelado, técnica habitual para decodificación especulativa o entrenamiento auxiliar.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO o instrucción supervisada. La model card no documenta el proceso de entrenamiento más allá de la configuración incluida. La integración con OCR externo (PaddleOCR PP-OCRv5) mediante `processor.load_ocr` indica que el modelo espera texto extraído de imágenes como entrada adicional, lo que sugiere un entrenamiento orientado a tareas de comprensión documental y respuesta a preguntas sobre imágenes con texto.

## Capacidades

- Procesamiento de imagen y texto conjuntamente (`image-text-to-text`).
- Respuesta a preguntas cerradas sobre imágenes: el ejemplo devuelve probabilidades sobre opciones predefinidas, lo que permite clasificación visual y QA de tipo sí/no u opción múltiple.
- Integración con OCR (PaddleOCR PP-OCRv5) para extraer texto de imágenes antes de la inferencia.
- Extracción de características (`feature-extraction`).
- Soporte de plantilla de chat (`chat template` incluida en el checkpoint).
- Capacidades multilingües: no disponibles (no declaradas).
- Tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Modo thinking, visión, audio: visión sí; thinking y audio no disponibles.

## Casos de uso

- Verificación documental automatizada: dado un escaneo de factura o formulario, el modelo responde a preguntas cerradas como "¿contiene la imagen la palabra 'Invoice'?" devolviendo probabilidades, útil para validación de documentos en pipelines de digitalización.
- Clasificación visual binaria o de opción múltiple: con la interfaz de `option_keys`, se puede usar para tareas de moderación de imágenes, control de calidad o detección de presencia/ausencia de elementos concretos.
- Extracción de información en flujos con OCR: combinando `load_ocr` con PaddleOCR, el modelo puede procesar documentos con texto y responder preguntas sobre su contenido, adecuado para digitalización de archivos administrativos.
- Enriquecimiento de bases de datos de imágenes: extracción de características visuales y textuales para búsqueda semántica o etiquetado automático.
- Asistencia en atención al cliente con soporte visual: responder preguntas cerradas sobre capturas de pantalla o imágenes enviadas por usuarios (por ejemplo, "¿aparece un error en la imagen?").
- Investigación en modelos multimodales: al ser un checkpoint con arquitectura Qwen 3.5 y atención lineal, sirve como base para experimentación en eficiencia computacional y decodificación especulativa (MTP congelado).
- Preprocesamiento en pipelines de agentes: como módulo de percepción visual que devuelve probabilidades estructuradas, encaja como paso previo a un agente que decide acciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~9,65 B parámetros en bfloat16, se requieren aproximadamente 19-20 GB solo para pesos, más overhead de activaciones y del codificador visual; en la práctica, se recomienda al menos 24 GB de VRAM para bfloat16.
- Cuantización: no se ofrecen pesos cuantizados oficialmente; para reducir VRAM habría que cuantizar manualmente (por ejemplo, a int8 o int4), lo que no está documentado ni validado por el autor.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para bfloat16 ajustado; GPUs con menos de 24 GB requerirían cuantización.
- Cabe en consumer GPU: sí, en RTX 4090 (24 GB) con bfloat16 al límite; en GPUs de 16 GB solo con cuantización.
- Opciones de despliegue: `transformers` (versión 5.19.0 según la model card) con `trust_remote_code=True`; requiere `flash-linear-attention`, `causal-conv1d` y `torch>=2.11`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Piccolo-9B-VL | ~9,65 B | no disponible | Apache 2.0 | Hugging Face (356 descargas) | Arquitectura Qwen 3.5, atención lineal, MTP congelado, integración OCR |
| Qwen2.5-VL-7B | ~7 B | 32k (aprox.) | Apache 2.0 | Amplia, muy usada | Modelo multimodal consolidado con benchmarks públicos |
| Qwen2.5-VL-72B | ~72 B | 32k (aprox.) | Apache 2.0 | Amplia | Versión grande para tareas exigentes |
| InternVL2.5-8B | ~8 B | 32k (aprox.) | MIT/Apache (según variante) | Amplia | Alternativa multimodal con buen rendimiento documentado |

La comparación es orientativa: Piccolo-9B-VL no publica benchmarks ni contexto declarado, por lo que no es posible una comparación cuantitativa rigurosa con Qwen2.5-VL o InternVL2.5. Su principal diferenciador es la arquitectura Qwen 3.5 con atención lineal y la interfaz de respuesta por probabilidades sobre opciones, más orientada a clasificación que a generación abierta.

## Limitaciones y advertencias

- No se han publicado benchmarks, por lo que el rendimiento real es desconocido y no verificable.
- La model card no declara idiomas soportados; el ejemplo de OCR usa reconocedor en inglés, lo que sugiere un sesgo hacia inglés en tareas documentales.
- El ejemplo de inferencia devuelve probabilidades sobre opciones cerradas, no texto libre; no está claro si el modelo soporta generación abierta de forma fiable.
- Requiere `trust_remote_code=True` y dependencias específicas (`transformers==5.19.0`, `torch>=2.11`, `flash-linear-attention`, `causal-conv1d`), lo que añade riesgo de incompatibilidad y de ejecución de código no auditado.
- Riesgo de alucinación: no evaluado; al tratarse de un modelo de clasificación probabilística, el riesgo se traslada a calibración de probabilidades, no documentada.
- Licencia Apache 2.0 permite uso comercial, pero al ser un modelo derivado de Qwen 3.5 conviene verificar las condiciones de la familia base.
- Tracción pública mínima (0 likes, 356 descargas) y fecha de creación reciente: no hay validación comunitaria ni informes independientes.
- No se documentan limitaciones de contexto ni de sesgos; se desconoce el comportamiento en dominios especializados.
- El fichero `model-frozen-mtp.safetensors` sugiere un módulo MTP congelado cuyo uso correcto no está explicado en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/agentscope-ai/Piccolo-9B-VL
- PaddleOCR PP-OCRv5 detector: https://huggingface.co/PaddlePaddle/PP-OCRv5_mobile_det_safetensors
- PaddleOCR PP-OCRv5 recognizer (inglés): https://huggingface.co/PaddlePaddle/en_PP-OCRv5_mobile_rec_safetensors
- Repositorio flash-linear-attention: https://github.com/fla-org/flash-linear-attention
- Repositorio causal-conv1d: https://github.com/Dao-AILab/causal-conv1d
