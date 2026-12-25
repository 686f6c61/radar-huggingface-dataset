# AZERDSQ/G1-nano-instruct

## Resumen

G1-nano-instruct es un modelo de lenguaje causal de 60 millones de parámetros desarrollado por AZERDSQ, entrenado desde cero y posteriormente ajustado con supervisión para instrucciones. Su rasgo diferencial es que todo el proceso de preentrenamiento y ajuste se realizó en una única NVIDIA Jetson con 8 GB de memoria unificada, lo que demuestra que es viable construir un modelo conversacional funcional con hardware de borde. Es la versión instruction-tuned de G1-nano-base y añade formato de chat, soporte multiturno y un checkpoint listo para conversación.

La arquitectura es un transformer decoder-only de estilo Llama, con 14 capas, tamaño oculto de 576, atención GQA (9 cabezas de consulta y 1 de clave/valor, head_dim 64), codificación posicional RoPE con θ=10000, SwiGLU y RMSNorm. El vocabulario es de 16.388 tokens (16.384 de SentencePiece más 4 tokens de chat) y la ventana de contexto es de 2.048 tokens nativa. El repositorio ocupa 0,2 GB y los pesos se publican en safetensors bajo licencia Apache 2.0.

Su relevancia radica en el nicho: modelos de muy pequeño tamaño, entrenados desde cero, con extremo control de recursos y con implementación propia en transformers. Sirve como estudio de caso reproducible para quienes trabajan en inferencia en el borde o quieren entender el ciclo completo de entrenamiento de un LM de bajo presupuesto, y como alternativa ligera para prototipos de chat en entornos con memoria muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (causal LM) |
| Parametros totales | 60.033.600 (embeddings compartidos con la cabeza LM) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (nativa) |
| Tipos de cuantizacion | no disponible (el repositorio publica safetensors; el autor menciona despliegue en Ollama) |
| Idiomas soportados | inglés (el autor indica "English only") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, con código propio mediante `trust_remote_code`) |
| Capas | 14 |
| Tamano oculto | 576 |
| Atencion | GQA, 9 cabezas de consulta / 1 de clave-valor, head_dim 64 |
| Posicionamiento | RoPE, θ=10000 |
| FFN | SwiGLU, tamano intermedio 1664 |
| Normalizacion | RMSNorm |
| Vocabulario | 16.388 (16.384 SentencePiece + 4 tokens de chat) |

## Arquitectura y entrenamiento

El modelo sigue el esquema Llama de transformer decoder-only: 14 bloques con atención de múltiples consultas agrupadas (GQA) de 9 cabezas de query y 1 cabeza de key/value, dimensión de cabeza 64, RoPE con theta 10000, SwiGLU con dimensión intermedia de 1664, RMSNorm y pesos de embedding compartidos con la proyección de salida. El objetivo de preentrenamiento es predicción causal del siguiente token; después se aplica un ajuste supervisado (SFT) sobre datos públicos de conversación en inglés. No se menciona RLHF, DPO ni otra fase de alineamiento.

El preentrenamiento utilizó texto web y libros en inglés. La restricción computacional es el dato técnico más destacado: tanto el preentrenamiento como el SFT se ejecutaron íntegramente en una NVIDIA Jetson con 8 GB de memoria unificada, lo que condiciona el tamaño de lote, la longitud de secuencia y el número de tokens vistos. El autor no publica el número de tokens de entrenamiento, la composición del dataset (fuentes, mezcla, filtrado), la duración ni los hiperparámetros, por lo que esos apartados quedan como no disponibles. La implementación es propia (tag `custom-code`), lo que obliga a cargar el modelo con `trust_remote_code=True`; la tokenización usa SentencePiece con un vocabulario de 16.384 piezas más 4 tokens de chat.

## Capacidades

- Generación de texto en inglés con codificación causal y hasta 2.048 tokens de contexto nativo.
- Chat multiturno con plantilla integrada y tokens propios de usuario, asistente y fin de turno (`<|user|>`, `<|assistant|>`, `<|end|>`).
- Continuación de texto y respuesta a preguntas de cultura general a escala reducida.
- Capacidad de razonamiento y matemáticas limitada a causa del tamaño (60M parámetros).
- Sin soporte de visión, audio ni modalidades adicionales.
- Sin tool calling, function calling ni mecanismos de agentes.
- Sin modo de pensamiento extendido; no se documenta ninguna capacidad de cadena de razonamiento explícita.
- Generación de una sola secuencia: no admite inferencia por lotes con padding según la propia model card.
- Idiomas: solo inglés; no disponible soporte multilingüe.

## Casos de uso

- Prototipado de pipelines conversacionales en hardware muy limitado: el modelo cabe en 8 GB de memoria unificada y ofrece plantilla de chat incorporada, por lo que sirve para validar flujos multiturno en Jetson, Raspberry Pi con RAM suficiente o miniportátiles antes de invertir en modelos mayores.
- Docencia y estudio de entrenamiento de LMs: al publicarse los dos checkpoints (base e instruct) y describirse el proceso completo en una Jetson, es útil como material de laboratorio para entender preentrenamiento causal, tokenización SentencePiece y SFT sobre datos públicos en ingleses.
- Aplicaciones de inferencia en el borde con requisitos de privacidad: clasificación ligera de solicitudes, generación de resúmenes breves o respuestas de FAQ locales en inglés sin depender de APIs externas, siempre con revisión humana por el riesgo de alucinación.
- Generación de plantillas y texto corto en entornos de CI o scripts: con más de 30 descargas y soporte en Ollama, resulta viable para pruebas de humo de servicios de generación de texto y como modelo de referencia en tests de integración.
- Investigación sobre eficiencia y cuantización: el reducido tamaño de los pesos (0,2 GB en el repo) permite experimentar con cuantizaciones de bajos bits, medición de latencia por token y compresión en dispositivos sin acceso a GPU dedicada.
- Charland development en inglés con bajo consumo energético: assistentes de demostración o interfaces educativas para niños donde el presupuesto energético y térmico es crítico, aceptando que las respuestas factuales serán poco fiables.

## Benchmarks y rendimiento

Datos publicados por el autor, evaluación zero-shot sobre los conjuntos de test completos con `lm-evaluation-harness` 0.4.11 y métrica `acc`:

| Tarea | G1-nano-instruct | G1-nano-base |
|---|---:|---:|
| LAMBADA (OpenAI) | 23,09 % | 22,90 % |
| PIQA | 60,34 % | 59,25 % |
| WinoGrande | 52,57 % | 51,54 % |
| ARC-Easy | 42,13 % | 42,26 % |
| ARC-Challenge | 20,48 % | 18,34 % |
| HellaSwag | no evaluado en instruct | 27,03 % |
| SciQ | 63,80 % | 63,90 % |
| Media | 43,74 % (media de 6 tareas) | 40,75 % |

El autor aclara que HellaSwag no se evaluó para el checkpoint instruct, de modo que la media mostrada es sobre 6 tareas y no es directamente comparable con la del modelo base. No se han publicado resultados adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Inferencia en precisión nativa (fp16/bf16): los 60M parámetros ocupan aproximadamente 0,12 GB en sus pesos, más la activación y el KV cache para 2.048 tokens; cabe holgadamente en cualquier GPU consumer con 2 GB o más de VRAM.
- Memoria unificada y borde: el propio autor entrenó y ajustó el modelo en una NVIDIA Jetson con 8 GB, lo que garantiza que la inferencia cabe con amplio margen en Jetson Orin Nano, Raspberry Pi 5 con 8 GB (vía llama.cpp) y equipos equivalentes.
- GPU recomendadas: cualquier GPU con soporte CUDA y al menos 2 GB de VRAM (RTX 3050, GTX 1660, RTX 4090, A100, H100) ejecuta el modelo sin problemas; no hay requisito de tensor parallelism ni de VRAM específica.
- Despliegue: soportado en Hugging Face Transformers con `trust_remote_code=True` y en Ollama mediante `ollama run azerdsq/g1-nano-instruct`. La compatibilidad con llama.cpp, vLLM o TGI no está confirmada en la información disponible.
- Inferencia por lotes: la model card indica que solo admite generación de secuencia única, sin inferencia por lotes con padding; esto limita el throughput en servidores.
- Latencia y throughput estimados: no disponibles (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| G1-nano-instruct | 60,03M | 2.048 | inglés | Apache 2.0 | Hugging Face y Ollama |
| G1-nano-base | 60,03M | 2.048 | inglés | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada solo describe el par de checkpoints G1-nano (instruct y base) del mismo autor; no incluye datos de otros modelos de tamaño similar como TinyLlama, GPT-2 pequeño o Qwen-0.5B, por lo que no se ofrece comparación numérica frente a ellos.

## Limitaciones y advertencias

- El tamaño de 60M parámetros limita severamente el conocimiento factual: el propio autor advierte que las respuestas pueden ser fluidas pero erróneas, con elevado riesgo de alucinación.
- Contexto máximo de 2.048 tokens; no admite documentos extensos ni conversaciones largas con memoria fiable.
- Entrenado exclusivamente en inglés; no debe usarse para usuarios hispanohablantes ni para tareas multilingües.
- El soporte multiturno no implica memoria a largo plazo ni consistencia entre turnos; el autor lo subraya de forma explícita.
- Solo genera una secuencia a la vez y no soporta inferencia por lotes con padding, lo que limita el despliegue en producción con alta concurrencia.
- Implementación propia con `custom-code`: requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio y auditar el código antes de usarlo en entornos sensibles.
- Los datos de entrenamiento, el código de entrenamiento y los checkpoints intermedios no se publican; la licencia Apache 2.0 cubre pesos, tokenizador y código de inferencia, pero no la trazabilidad del dataset.
- Advertencia explícita del autor: no usar en decisiones de alto impacto, verificación factual, consejo médico o legal ni acciones autónomas.
- En benchmarks, la media publicada (43,74 %) corresponde a 6 tareas porque HellaSwag no se evaluó en instruct; su comparación directa con el modelo base debe leerse con esa salvedad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AZERDSQ/G1-nano-instruct
- Checkpoint base: https://huggingface.co/AZERDSQ/G1-nano-base
- Organización en Hugging Face: https://huggingface.co/AZERDSQ
- Repositorio en Ollama: https://ollama.com/azerdsq/g1-nano-instruct
