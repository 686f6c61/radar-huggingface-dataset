# massivetexts/ocsai2-qwen-9B-paper-lora

## Resumen

Ocsai 2 (Qwen 3.5 9B), paper split, es un adaptador LoRA de rango 64 publicado por massivetexts que convierte al modelo base Qwen/Qwen3.5-9B en un evaluador automatico de originalidad para pruebas de creatividad (Alternate Uses Task y tareas similares). El modelo puntua respuestas en una escala de 1.0 a 5.0 en once idiomas, replicando juicios humanos de originalidad mediante una lectura probabilistica de la salida del LLM en lugar de generacion libre.

El entrenamiento se realizo sobre 155.612 ejemplos (4.744 de validacion) derivados de estudios previos de pensamiento divergente, con 101.063 respuestas unicas en once idiomas rescaladas a la escala 1-5. El adaptador pesa 0,7 GB y se distribuye bajo licencia Apache 2.0. Su relevancia radica en que permite evaluar creatividad a escala sin depender de APIs de terceros, con un rendimiento reportado de r = 0,801 (Pearson) y RMSE 0,486 en el conjunto de test de 14.486 respuestas, muy cercano al fine-tune de GPT-4.1-mini (r = 0,824).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 64) sobre Qwen/Qwen3.5-9B (transformer decoder-only) |
| Parametros totales | No disponible (base de 9B + adaptador LoRA de 0,7 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No especificados en la model card; existe copia fusionada en 8 bits |
| Idiomas soportados | en, es, fr, de, it, nl, pl, ru, ar, zh, he |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 64 sobre el modelo base Qwen/Qwen3.5-9B. No modifica la arquitectura del base; se aplica mediante PEFT y requiere cargar el modelo Qwen3.5-9B en bf16 y montar el adaptador encima con `PeftModel.from_pretrained`. Para servir en produccion, el autor ofrece una copia fusionada en 8 bits en `massivetexts/ocsai2-qwen-9B-paper`.

El entrenamiento utiliza los splits de entrenamiento del dataset Ocsai 2 (155.612 ejemplos, 4.744 de validacion), construidos a partir de 101.063 respuestas humanas unicas de 13 estudios de pensamiento divergente (Acar et al. 2024, Beaty et al. 2018, Silvia et al. 2008/2009/2017, entre otros), cada fuente reescalada a la escala 1-5. Solo la tarea Alternate Uses es multilingue; las otras cuatro tareas son solo en ingles. Ocsai 2 es un metodo cross-lingual: las respuestas se traducen automaticamente, las que expresan la misma idea se agrupan entre idiomas y cada grupo recibe una unica puntuacion, de modo que la misma idea obtiene el mismo valor en cualquier idioma.

La innovacion clave esta en la lectura de la puntuacion: no se genera texto y se parsea, sino que se calcula la log-probabilidad de los 41 candidatos de puntuacion (1.0 a 5.0 en decimas, tres tokens cada uno) y se combinan. La metrica principal es weighted@5 (media ponderada por probabilidad de los cinco candidatos mas probables), acompanada de confidence (masa de probabilidad top-5) y top-1 (el candidato mas probable). Se usa `enable_thinking=False` en la plantilla de chat y un prompt de dos mensajes (system + user) generado por `Ocsai2_Prompter`.

## Capacidades

- Puntuacion de originalidad en escala 1.0-5.0 (en decimas) para pruebas de creatividad como Alternate Uses.
- Evaluacion multilingue en once idiomas, con alineacion cross-lingual de ideas.
- Acepta subconjuntos arbitrarios del prompt (ACTION, TASK, PROMPT, TASK QUESTION, LANGUAGE, RESPONSE); basta con TASK o TASK QUESTION.
- Salida probabilistica interpretable: weighted@5, top-1 y confianza basada en masa top-5.
- Modo de conversacion con plantilla de chat de Qwen (`enable_thinking=False`).
- No es un modelo generativo de creatividad: puntua respuestas, no las produce.
- No se reporta soporte de tool calling, agentes ni vision.

## Casos de uso

- Evaluacion automatica de pruebas de creatividad en investigacion: sustituye o reduce el coste de jueces humanos en estudios de pensamiento divergente, con r = 0,801 frente a las puntuaciones humanas en el conjunto de test.
- Scoring a gran escala en plataformas educativas: evaluar las respuestas de alumnos a tareas de usos alternativos de forma instantanea y en once idiomas sin depender de APIs de terceros.
- Investigacion cross-lingual: comparar la originalidad de respuestas equivalentes en distintos idiomas gracias a la alineacion de ideas del entrenamiento.
- Reproduccion de resultados academicos: el split "paper" replica el split reportado en el articulo, permitiendo reproducir las cifras publicadas.
- Filtrado de datasets de creatividad: puntuar y priorizar respuestas originales frente a las convencionales al construir corpora de entrenamiento para modelos generativos.
- Evaluacion comparativa de sistemas de IA generativa: puntuar la originalidad de salidas de distintos LLMs bajo una misma escala humana, util en benchmarking interno.
- HERRAMIENTA self-hosted en GPU propia: el adaptador (0,7 GB) con el base 9B en bf16 o la copia fusionada en 8 bits permite despliegue local sin enviar datos a servicios externos.
- Evaluacion de tareas de usos inusuales en I+D de producto: medir la calidad de ideas generadas en talleres de ideacion y priorizar candidatas.

## Benchmarks y rendimiento

Resultados en el conjunto de test de 14.486 respuestas (escala 1-5, una sola ejecucion, una semilla):

| Metrica | Pearson r | RMSE |
|---|---:|---:|
| weighted@5 (reportada) | 0,801 | 0,486 |
| top-1 | 0,766 | 0,539 |
| GPT-4.1-mini Ocsai 2 (referencia) | 0,824 | 0,461 |

Desglose por idioma (weighted@5): ingles r = 0,841, RMSE 0,467 (n = 5.701); italiano r = 0,65, RMSE 0,57 (n = 1.229); espanol r = 0,63, RMSE 0,47 (n = 91); hebreo r = 0,63, RMSE 0,79 (n = 123); arabe r = 0,35, RMSE 0,97 (n = 113).

## Requisitos de hardware

- VRAM estimada: ~18-20 GB para el base Qwen3.5-9B en bf16 con el adaptador; ~9-10 GB con la copia fusionada en 8 bits; ~6-7 GB con cuantizacion 4 bits (no oficial).
- GPU recomendadas: A100, H100, L40S, RTX 4090 o RTX 6000 Ada para bf16; GPUs de 8-12 GB con la version fusionada en 8 bits o cuantizada.
- Cabe en GPU consumer de gama alta (RTX 4090, RTX 3090) en bf16; en 8 bits entra en RTX 4070/4080 o similares.
- Despliegue: transformers + PEFT segun el autor; la copia fusionada puede servirse con vLLM/TGI; para el adaptador se recomienda la copia fusionada en servidores.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento (test 14.486) |
|---|---|---|---|---|---|
| Ocsai 2 Qwen 3.5 9B LoRA (este) | 9B + LoRA r64 | no disponible | apache-2.0 | Hugging Face | r = 0,801, RMSE 0,486 |
| Ocsai 2 GPT-4.1-mini | propietario | no disponible | propietaria | API cerrada | r = 0,824, RMSE 0,461 |
| Ocsai 2 Gemma 4 31B | 31B | no disponible | no disponible | Hugging Face | sin resultado publicado en este conjunto |
| Ocsai 2 Qwen 3.5 9B merged 8-bit | 9B | no disponible | apache-2.0 | Hugging Face | misma asi que el adaptador |

## Limitaciones y advertencias

- Idiomas con poco datos nativos: arabe (r = 0,35), espanol (r = 0,63), hebreo (r = 0,63) e italiano (r = 0,65) tienen una concordancia notablemente menor que el ingles (0,841), y los tamanos de test son pequenos en arabe, espanol y hebreo.
- Tareas no vistas: la concordancia baja en tipos de tarea no presentes en entrenamiento; no hay resultado especifico publicado para este modelo en esas tareas. Verificar con juicios humanos antes de confiar en las puntuaciones.
- Una sola ejecucion por modelo: no se ha medido la varianza entre semillas.
- Riesgo de alucinacion: como evaluador probabilistico, la lectura errónea del prompt (p. ej. sin TASK ni TASK QUESTION) degrada la puntuacion; la salida debe interpretarse con la lectura log-probabilistica, no como generacion de texto.
- Las puntuaciones estiman juicios humanos de originalidad; no son una medida de una persona.
- La licencia Apache 2.0 permite uso comercial, pero el marco original Open Creativity Scoring no sirve este modelo; el autor recomienda uso self-hosted.
- Para servir en produccion es necesario usar la copia fusionada 8-bit; el repositorio contiene solo el adaptador LoRA.
- Zona horaria/region: region US en la metadata de Hugging Face.

## Enlaces

- Adaptador LoRA en Hugging Face: https://huggingface.co/massivetexts/ocsai2-qwen-9B-paper-lora
- Copia fusionada 8-bit: https://huggingface.co/massivetexts/ocsai2-qwen-9B-paper
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de codigo Ocsai: https://github.com/massivetexts/ocsai
- Archivo del prompter: https://github.com/massivetexts/ocsai/blob/main/ocsai/prompter/ocsai2_prompter.py
- Guia de self-hosting: https://github.com/massivetexts/ocsai/blob/main/docs/self-hosting-ocsai2.md
