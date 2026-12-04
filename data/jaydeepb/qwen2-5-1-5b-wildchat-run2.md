# jaydeepb/qwen2.5-1.5b-wildchat-run2

## Resumen

qwen2.5-1.5b-wildchat-run2 es un ajuste fino (fine-tuning) del modelo Qwen2.5-1.5B de Alibaba, publicado por el investigador Jaydeep Borkar. El modelo se ha entrenado durante una epoca sobre una muestra de 1 millon de secuencias de 128 tokens extraidas del dataset WildChat, un corpus de conversaciones reales de usuarios con asistentes de lenguaje. No es un modelo pensado para produccion, sino un artefacto de investigacion para el estudio del fenomeno de la memorizacion en modelos de lenguaje.

El modelo forma parte del paper "Predicting Memorization Before Fine-Tuning Language Models" (Borkar, Mireshghallah y Smith, EACL 2027), que investiga si es posible predecir, antes de ajustar un modelo, que secuencias concretas del dataset de entrenamiento acabara memorizando. Esta es la variante Run 2: se entreno sobre una muestra distinta a la del modelo Run 1, y se usa para validar si el clasificador entrenado con Run 1 predice correctamente la memorizacion de Run 2.

Arquitectonicamente hereda la estructura transformer decoder-only densa de Qwen2.5-1.5B, con 1.543.714.304 parametros totales y una ventana de contexto nativa de 32.768 tokens (aunque el ajuste fino se hizo con secuencias de solo 128 tokens). Su relevancia es fundamentalmente academica: sirve como caso de estudio controlado sobre privacidad, memorizacion y riesgo de filtracion de datos personales en LLM ajustados con datos conversacionales reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens en el modelo base; ajuste fino realizado con secuencias de 128 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar; admite cuantizacion estandar tipo GGUF/AWQ al derivar de Qwen2.5) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Qwen2.5-1.5B original: un transformer decoder-only denso con atencion causal, normalizacion RMSNorm, activaciones SwiGLU y embeddings rotatorios (RoPE), con atencion de consulta agrupada (GQA) en las capas de atencion. El ajuste fino no modifica la topologia, solo los pesos.

El entrenamiento consistio en una unica epoca sobre una muestra de 1 millon de secuencias de 128 tokens extraidas de WildChat, con tasa de aprendizaje 5e-5 y un schedule coseno. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales; es un ajuste supervisado estandar. La innovacion del trabajo no esta en el modelo en si, sino en el marco experimental: comparar la memorizacion observada en dos ejecuciones (Run 1 y Run 2) sobre muestras distintas del mismo dataset para validar un clasificador predictivo de memorizacion.

## Capacidades

- Generacion de texto conversacional en el estilo de los dialogos de WildChat, con turnos multi-turno.
- Razonamiento basico e instrucciones generales heredadas de Qwen2.5-1.5B.
- Generacion de codigo y matematicas basicas a nivel de un modelo de 1.5B parametros.
- Soporte de tool calling y function calling heredado del modelo base (no validado especificamente en este ajuste).
- Capacidades multilingues heredadas de Qwen2.5 (chino e ingles principalmente), aunque no se documenta el comportamiento tras el ajuste.
- Valor como herramienta de investigacion: permite estudiar la memorizacion de secuencias de entrenamiento y la filtracion de datos conversacionales.

## Casos de uso

- Investigacion sobre memorizacion: sirve para medir que secuencias exactas del dataset WildChat reproduce el modelo, comparando Run 1 y Run 2 y validando clasificadores predictivos de memorizacion.
- Auditoria de privacidad: permite analizar si un ajuste fino con conversaciones reales de usuarios puede filtrar informacion personal (PII) contenida en WildChat, y con que frecuencia.
- Estudio de extraccion de datos de entrenamiento: al ser un caso controlado con dataset conocido, facilita experimentos de data extraction y ataques de inversion de modelo.
- Evaluacion de mitigaciones: punto de partida para probar tecnicas de deduplicacion, filtrado o differential privacy antes de ajustar modelos reales.
- Reproducibilidad academica: referencia para replicar los resultados del paper de EACL 2027 sobre prediccion de memorizacion.
- Docencia y divulgacion: ejemplo didactico de como un fine-tuning pequeno y barato puede memorizar contenido de un corpus conversacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, aproximadamente 3,1 GB solo de pesos, mas overhead de activaciones y cache KV; en la practica, 4-6 GB de VRAM para secuencias cortas.
- En cuantizacion de 8 bits (int8), alrededor de 1,6 GB de pesos; en 4 bits (Q4), alrededor de 0,9-1 GB.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente; en GPU de datacenter (A100, H100) sobra capacidad y se puede servir con alto throughput.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas con 8 GB o mas, e incluso en sistemas con CPU y llama.cpp.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp y Ollama (previa conversion a GGUF), dado que es compatible con endpoints.
- Latencia y throughput: no se han publicado mediciones especificas; por tamano, se espera un throughput alto en GPU consumer (del orden de cientos a miles de tokens por segundo en batch), pero es una estimacion no verificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Proposito |
|---|---|---|---|---|
| qwen2.5-1.5b-wildchat-run2 | 1,54 B | 32.768 (base) / 128 en entrenamiento | Apache 2.0 | Investigacion de memorizacion |
| Qwen/Qwen2.5-1.5B (base) | 1,54 B | 32.768 | Apache 2.0 | Uso general, produccion |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 | Apache 2.0 | Asistente conversacional alineado |
| Modelos pequenos tipo Llama 3.2 1B / Gemma 2 2B | 1-2 B | 8.192-128.000 | Licencias propias | Uso general |

La comparacion relevante es con el modelo base y su variante Instruct: este ajuste no busca superarles en calidad, sino servir como caso de estudio de memorizacion. Para uso en produccion, Qwen2.5-1.5B-Instruct es la opcion adecuada.

## Limitaciones y advertencias

- Modelo de investigacion: no esta alineado para uso en produccion ni para interactuar con usuarios finales; puede generar respuestas incoherentes o repetitivas.
- Riesgo elevado de memorizacion: al haberse entrenado una epoca sobre WildChat, puede reproducir literalmente fragmentos de conversaciones reales, incluyendo posibles datos personales.
- Sesgos: hereda los sesgos de Qwen2.5-1.5B y los del corpus WildChat, que contiene conversaciones no curadas de usuarios reales.
- Alucinacion: como todo modelo de 1,5B, tiende a inventar hechos; el ajuste conversacional no corrige esta limitacion.
- Contexto de entrenamiento muy corto (128 tokens): el comportamiento en ventanas largas no esta validado tras el ajuste.
- Idiomas: no se documenta el rendimiento multilingue tras el ajuste; el modelo base esta orientado a ingles y chino.
- Licencia Apache 2.0 permite uso comercial, pero el contenido memorizado de WildChat puede acarrear riesgos legales y de privacidad si se redistribuye.
- No usar como sustituto de un asistente alineado: carece de RLHF, filtros de seguridad y evaluaciones de robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jaydeepb/qwen2.5-1.5b-wildchat-run2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Dataset WildChat: https://huggingface.co/datasets/allenai/WildChat
- Paper: https://arxiv.org/abs/2611.38437
