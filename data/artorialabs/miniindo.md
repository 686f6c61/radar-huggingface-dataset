# artorialabs/MiniIndo

## Resumen

MiniIndo es una familia de modelos de lenguaje compactos especializados en indonesio, desarrollada por Riel Augustus bajo el sello artorialabs. Se construye mediante destilación de conocimiento y poda estructurada a partir de Qwen2.5-0.5B-Instruct, con el objetivo de ejecutarse íntegramente en CPU de baja potencia sin GPU, actuando como primer respondedor local en una arquitectura híbrida local-nube. La familia abarca variantes de 66M, 101M, 194M y 376M parámetros, siendo la de 194M la recomendada por el autor.

El modelo resuelve un problema concreto: ofrecer inferencia privada y de coste cero en dispositivos modestos (probado en un Intel Core i5-5200U a 1,5 GHz) antes de escalar consultas complejas, fuera de contexto o en tiempo real a un agente en la nube. Para ello incorpora un doble mecanismo de escalado basado en un contrato de token explícito y en umbrales de incertidumbre medidos mediante logprobs.

La relevancia actual reside en su enfoque de eficiencia extrema: comprime el vocabulario original de 151.936 a 20.000 tokens (reduciendo embeddings de 136M a 17,9M parámetros), mantiene intactas las 24 capas de atención y poda únicamente canales FFN redundantes. La variante publicada en este repositorio concreta tiene 101.454.976 parámetros reales y se distribuye bajo licencia Apache 2.0 en formatos transformers y GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Qwen2.5 (poda de capas y FFN, vocabulario comprimido) |
| Parametros totales | 101.454.976 (variante publicada); familia de 66M a 376M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con secuencias de 512 a 1280 tokens) |
| Tipos de cuantizacion | GGUF Q4_K_M y Q3_K_M (publicados); FP16 en checkpoints |
| Idiomas soportados | indonesio (id), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

MiniIndo parte de Qwen2.5-0.5B-Instruct (494M parámetros, vocabulario de 151.936 tokens) y aplica una estrategia de compresión en dos ejes. Primero, reduce el vocabulario a los 20.000 tokens BPE más relevantes para indonesio, inglés y código, remapeando `embed_tokens` y `lm_head` 1:1 mediante `id_map.pt` y bajando los embeddings de 136,1M a 17,92M parámetros. Segundo, aplica poda estructurada: la variante de 101M conserva 14 de las 24 capas mediante muestreo escalonado y reduce el FFN de 4864 a 1536; la de 194M mantiene las 24 capas de atención intactas y poda solo canales SwiGLU de 4864 a 2048 por saliencia L2; la de 376M no pierde pesos.

El proceso de recuperación ("healing") se realiza en dos etapas. La etapa 1 aplica destilación por KL sobre los Top-64 logits con Qwen2.5-1.5B-Instruct como profesor (temperatura 2,0, alfa 0,75), escalando la longitud de secuencia de 512 a 1280; la variante de 194M convergió a KL de 0,42-0,67 en 600 pasos. La etapa 2 es un SFT sobre un dataset curado de 14.234 muestras en indonesio (Q&A, explicaciones técnicas, aritmética multiunidad, conversación casual y needle-in-a-haystack), con label smoothing de 0,05 y batching por buckets de longitud. Los datos de chat de WhatsApp se anonimizaron estrictamente (0 PII) y se filtraron contra contaminación de benchmarks; el autor descarta DPO por generar colapso repetitivo.

## Capacidades

- Generación de texto conversacional en indonesio e inglés, incluyendo registro casual de mensajería.
- Respuesta a preguntas fundamentadas en contexto (Q&A sobre fragmentos de conversación).
- Resumen de conversaciones grupales de WhatsApp.
- Atribución multi-hablante: identificación de quién dijo qué en hilos de grupo.
- Aritmética de problemas verbales multiunidad y explicaciones técnicas básicas de Python.
- Manejo de contexto largo tipo needle-in-a-haystack (hasta 1280 tokens en entrenamiento).
- Contrato de escalado explícito: emite el token `[ESKALASI_CLOUD]` cuando detecta consultas fuera de contexto, imposibles o en tiempo real.
- Señal de incertidumbre vía logprobs por token para enrutamiento automático a la nube.
- No soporta tool calling ni function calling según la información disponible.
- No dispone de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Atención al cliente por WhatsApp en indonesio: el modelo gestiona conversaciones multi-turno y responde localmente consultas frecuentes, derivando a la nube solo cuando emite `[ESKALASI_CLOUD]` o la confianza media cae por debajo del umbral, con coste cero por consulta resuelta.
- Asistente personal offline en hardware antiguo: desplegado con llama.cpp en un portátil de doble núcleo, ofrece respuestas privadas sin enviar datos a terceros, útil en entornos con conectividad intermitente.
- Enrutador híbrido local-nube: actúa como capa 1 de un pipeline que decide entre respuesta local instantánea y escalado a un agente con herramientas y web, reduciendo el gasto en API y la latencia media.
- Resumen de grupos de mensajería: procesa ventanas de chat anonimizadas y genera resúmenes concisos de conversaciones grupales, aprovechando el entrenamiento específico en `a_sum`.
- Filtrado y triaje de soporte técnico: clasifica y responde consultas básicas de Python o tecnología, escalando las que requieren razonamiento profundo o datos actualizados.
- Despliegue en dispositivos embebidos o kioscos: al caber en CPU con cuantización Q4_K_M y un consumo de RAM reducido, puede integrarse en terminales de bajo coste para asistencia en indonesio.
- Prototipado de investigación en destilación: sirve como caso de estudio reproducible de compresión de vocabulario y poda FFN con recuperación por KL, útil para experimentos académicos.

## Benchmarks y rendimiento

El autor reporta métricas de destilación y de ejecución en CPU, pero no publica resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Metrica | Valor reportado |
|---|---|
| KL de recuperación (variante 194M) | 0,42-0,67 en 600 pasos |
| Umbral de escalado avg_lp (194M) | -0,95 |
| Umbral de escalado avg_lp (376M) | -0,78 |
| Hardware de prueba | Intel Core i5-5200U, 2 hilos, sin GPU |
| Dataset SFT | 14.234 muestras, 0 fuga de evaluación |

## Requisitos de hardware

- VRAM: no aplica para el modo principal; la inferencia está diseñada para CPU.
- RAM estimada: reducida gracias a la cuantización Q4_K_M y Q3_K_M; el autor probó la familia completa en un i5-5200U de doble núcleo con servicios en segundo plano.
- GPU recomendadas: no requeridas; opcionalmente cualquier GPU consumer (RTX 3060 o superior) para acelerar, aunque el diseño es CPU-first.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño de 101M parámetros en la variante publicada.
- Opciones de despliegue: llama.cpp (`llama-server` en 127.0.0.1:8095 con `logprobs=true`), Ollama, transformers, vLLM para las variantes mayores.
- Latencia y throughput: el autor declara inferencia "rápida" en CPU de doble núcleo, pero no se publican tokens por segundo en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| MiniIndo (101M) | 101M | no disponible | id, en | Apache 2.0 | CPU-first, escalado a nube |
| Qwen2.5-0.5B-Instruct | 494M | 32.768 tokens | multilingüe | Apache 2.0 | Base generalista |
| Qwen2.5-1.5B-Instruct | 1.540M | 32.768 tokens | multilingüe | Apache 2.0 | Profesor de destilación |
| Gemma 2 2B | 2.600M | 8.192 tokens | multilingüe | Gemma license | Generalista compacto |

MiniIndo sacrifica cobertura multilingüe y contexto amplio a cambio de un tamaño 5 veces menor que su base y un enfoque específico en indonesio con enrutamiento a nube. Frente a alternativas generalistas como Qwen2.5-0.5B o Gemma 2 2B, su ventaja es la eficiencia en CPU y el mecanismo de escalado; su desventaja es la falta de benchmarks públicos y un alcance lingüístico limitado.

## Limitaciones y advertencias

- Sesgos: el corpus de entrenamiento incluye exportaciones de WhatsApp anonimizadas, lo que puede introducir sesgos de registro coloquial y de los grupos de origen.
- Alucinación: el modelo está diseñado para mitigarla mediante el token `[ESKALASI_CLOUD]` y umbrales de logprobs, pero sin esos mecanismos activos el riesgo persiste, especialmente en consultas fuera de contexto.
- Contexto limitado: el entrenamiento usa secuencias de 512 a 1280 tokens; no se especifica la ventana máxima de inferencia, por lo que no es apto para documentos largos.
- Idiomas: solo indonesio e inglés; el vocabulario comprimido elimina tokens CJK, árabe y cirílico, degradando cualquier uso fuera de esos idiomas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-0.5B-Instruct impone sus propios términos que conviene revisar.
- Sin benchmarks estándar publicados: la evaluación es cualitativa y de métricas internas, lo que dificulta comparaciones rigurosas en producción.
- El mecanismo de escalado depende de que el servidor exponga logprobs; sin ellos, la detección de incertidumbre no funciona.
- Variantes de 66M y 101M con poda agresiva de capas pueden presentar mayor pérdida de conocimiento factual que la de 194M.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/artorialabs/MiniIndo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Profesor de destilación: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Sintetizador de datos: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Paper Minitron (referencia metodológica): no disponible en la información proporcionada
