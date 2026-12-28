# KrynexAI/Tiny-FI-5.9M

## Resumen

Tiny-FI-5.9M es un modelo de lenguaje en finés de 5,91 millones de parámetros entrenado desde cero (inicialización aleatoria, sin pesos preentrenados) por KrynexAI. Toda la implementación —forward, backward y AdamW— está escrita en NumPy puro, sin PyTorch, lo que lo convierte en una pieza de carácter experimental y didáctico más que en un modelo de producción. Resuelve, sobre todo, la pregunta de hasta dónde se puede llegar con un presupuesto de cómputo extremo: el entrenamiento se ejecutó en la CPU de un teléfono móvil con 4 hilos durante 275 minutos.

La arquitectura es un decoder estilo Llama con 6 capas, dimensión oculta 256, 8 cabezas de atención, FFN de 704 y embeddings atados, con RMSNorm, RoPE y SwiGLU. El vocabulario es un tokenizador propio de palabras y caracteres de 4.258 tokens y la ventana de contexto es de 256 tokens, en formato ChatML. Se entrenó sobre 30.591 conversaciones procedentes de dos datasets finlandeses de instrucciones, en su mayoría sintéticos y basados en plantillas.

Es relevante por su valor como referencia reproducible: muestra el coste mínimo y las técnicas necesarias para construir un LM de chat funcional en un idioma de recursos medios como el finés, y sirve de línea base para experimentos de escalado o de destilación hacia modelos mayores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo Llama (RMSNorm, RoPE, SwiGLU, embeddings atados) |
| Parametros totales | 5.910.272 (aproximadamente 5,91 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan versiones cuantizadas) |
| Idiomas soportados | finés (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), con `config.json`, `tokenizer.json`, `tiny_lm.py` y `np_llama.py` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder de 6 capas con `hidden_size=256`, 8 cabezas de atención (32 dimensiones por cabeza), `intermediate_size=704` y `vocab_size=4258`, con `tie_word_embeddings=true`. Emplea RMSNorm, RoPE (variante `half`) y activación SwiGLU, y sigue la convención de nombres de pesos compatible con Llama, aunque el código de inferencia provisto es exclusivamente NumPy y no se incluye implementación en PyTorch. El tokenizador no es de Hugging Face, por lo que `AutoTokenizer` no carga `tokenizer.json`; hay que usar `TinyTokenizer`.

El entrenamiento partió de inicialización aleatoria (semilla 42) y se realizó íntegramente en NumPy: forward, backward y optimizador AdamW con decaimiento de peso 0,05, clipping global de gradiente 1,0 y tasa de aprendizaje 0,0015 con warmup lineal y decaimiento coseno. Los datos fueron 2.591 ejemplos de `jejeso/suomi-instruct-2747` más una muestra estratificada por categorías de 28.000 ejemplos de `jejeso/suomi-synth-instruct-250k`, totalizando 30.591 conversaciones, con pérdida de entropía cruzada sobre todos los tokens de la conversación. Se dieron 3.971 pasos de optimizador (tamaño de lote de 4 conversaciones por paso) y el entrenamiento se detuvo por límite de tiempo a los 275 minutos, dentro de la primera época (`stopped_early=true`). No se aplicaron RLHF ni DPO. Pérdidas reportadas: eval combinada de 1.156 ejemplos con pérdida de secuencia completa 1,3331 y pérdida en tokens de asistente 1,7208; test sintético de 1.000 ejemplos con 1,1911 y 1,3443 respectivamente.

## Capacidades

- Generación de texto y chat en finés siguiendo el formato ChatML (`<|im_start|>`, `<|im_end|>`).
- Respuesta a instrucciones conversacionales de una sola interacción, con contexto máximo de 256 tokens.
- Tokenizador propio de palabras frecuentes con respaldo por caracteres, que permite codificar cualquier texto finés aunque el corpus haya sido limitado.
- Capacidad muy limitada de cálculo aritmético, traducción y conocimiento factual: las muestras del autor incluyen respuestas gramaticalmente incorrectas y datos inventados.
- Sin soporte de tool calling, function calling, agentes ni razonamiento multi-paso; no dispone de modo de pensamiento.
- Sin capacidades multimodales (ni visión ni audio).
- Etiquetas think: no procede, la model card no menciona modo de razonamiento.

## Casos de uso

- Línea base de investigación para escalado: sirve como punto de partida de 5,91 M de parámetros para medir cómo evolucionan pérdida y calidad al aumentar capas, dimensión o pasos de entrenamiento en un idioma concreto.
- Experimentos de tokenización en finés: al disponer de un tokenizador propio de 4.258 entradas, es útil para comparar estrategias de vocabulario (palabra más respaldo de caracteres) frente a BPE en corpus finlandeses pequeños.
- Docencia y divulgación de arquitecturas transformer: la condensación de RMSNorm, RoPE, SwiGLU y AdamW en código NumPy legible permite ilustrar el paso adelante y el paso atrás sin depender de frameworks.
- Pruebas de pipelines de inferencia sin GPU: la implementación `np_llama.py` permite validar formatos de prompt ChatML y flujos de carga de safetensors en entornos sin CUDA.
- Demostración de viabilidad de entrenamiento en hardware extremo: reproduce el protocolo de entrenamiento en CPU de móvil con límite temporal, útil como benchmark de eficiencia de código.
- Evaluación de robustez de evaluadores: como generador deliberadamente débil, sirve para comprobar que los arneses de evaluación de chat en finés detectan correctamente salidas incoherentes o repetitivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las únicas métricas proporcionadas son de pérdida (entropía cruzada) durante la evaluación, recogidas en la tabla siguiente.

| Conjunto de evaluación | Ejemplos | Pérdida secuencia completa | Pérdida tokens asistente |
|---|---|---|---|
| Eval original | 156 | 2,0483 | 2,7455 |
| Validación sintética | 1.000 | 1,1869 | 1,3522 |
| Test sintético | 1.000 | 1,1911 | 1,3443 |
| Eval combinada | 1.156 | 1,3331 | 1,7208 |

## Requisitos de hardware

- VRAM: no disponible de forma explícita; con 5,91 M de parámetros en FP32 (unos 24 MB) o incluso en FP16 el modelo cabe en la memoria de casi cualquier dispositivo, incluida la CPU.
- GPU recomendadas: innecesarias. El autor ejecutó tanto entrenamiento como inferencia en CPU; cualquier GPU consumer (RTX 4090, RTX 3060) o incluso un portátil sin GPU es suficiente.
- Cabe holgadamente en GPU consumer y en CPU; el límite práctico es el soporte de NumPy del entorno, no la memoria.
- Despliegue: el repositorio no incluye código PyTorch, por lo que no hay integración directa con vLLM, TGI ni Ollama. La única vía documentada es el script de inferencia NumPy con `tiny_lm.py` y `np_llama.py`. Los pesos están en safetensors con nombres compatibles con Llama, lo que en teoría permitiría reconvertirlos, pero no se documenta ningún proceso de conversión.
- Latencia y throughput: no disponibles. Para una ventana de 256 tokens y 6 capas de dimensión 256, la generación será del orden de milisegundos por token en CPU, aunque no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arq. | Licencia | Notas |
|---|---|---|---|---|---|
| Tiny-FI-5.9M | 5,91 M | 256 | Llama decoder, NumPy | Apache 2.0 | Entrenado desde cero, solo finés |
| Tiny-FI-1.5M | 1,5 M (según la card, "about 4x larger") | no disponible | Llama decoder, NumPy | Apache 2.0 | Versión anterior del mismo autor, del mismo proyecto |
| Modelos ajustados sobre bases Llama/Mistral para finés | miles de millones | 4k-32k | Transformer PyTorch | Variable | Requieren pesos preentrenados y GPU; no comparables en cómputo |
| Modelos de juguete tipo Karpathy nanoGPT | 10-124 M | 256-1024 | GPT-2, PyTorch | MIT | Referencia habitual de entrenamiento desde cero; mayor presupuesto de cómputo |

## Limitaciones y advertencias

- Tamaño muy reducido y presupuesto de entrenamiento escaso: 3.971 pasos y parada temprana clave por límite de tiempo (`stopped_early=true`), sin completar siquiera una época.
- Datos mayoritariamente sintéticos y basados en plantillas, lo que provoca repetición de patrones fuera de contexto.
- Las propias muestras del autor muestran respuestas incoherentes, agramaticales o con datos inventados (por ejemplo, "108", "500" o "Luku 1444" ante preguntas aritméticas), por lo que no es fiable como fuente de información.
- Sin conocimiento de eventos recientes y sin capacidad fiable de cálculo ni de programación.
- Ventana de contexto de 256 tokens, insuficiente para conversaciones multi-turno largas o documentos.
- Licencia Apache 2.0 permisiva (uso comercial permitido), pero el modelo no es apto para producción; la card advierte explícitamente de que no debe usarse en decisiones importantes.
- El tokenizador propio impide usar herramientas estándar de Hugging Face (`AutoTokenizer`), y la ausencia de código PyTorch limita la integración con servidores de inferencia convencionales.
- Sesgos concretos no documentados; al entrenarse sobre un corpus sintético en finés, cabe esperar sesgos de plantilla y cobertura léxica limitada.

## Enlaces

- Hugging Face: https://huggingface.co/KrynexAI/Tiny-FI-5.9M
- Dataset de instrucciones original: https://huggingface.co/datasets/jejeso/suomi-instruct-2747
- Dataset sintético de instrucciones: https://huggingface.co/datasets/jejeso/suomi-synth-instruct-250k
