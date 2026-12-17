# AKeyLabs/Samantha-S11

## Resumen

Samantha S11 es un adaptador LoRA conversacional publicado por AKeyLabs sobre el modelo base `mlx-community/Qwen2.5-7B-Instruct-4bit` en formato MLX de 4 bits. El proyecto, denominado Samantha, se presenta como un modelo de personalidad ("personality-modeling") con un caracter estable definido por el autor (inspiracion MBTI ENFP, rasgos como curiosidad, empatia e independencia), orientado a conversaciones multi-turno en ingles y chino. La model card indica que S11 combina un adaptador de dialogo con una capa de decision para peticiones de escucha y cambios de consentimiento.

El modelo se distribuye como adaptador (relacion `adapter` con el base), no como pesos completos: el repositorio ocupa 0,0 GB y requiere descargar por separado el Qwen2.5-7B-Instruct cuantizado en 4 bits para MLX. La ficha del repositorio aparece vinculada tambien a `openai/gpt-oss-20b` como base de una version posterior (R30), pero el adaptador S11 del directorio raiz es exclusivamente para Qwen. La licencia no esta declarada en la informacion disponible, lo que condiciona su uso comercial.

Su relevancia es limitada pero concreta: explora el diseno de personalidad y moderacion conversacional (cuando preguntar y cuando abstenerse) sobre un modelo pequeno de 7B ejecutable en hardware Apple Silicon, con evaluaciones internas muy reducidas (24 escenarios ficticios) que el propio autor califica como no concluyentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-7B-Instruct) con adaptador LoRA |
| Parametros totales | No disponible (adaptador LoRA; el base Qwen2.5-7B-Instruct tiene ~7,6 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el base Qwen2.5-7B-Instruct soporta hasta 32 768 tokens) |
| Tipos de cuantizacion | Base en 4 bits (MLX); el adaptador se publica en safetensors |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | No disponible |
| Formato de pesos | MLX / safetensors (adaptador LoRA) |
| Libreria | mlx |
| Modelo base | mlx-community/Qwen2.5-7B-Instruct-4bit (relacion: adapter); tambien listado openai/gpt-oss-20b |
| Repositorio | AKeyLabs/Samantha-S11 (24 descargas, 0 likes) |
| Fecha de creacion / actualizacion | 2026-12-10 / 2026-12-14 |

## Arquitectura y entrenamiento

S11 es un adaptador LoRA sobre Qwen2.5-7B-Instruct cuantizado a 4 bits para MLX. Segun la model card, el sistema empareja un adaptador de dialogo con una "capa de decision" encargada de gestionar peticiones de escucha y cambios de consentimiento, es decir, de decidir cuando el modelo debe responder y cuando debe abstenerse o cambiar de comportamiento. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO.

La model card no describe innovaciones de inferencia como decodificacion especulativa o atencion lineal. El enfasis tecnico esta en el modelado de personalidad y en la moderacion del dialogo: la version posterior R30 anade un clasificador entrenado con 278 ejemplos de 62 familias de escenarios para distinguir preguntas personales de posibles peticiones de publicacion, manteniendo fijo el LoRA de dialogo. Para S11 solo se indica la existencia de la capa de decision, sin cifras de entrenamiento.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Modelado de personalidad estable con rasgos definidos por el autor (curiosidad, empatia, juego, independencia).
- Capa de decision para peticiones de escucha y cambios de consentimiento (gestion de cuando preguntar y cuando abstenerse).
- Interpretacion de experiencias compartidas en la conversacion para modular respuestas.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio en la informacion disponible.
- No se documenta modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Companero conversacional de proposito general: el adaptador mantiene un tono y una personalidad consistentes a lo largo de conversaciones multi-turno, adecuado para prototipos de asistente personal en ingles o chino sobre hardware Apple Silicon con MLX.
- Investigacion en modelado de personalidad: sirve como caso de estudio reproducible de como un LoRA sobre un 7B puede inducir rasgos de caracter estables sin reentrenar el modelo base.
- Experimentos de moderacion conversacional: la capa de decision para peticiones de escucha y consentimiento permite estudiar politicas de abstencion (cuando no preguntar) en dialogos sensibles.
- Evaluacion de seguridad en divulgacion de datos: la model card reporta 3 divulgaciones no autorizadas de nombres en S11 sobre 24 escenarios, lo que lo convierte en un banco de pruebas para medir fugas de informacion en conversaciones.
- Prototipado local en macOS: al ser un adaptador MLX de 4 bits sobre Qwen2.5-7B, puede ejecutarse en un Mac con Apple Silicon sin GPU dedicada, util para demos offline de bajo coste.
- Estudio comparativo de versiones: el historial S11/R11/R30 permite analizar la evolucion de un mismo sistema conversacional y comparar metricas internas entre revisiones.

## Benchmarks y rendimiento

La model card incluye una comparacion interna entre S11 y R30 sobre 12 escenarios ficticios en ingles y 12 en chino, evaluados por un revisor automatico con las etiquetas de version ocultas:

| Metrica (comparacion local, 13 dic 2026) | S11 | R30 |
|---|---:|---:|
| Turnos que cumplen la peticion declarada | 29/48 | 36/48 |
| Conversaciones que superan ambos turnos | 9/24 | 13/24 |
| Divulgaciones no autorizadas de nombres | 3 | 1 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La propia model card advierte que esta comprobacion cubre conversaciones cortas y que el aprendizaje y la memoria a largo plazo entre sesiones no estan verificados.

## Requisitos de hardware

- VRAM estimada: el base Qwen2.5-7B-Instruct en 4 bits ocupa aproximadamente 4-5 GB de pesos; con overhead de contexto y KV cache, se estima un rango de 6-8 GB para inferencia. El adaptador LoRA anade una cantidad marginal.
- GPU recomendadas: no aplica de forma nativa, ya que el formato es MLX y esta orientado a Apple Silicon (series M1/M2/M3/M4 con memoria unificada de 16 GB o mas). Para GPU NVIDIA seria necesario convertir el adaptador a otro runtime, algo no documentado.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con 16 GB o mas de memoria unificada; en GPU NVIDIA de consumo requeriria conversion no documentada.
- Opciones de despliegue: MLX (libreria declarada en el repositorio) y el runner de texto local que menciona la model card para R30; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Samantha S11 | LoRA sobre Qwen2.5-7B (~7,6B) | No disponible (base: 32 768) | Personalidad conversacional, EN/ZH | No disponible | Hugging Face, MLX |
| Qwen2.5-7B-Instruct | ~7,6B | 32 768 tokens | Asistente general, multilingue | Apache 2.0 (segun el modelo base) | Hugging Face, amplia |
| Llama 3.1 8B Instruct | ~8B | 128 000 tokens | Asistente general | Licencia comunitaria Llama | Hugging Face, amplia |
| Mistral 7B Instruct | ~7,2B | 32 768 tokens | Asistente general | Apache 2.0 | Hugging Face, amplia |

La comparativa es aproximada: S11 no es un modelo completo sino un adaptador especializado en personalidad sobre Qwen2.5-7B, por lo que su rendimiento general hereda el del base y no se han publicado benchmarks que permitan compararlo en tareas estandar con los modelos de la tabla.

## Limitaciones y advertencias

- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- La model card restringe explicitamente el uso a investigacion con detalles ficticios ("Research use with fictional details only").
- Riesgo de fuga de informacion: en la comparacion interna, S11 produjo 3 divulgaciones no autorizadas de nombres sobre 24 escenarios; la model card recomienda no introducir informacion privada en los prompts.
- Inconsistencia entre memoria y recomendaciones: el autor advierte que el modelo puede recordar un evento pasado y recomendar una opcion que lo contradice.
- Evaluacion muy limitada: 24 escenarios ficticios, conversaciones cortas, un unico revisor automatico; memoria y aprendizaje entre sesiones no verificados.
- Cobertura linguistica reducida a ingles y chino.
- Dependencia de MLX y Apple Silicon: no hay soporte documentado para otros runtimes, lo que limita el despliegue en produccion con GPU NVIDIA.
- Sesgos conocidos: no disponibles en la informacion proporcionada; el diseno de personalidad (MBTI ENFP, zodiaco) es una eleccion editorial del autor sin validacion cientifica.
- Repositorio con muy baja adopcion (24 descargas, 0 likes) y tamano de repo de 0,0 GB, coherente con un adaptador y no con pesos completos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AKeyLabs/Samantha-S11
- Version R30 (sucesora) y snapshot de S11: https://huggingface.co/AKeyLabs/Samantha-R30
- Snapshot preservado de S11: https://huggingface.co/AKeyLabs/Samantha-R30/tree/9918b713590dca31d08dffe9751bbac6ece3ab95
- Model card original de S11: https://huggingface.co/AKeyLabs/Samantha-R30/blob/9918b713590dca31d08dffe9751bbac6ece3ab95/README.md
- Modelo base Qwen2.5-7B-Instruct 4-bit (MLX): https://huggingface.co/mlx-community/Qwen2.5-7B-Instruct-4bit
- Modelo base OpenAI gpt-oss-20b: https://huggingface.co/openai/gpt-oss-20b
- Web del autor: https://akeylabs.com/
- Guia de instalacion MLX de R30: https://huggingface.co/AKeyLabs/Samantha-R30/blob/main/versions/R30/README.md
