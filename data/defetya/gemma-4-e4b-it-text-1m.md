# Defetya/gemma-4-E4B-it-text-1m

## Resumen

Gemma 4 E4B IT text-1m es una conversión text-only del modelo instructivo multimodal Gemma 4 E4B de Google, publicada por el usuario Defetya en Hugging Face. El autor ha eliminado las torres de visión y audio del checkpoint original, conservando únicamente el stack de texto, y ha extendido la ventana de contexto nativa de 131.072 tokens hasta 1.048.576 tokens (1M) mediante una reescalado de las frecuencias rotatorias (RoPE) en las capas de atención global. El resultado es un modelo de 7.463.013.418 parámetros en BF16 con embeddings de salida atados, pensado para escenarios de contexto muy largo en aplicaciones puramente textuales.

La relevancia de esta ficha radica en que demuestra una técnica de extensión de contexto sin entrenamiento adicional: el autor divide por ocho las frecuencias inversas no nulas de RoPE en atención global, manteniendo la configuración rotatoria proporcional de Gemma y la fracción rotatoria del 25%, mientras que las capas de atención local conservan sus frecuencias originales y su ventana deslizante de 512 tokens. Esto permite alcanzar 1M de tokens de contexto declarado sin reentrenar, aunque con caveats importantes sobre el comportamiento en contextos cortos y la validación empírica limitada.

El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial, y está disponible en formato safetensors para Transformers. Su tamaño de 7,46 mil millones de parámetros lo sitúa en la gama media, apto para despliegue en GPUs de consumo con cuantización, aunque el contexto de 1M exige una gestión cuidadosa de la memoria KV.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4) con atención global y local, RoPE proporcional |
| Parametros totales | 7.463.013.418 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.048.576 tokens (declarada); nativa original 131.072 |
| Tipos de cuantizacion | no disponible (el repo publica pesos BF16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); incluye `inactive_shared_tail.safetensors` para procedencia |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only derivado de Gemma 4 E4B IT. La conversión elimina las torres de visión y audio junto con sus capas de proyección, conservando el vocabulario completo, los embeddings por capa, la plantilla de chat y los IDs de parada de generación (1, 106 y 50). Mantiene 42 buffers escalares persistentes y un embedding de salida atado. La arquitectura conserva la combinación de capas de atención global y local característica de Gemma: las capas locales mantienen su ventana deslizante de 512 tokens y sus frecuencias RoPE originales, mientras que las globales ven divididas por ocho sus frecuencias inversas no nulas, respetando la fracción rotatoria del 25%.

No hay entrenamiento adicional ni adaptación de contexto largo: la conversión es puramente de pesos y configuración. El autor preserva 55.055.616 valores correspondientes a 54 tensores extra de la cola compartida K/V en `inactive_shared_tail.safetensors` por motivos de procedencia; el modelo ejecutable carga desde `model.safetensors` y obtiene las claves y valores de esas capas desde capas anteriores. La validación se realizó con Transformers 5.26.0.dev0 contra la fuente multimodal fijada: con frecuencias nativas y extendidas, las diferencias máximas en logits y estados ocultos finales fueron cero en un prompt de 17 tokens; sin embargo, cambiar de frecuencias nativas a extendidas alteró logits individuales hasta 6,0390625, lo que implica que el comportamiento en contexto corto puede variar.

## Capacidades

- Generación de texto conversacional con plantilla de chat instructiva y IDs de parada configurados.
- Razonamiento y respuesta a instrucciones heredados del modelo base Gemma 4 E4B IT.
- Recuperación de información en contextos muy largos: validado con sondas de recuperación greedy a 4.096 y 196.608 tokens de entrada reales, devolviendo tres códigos insertados en el orden solicitado.
- Procesamiento de hasta 1.048.576 tokens declarados, útil para documentos extensos o conversaciones multi-turno muy largas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; la conversión elimina explícitamente visión y audio.

## Casos de uso

- Análisis de documentación técnica extensa: el modelo puede ingerir manuales, especificaciones o bases de código de cientos de miles de tokens en una sola pasada gracias a su ventana de 1M, evitando técnicas de chunking y recuperación externa.
- Revisión de contratos y documentos legales: con contexto de 1M tokens es posible cargar expedientes completos y formular preguntas que requieran correlacionar cláusulas dispersas a lo largo de cientos de páginas.
- Conversaciones de atención al cliente de muy largo recorrido: la ventana extendida permite mantener historiales multi-turno sin truncamiento, aunque el comportamiento en contexto corto puede diferir del original.
- Resumen de repositorios y auditoría de código: al conservar el vocabulario y la plantilla de chat, puede procesar archivos concatenados de gran tamaño para generar resúmenes o detectar inconsistencias entre módulos.
- Procesamiento de transcripciones o corpus textuales masivos: útil en pipelines de investigación que requieran análisis global sobre colecciones de documentos que superen los 131.072 tokens nativos.
- Recuperación de agujas en pajar (needle-in-a-haystack) en producción: validado hasta 196.608 tokens, adecuado para sistemas de preguntas y respuestas sobre archivos largos donde la información relevante está dispersa.
- Prototipado de agentes de lectura de documentos: como modelo text-only ligero (7,46B) puede desplegarse en GPUs de consumo con cuantización para tareas de lectura y extracción sobre contextos extensos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta validación de conversión (diferencias de logits cero con frecuencias nativas y extendidas en un prompt de 17 tokens) y sondas de recuperación greedy a 4.096 y 196.608 tokens, sin métricas estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15 GB solo para pesos (7,46B × 2 bytes), más memoria KV cache que crece linealmente con el contexto; a 1M tokens la caché KV puede exceder con creces la capacidad de GPUs individuales.
- El autor validó la sonda de 196.608 tokens en FP16 con KV cache y chunks de prefill de 256 tokens sobre ocho RTX 2080 Ti (11 GB cada una), lo que indica que el contexto largo requiere sharding o múltiples GPUs.
- GPU recomendadas: A100 80GB, H100 80GB para contexto largo en una sola unidad; RTX 4090 (24 GB) para contexto moderado en BF16 o FP16.
- Cabe en GPU de consumo (RTX 3090/4090, 24 GB) para inferencia en BF16 con contextos cortos o medios; para contextos de cientos de miles de tokens se necesita cuantización o paralelismo multi-GPU.
- Opciones de despliegue: Transformers (`AutoModelForCausalLM` y `AutoTokenizer`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y el repo no publica GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Defetya/gemma-4-E4B-it-text-1m | 7,46B | 1.048.576 (declarado) | Apache 2.0 | safetensors BF16 | Conversión text-only sin entrenamiento de contexto largo |
| google/gemma-4-E4B-it (base) | no disponible en la informacion | 131.072 (nativo) | no disponible en la informacion | no disponible en la informacion | Modelo multimodal original con visión y audio |
| Alternativas de contexto largo de la misma gama | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- La extensión de contexto a 1M no incluye entrenamiento de adaptación: el autor advierte que el comportamiento en contexto corto puede cambiar, con variaciones de logits de hasta 6,0390625 al pasar de frecuencias nativas a extendidas.
- La validación de recuperación solo llega a 196.608 tokens reales, muy por debajo del límite declarado de 1.048.576; el rendimiento más allá de esa longitud no está verificado.
- Las sondas de recuperación usaron un único prompt sintético con relleno repetido, por lo que no garantizan robustez en documentos reales diversos.
- Al eliminar visión y audio, el modelo no puede procesar imágenes ni audio aunque el base sí lo hiciera.
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni limitaciones idiomáticas; se heredan los del modelo base Gemma 4 E4B IT, no detallados aquí.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es de Google y el autor indica que el derivado se distribuye bajo Apache 2.0; conviene revisar los términos del modelo original por si hubiera condiciones adicionales.
- El repo incluye tensores inactivos de la cola compartida K/V en un archivo separado; el modelo ejecutable depende de que la implementación de Transformers obtenga K/V de capas anteriores, lo que puede requerir versiones específicas (validado con 5.26.0.dev0).
- El contexto de 1M exige memoria KV cache muy elevada, lo que limita el despliegue en una sola GPU de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/Defetya/gemma-4-E4B-it-text-1m
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Revisión fuente de Google: https://huggingface.co/google/gemma-4-E4B-it/tree/4ecc2ba63bcac23ba4a767fc87025b1450f84c9c
- Manifiesto de conversión: https://huggingface.co/Defetya/gemma-4-E4B-it-text-1m/blob/main/conversion_manifest.json
- Licencia: https://huggingface.co/Defetya/gemma-4-E4B-it-text-1m/blob/main/LICENSE
