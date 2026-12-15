# bguzzo2k/pico-gpt

## Resumen

Pico-GPT es un modelo de lenguaje de tipo chat, con arquitectura estilo Llama, de 15,7 millones de parámetros desarrollado por el usuario bguzzo2k y entrenado desde cero íntegramente en CPU (AWS Graviton, 16 núcleos, precisión fp32). Se trata de un proyecto educativo cuyo objetivo es demostrar que es posible entrenar y ejecutar un modelo conversacional completo en hardware sin GPU, con un tamaño de pesos de 63 MB y un contexto de apenas 256 tokens.

El modelo combina una fase de preentrenamiento sobre Wikipedia en inglés simple (204 millones de tokens, 10,9 horas) con una fase de ajuste supervisado (SFT) sobre 26.745 conversaciones (11,5 millones de tokens, 34 minutos). No está integrado en la librería `transformers`: la carga de los pesos requiere el código del repositorio de GitHub del autor. Su relevancia es fundamentalmente didáctica y de investigación sobre pipelines de entrenamiento desde cero en entornos de bajo coste.

Pico-GPT no es un asistente general: responde con una única frase corta, no tiene entrenamiento de seguridad y está pensado exclusivamente para experimentación y aprendizaje. Cualquier uso en producción o con usuarios reales está desaconsejado por el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Llama (RMSNorm, RoPE, SwiGLU, sin biases, embeddings de entrada y salida atados) |
| Parametros totales | 15.735.168 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`, 63 MB) |

Otras especificaciones: 8 capas, dimensión 384, 6 cabezas de atención, dimensión oculta SwiGLU de 1.024, tokenizador BPE a nivel de byte con 4.096 tokens y 5 tokens especiales de chat, precisión fp32, tamaño del repositorio 0,1 GB.

## Arquitectura y entrenamiento

Pico-GPT es un transformer decoder de 8 capas y dimensión 384 con 6 cabezas de atención, que utiliza RMSNorm, RoPE para la codificación posicional, activación SwiGLU con dimensión oculta de 1.024, sin términos de sesgo y con los embeddings de entrada y salida atados. El tokenizador es un BPE a nivel de byte de 4.096 tokens, al que se añaden 5 tokens especiales de chat (`<|bos|>`, `<|user_start|>`, `<|user_end|>`, `<|assistant_start|>`, `<|assistant_end|>`). La arquitectura no está implementada en `transformers`, por lo que es necesario usar el código del repositorio de GitHub para cargar los pesos.

El entrenamiento se divide en dos fases. El preentrenamiento se realizó sobre `wikimedia/wikipedia` (versión `20231101.simple`, Wikipedia en inglés simple) segmentada en frases individuales, con 204 millones de tokens durante 10,9 horas; se inserta `<|bos|>` antes de cada frase para que el modelo aprenda a detenerse tras una oración. El ajuste supervisado (SFT) empleó 26.745 conversaciones y 11,5 millones de tokens durante 34 minutos, con datos de tres fuentes: 20.000 preguntas «What is X?» generadas a partir de Wikipedia, 2.260 conversaciones cotidianas de `HuggingFaceTB/everyday-conversations-llama3.1-2k` y 4.485 respuestas cortas de `databricks/databricks-dolly-15k`. La pérdida se calcula únicamente sobre los tokens de la respuesta del asistente. Todo el entrenamiento se ejecutó en CPU (AWS Graviton, 16 núcleos, fp32) a una velocidad media de aproximadamente 5.200 tokens/s.

## Capacidades

- Generación de texto en inglés con respuestas de una sola frase corta.
- Formato de chat conversacional con turnos múltiples delimitados por los tokens especiales `<|user_start|>`, `<|user_end|>`, `<|assistant_start|>` y `<|assistant_end|>`.
- Detención fiable tras una oración: tasa de parada del 100 % en 100 preguntas de prueba.
- Respuestas a preguntas factuales simples del tipo «What is X?» basadas en Wikipedia en inglés simple hasta 2023.
- Conversación cotidiana básica (fine-tuning sobre conversaciones de Everyday Conversations).
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de pensamiento.
- Capacidad multilingüe: únicamente inglés.

## Casos de uso

- Docencia y formación en machine learning: el modelo sirve para ilustrar un pipeline completo de entrenamiento desde cero (tokenización, preentrenamiento, SFT, chat) en un entorno de CPU sin GPU, con un coste de cómputo de aproximadamente 11 horas.
- Experimentación con tokenizadores y arquitecturas: al ser un modelo de 15,7 millones de parámetros y 63 MB de pesos, permite iterar rápidamente sobre cambios en la arquitectura (RoPE, RMSNorm, SwiGLU) y observar su efecto en la pérdida.
- Pruebas de despliegue en entornos sin GPU: puede ejecutarse en instancias ARM (AWS Graviton) o en portátiles modestos, lo que lo hace útil para validar pipelines de inferencia en CPU.
- Investigación sobre ajuste supervisado con datos sintéticos: el uso de 20.000 preguntas «What is X?» generadas desde Wikipedia es un caso reproducible de construcción de datasets de SFT de bajo coste.
- Evaluación de formatos de chat: permite estudiar cómo un modelo pequeño aprende a respetar tokens especiales de turno y a detenerse tras una oración (tasa de parada del 100 %).
- Demostraciones educativas de inferencia: la ventana de 256 tokens y las respuestas de una frase lo hacen adecuado para explicar conceptos de generación autorregresiva y decodificación en charlas o talleres.
- No es adecuado para atención al cliente, generación de código en producción, agentes ni ninguna tarea que requiera razonamiento largo o contexto extenso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor únicamente reporta métricas de entrenamiento:

| Metrica | Valor |
|---|---|
| Pérdida de preentrenamiento | 8,39 → 2,61 (1,17 bits por byte) |
| Pérdida de fine-tuning | 3,14 → 1,42 |
| Tasa de parada tras una oración | 100 de 100 preguntas de prueba |
| Velocidad de entrenamiento | ~5.200 tokens/s (CPU AWS Graviton, 16 núcleos, fp32) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; los pesos en fp32 ocupan 63 MB, por lo que caben en cualquier GPU consumer y en memoria RAM convencional.
- GPU recomendadas: no es necesario GPU; el modelo está diseñado para ejecutarse en CPU.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en CPU de escritorio o instancias ARM como AWS Graviton.
- Opciones de despliegue: el autor proporciona el comando `pico-gpt chat` del repositorio de GitHub; no hay soporte para vLLM, llama.cpp, Ollama ni TGI, ya que la arquitectura no está en `transformers`.
- Latencia y throughput estimados: no disponibles para inferencia; el único dato de velocidad es el de entrenamiento (~5.200 tokens/s en CPU Graviton de 16 núcleos).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas por el autor. Como referencia estructural, se compara con otros modelos pequeños de la misma categoría:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pico-GPT | 15,7 M | 256 tokens | no disponible | Hugging Face + GitHub del autor |
| SmolLM2-135M | 135 M | 8.192 tokens | Apache 2.0 | Hugging Face, integrado en `transformers` |
| Qwen2.5-0.5B | 0,5 B | 32.768 tokens | Apache 2.0 | Hugging Face, integrado en `transformers` |

Pico-GPT es aproximadamente 8,6 veces más pequeño que SmolLM2-135M y 32 veces más pequeño que Qwen2.5-0.5B, con un contexto de 256 tokens frente a decenas de miles en los alternativas. Su ventaja diferencial es el entrenamiento íntegro en CPU y su valor didáctico; su desventaja es la ausencia de benchmarks, de licencia declarada y de integración con el ecosistema estándar.

## Limitaciones y advertencias

- Conocimiento limitado a Wikipedia en inglés simple hasta 2023; no conoce eventos recientes.
- Responde con una única frase corta; el razonamiento largo falla.
- Sin entrenamiento de seguridad: el autor desaconseja explícitamente su uso con usuarios o en producción.
- Contexto de solo 256 tokens: las conversaciones largas pierden el inicio.
- Es un modelo didáctico y pequeño, con errores factuales frecuentes.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido.
- No está integrado en `transformers`; requiere el código del repositorio de GitHub para cargar los pesos.
- Solo soporta inglés.
- Riesgo de alucinación elevado por el tamaño reducido y la naturaleza del dataset de preentrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/bguzzo2k/pico-gpt
- Repositorio de GitHub: https://github.com/bGuzzo/pico-gpt
- Dataset de preentrenamiento: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset de conversaciones: https://huggingface.co/datasets/HuggingFaceTB/everyday-conversations-llama3.1-2k
- Dataset Dolly: https://huggingface.co/datasets/databricks/databricks-dolly-15k
