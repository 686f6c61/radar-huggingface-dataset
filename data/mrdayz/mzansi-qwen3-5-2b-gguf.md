# mrDayz/Mzansi-Qwen3.5-2B-GGUF

## Resumen

Mzansi-Qwen3.5-2B-GGUF es una coleccion de cuantizaciones GGUF del modelo Mzansi-Qwen3.5-2B, un ajuste fino del modelo base Qwen/Qwen3.5-2B orientado a las once lenguas oficiales escritas de Sudafrica, ademas de jerga local y cambios de codigo entre idiomas (code-switching). Lo desarrolla el usuario mrDayz y esta pensado para ejecutarse en hardware muy limitado: PCs con 4 GB de RAM y procesadores Celeron, ordenadores antiguos de biblioteca y Raspberry Pi.

El modelo base cuenta con 1.942.653.248 parametros (aproximadamente 2B) y el autor distribuye las cuantizaciones con licencia Apache 2.0. La propuesta diferencial no es el tamano, sino la calibracion: el autor aplica una imatrix construida con las once lenguas sudafricanas y proteccion dinamica de tensores al estilo Unsloth (manteniendo `token_embd` y `output` en Q6_K) sobre pesos LoRA QAT int4 de Unsloth.

El resultado es un paquete de ficheros de entre 1,02 y 1,93 GB que, segun la model card, alcanza un pico de RSS de solo 1,31 GB en la variante UD-IQ4_XS, con velocidades de 27,6 tok/s en 2 hilos y 40,7 tok/s en 4 hilos en CPU pura. Es relevante para escenarios de despliegue offline en entornos con recursos muy escasos y para la cobertura de lenguas de bajos recursos (zu, xh, ss, nr, nso, tn, st, ts, ve) que rara vez estan bien representadas en modelos de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3.5-2B); no se detalla en la informacion disponible |
| Parametros totales | 1.942.653.248 (aproximadamente 2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | la model card usa `-c 4096` en el ejemplo de llama-server; no se especifica el maximo del modelo base |
| Tipos de cuantizacion | GGUF: UD-IQ4_XS, UD-Q4_K_XL, UD-IQ3_M, Q4_K_M, Q8_0 (imatrix de 11 lenguas + jerga sudafricana) |
| Idiomas soportados | en, af, zu, xh, ss, nr, nso, tn, st, ts, ve (mas jerga local y code-switching) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp y Ollama) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del base Qwen/Qwen3.5-2B, un transformer decoder-only de aproximadamente 2B parametros. La model card no detalla la arquitectura interna del base (atencion, capas, dimensiones ocultas) ni el numero de tokens de entrenamiento, la composicion exacta del dataset o si hubo RLHF o DPO. Lo que si se documenta es la metodologia de cuantizacion: los pesos provienen de un LoRA QAT int4 de Unsloth, y sobre ellos se aplica una imatrix calibrada con las once lenguas oficiales sudafricanas mas jerga local, junto con proteccion dinamica de tensores que mantiene `token_embd` y `output` en Q6_K para preservar la calidad del vocabulario multilingue.

La innovacion tecnica destacable es precisamente esa calibracion multilingue de la imatrix, que segun el autor mejora de forma sustancial las metricas en lenguas de bajos recursos respecto al base cuantizado de forma estandar. No se mencionan tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido; el ejemplo de despliegue incluye el flag `--reasoning-budget 0`, lo que sugiere que el base puede emitir etiquetas think pero que el autor recomienda desactivarlas para este uso.

## Capacidades

- Generacion de texto conversacional en ingles, afrikaans y las nueve lenguas oficiales sudafricanas restantes (zu, xh, ss, nr, nso, tn, st, ts, ve).
- Traduccion entre lenguas sudafricanas y el ingles, con mejora reportada de +10,3 puntos de chrF++ en la direccion 10 lenguas SA a ingles.
- Comprension de jerga local y code-switching entre ingles y lenguas sudafricanas.
- Clasificacion de intencion (Injongo-Intent) en zulu, xhosa y sotho.
- Clasificacion de noticias (MasakhaNEWS) en xhosa en modo zero-shot.
- Conversacion multi-turno basica (tag `conversational`).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni matemáticas avanzadas en la informacion disponible.

## Casos de uso

- Atencion al ciudadano offline en bibliotecas y oficinas publicas: el modelo cabe en un Celeron con 4 GB de RAM (pico de 1,31 GB en UD-IQ4_XS) y funciona sin conexion mediante el servidor web integrado de llama.cpp, lo que permite desplegar un asistente multilingue en equipos antiguos sin depender de la nube.
- Traduccion y resumen de documentos oficiales entre ingles y lenguas sudafricanas: la mejora de +10,3 chrF++ en la direccion 10 lenguas SA a ingles y los incrementos especificos en tshivenda (+21,8), xitsonga (+13,9), siSwati (+13,8) y sepedi (+11,2) lo hacen util para preprocesar textos administrativos en lenguas de bajos recursos.
- Clasificacion de intencion en asistentes de voz o chat para servicios publicos: el salto de 9,7% a 30,3% en Injongo-Intent (zulu, xhosa, sotho) permite enrutar consultas ciudadanas en su idioma original sin pasar por el ingles.
- Moderacion y clasificacion de noticias en xhosa: con 24,7% de accuracy y 25,8% de macro-F1 en MasakhaNEWS zero-shot, sirve como primera capa de etiquetado automatico en redacciones y agregadores locales.
- Educacion y alfabetizacion digital en zonas con hardware limitado: al ejecutarse en Raspberry Pi y PCs de biblioteca con mas de 2,5 GB de RAM libres para el sistema, puede ofrecer tutoria conversacional en lengua materna sin coste de infraestructura.
- Prototipado rapido de aplicaciones multilingues para el mercado sudafricano: con Ollama en dos comandos (`ollama create` y `ollama run`) y licencia Apache 2.0, un equipo puede validar flujos conversacionales en las once lenguas antes de invertir en modelos mayores.
- Procesamiento de mensajes de WhatsApp y redes sociales con jerga local: la variante UD-Q4_K_XL reporta 74,6% en la metrica interna de WhatsApp y 34,8 tok/s en 2 hilos, adecuada para clasificar y responder mensajes informales con code-switching.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (CPU pura, comparando UD-Q4_K_XL con el base Qwen3.5-2B Q4_K_M):

| Benchmark | Base Qwen3.5-2B Q4_K_M | Mzansi UD-Q4_K_XL | Variacion |
|---|---|---|---|
| 10-Lang SA a ingles, chrF++ (BF16) | 33,3 | 43,6 | +10,3 |
| Injongo-Intent (zul/xho/sot, test oficial) | 9,7% | 30,3% | +20,7% (3,1x) |
| MasakhaNEWS xho zero-shot, accuracy | 21,3% | 24,7% | +3,4% |
| MasakhaNEWS xho zero-shot, macro-F1 | 18,7% | 25,8% | +7,1% |
| QA 11 lenguas (UD-IQ4_XS) | no disponible | 90,9% | no disponible |
| Eng Guard (UD-IQ4_XS) | no disponible | 85,4% | no disponible |
| WhatsApp (UD-Q4_K_XL) | no disponible | 74,6% | no disponible |
| SA Slang (UD-IQ3_M) | no disponible | 57,5% | no disponible |

El autor senala ademas que el chrF++ de 43,6 supera al de Qwen3.5-4B en la misma tarea (43,3). No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

Rendimiento en CPU reportado por variante:

| Fichero | Tamano | Pico RSS | 2 hilos | 4 hilos |
|---|---|---|---|---|
| UD-IQ4_XS | 1,16 GB | 1,31 GB | 27,6 tok/s (15,2 palabras SA/s) | 40,7 tok/s |
| UD-Q4_K_XL | 1,23 GB | 1,93 GB | 34,8 tok/s (14,8 palabras SA/s) | 39,6 tok/s |
| UD-IQ3_M | 1,02 GB | 1,37 GB | 15,9 tok/s (10,0 palabras SA/s) | 26,8 tok/s |
| Q4_K_M | 1,23 GB | 1,93 GB | 34,4 tok/s | 39,6 tok/s |
| Q8_0 | 1,93 GB | 2,05 GB | 21,8 tok/s | 26,0 tok/s |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el escenario principal (CPU); el pico de RSS en RAM va de 1,31 GB (UD-IQ4_XS) a 2,05 GB (Q8_0).
- GPU recomendadas: no se especifican; el autor disena el modelo para CPU con `-ngl 0`.
- Cabe en GPU consumer: si, en cualquier GPU con 2-3 GB de VRAM libre al cargar en GPU, aunque no es el objetivo declarado.
- Cabe en hardware de muy bajos recursos: PCs con 4 GB de RAM y Celeron, ordenadores antiguos de biblioteca y Raspberry Pi; la variante UD-IQ4_XS deja mas de 2,5 GB de RAM libres para el sistema y el navegador.
- Opciones de despliegue: Ollama (`ollama create` + `ollama run`), llama.cpp (`llama-server` con interfaz web integrada offline) y cualquier runtime compatible con GGUF.
- Latencia y throughput: 27,6-40,7 tok/s en UD-IQ4_XS y 34,8-39,6 tok/s en UD-Q4_K_XL en CPU; el autor reporta 15,2 y 14,8 palabras sudafricanas por segundo respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas SA | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Mzansi-Qwen3.5-2B-GGUF | 1,94B | 4096 en el ejemplo | 11 + jerga | Apache 2.0 | GGUF | Imatrix multilingue SA; 1,31 GB de pico RSS |
| Qwen/Qwen3.5-2B (base) | 1,94B | no disponible | no especificado | Apache 2.0 | safetensors, GGUF | Referencia de comparacion; chrF++ 33,3 e Injongo 9,7% |
| Qwen/Qwen3.5-4B | no disponible | no disponible | no especificado | no disponible | no disponible | Superado por Mzansi en chrF++ SA a ingles (43,6 frente a 43,3) segun el autor |
| Otros GGUF de 2B para lenguas de bajos recursos | no disponible | no disponible | no disponible | no disponible | GGUF | No se dispone de comparativas publicas en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; no hay validacion independiente de los benchmarks, que son autoinformados por el autor.
- El contexto usado en el ejemplo oficial es de 4096 tokens; no se confirma cual es el maximo real del base ni si las cuantizaciones lo preservan.
- Las metricas absolutas en tareas dificiles siguen siendo bajas: 30,3% en Injongo-Intent y 24,7% de accuracy en MasakhaNEWS xhosa indican que el modelo no es fiable como clasificador autonomo en produccion sin supervision.
- Riesgo de alucinacion propio de un modelo de 2B, agravado en lenguas de bajos recursos donde los datos de entrenamiento son escasos; no se documentan evaluaciones de factualidad.
- No se documentan sesgos conocidos ni evaluaciones de seguridad; la cobertura de jerga local puede introducir respuestas coloquiales inadecuadas en contextos formales.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene verificar la licencia del modelo base Qwen3.5-2B por separado.
- El flag `--reasoning-budget 0` en el ejemplo sugiere que el modo de razonamiento extendido esta desactivado por defecto en este despliegue; no se detalla su comportamiento si se activa.
- No se documentan capacidades de tool calling, agentes ni vision, por lo que no debe asumirse su disponibilidad.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mrDayz/Mzansi-Qwen3.5-2B-GGUF
- Modelo base del ajuste: https://huggingface.co/mrDayz/Mzansi-Qwen3.5-2B
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-2B
- Unsloth (framework de cuantizacion y QAT): https://github.com/unslothai/unsloth
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
