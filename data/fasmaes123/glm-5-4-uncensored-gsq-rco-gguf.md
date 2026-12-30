# Fasmaes123/GLM-5.4-Uncensored-GSQ-RCO-GGUF

## Resumen
GLM-5.4-Uncensored-GSQ-RCO-GGUF es una cuantización experimental en formato GGUF del modelo GLM-5.4 de Z.ai, publicada por AtomicChat (y redistribuida bajo el usuario Fasmaes123). Se trata de un modelo de arquitectura MoE (mixture of experts) con 743.377.032.194 parámetros totales, orientado a generación de texto y conversación, al que se le ha aplicado una edición de rechazo ("refusal edit") directamente en los pesos para eliminar respuestas negativas, de modo que no requiere LoRA adicional.

La relevancia de esta ficha radica en que combina dos aspectos poco habituales: por un lado, una variante "uncensored" de un modelo frontier de gran escala; por otro, una cuantización de extrema agresividad (IQ1_M e IQ2_XXS) que reduce un modelo de más de 700.000 millones de parámetros a ficheros de 185 GB y 211,42 GB respectivamente. El modelo base, GLM-5.4-BF16, emplea un mecanismo denominado "GLM Loop": de los 78 bloques de pesos, 28 se ejecutan dos veces con entradas separadas de KV cache.

El repo ocupa 396,4 GB, requiere soporte específico de llama.cpp (PR #35707) y está pensado para despliegues en clusters con GPUs de 40 GB o superiores. La licencia es "glm-5.4" (etiquetada como "other"), lo que condiciona el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con mecanismo GLM Loop: 28 de 78 bloques ejecutados dos veces con KV cache separada |
| Parámetros totales | 743.377.032.194 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (los ejemplos de llama-server usan `-c 4096`; el autor menciona contextos largos sin cifra) |
| Tipos de cuantización | IQ1_M (185,00 GB, 5 ficheros) e IQ2_XXS (211,42 GB, 6 ficheros) |
| Idiomas soportados | no disponible |
| Licencia | glm-5.4 (etiquetada como "other"; enlace a la licencia del modelo base) |
| Formato de pesos | GGUF (multiparte; SHA-256 verificable) |

## Arquitectura y entrenamiento
El modelo base es zai-org/GLM-5.4-BF16, un transformer MoE de gran escala. La innovación arquitectónica destacada en la documentación es el "GLM Loop": de los 78 bloques de pesos, 28 se ejecutan dos veces con entradas de KV cache separadas, lo que implica un cómputo efectivo superior al que sugeriría el número de parámetros. No se proporciona información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La variante publicada por AtomicChat es una cuantización experimental solo de texto con cuantización GSQ-RCO e imatrix. La edición de rechazo está incorporada en los pesos, de modo que no hace falta cargar ningún LoRA. Los adaptadores de cribado y los ficheros de experimento se distribuyen por separado en el repositorio AtomicChat/GLM-5.4-Ablit. Existen dos compilaciones: IQ1_M (elimina más rechazos) e IQ2_XXS (elimina menos rechazos según la evaluación del autor).

## Capacidades
- Generación de texto conversacional en modo chat (etiqueta "conversational").
- Razonamiento y generación de texto de propósito general, heredados del modelo base GLM-5.4.
- Comportamiento "uncensored": los pesos incorporan una edición que reduce las respuestas de rechazo.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Arquitectura MoE con ejecución de bloques repetidos (GLM Loop).
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling y function calling: no disponible como afirmación explícita; el autor menciona "tool calls" como caso de uso en las notas de ejecución.
- Capacidades de visión o audio: no disponibles; la cuantización es explícitamente solo de texto.

## Casos de uso
- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de una edición de rechazo en los pesos comparando IQ1_M frente a IQ2_XXS y frente a la versión sin editar de GLM-5.4.
- Evaluación de cuantizaciones extremas: sirve para medir la degradación de calidad de un modelo de 743.000 millones de parámetros al comprimirlo a bits IQ1/IQ2, con los ficheros SHA-256 disponibles para reproducibilidad.
- Despliegue de chat conversacional en clúster: los ejemplos de llama-server (`-ngl 999 -c 4096 -np 1 --jinja`) permiten levantar un endpoint compatible con la API de chat para conversaciones de contexto moderado.
- Fine-tuning o prompting sobre dominios con filtros de contenido estrictos: al no contener LoRA adicional y llevar la edición en los pesos, simplifica el pipeline de carga frente a enfoques con adaptadores.
- Banco de pruebas de infraestructura: el caso GLM Loop (28 bloques repetidos) convierte la lectura de 5 o 6 shards GGUF en una prueba realista de pipeline-parallel y offload en GPUs de 40 GB.
- Integración en aplicaciones de escritorio con GPU limitada: el plan con 12 GB de VRAM más 32 o 64 GB de RAM y offload por NVMe en Atomic Chat apunta a equipos de estación de trabajo, aunque no está disponible la latencia medida.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

El autor sí publica observaciones de estabilidad: en ocho A100 de 40 GB, llama-server a veces cambia la asignación de GPUs al recargar cuando el buffer de cómputo CUDA no cabe en el intento de pipeline-parallel. En 15 prompts de validación, las recargas repetidas de IQ2_XXS con la misma colocación dieron distribuciones idénticas del primer token; algunas recargas variaron ligeramente (una recarga de shard de la build editada cambió el top token en 4 de 15 prompts, KL top-50 media 0,156; la build sin editar, en 1 de 15, media 0,056).

## Requisitos de hardware
- VRAM estimada: IQ1_M ocupa 185,00 GB en 5 ficheros; IQ2_XXS, 211,42 GB en 6 ficheros. El tamaño de descarga excluye KV cache y buffers de runtime.
- Configuración validada por el autor: ocho GPUs A100 de 40 GB (320 GB totales de VRAM) con llama-server.
- Despliegue alternativo propuesto: GPU de 12 GB con 32 o 64 GB de RAM y offload a NVMe mediante Atomic Chat (cifras de latencia no disponibles).
- GPUs consumer: no cabe en una RTX 4090 (24 GB) sin offload masivo; no disponible si funciona en dicho escenario.
- Software: llama.cpp con soporte GLM Loop (PR #35707); el autor probó los commits 2f8813f (tests en GPU) y 24cc58d (verificación de logits en CPU con ocho entradas cortas, IQ1_M).
- Carga recomendada: cargar solo el fichero `00001-of-00005` o `00001-of-00006` y mantener el resto en el mismo directorio.
- Throughput y latencia: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización disponible | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| GLM-5.4-Uncensored-GSQ-RCO-GGUF (este) | 743.377.032.194 (MoE) | no disponible | IQ1_M, IQ2_XXS | glm-5.4 ("other") | no disponible |
| zai-org/GLM-5.4-BF16 (base) | no disponible en el documento | no disponible | BF16 | glm-5.4 | no disponible |
| AtomicChat/GLM-5.4-GSQ-RCO-GGUF (sin edición) | mismo base | no disponible | GSQ-RCO GGUF | glm-5.4 | no disponible |
| AtomicChat/GLM-5.3-GGUF | no disponible | no disponible | GGUF | no disponible | no disponible |

## Limitaciones y advertencias
- Licencia "glm-5.4" (other): conviene revisar el texto enlazado antes de cualquier uso comercial o redistribución.
- Cuantización a IQ1/IQ2: la compresión a 1 y 2 bits por peso sobre el base BF16 introduce degradación de calidad en la generación real.
- El modelo es una edición "uncensored": el autor reconoce que las builds eliminan rechazos, lo que aumenta el riesgo de contenido dañino, sesgo y alucinaciones no filtradas en producción.
- Sin datos de idiomas soportados, sesgos conocidos ni composición del dataset: el comportamiento multilingüe y de dominio es imprevisible sin evaluación propia.
- Soporte de runtime incompleto: requiere llama.cpp con PR #35707 o un fork de AtomicBot; las rutas estándar de vLLM, TGI o Ollama no aparecen documentadas.
- Reproducibilidad parcial: el autor documenta variaciones de logits entre recargas; conviene comparar checksums (SHA-256 incluido) y usar un directorio separado para cada build.
- Contexto: los comandos de ejemplo fijan `-c 4096`; no hay confirmación de que contextos largos, tool calls y offload funcionen sin problemas en producción.
- Repo sin descargas ni likes en el momento de la publicación; redistribución bajo el usuario Fasmaes123 de una build de AtomicChat, sin garantías de mantenimiento.

## Enlaces
- Hugging Face: https://huggingface.co/Fasmaes123/GLM-5.4-Uncensored-GSQ-RCO-GGUF
- Repositorio original de la build: https://huggingface.co/AtomicChat/GLM-5.4-Uncensored-GSQ-RCO-GGUF/tree/main
- Ficheros de integrity SHA-256: https://huggingface.co/AtomicChat/GLM-5.4-Uncensored-GSQ-RCO-GGUF/blob/main/SHA256SUMS
- Adaptadores y experimentos: https://huggingface.co/AtomicChat/GLM-5.4-Ablit
- Modelo base: https://huggingface.co/zai-org/GLM-5.4-BF16
- Licencia del base: https://huggingface.co/zai-org/GLM-5.4-BF16/blob/cc29741e07738f2658a64edb0279031cff54cac4/LICENSE
- Build sin editar: https://huggingface.co/AtomicChat/GLM-5.4-GSQ-RCO-GGUF
- GLM-5.3 GGUFs: https://huggingface.co/AtomicChat/GLM-5.3-GGUF
- llama.cpp PR #35707: https://github.com/ggml-org/llama.cpp/pull/35707
- Commit de tests GPU: https://github.com/AtomicBot-ai/llama.cpp/commit/2f8813fff5d54c2c8fbf736daddb16d0b0650890
- Commit de verificación CPU: https://github.com/AtomicBot-ai/llama.cpp/commit/24cc58d7fc4d439bc5a736f8c1813ef7aefece57
- Atomic Chat: https://atomic.chat/
- Repositorio Atomic-Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X de Atomic Chat: https://x.com/atomic_chat_hq
- API sin censura mencionada por el autor: https://aimlapi.com/uncensored-ai
