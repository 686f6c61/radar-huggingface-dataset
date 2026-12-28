# faseeh45345/qwen2.5-0.5b-urdu-cpt-sft

## Resumen

`faseeh45345/qwen2.5-0.5b-urdu-cpt-sft` es un modelo de lenguaje conversacional bilingue urdu-ingles derivado de Qwen/Qwen2.5-0.5B mediante un proceso en dos fases: entrenamiento continuado (continual pre-training, CPT) sobre urdu con repeticion de datos en ingles y posterior ajuste por instrucciones (SFT) en formato ChatML. Lo desarrolla un equipo del curso CS 417 de NUST SEECS liderado por Muhammad Faseeh, con el checkpoint entrenado por Muhammad Saad Hussain y Muhammad Ali Usman, y publicado como espejo de un repositorio original.

El modelo resuelve un problema concreto: el modelo base Qwen2.5-0.5B tiene un soporte limitado de urdu, y este fine-tuning mejora de forma medible la perplejidad en urdu (de 11,37 a 5,89 en la comparativa interna del autor) y la consistencia de idioma en las respuestas (97 % en urdu y 100 % en ingles), reduciendo ademas los bucles degenerados de 28 a 1 sobre 60 respuestas. Con 494 millones de parametros, es un modelo pequeno pensado para entornos con recursos muy limitados y para experimentacion academica.

Es relevante ahora porque demuestra un flujo reproducible de adaptacion linguistica de bajo coste (LoRA + CPT + SFT) sobre un modelo de 0,5B, aunque el propio autor lo califica de experimental y no apto para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantizacion estandar de llama.cpp/GGUF y bitsandbytes, no documentado por el autor) |
| Idiomas soportados | Urdu (ur) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 1,0 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B, un transformer decoder-only de 494 millones de parametros. El entrenamiento se divide en dos fases. En la fase de CPT se aplico LoRA con rango 64 sobre todas las capas lineales: 10 millones de tokens con un 75 % en urdu, seguidos de 30 millones de tokens no vistos (40 millones en total), con repeticion de datos en ingles procedentes de FineWeb-Edu para mitigar el olvido catastrofico. En la fase de SFT se usaron 30.000 filas bilingues en formato ChatML (61 % en urdu), 2 epocas, LoRA con tasa de aprendizaje 2e-4 y calculo de perdida solo sobre los tokens del asistente. Antes del SFT se inicializo el embedding de `<|im_end|>` para que el modelo aprenda a detenerse, y el adaptador LoRA se fusiono en los pesos finales.

Como innovacion practica destacable, el ajuste del token de fin de turno y la mezcla de datos en ingles con repeticion reducen el bucle degenerativo tipico de modelos pequenos entrenados en idiomas de bajos recursos. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en urdu e ingles.
- Consistencia de idioma: responde en el idioma del prompt (97 % en urdu, 100 % en ingles segun la evaluacion del autor).
- Razonamiento basico y respuesta a preguntas factuales, con precision limitada en hechos sobre urdu.
- Seguimiento de instrucciones en formato ChatML con rol de sistema, usuario y asistente.
- Capacidad multilingue limitada a los dos idiomas del entrenamiento.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento explicito ni vision o audio.

## Casos de uso

- Asistente conversacional de bajo coste en urdu: puede desplegarse en entornos con poca VRAM para mantener conversaciones multi-turno en urdu e ingles, aprovechando el formato ChatML y la consistencia de idioma medida por el autor.
- Traduccion y reescritura informal urdu-ingles: util para preprocesar o normalizar texto bilingue en aplicaciones de moderacion o clasificacion previa a modelos mayores.
- Prototipado academico de adaptacion linguistica: sirve como referencia reproducible de un pipeline CPT + SFT con LoRA sobre un modelo de 0,5B.
- Generacion de respuestas cortas en chatbots de nicho: adecuado para demos o entornos educativos donde el coste computacional es la restriccion principal.
- Filtrado y etiquetado de datos en urdu: puede generar descripciones o reformulaciones breves para aumentar datasets de entrenamiento.
- Evaluacion comparativa de tecnicas de fine-tuning: por su tamano reducido, permite iterar rapidamente sobre hiperparametros y estrategias de mezcla de datos.

## Benchmarks y rendimiento

El autor publica una evaluacion interna comparando este checkpoint con su ejecucion corta previa (hax-x/qwen2.5-0.5b-urdu-en-chat) sobre el mismo conjunto de pruebas:

| Metrica | Short run | Este modelo |
|---|---|---|
| Perplejidad en urdu | 11,37 | 5,89 |
| Perplejidad en ingles | 13,24 | 14,62 |
| Coincidencia de idioma (prompts urdu / ingles) | 93 % / 93 % | 97 % / 100 % |
| Respuestas en bucle (de 60) | 28 | 1 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1 GB de pesos mas overhead de activaciones y cache KV, en torno a 1,5-2 GB.
- En cuantizacion de 8 bits: aproximadamente 0,5-1 GB de VRAM; en 4 bits, menos de 1 GB.
- Cabe en cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en GPUs integradas o CPU.
- Opciones de despliegue: transformers (ejemplo oficial en la model card), llama.cpp/Ollama tras conversion a GGUF, vLLM y TGI (soporte estandar para Qwen2).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera generacion en tiempo real en GPU de consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| faseeh45345/qwen2.5-0.5b-urdu-cpt-sft | 494 M | No disponible | ur, en | Apache 2.0 | CPT + SFT en urdu; experimental |
| Qwen/Qwen2.5-0.5B | 494 M | 32.768 tokens (segun documentacion de Qwen2.5) | Multilingue (sin urdu destacado) | Apache 2.0 | Modelo base; peor perplejidad en urdu segun el autor |
| hax-x/qwen2.5-0.5b-urdu-en-chat | 494 M | No disponible | ur, en | No disponible | Ejecucion corta del mismo equipo; perplejidad en urdu 11,37 |

## Limitaciones y advertencias

- Precision factual debil en urdu: el autor advierte que el modelo puede nombrar mal capitales u otros hechos.
- Modelo experimental: el propio autor indica explicitamente que no es apto para produccion.
- Perplejidad en ingles ligeramente peor que la ejecucion corta (14,62 frente a 13,24), lo que sugiere cierto olvido parcial tras el CPT.
- Contexto maximo no documentado; no se recomienda asumir ventanas largas.
- Sesgos: no se documenta analisis de sesgos; al entrenarse con FineWeb-Edu y datos en urdu, puede heredar sesgos de esas fuentes.
- Riesgo de alucinacion en preguntas factuales, especialmente fuera de los dominios vistos en SFT.
- Licencia Apache 2.0 permite uso comercial, pero la calidad del modelo desaconseja su uso en produccion sin evaluacion adicional.
- Repositorio con 0 descargas y 0 likes; es un espejo de un proyecto academico, sin mantenimiento documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/faseeh45345/qwen2.5-0.5b-urdu-cpt-sft
- Repositorio original: https://huggingface.co/Saadktk/qwen2.5-0.5b-urdu-cpt-sft
- Codigo del proyecto: https://github.com/M-Saad-Hussain-Khattak/urdu-english-qwen-llm
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
