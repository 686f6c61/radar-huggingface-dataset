# micklee17/t5gemma-2-145m-cantonese

## Resumen

t5gemma-2-145m-cantonese es un modelo seq2seq de 145,3 millones de parámetros afinado por el usuario micklee17 a partir de google/t5gemma-2-270m-270m. Su tarea es reescribir chino escrito estándar en cantonés hablado con caracteres tradicionales, cubriendo tanto la conversión de registro escrito a hablado como el paso de mandarín a cantonés coloquial.

El modelo emplea la arquitectura T5Gemma-2 (encoder-decoder transformer) con 18 capas de encoder y 6 de decoder, y se distribuye en dos formatos: pesos PyTorch en BF16 (model.safetensors) y ONNX en FP16 (325,5 MiB) preparados para onnxruntime y despliegue en WebAssembly. Es relevante porque ofrece una alternativa ligera, ejecutable en el navegador o en hardware modesto, para tareas de localización lingüística del cantonés, un idioma con pocos recursos en comparación con el mandarín.

El repositorio se creó y actualizó el 27 de diciembre de 2026, cuenta con 0 descargas y 0 likes en el momento de la consulta, y se publica bajo la licencia Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5Gemma-2 (encoder-decoder transformer), 18 capas de encoder y 6 de decoder, head_dim 256 |
| Parametros totales | 145.319.808 (145,3 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos PyTorch) y FP16 (ONNX); no se documentan GGUF ni INT8/INT4 |
| Idiomas soportados | zh (chino escrito estándar) y yue (cantonés) |
| Licencia | Gemma Terms of Use (license: gemma) |
| Formato de pesos | safetensors (BF16) y ONNX (FP16, encoder_model_fp16.onnx y decoder_model_fp16.onnx) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura T5Gemma-2 de Google en configuración encoder-decoder, con 18 capas en el encoder y 6 en el decoder y una dimensión de cabeza de atención de 256. La model card indica que es un fine-tune de google/t5gemma-2-270m-270m; el identificador del repositorio hace referencia a la variante de 145M, coherente con los 145,3 millones de parámetros registrados en los metadatos del Hub.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o ajuste supervisado. La model card tampoco describe innovaciones técnicas adicionales más allá de la propia arquitectura T5Gemma-2. El código de ejemplo indica que el modelo base incluye vision_tower y multi_modal_projector, que el autor recomienda desactivar (encoder.vision_tower = None y encoder.multi_modal_projector = None) para la inferencia de texto.

## Capacidades

- Traducción y reescritura de chino escrito estándar a cantonés hablado en caracteres tradicionales.
- Conversión de mandarín a cantonés coloquial (etiquetas mandarin-to-cantonese y written-to-spoken).
- Generación de texto seq2seq con la clase T5Gemma2ForConditionalGeneration de transformers.
- Inferencia mediante ONNX Runtime y despliegue en WebAssembly para entornos edge.
- Funcionamiento en CPU o GPU, con pesos BF16 o FP16.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Localización de aplicaciones y sitios web: el modelo reescribe cadenas en chino escrito estándar a cantonés coloquial para interfaces dirigidas a usuarios de Hong Kong y Macao, con el formato ONNX ejecutándose en el cliente vía WebAssembly sin exponer datos de usuario a un servidor.
- Subtitulado y doblaje de contenido: conversión de guiones escritos a frases naturales en cantonés hablado antes de la síntesis de voz, reduciendo la corrección manual de registro.
- Atención al cliente en cantonés: reescritura de respuestas plantilla generadas en chino estándar a un registro coloquial que los usuarios de cantonés perciben como natural.
- Normalización de datos de entrenamiento: generación de pares chino estándar-cantonés para ampliar corpus de TTS o ASR en cantonés, un idioma con recursos limitados.
- Mensajería y chatbots de comunidad: adaptación de mensajes formales a registro oral para foros, redes sociales o asistentes conversacionales de comunidades cantonesas.
- Traducción asistida en entornos sin conexión: modelos ONNX FP16 de 325,5 MiB ejecutables en portátiles o dispositivos edge para traducción de campo sin acceso a red.
- Evaluación de calidad lingüística: uso como referencia para comparar variantes de tamaño (por ejemplo, frente a t5gemma-2-100m-cantonese) en tareas de reescritura de frases complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en BF16, aproximadamente 0,3 GB solo para los pesos (145,3 M parámetros); en FP16 ONNX, 325,5 MiB para encoder y decoder combinados. El consumo total con cachés y activaciones es bajo pero no está cuantificado en la model card.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1050 Ti, RTX 3050, GTX 1660, RTX 4090). No requiere A100 ni H100.
- Cabe en GPU de consumo y también en CPU: es apta para portátiles y dispositivos edge.
- Opciones de despliegue: transformers (PyTorch BF16, attn_implementation="eager"), ONNX Runtime (encoder_model_fp16.onnx y decoder_model_fp16.onnx con tokenizer.json) y WebAssembly para navegador.
- Detalles de inferencia ONNX: 18 capas de cross-K/V en el encoder, 6 capas de self-K/V en el decoder (past_self_{k,v}_0..5), head_dim=256, decodificación voraz con no_repeat_ngram_size=3.
- Latencia y throughput: no disponible en la model card.
- Nota de implementación: el ejemplo oficial desactiva vision_tower y multi_modal_projector antes de mover el modelo a GPU o CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| micklee17/t5gemma-2-145m-cantonese | 145,3 M | no disponible | Gemma Terms of Use | Hugging Face (safetensors + ONNX) | Variante orientada a frases complejas y escritorio/servidor |
| micklee17/t5gemma-2-100m-cantonese | no disponible | no disponible | Gemma Terms of Use | Hugging Face | Variante más pequeña y equilibrada; el autor remite a ella para comparación completa |
| google/t5gemma-2-270m-270m | 270 M (según nombre del repositorio base) | no disponible | Gemma Terms of Use | Hugging Face | Modelo base multilingüe sin el afinado específico a cantonés |
| Alternativas especializadas en cantonés | no disponible | no disponible | no disponible | no disponible | No hay datos comparativos en la información proporcionada |

No se dispone de datos de benchmarks que permitan comparar el rendimiento entre estas variantes.

## Limitaciones y advertencias

- Sesgos: no se documentan análisis de sesgos; al tratarse de un modelo pequeño afinado, puede reflejar sesgos de los datos de ajuste, no descritos en la model card.
- Alucinación: no hay evaluación publicada; en tareas generativas seq2seq existe riesgo de introducir contenido no presente en la entrada, especialmente en frases largas o ambiguas.
- Cobertura de idioma: solo chino estándar (zh) y cantonés (yue); no se documenta soporte para otros idiomas ni variantes dialectales.
- Longitud de contexto: no especificada; el ejemplo usa max_new_tokens=60, por lo que fragmentos largos requieren validación empírica.
- Licencia: Gemma Terms of Use impone condiciones específicas para uso comercial y redistribución; es necesario revisar los términos antes de integrar el modelo en productos.
- Madurez: repositorio con 0 descargas y 0 likes y creado el mismo día de la consulta; no hay validación comunitaria ni métricas publicadas.
- Implementación: el código de ejemplo exige desactivar vision_tower y multi_modal_projector; omitir este paso puede provocar fallos o consumo innecesario de memoria.
- Decodificación ONNX: la model card especifica decodificación voraz con no_repeat_ngram_size=3; no se garantiza la misma calidad con otros parámetros de generación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/micklee17/t5gemma-2-145m-cantonese
- Variante de 100M y comparativa de familia: https://huggingface.co/micklee17/t5gemma-2-100m-cantonese
- Demo en vivo: https://micklee17.github.io/cantonese-transliteration-app/
- Modelo base: https://huggingface.co/google/t5gemma-2-270m-270m
- Términos de uso de Gemma: no disponible en la información proporcionada
- Paper o blog técnico del modelo: no disponible en la información proporcionada
