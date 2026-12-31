# aofusa/jp-tiny-chat-poc-qwen35-08b-jis1-pruned

## Resumen

`aofusa/jp-tiny-chat-poc-qwen35-08b-jis1-pruned` es una prueba de concepto (PoC) de un modelo de chat en japones derivado de `Qwen/Qwen3.5-0.8B` mediante extraccion del modulo de texto y poda del vocabulario a 12.288 tokens restringidos al conjunto JIS de nivel 1 y a la codificacion CP932. Lo desarrolla el usuario `aofusa` y esta orientado a conversaciones cotidianas en japones de hasta 140 caracteres, con una tasa de cumplimiento JIS1/CP932 del 100,0 % declarada por el autor.

El modelo conserva 510,7 millones de parametros (frente a los 0,8B del modelo base) y se distribuye en safetensors (974,1 MB) y GGUF (311,0 MB en Q4_K_M). Su relevancia radica en explorar un compromiso extremo entre reduccion de vocabulario, restriccion de juego de caracteres y capacidad conversacional en un modelo que cabe en hardware muy modesto, asi como en el uso de datos sinteticos generados por `google/gemma-4-31B-it` para destilar el comportamiento conversacional.

Se trata de un modelo experimental con descargas y likes nulos en el momento de la consulta, sin pipeline declarado en el Hub, y explicitamente no apto para codigo, conocimiento especializado, generacion long-form ni idiomas distintos del japones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de texto (`qwen3_5_text`, extraccion text-only del base Qwen3.5-0.8B) |
| Parametros totales | 510.696.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (311,0 MB); safetensors en punto flotante (974,1 MB) |
| Idiomas soportados | japones (ja) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |
| Vocabulario | 12.288 tokens (poda JIS de nivel 1 / CP932) |
| Tamano del repo | 1,3 GB |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-0.8B` (licencia Apache 2.0), del que se extrae unicamente el submodelo de texto y se reduce el vocabulario a 12.288 tokens limitados al conjunto JIS de nivel 1 y a CP932. La arquitectura resultante es un transformer de tipo `qwen3_5_text` con 510,7 millones de parametros, sin modulo de vision ni capacidad multimodal. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

El ajuste conversacional se realizo mediante destilacion con datos sinteticos de chat en japones generados por `google/gemma-4-31B-it` (Apache 2.0). Para la inferencia en GGUF con `llama-server` u otros motores compatibles, el autor incluye `banned_output_token_ids.json`, que contiene 178 fragmentos de bytes compatibles de ByteLevel BPE; su aplicacion como `logit_bias` con valor -100 permite suprimir de forma estricta la salida de bytes fuera de JIS1. No se detallan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en japones para turnos cortos (objetivo de 140 caracteres o menos).
- Restriccion estricta del juego de caracteres a JIS nivel 1 / CP932, con tasa de cumplimiento del 100,0 % declarada.
- Capacidad de mantener dialogos multi-turno breves, aunque con deriva observada en los ejemplos de la model card (aparicion de marcas de rol mal formadas como `assistanf`).
- No soporta generacion de codigo, conocimiento especializado, textos largos ni idiomas extranjeros, segun la propia advertencia del autor.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision, audio o modo de razonamiento extendido: no disponibles.

## Casos de uso

- Prototipado de asistentes conversacionales japoneses en entornos con restricciones de codificacion CP932: el modelo garantiza salida dentro de JIS1, lo que simplifica su integracion en sistemas heredados que solo aceptan ese juego de caracteres.
- Evaluacion de tecnicas de poda de vocabulario: sirve como banco de pruebas para medir el impacto de reducir el vocabulario a 12.288 tokens sobre tareas de comprension y dialogo (JCommonsenseQA, JGLUE JNLI, JMMLU).
- Despliegue en dispositivos de borde o CPU: con 311,0 MB en GGUF Q4_K_M y 167,3 tok/s medidos en el propio banco del autor, es viable en Raspberry Pi, mini-PC o moviles con `llama.cpp`.
- Generacion de respuestas cortas para chat de atencion al cliente de bajo riesgo: dialogos de saludo, confirmaciones y small talk de hasta 140 caracteres donde no se requiere conocimiento factual.
- Investigacion sobre destilacion con datos sinteticos: permite estudiar la transferencia de estilo conversacional desde un modelo grande (`gemma-4-31B-it`) a un modelo de 0,5B con vocabulario restringido.
- Filtrado previo o generacion de plantillas en pipelines de datos japoneses: util para producir texto de relleno o respuestas de ejemplo dentro de JIS1 sin coste de inferencia apreciable.
- Base para experimentos de ajuste fino posterior (Stage 2) sobre un vocabulario reducido, aprovechando que el checkpoint es pequeno y entrenable en una sola GPU consumer.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (PoC):

| Metrica | Valor |
|---|---|
| JIS1 / CP932 cumplimiento | 100,0 % |
| Respuestas de 140 caracteres o menos | 40,0 % |
| GGUF Q4_K_M: JIS1 | 100,0 % |
| GGUF Q4_K_M: <=140 caracteres | 100,0 % |
| GGUF Q4_K_M: velocidad | 167,3 tok/s |
| JCommonsenseQA | 47,0 % |
| JGLUE JNLI | 15,0 % |
| JMMLU (extracto) | 32,0 % |
| Japanese MT-Bench (conversacional, juez Gemma4-31B) | 2,6 / 10,0 |

Comparacion con modelos de referencia bajo el mismo arnes, segun el autor:

| Modelo | JComQA | JNLI | JMMLU | MT-Bench |
|---|---|---|---|---|
| `ref_gemma4_31b_it` | 97,0 % | 81,0 % | 83,0 % | 8,8 / 10 |
| `ref_lfm25_12b_jp` | 77,0 % | 28,0 % | 50,0 % | 4,3 / 10 |
| Este modelo (PoC) | 47,0 % | 15,0 % | 32,0 % | 2,6 / 10 |

No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,3-0,4 GB en GGUF Q4_K_M (fichero de 311,0 MB) y en torno a 1,0-1,2 GB en safetensors a precision completa (974,1 MB de pesos).
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM es suficiente; el modelo no requiere A100, H100 ni GPUs de datacenter.
- Cabe en GPU consumer: si, incluidas GTX 1650, RTX 3050, RTX 4060 y superiores; tambien es ejecutable en CPU.
- Opciones de despliegue: `llama.cpp` y `llama-server` (con `banned_output_token_ids.json` en `logit_bias`), Ollama y cualquier runtime compatible con GGUF; para safetensors, transformers con el tipo `qwen3_5_text`. No se documenta compatibilidad con vLLM o TGI.
- Latencia y throughput: 167,3 tok/s medidos por el autor sobre GGUF Q4_K_M, sin especificar el hardware empleado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento japones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `aofusa/jp-tiny-chat-poc-qwen35-08b-jis1-pruned` | 510,7 M | no disponible | JComQA 47,0 %, JNLI 15,0 %, JMMLU 32,0 %, MT-Bench 2,6/10 | Apache 2.0 | Hugging Face (0 descargas) |
| `Qwen/Qwen3.5-0.8B` (base) | 800 M aprox. | no disponible | no disponible | Apache 2.0 | Hugging Face |
| `ref_lfm25_12b_jp` | 1,2 B (etiqueta del autor) | no disponible | JComQA 77,0 %, JNLI 28,0 %, JMMLU 50,0 %, MT-Bench 4,3/10 | no disponible en la informacion | no disponible en la informacion |
| `ref_gemma4_31b_it` | 31 B | no disponible | JComQA 97,0 %, JNLI 81,0 %, JMMLU 83,0 %, MT-Bench 8,8/10 | Apache 2.0 | no disponible en la informacion |

La comparativa evidencia que la poda JIS1 reduce drasticamente el rendimiento en tareas de conocimiento y comprension frente a modelos japoneses mas grandes, compensando parcialmente con velocidad y cumplimiento estricto de codificacion.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; unicamente se documenta que el modelo esta limitado a japones y a un juego de caracteres reducido.
- Riesgo de alucinacion: alto en conocimiento factual, ya que JCommonsenseQA (47,0 %), JNLI (15,0 %) y JMMLU (32,0 %) indican un conocimiento muy limitado.
- Deriva de formato: los ejemplos de la model card muestran contaminacion de roles (`user`, `assistanf` mal escrita) y mezcla de turnos, lo que afecta a la limpieza de la salida en produccion.
- Limitacion de longitud: solo el 40,0 % de las respuestas respeta el limite de 140 caracteres en punto flotante; el GGUF Q4_K_M reporta el 100,0 %, dato no replicado en otros formatos.
- Contexto: no disponible, lo que impide garantizar manejo de conversaciones largas.
- Licencia: Apache 2.0, permisiva y compatible con uso comercial, pero el modelo es una prueba de concepto sin garantias y el autor advierte explicitamente de que no cubre codigo, conocimiento especializado, textos largos ni idiomas extranjeros.
- Caveat para produccion: requiere aplicar `logit_bias` sobre los 178 IDs de `banned_output_token_ids.json` para garantizar de forma estricta la salida JIS1; sin esa configuracion la restriccion de caracteres no esta asegurada.
- Coexistencia de variedades de japones: al tratarse de datos sinteticos, no se documenta cobertura de dialectos ni registros formales.
- Adopcion: 0 descargas y 0 likes en el Hub; no existe validacion por parte de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/aofusa/jp-tiny-chat-poc-qwen35-08b-jis1-pruned
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Generador de datos sinteticos mencionado: https://huggingface.co/google/gemma-4-31B-it
