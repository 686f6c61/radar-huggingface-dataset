# lugman/Qwen2.5-1.5B-MuSiQue-SGR-Opus-DeepSeek

## Resumen

Qwen2.5-1.5B-MuSiQue-SGR-Opus-DeepSeek es un ajuste fino (fine-tune) del modelo Qwen2.5-1.5B-Instruct de Alibaba, publicado por el usuario independiente lugman en Hugging Face. El modelo está especializado en razonamiento multi-salto (multi-hop question answering) mediante un entrenamiento sobre 2.000 preguntas del conjunto MuSiQue (con 2 y 3 saltos de razonamiento), cuyas soluciones docentes fueron reescritas por DeepSeek v4.1 Flash bajo una instrucción afinada por Claude Opus 5.5 y la técnica Surprisal-Guided Rewriting (SGR), que acerca las reescrituras al estilo que el propio modelo estudiante generaría.

La relevancia de esta ficha es doble: por un lado, muestra el patrón de destilación de cadenas de razonamiento sobre modelos pequeños (1,5 mil millones de parámetros); por otro, ilustra una metodología de destilación con reescritura guiada por sorpresa que busca reducir la brecha de distribución entre las soluciones del profesor y las capacidades del alumno.

El modelo conserva la arquitectura transformer decoder-only de Qwen2.5, con 1.543.714.304 parámetros reales (según safetensors) y una ventana de contexto de 32.768 tokens heredada del modelo base. La licencia es Apache 2.0 y la información publicada sobre benchmarks es escasa: solo se reportan seis métricas agregadas de tres ejecuciones de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), con atención de causal estándar |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible (el repo publica safetensors en precisión original; no se listan GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | en (inglés; el modelo base soporta más idiomas, pero la model card solo declara en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de 1,5 mil millones de parámetros con atención causal estándar, normalización RMSNorm y embeddings rotatorios (RoPE) para la codificación posicional. No se trata de un modelo MoE ni de una arquitectura híbrida SSM: es un transformer clásico de la familia Qwen2.

El ajuste fino se realizó sobre 2.000 preguntas multi-salto del dataset MuSiQue (2 y 3 saltos), cuyas soluciones docentes fueron generadas originalmente por DeepSeek v4.1 Flash y posteriormente reescritas mediante Surprisal-Guided Rewriting (SGR), una instrucción afinada por Claude Opus 5.5 que modifica las respuestas del profesor para que se parezcan más a lo que el propio alumno (Qwen2.5-1.5B) escribiría, reduciendo así la discrepancia de distribución entre profesor y estudiante. La semilla de entrenamiento es 3407. El repositorio contiene las ramas `epoch-1` y `epoch-2` con los pesos tras la primera y segunda de las tres épocas de entrenamiento. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO adicionales.

## Capacidades

- Generación de texto conversacional en inglés, heredada de Qwen2.5-1.5B-Instruct.
- Razonamiento multi-salto (multi-hop QA): el modelo está específicamente entrenado para responder preguntas que requieren encadenar evidencia de 2 o 3 pasos.
- Razonamiento matemático básico (evaluado en MATH con 35,1 % de precisión).
- Generación de código (evaluado en MBPP con 41,7 % de pass rate).
- Seguimiento de instrucciones (evaluado en IFEval con 28,7 % de precisión).
- Razonamiento de sentido común y conocimiento general (ARC-Challenge, 66,5 % de precisión).
- Soporte de tool calling / function calling: no disponible en la información proporcionada (el modelo base Qwen2.5 lo soporta, pero no se confirma en este fine-tune).
- Capacidades de agente y razonamiento multi-paso: parcialmente cubiertas por el entrenamiento multi-hop, aunque no se documentan explícitamente flujos agénticos.
- Capacidades multilingües: solo se declara inglés (`en`); el modelo base soporta más idiomas, pero no se garantiza su preservación tras el ajuste.
- Capacidad especial: no se documenta modo de pensamiento (thinking mode), visión ni audio.

## Casos de uso

- Respuesta a preguntas multi-salto en dominios documentales: el modelo está entrenado para encadenar evidencia de 2 o 3 pasos, por lo que resulta adecuado para asistentes de búsqueda que deben sintetizar información de varias fuentes antes de responder.
- Evaluación de pipelines de recuperación aumentada (RAG): sirve como modelo de referencia para medir si un sistema de recuperación proporciona suficiente evidencia para responder preguntas que requieren composición de fragmentos.
- Prototipado de asistentes conversacionales en inglés: con 1,5 mil millones de parámetros y licencia Apache 2.0, es desplegable en hardware modesto para demos y pruebas de concepto.
- Generación de código en entornos con restricciones de recursos: su rendimiento en MBPP (41,7 %) permite usarlo para autocompletado o generación de fragmentos simples en pipelines de CI/CD donde no se justifica un modelo mayor.
- Investigación sobre destilación de cadenas de razonamiento: el modelo y su dataset asociado sirven como caso de estudio reproducible de la técnica SGR y de la destilación profesor-alumno en modelos pequeños.
- Fine-tuning posterior sobre dominios específicos: al ser un modelo de 1,5 B con licencia permisiva, es una base económica para ajustes adicionales en tareas de razonamiento vertical (legal, médico, financiero) donde se requiera contexto largo de hasta 32.768 tokens.

## Benchmarks y rendimiento

Resultados publicados en la model card (media de tres ejecuciones de evaluación, en porcentaje):

| Benchmark | Métrica | Resultado |
|---|---|---|
| MuSiQue | F1 | 45,8 |
| MuSiQue | Exact match | 37,0 |
| MATH | Accuracy | 35,1 |
| IFEval | Accuracy | 28,7 |
| ARC-Challenge | Accuracy | 66,5 |
| MBPP | Pass rate | 41,7 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 4-5 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,6 GB para pesos; en 4 bits, alrededor de 0,8-1 GB.
- GPU recomendadas: cualquier GPU consumer moderna con 8 GB o más (RTX 3060, RTX 4060, RTX 4070, RTX 4090) puede ejecutar el modelo en FP16; para contextos largos cercanos a 32.768 tokens se recomienda 16 GB o más.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 8 GB o más, especialmente con cuantización.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y previsiblemente llama.cpp/Ollama si se generan cuantizaciones GGUF, aunque no se publican en el repo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen2.5-1.5B-MuSiQue-SGR-Opus-DeepSeek | 1,54 B | 32.768 | Apache 2.0 | Fine-tune especializado en multi-hop QA; benchmarks propios en MuSiQue, MATH, IFEval, ARC-C y MBPP |
| Qwen2.5-1.5B-Instruct (base) | 1,54 B | 32.768 | Apache 2.0 | Modelo generalista; sin datos de benchmarks específicos de multi-hop en esta ficha |
| Modelos de ~1,5 B de la familia Llama 3.2 o Gemma 2 | ~1-2 B | variable | licencias comunitarias | Alternativas generalistas de tamaño similar; no se dispone de comparación directa publicada |

No se dispone de una comparación benchmark a benchmark con alternativas en la información proporcionada; la tabla anterior es orientativa y se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste se realizó solo sobre 2.000 preguntas de MuSiQue, por lo que el modelo puede degradar su rendimiento generalista respecto al Qwen2.5-1.5B-Instruct original en tareas fuera del razonamiento multi-hop.
- Idiomas: solo se declara inglés; el multilingüismo del modelo base puede no conservarse tras el fine-tune.
- Riesgo de alucinación: como todo modelo de 1,5 B, tiende a inventar hechos cuando la evidencia es insuficiente, especialmente en preguntas multi-salto con contexto ambiguo.
- Sesgos: no se documentan evaluaciones de sesgo ni de toxicidad en la información disponible; se heredan los sesgos del modelo base y del corpus de destilación.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene revisar los términos del modelo base Qwen2.5 y del dataset asociado.
- Madurez: el repositorio tiene 396 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad; los benchmarks son autoinformados y no reproducidos de forma independiente.
- Contexto: aunque hereda 32.768 tokens, el entrenamiento se realizó sobre preguntas de MuSiQue, que suelen ser cortas; el rendimiento en contextos largos reales no está validado.
- Producción: no se documentan cuantizaciones oficiales ni pruebas de latencia/throughput, por lo que su uso en producción requiere validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-MuSiQue-SGR-Opus-DeepSeek
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/MuSiQue-Qwen2.5-1.5B-DeepSeek-V4.1-Flash-Rewrites
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset MuSiQue (referencia del benchmark): no disponible en la información proporcionada
- Paper o blog de la técnica SGR: no disponible en la información proporcionada
