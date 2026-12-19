# enusha/Babula-Somnium

## Resumen

Babula Somnium es un modelo de lenguaje causal decoder-only de arquitectura estilo LLaMA, desarrollado por el usuario enusha y publicado en Hugging Face. Con apenas 15.979.776 parámetros (aproximadamente 16M), se trata de un modelo intencionadamente diminuto, preentrenado desde inicialización aleatoria sobre unos 500 millones de tokens. Su propósito es la experimentación, el despliegue en dispositivos de borde y la inferencia en CPU, no la generación de calidad de producción.

El modelo emplea una arquitectura transformer estándar con 6 capas, dimensión oculta de 384, 6 cabezas de atención (6 cabezas KV, dimensión de cabeza 64), activación SwiGLU, normalización RMSNorm y codificación posicional RoPE con theta 10000. El vocabulario es de 8193 tokens y la longitud de contexto está limitada a 256 tokens. Incluye un formato de chat basado en etiquetas y una plantilla Jinja embebida también en los ficheros GGUF.

Su relevancia actual es limitada pero concreta: sirve como banco de pruebas para pipelines de inferencia ligera (llama.cpp, Ollama), para estudiar el comportamiento de modelos muy pequeños y para validar formatos de chat y cuantizaciones en entornos con recursos mínimos. No está pensado para tareas que requieran precisión factual o razonamiento complejo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 15.979.776 (~16M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M (GGUF) |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors, GGUF |
| Capas | 6 |
| Tamano oculto | 384 |
| Tamano intermedio | 1344 |
| Cabezas de atencion / KV | 6 / 6 (dimension de cabeza 64) |
| Activacion | SwiGLU (MLP con compuerta SiLU) |
| Normalizacion | RMSNorm (eps=1e-5) |
| Codificacion posicional | RoPE (theta=10000) |
| Vocabulario | 8193 |
| Embeddings | entrada/salida compartidos (tied) |
| Dtype | float32 |
| Tamano del repositorio | 0.1 GB |

## Arquitectura y entrenamiento

Babula Somnium es un transformer decoder-only de estilo LLaMA con 6 capas, dimensión oculta 384 y MLP intermedio de 1344 con activación SwiGLU. Usa RMSNorm con epsilon 1e-5, RoPE con theta 10000 para la codificación posicional y embeddings de entrada y salida compartidos. La atención tiene 6 cabezas de consulta y 6 cabezas KV, con dimensión de cabeza 64, lo que implica atención multi-cabeza estándar sin compartición de KV. El vocabulario es de 8193 tokens.

El entrenamiento parte de inicialización aleatoria y procesa aproximadamente 500.000.000 de tokens, finalizando en el paso 30.518. La pérdida de validación reportada es 2.4435, lo que corresponde a una perplejidad aproximada de 11.5. Los metadatos de entrenamiento están incluidos en el fichero `training_metadata.json` del repositorio. No se documenta el uso de RLHF, DPO ni ningún otro ajuste por preferencias, ni se detalla la composición del dataset más allá de que el foco es el inglés. Tampoco se mencionan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto autoregresiva en inglés con una ventana de contexto de 256 tokens.
- Formato de chat basado en etiquetas: `[BOS][SYSTEM]...[END][USER]...[END][ASSISTANT]...[END]`, con plantilla `chat_template.jinja` incluida y embebida en los GGUF.
- Conversación multi-turno muy corta, limitada por la ventana de 256 tokens.
- Inferencia en CPU y dispositivos de borde gracias a su tamaño reducido (13-32 MB según cuantización).
- Compatibilidad con llama.cpp y Ollama mediante ficheros GGUF.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües: no disponibles; el entrenamiento se centra en inglés.

## Casos de uso

- Experimentación educativa con transformers: el modelo permite cargar y ejecutar un LlamaForCausalLM completo en pocos segundos, ideal para enseñar cómo funciona la generación autoregresiva y el formato de chat con etiquetas.
- Pruebas de pipelines de cuantización: los ficheros F16, Q8_0 y Q4_K_M permiten validar el flujo de conversión y comparar tamaño frente a calidad en un modelo de 16M parámetros.
- Inferencia en dispositivos de borde o CPU sin GPU: con 13-17 MB en Q4_K_M o Q8_0, cabe en microcontroladores con suficiente RAM y en Raspberry Pi, útil para demos de generación de texto offline.
- Validación de plantillas de chat y tokenizadores: su `chat_template.jinja` y su vocabulario de 8193 tokens sirven para probar integraciones de chat en frameworks antes de escalar a modelos mayores.
- Integración con Ollama y llama.cpp como caso de prueba: permite verificar Modelfiles, comandos `llama-cli` y flujos de creación de modelos locales con un artefacto mínimo.
- Generación de texto muy breve y controlada (hasta 256 tokens) en prototipos de autocompletado o respuestas cortas donde la precisión factual no es crítica.
- Benchmark de latencia y throughput en hardware modesto: al ser tan pequeño, sirve para medir el coste base de un pipeline de inferencia sin que el modelo sea el cuello de botella.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de rendimiento reportado es la pérdida de validación de 2.4435 (perplejidad aproximada de 11.5) tras 500 millones de tokens de entrenamiento y 30.518 pasos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en cualquier cuantización; en float32 los pesos ocupan aproximadamente 64 MB (16M parámetros x 4 bytes), y en Q4_K_M alrededor de 13 MB.
- GPU recomendadas: no se requieren GPU; cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) ejecuta el modelo con holgura. También funciona en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer actual e incluso en iGPU y dispositivos de borde.
- Opciones de despliegue: transformers (safetensors), llama.cpp (GGUF), Ollama (Modelfile), y text-generation-inference según los tags del repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el tamaño (16M parámetros) y la ventana de 256 tokens, se espera una latencia muy baja en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni comparativas oficiales. A continuación se comparan características estructurales con alternativas de tamaño similar, usando solo datos conocidos de cada modelo:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Babula Somnium | ~16M | 256 | en | no disponible | safetensors, GGUF |
| SmolLM2-135M | 135M | 8192 | en (principalmente) | Apache 2.0 | safetensors, GGUF |
| Qwen2.5-0.5B | 0.5B | 32768 | multilingüe | Apache 2.0 | safetensors, GGUF |
| TinyLlama-1.1B | 1.1B | 2048 | en | Apache 2.0 | safetensors, GGUF |

Babula Somnium es entre uno y dos órdenes de magnitud menor que estas alternativas, con una ventana de contexto mucho más corta (256 frente a 2048-32768) y sin licencia declarada, lo que impide confirmar su uso comercial. Las alternativas citadas tienen licencias permisivas y contextos mayores, por lo que son preferibles para cualquier uso real; Babula Somnium queda restringido a experimentación y pruebas de infraestructura.

## Limitaciones y advertencias

- Modelo muy pequeño: se espera baja precisión factual, razonamiento débil y seguimiento de instrucciones limitado, tal como advierte la propia model card.
- Contexto limitado a 256 tokens, insuficiente para conversaciones largas o documentos.
- Entrenamiento centrado en inglés; no hay soporte multilingüe documentado.
- Sin ajuste de seguridad: las salidas pueden ser poco fiables o inapropiadas.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de cualquier despliegue.
- Riesgo de alucinación elevado por el tamaño reducido y la cantidad limitada de tokens de entrenamiento (500M).
- El formato de chat depende de etiquetas específicas (`[BOS]`, `[SYSTEM]`, `[USER]`, `[ASSISTANT]`, `[END]`); un uso incorrecto degrada la calidad de las respuestas.
- No hay benchmarks publicados que permitan evaluar su rendimiento frente a alternativas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/enusha/Babula-Somnium
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
