# lucianosb/boto-9B

## Resumen

Boto-9B es un ajuste fino (fine-tuning) del modelo Gemma 2 de 9.000 millones de parámetros, especializado en lengua portuguesa. Lo desarrolla el usuario lucianosb y se distribuye bajo licencia Apache 2.0. El modelo parte del checkpoint cuantizado a 4 bits de Unsloth (`unsloth/gemma-2-9b-bnb-4bit`) y se entrena mediante SFT (supervised fine-tuning) sobre el dataset propio `lucianosb/cetacean-ptbr`, con el objetivo de mejorar el rendimiento en tareas de generación de texto y comprensión en portugués (especialmente portugués de Brasil).

El modelo resuelve el problema de la baja cobertura del portugués en los LLM de propósito general: al partir de Gemma 2 y ajustarlo con datos en portugués, mejora en benchmarks específicos del idioma como ENEM, BLUEX, OAB o Assin2. Con 9.241.705.984 parámetros reales (según safetensors) y un repositorio de 18,6 GB, es un modelo de tamaño medio que puede desplegarse en hardware relativamente asequible.

Es relevante ahora porque demuestra el patrón de adaptación lingüística de un modelo abierto potente (Gemma 2) a un idioma concreto con recursos limitados, y porque publica resultados verificables en el Open Portuguese LLM Leaderboard. El autor advierte que el modelo es "hablador": sus respuestas tienden a ser largas y no siempre objetivas por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2) |
| Parametros totales | 9.241.705.984 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Gemma 2) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el modelo base se entreno desde una version bnb-4bit |
| Idiomas soportados | portugues (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Boto-9B es un fine-tuning supervisado (SFT) de Gemma 2 9B, un transformer decoder-only. El entrenamiento se realizo con las librerias Unsloth y TRL, partiendo del checkpoint `unsloth/gemma-2-9b-bnb-4bit` (Gemma 2 9B cuantizado a 4 bits con bitsandbytes). El dataset de ajuste es `lucianosb/cetacean-ptbr`, un corpus en portugues creado por el autor; no se especifica en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO posteriores al SFT.

La innovacion principal es la adaptacion linguistica: se toma un modelo base multilingue de alto rendimiento y se especializa en portugues mediante SFT. No se documentan en la informacion disponible tecnicas adicionales como decodificacion especulativa o atención lineal. El tag `endpoints_compatible` sugiere compatibilidad con Text Generation Inference (TGI) para despliegue.

## Capacidades

- Generacion de texto conversacional en portugues, con respuestas tendentes a la extension (el autor lo describe como "hablador").
- Razonamiento y respuesta a preguntas de tipo examen (ENEM, OAB, BLUEX) en portugues.
- Inferencia de relaciones textuales (NLI/RTE) y similitud semantica (STS) evaluadas en Assin2 y FaQuAD.
- Clasificacion de texto en portugues: deteccion de discurso de odio (HateBR, PT Hate Speech) y analisis de sentimiento (tweetSentBR).
- Capacidades multilingues limitadas al portugues segun la model card; no se declaran otros idiomas.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Atencion al cliente en portugues: el modelo puede gestionar conversaciones multi-turno en portugues de Brasil; su tendencia a respuestas largas encaja en contextos donde se busca explicacion detallada, aunque requiere control de longitud en produccion.
- Generacion de contenido editorial en portugues: redaccion de articulos, resumenes o material divulgativo, aprovechando su ajuste sobre corpus en portugues.
- Preparacion de examenes (ENEM, OAB): generacion de explicaciones y respuestas razonadas a preguntas de examen, respaldado por sus resultados en esos benchmarks.
- Analisis de sentimiento y moderacion de contenido: clasificacion de tweets y deteccion de discurso de odio en portugues, con resultados medidos en tweetSentBR, HateBR y PT Hate Speech.
- Similitud semantica y deteccion de parafrasis: uso en tareas de comparacion de textos y deduplicacion de contenido en portugues (Assin2 STS, Assin2 RTE).
- Investigacion en NLP en portugues: como baseline ajustado para experimentos de adaptacion linguistica y evaluacion en el Open Portuguese LLM Leaderboard.
- Prototipado rapido de asistentes conversacionales en portugues: al ser desplegable con TGI y tener pesos en safetensors, se integra en pipelines de inferencia estandar.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el Open Portuguese LLM Leaderboard:

| Benchmark | Metrica | Valor | Few-shot |
|---|---|---|---|
| ENEM Challenge (No Images) | accuracy | 75,02 | 3 |
| BLUEX (No Images) | accuracy | 63,28 | 3 |
| OAB Exams | accuracy | 54,40 | 3 |
| Assin2 RTE | f1-macro | 89,38 | 15 |
| Assin2 STS | pearson | 76,59 | 15 |
| FaQuAD NLI | f1-macro | 56,86 | 15 |
| HateBR Binary | f1-macro | 77,88 | 25 |
| PT Hate Speech Binary | f1-macro | 61,51 | 25 |
| tweetSentBR | f1-macro | 61,11 | 25 |

No se han publicado en la informacion disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K, ni comparaciones directas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 9,2B parametros, en FP16 se requieren aproximadamente 18-19 GB, y en cuantizacion de 4 bits en torno a 6-7 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: A100 o H100 para FP16 sin cuantizar; RTX 4090 (24 GB) para FP16 ajustado o cuantizaciones de 8 bits.
- Cabe en GPU de consumo: si, en tarjetas con 8-12 GB o mas usando cuantizacion de 4 u 8 bits (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4090).
- Opciones de despliegue: Text Generation Inference (TGI, por el tag `endpoints_compatible`), transformers, llama.cpp/Ollama mediante conversion a GGUF (no se proporcionan pesos GGUF oficiales en la informacion disponible), vLLM.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Boto-9B | 9,24B | no disponible | Apache 2.0 | Fine-tuning de Gemma 2 9B para portugues |
| Gemma 2 9B (base) | 9,24B | no disponible | Gemma license | Modelo general multilingue |
| Tucano (modelos en portugues) | variable | no disponible | variable | LLM ajustados para portugues |
| Sabia (modelos en portugues) | variable | no disponible | variable | LLM ajustados para portugues |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada; no se aportan resultados de otros modelos en los mismos benchmarks.

## Limitaciones y advertencias

- El autor advierte que no se implementaron mecanismos de moderacion de contenido; el modelo puede reproducir estereotipos sociales de cultura, genero, etnia, raza o edad presentes en los datos de entrenamiento.
- Riesgo de alucinacion inherente a los LLM de generacion de texto; el autor indica que el modelo no comprende ni interpreta el contenido como un humano.
- Las respuestas tienden a ser largas y no siempre objetivas por defecto ("hablador"), lo que puede requerir control de longitud y prompts de sistema en produccion.
- Cobertura linguistica limitada al portugues; no se declaran capacidades en otros idiomas.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false`).
- Aunque la licencia es Apache 2.0, el modelo deriva de Gemma 2, cuyos terminos de uso pueden imponer condiciones adicionales; conviene revisar la licencia del modelo base antes de uso comercial.
- No se documenta longitud de contexto oficial ni soporte de tool calling, lo que limita su uso en pipelines de agentes complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lucianosb/boto-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/lucianosb/cetacean-ptbr
- Modelo base (Unsloth, 4-bit): https://huggingface.co/unsloth/gemma-2-9b-bnb-4bit
- Open Portuguese LLM Leaderboard: https://huggingface.co/spaces/eduagarcia/open_pt_llm_leaderboard?query=lucianosb/boto-9B
- Gemma 2 (modelo base original): https://huggingface.co/google/gemma-2-9b
