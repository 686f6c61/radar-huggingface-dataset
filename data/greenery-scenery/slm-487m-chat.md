# greenery-scenery/slm-487m-chat

## Resumen

SLM 487M Chat es un modelo de lenguaje conversacional de 486.736.896 parámetros (aproximadamente 487 M) publicado por el usuario greenery-scenery en Hugging Face. Se trata de un checkpoint de ajuste fino supervisado (SFT) orientado a conversaciones con formato ChatML, entrenado en JAX y exportado a múltiples formatos de inferencia (GGUF, ONNX y pesos Llama). Su relevancia radica en que está diseñado específicamente para ejecutarse en el navegador mediante runtimes como wllama, con un contexto de 2047 tokens que incluye el prompt.

El modelo emplea una arquitectura tipo Llama con 32 capas, RoPE analítico corregido ("fixed analytical RoPE") y embeddings de entrada y salida separados. El autor indica que el checkpoint publicado es una instantánea de un entrenamiento que puede seguir en curso, y advierte explícitamente de que la paridad de compresión entre formatos no equivale a una evaluación de calidad conversacional.

Al ser un modelo de menos de 500 M de parámetros, su interés principal es la inferencia local y en cliente (navegador o CPU), no la competición en benchmarks de razonamiento o código. La información disponible sobre licencia, idiomas y datos de entrenamiento es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama, 32 capas, RoPE analítico corregido, embeddings de entrada y salida separados |
| Parametros totales | 486.736.896 (~487 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2047 tokens, incluyendo el prompt |
| Tipos de cuantizacion | GGUF: F16, Q8_0, Q4_0; ONNX: Q4 Compact (bloques de 128), Q4 Balanced (bloques de 32), Q8 (WASM CPU), FP16 (pesos en float16, activaciones y cachés en float32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el autor indica que la conversion no otorga nueva licencia y siguen aplicando los terminos del modelo original y de los datos de entrenamiento) |
| Formato de pesos | safetensors, GGUF, ONNX |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de tipo Llama con 32 capas, RoPE analítico corregido y matrices de embedding de entrada y salida separadas (no atadas). El contexto de entrenamiento es de 2047 tokens, incluyendo el prompt, lo que limita las conversaciones a ventanas cortas.

El checkpoint publicado corresponde a una instantánea del run de W&B `greenery-nus/jax-chatbot/chat-sft-0-1-from1104:latest-chat` en su actualización 1, entrenado en JAX. Se trata de un ajuste fino supervisado sobre datos conversacionales; los datos de chat provienen del dataset `greenery-scenery/chat-mix-0.1`. No se dispone de información sobre el número total de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El autor señala que el entrenamiento puede seguir en curso y remite a `provenance.json` y `validation.json` para la identidad de la fuente y las comprobaciones numéricas.

## Capacidades

- Generación de texto en formato conversacional ChatML.
- Conversaciones multi-turno dentro de una ventana de 2047 tokens.
- Inferencia en navegador mediante wllama (GGUF) u ONNX Runtime Web.
- Inferencia en local con llama.cpp mediante GGUF.
- Ejecución en CPU mediante ONNX Q8 con WASM.
- No se documentan capacidades de razonamiento avanzado, código, matemáticas, visión, audio, tool calling, function calling ni uso de agentes.
- No se documentan capacidades multilingües ni idiomas soportados.
- No se documenta modo de pensamiento ni etiquetas think.

## Casos de uso

- Chatbot embebido en navegador: el modelo puede integrarse en una web mediante wllama con GGUF Q4_0 u ONNX Runtime Web, gestionando conversaciones ChatML de hasta 2047 tokens sin enviar datos a un servidor, gracias a su tamaño de 487 M parámetros y a la caché del navegador que evita descargas repetidas.
- Asistente conversacional offline en CPU: usando ONNX Q8 con WASM CPU o GGUF Q4_0 en llama.cpp, puede desplegarse en equipos sin GPU para tareas de respuesta simple y generación de texto conversacional.
- Prototipado de interfaces de chat en cliente: adecuado para desarrolladores que quieran probar flujos de conversación ChatML en el navegador con un modelo pequeño antes de migrar a modelos mayores.
- Filtrado o etiquetado ligero de texto conversacional: con contexto de 2047 tokens puede clasificar o resumir mensajes cortos en pipelines de bajo coste, siempre que se acepte la calidad limitada de un modelo de 487 M.
- Educación y experimentación: útil para estudiar el impacto de la cuantización (F16 frente a Q8_0 y Q4_0) y de los formatos de exportación (GGUF frente a ONNX) en un modelo pequeño.
- Inferencia en dispositivos con recursos muy limitados: el formato Q4_0 y el tamaño del modelo permiten ejecutarlo en entornos con poca memoria, aunque el autor advierte de que la cuantización puede degradar la calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que la paridad de compresión entre formatos no constituye una evaluación de calidad del chatbot y remite a `validation.json` para comprobaciones numéricas, no para métricas de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia por tamaño de pesos, un modelo de 487 M parámetros ocupa aproximadamente 1 GB en FP16, unos 500 MB en Q8 y unos 250 MB en Q4, sin contar cachés de atención ni overhead del runtime.
- GPU recomendadas: no disponible. El modelo está orientado a ejecución en navegador y CPU; no se documentan GPU concretas.
- Cabe en GPU de consumo: sí, por tamaño, cualquier GPU con al menos 1-2 GB de VRAM podría alojarlo en FP16, aunque no hay datos oficiales de rendimiento.
- Opciones de despliegue: wllama con GGUF Q4_0 (valor por defecto de la UI), llama.cpp con GGUF (F16, Q8_0, Q4_0), ONNX Runtime Web con Q4 Compact, Q4 Balanced, Q8 (WASM CPU) y FP16.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia cualitativa, se trata de un modelo de menos de 500 M parámetros orientado a inferencia en navegador, categoría en la que compiten otros modelos pequeños exportados a GGUF y ONNX, pero no se aportan datos verificables para comparar parámetros, contexto, rendimiento ni licencia.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SLM 487M Chat | 486.736.896 | 2047 tokens | no disponible | GGUF, ONNX, safetensors |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documenta análisis de sesgos.
- Riesgo de alucinación: no se documenta, pero es esperable en un modelo de 487 M parámetros sin evaluación publicada.
- Limitaciones de contexto: ventana de 2047 tokens incluyendo el prompt, insuficiente para conversaciones largas o documentos extensos.
- Limitaciones de idioma: no se especifican idiomas soportados.
- Restricciones de licencia: la licencia no está disponible; el autor advierte de que la conversión no otorga nueva licencia y siguen aplicando los términos del modelo original y de los datos de entrenamiento (`greenery-scenery/chat-mix-0.1`). No se puede confirmar el uso comercial.
- El checkpoint es una instantánea de un entrenamiento que puede seguir en curso; la calidad puede cambiar en futuras actualizaciones.
- La cuantización Q4_0 es un formato de 4 bits simple, no Q4_K_M, y puede degradar la calidad en un modelo pequeño.
- La paridad de compresión entre formatos no equivale a calidad conversacional; no hay evaluación de calidad publicada.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/greenery-scenery/slm-487m-chat
- Dataset de datos de chat: https://huggingface.co/datasets/greenery-scenery/chat-mix-0.1
- Archivos de procedencia y validación mencionados en la model card: `provenance.json`, `validation.json` y `browser-manifest.json` (en el repositorio del modelo)
