# capalmer1013/Qwen4-35B-A3B-oQ3e-mtp

## Resumen

Qwen4-35B-A3B-oQ3e-mtp es una compilación cuantizada en formato MLX del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario capalmer1013. Se trata de una versión de precisión mixta (predominantemente 3 bits) generada con el cuantizador oQe de oMLX, pensada para ejecutarse en un Mac con 24 GB de memoria unificada. El modelo conserva la cabeza de predicción multi-token (MTP) del original y elimina el codificador de visión, quedando como un modelo solo de texto.

La relevancia de esta ficha radica en que ilustra una práctica creciente: cuantizaciones comunitarias de modelos MoE grandes para hardware de consumo Apple Silicon. El modelo base Qwen4-35B-A3B es un MoE de aproximadamente 35B parámetros en el lenguaje (más una tabla de búsqueda n-gram de 20,5B parámetros y la cabeza MTP), y esta versión reduce el peso en disco a 30,0 GB (27,9 GiB) con un uso de memoria de unos 17-18 GiB cargado y 19,8 GiB en pico, siempre que la tabla n-gram se mantenga en SSD mediante la opción de offload de oMLX.

La licencia es Apache 2.0, heredada del modelo base, y el formato de pesos es safetensors para MLX. No hay información publicada sobre idiomas soportados ni sobre benchmarks en la documentación disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mezcla de Expertos) con cabeza MTP; cuantización MLX de precisión mixta |
| Parametros totales | 56,8B almacenados en BF16 en el modelo base (20,5B tabla n-gram, ~35B lenguaje, resto MTP y visión). En esta build el codificador de visión está eliminado |
| Parametros activos | No disponible (el sufijo A3B sugiere ~3B activos, pero no se confirma en la información) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 3 bits por defecto (group size 64) con anchos de bits mayores en tensores sensibles; cuantización oQe de oMLX |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con predicción multi-token (MTP) y una tabla de búsqueda n-gram de 20,5B parámetros que se consulta en cada token. Esta build cuantizada emplea el método oQe de oMLX, que recopila una matriz de importancia a partir de texto de calibración, asigna un ancho de bits por tensor y ajusta el redondeo capa por capa para reducir el error de salida. La calibración se realizó con 1.024 muestras de 512 tokens extraídas de conversación (ultrachat_200k), código (CodeFeedback-Filtered-Instruction), tool calling, respuestas con razonamiento del propio modelo y sesiones de agente en OpenCode. De las 31.488 proyecciones de expertos, 9 (tres expertos) no recibieron tokens de calibración. La matriz de importancia se aplicó a 744 tensores; tres no la recibieron (la cabeza de salida y dos pesos de mezclador de hiperconexión).

No se dispone de información sobre el número total de tokens de entrenamiento del modelo base, la composición completa de su dataset ni si se aplicó RLHF o DPO. La cuantización mantiene la cabeza MTP y elimina el codificador de visión, por lo que el resultado es un modelo solo de texto. El tamaño en disco es de 30,0 GB (27,9 GiB) y el uso de memoria es de aproximadamente 17-18 GiB cargado y 19,8 GiB en pico, con la tabla n-gram en SSD.

## Capacidades

- Generación de texto en modo solo texto (sin visión, el codificador está eliminado).
- Razonamiento con modo de pensamiento configurable (reasoning effort alto por defecto; se recomienda bajo).
- Generación de código y tareas de programación, con calibración específica en código.
- Soporte de tool calling y function calling, con calibración en muestras de tool calling.
- Uso en agentes y razonamiento multi-paso, validado en sesiones de agente en OpenCode.
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Predicción multi-token (MTP) conservada del modelo base.
- Tabla n-gram de 20,5B parámetros consultada en cada token (con offload a SSD en oMLX).

## Casos de uso

- Asistente de programación en local en un Mac de 24 GB: el modelo se integra en OpenCode o cualquier app compatible con la API OpenAI en `http://localhost:8000/v1`, con reasoning effort bajo para evitar pasos de pensamiento superiores a 6.000 tokens, y con la capacidad de entrada/salida limitada a texto para evitar rechazos de peticiones con imágenes.
- Agentes de código multi-paso: las sesiones de agente en OpenCode con 32 tareas pequeñas de programación demuestran que el modelo puede encadenar tool calls y editar archivos, siempre que se configure `capabilities: { input: ["text"], output: ["text"] }` para que la app no adjunte imágenes.
- Atención al cliente o chat multi-turno en local: la calibración en ultrachat_200k y el soporte de tool calling permiten gestionar conversaciones con llamadas a funciones, aunque la longitud de contexto no está documentada.
- Generación de código en pipelines de CI/CD: el soporte de tool calling y la calibración en CodeFeedback-Filtered-Instruction lo hacen adecuado para tareas de generación y revisión de código, con la limitación de que solo funciona en MLX/oMLX.
- Evaluación de cuantizaciones en investigación: esta build sirve como referencia para estudiar el impacto de la cuantización 3 bits con precisión mixta en un MoE de ~35B, comparando con la versión 4-bit que no cabe en 24 GB (22,6-22,9 GiB cargado, 24,6 GiB en pico).
- Despliegue en Apple Silicon con memoria limitada: con SSD N-gram Offload y el guard de memoria en balanceado, el modelo cabe en 24 GB dejando unos 4 GB para el resto de aplicaciones, lo que permite ejecutar un MoE grande en un portátil o Mac mini.
- Razonamiento con esfuerzo bajo: para preguntas que no requieren cadenas de pensamiento largas, el modo low reduce el pensamiento mediano de ~3.100 a ~1.200 caracteres en una prueba de seis preguntas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: ~17-18 GiB cargado y 19,8 GiB en pico, con la tabla n-gram de 20,5B parámetros en SSD mediante SSD N-gram Offload. Sin offload no cabe en 24 GB.
- GPU recomendadas: Apple Silicon con 24 GB de memoria unificada (objetivo declarado). Las mediciones se tomaron en un Mac Studio de 128 GB con oMLX limitado a un techo de 21 GB para simular un Mac de 24 GB; no se probó en un Mac real de 24 GB.
- Cabe en GPU de consumo: sí, en Mac con 24 GB de memoria unificada; no se documenta soporte para GPU NVIDIA (la build es MLX, no vLLM ni llama.cpp).
- Opciones de despliegue: oMLX 0.8.5 o superior (probado con una copia de desarrollo 36 commits por delante de 0.8.5). Otros runners MLX no se probaron. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se recomienda mantener el modelo en el SSD interno porque la tabla n-gram se lee en cada token, y cerrar otras aplicaciones pesadas porque el pico deja unos 4 GB libres.
- Configuración obligatoria: activar Trust Remote Code (el tokenizer es código Python incluido en el repo) y SSD N-gram Offload; dejar el guard de memoria en balanceado; configurar reasoning effort en low.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ3e-mtp (esta build) | 56,8B almacenados en el base (20,5B n-gram, ~35B lenguaje), 3 bits | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face, solo MLX/oMLX |
| Qwen/Qwen4-35B-A3B (BF16) | 56,8B almacenados (20,5B n-gram, ~35B lenguaje, MTP y visión) | No disponible | No disponible en la información | Apache 2.0 | Hugging Face, formato BF16 |
| Build 4-bit oQe del mismo modelo (no publicada) | Mismo base, 4 bits | No disponible | No disponible; 22,6-22,9 GiB cargado y 24,6 GiB en pico, no cabe en 24 GB | Apache 2.0 | No publicada |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Solo texto: el codificador de visión está eliminado y oMLX rechaza cualquier petición que incluya una imagen; si una app adjunta imágenes (por ejemplo, tras abrir un PNG), todas las peticiones posteriores de esa conversación son rechazadas. Es necesario declarar `capabilities: { input: ["text"], output: ["text"] }` en la app.
- Reasoning effort alto por defecto: en pruebas de agente de código, aproximadamente un tercio de las ejecuciones tuvo un paso con más de 6.000 tokens de pensamiento; con esfuerzo bajo, ninguno. Se recomienda configurar low.
- No probado en un Mac real de 24 GB: todas las mediciones se hicieron en un Mac Studio de 128 GB con oMLX limitado a 21 GB; el comportamiento real en 24 GB no está verificado.
- Dependencia de oMLX: solo se probó en oMLX (copia de desarrollo 36 commits por delante de 0.8.5); otros runners MLX no se probaron y no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Requiere Trust Remote Code: el tokenizer es código Python incluido en el repo, lo que implica ejecutar código remoto.
- Requiere SSD N-gram Offload: sin esta opción el modelo no cabe en 24 GB; además, la tabla n-gram se lee del SSD en cada token, por lo que debe mantenerse en el SSD interno y cerrar aplicaciones pesadas (el pico deja ~4 GB libres).
- Calibración incompleta en algunos tensores: 9 de 31.488 proyecciones de expertos (tres expertos) no recibieron tokens de calibración, y tres tensores (cabeza de salida y dos mezcladores de hiperconexión) no recibieron matriz de importancia.
- Idiomas y contexto no documentados: no se especifican idiomas soportados ni longitud de contexto, lo que limita la evaluación para producción multilingüe o de contexto largo.
- Riesgo de alucinación y sesgos: no hay información publicada específica; al ser una cuantización de 3 bits, puede haber degradación adicional respecto al modelo BF16, aunque no se aportan métricas.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el modelo base y los datasets de calibración (ultrachat_200k, CodeFeedback-Filtered-Instruction) tienen sus propias condiciones que conviene revisar.

## Enlaces

- Hugging Face: https://huggingface.co/capalmer1013/Qwen4-35B-A3B-oQ3e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- oMLX: https://github.com/jundot/omlx
- Dataset de chat: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset de código: https://huggingface.co/datasets/m-a-p/CodeFeedback-Filtered-Instruction
- OpenCode: https://opencode.ai
