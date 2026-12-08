# detectivevoke/Qwen4-35B-A3B-Pi-Hermes-Concise-UD-Q4_K_M-GGUF

## Resumen

Qwen4-35B-A3B-Pi-Hermes-Concise es un ajuste fino del modelo Qwen4-35B-A3B de Alibaba (familia Qwen), un transformer de tipo Mixture-of-Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. El ajuste consiste en una LoRA desarrollada por el usuario dymoo, denominada Pi-Hermes-Concise, cuyo objetivo es reducir la longitud de las trazas de razonamiento del modelo base sin desactivar el modo de pensamiento, manteniendo un coste de precision acotado.

Esta publicacion concreta, del usuario detectivevoke, es un GGUF cuantizado en Q4_K_M con la LoRA ya fusionada en los pesos, de modo que funciona en cualquier backend compatible con llama.cpp sin necesidad de cargar un adaptador externo. Esto resuelve un problema practico: llama.cpp no admite `--lora` cuando reparte el modelo entre varias GPU con tensor parallelism (`-sm tensor`), por lo que un GGUF con la LoRA horneada amplia la compatibilidad de despliegue.

El modelo resulta relevante para quienes integran Qwen4 en bucles de agentes o pipelines de codigo, donde la latencia y el consumo de tokens importan mas que el ultimo punto porcentual de exactitud. Segun los datos de la model card, la version Concise reduce un 44 % los tokens generados y un 41 % el tiempo de pared en HumanEval, a cambio de 1,2 puntos de pass@1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (derivada de Qwen4-35B-A3B) |
| Parametros totales | 35.000 millones (aproximado, segun nomenclatura) |
| Parametros activos | 3.000 millones (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (esta publicacion); el repositorio base de Unsloth ofrece otras variantes UD |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dividido en dos ficheros, `-00001-of-00002` y `-00002-of-00002`) |

## Arquitectura y entrenamiento

La base es Qwen4-35B-A3B, un transformer con capas de mezcla de expertos en el que solo una fraccion de los parametros se activa por token (aproximadamente 3.000 millones de 35.000 millones), lo que reduce el coste de inferencia respecto a un modelo denso del mismo tamano. La model card menciona soporte para decodificacion especulativa MTP (`--spec-type draft-mtp`), vision mediante proyector multimodal (`--mmproj`) y tablas de mayor precision denominadas engram (`--ple`), lo que indica que el modelo base incorpora capacidades multimodales y mecanismos de memoria o recuperacion asociativa.

El ajuste fino es una LoRA entrenada por dymoo sobre Qwen4-35B-A3B, orientada a acortar las trazas de razonamiento y a mejorar el comportamiento de llamada a herramientas y de parada en arneses de agentes como Hermes. La fusion en el GGUF se realizo de forma practicamente sin perdida: cada tensor afectado por la LoRA ya estaba en Q8_0 en esta cuantizacion, se desquantizo, se le sumo el delta de la LoRA (`W += (alpha / r) · B·A`) y se requantizo a Q8_0, afectando a 220 tensores. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el ajuste.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento activable y controlable mediante el parametro `reasoning_effort`.
- Razonamiento conciso: trazas de pensamiento mas cortas que el modelo base, con el modo think todavia activo.
- Generacion de codigo, evaluada en HumanEval con un pass@1 del 94,5 %.
- Resolucion de problemas matematicos, evaluada en GSM8K con una exactitud del 96,8 %.
- Soporte de tool calling y function calling, con comportamiento de parada ajustado para arneses de agentes.
- Capacidades de agente y razonamiento multi-paso, orientadas a bucles de codigo y automatizacion.
- Vision, mediante el proyector multimodal `--mmproj` heredado del modelo base.
- Decodificacion especulativa MTP para acelerar la generacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Bucles de agente de codigo: el modelo puede ejecutar ciclos iterativos de generacion, llamada a herramientas y correccion con turnos mas rapidos, ya que la version Concise reduce un 41 % el tiempo de pared en HumanEval frente al base.
- Asistentes de programacion en IDE: la reduccion del 44 % en tokens generados en tareas de codigo disminuye el coste por peticion y la latencia percibida, manteniendo un pass@1 del 94,5 %.
- Automatizacion de tareas de soporte tecnico: el soporte de tool calling y el comportamiento de parada ajustado permiten encadenar consultas a APIs y bases de conocimiento con menos turnos desperdiciados.
- Despliegue en infraestructura multi-GPU: al tener la LoRA fusionada, el GGUF funciona con `-sm tensor` en llama.cpp, lo que permite servirlo repartido entre varias GPU sin el fallo de carga del adaptador.
- Prototipado en estaciones de trabajo con una sola GPU: la cuantizacion Q4_K_M y la arquitectura MoE con 3.000 millones de parametros activos facilitan la inferencia local sin infraestructura de centro de datos.
- Evaluacion comparativa de estrategias de razonamiento: el parametro `reasoning_effort` permite medir el equilibrio entre exactitud y coste en tareas propias sin cambiar de modelo.
- Pipelines de generacion de codigo en CI/CD: la velocidad de decodificacion (122 tok/s) y el menor volumen de tokens hacen viable la generacion y revision automatica de parches en integracion continua.

## Benchmarks y rendimiento

Datos publicados en la model card, con la misma cuantizacion y los mismos ajustes de llama.cpp, `reasoning_effort: high`, temperatura 0 y una unica ejecucion por prueba.

| Benchmark | Base Qwen4-35B-A3B | Pi-Hermes-Concise | Variacion |
|---|---|---|---|
| HumanEval pass@1 (164) | 157 (95,7 %) | 155 (94,5 %) | −1,2 pts |
| HumanEval tokens generados | 115.846 | 64.535 | −44 % |
| HumanEval tiempo de pared | 1.034 s | 605 s | −41 % |
| GSM8K exactitud (primeros 250) | 248 (99,2 %) | 242 (96,8 %) | −2,4 pts |
| GSM8K tokens generados | 71.589 | 56.455 | −21 % |
| GSM8K tiempo de pared | 684 s | 565 s | −17 % |
| Velocidad de decodificacion | 122 tok/s | 122 tok/s | sin cambio |

El autor senala que en HumanEval cada modelo resolvio problemas que el otro fallo (7 frente a 5), por lo que esa diferencia esta dentro del ruido, mientras que en GSM8K el modelo base resolvio 6 preguntas que la version Concise fallo y nunca al reves, lo que indica una perdida real de exactitud en matematicas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada; con 35.000 millones de parametros en Q4_K_M el peso de los ficheros ronda los 20 GB, a lo que hay que sumar la cache KV y, en su caso, el proyector de vision.
- GPU recomendadas: no disponibles en la informacion proporcionada. El modelo admite reparto entre varias GPU mediante `-sm tensor` en llama.cpp.
- Cabe en GPU de consumo: probable en tarjetas con 24 GB o mas de VRAM en esta cuantizacion, aunque el dato no se confirma en la model card.
- Opciones de despliegue: llama.cpp mediante `llama-server`, con soporte de `-ngl 999`, `-fa on`, `--jinja`, decodificacion especulativa MTP, vision con `--mmproj` y `--ple`.
- Latencia y throughput: 122 tok/s de decodificacion en la configuracion de evaluacion del autor; tiempo de pared de 605 s en HumanEval y 565 s en GSM8K para la version Concise.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval pass@1 | GSM8K | Licencia | Formato |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | 95,7 % | 99,2 % | Apache-2.0 | safetensors, GGUF |
| Qwen4-35B-A3B Pi-Hermes-Concise (esta publicacion) | 35B totales / 3B activos | no disponible | 94,5 % | 96,8 % | Apache-2.0 | GGUF Q4_K_M |
| Qwen4-35B-A3B-Pi-Hermes-Concise-LoRA (adaptador) | 35B totales / 3B activos | no disponible | no disponible | no disponible | Apache-2.0 | adaptador LoRA |

La comparacion con modelos de otras familias no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de exactitud en matematicas: la caida de 2,4 puntos en GSM8K es consistente y el autor la califica de real, no de ruido. Para tareas matematicas exigentes recomienda el modelo base o subir `reasoning_effort`.
- Compromiso explicito: la reduccion de razonamiento no es gratuita; se tradea precision por velocidad y menor consumo de tokens.
- Evaluaciones con una sola ejecucion por prueba y conjuntos reducidos (164 problemas en HumanEval, 250 en GSM8K), lo que limita la significacion estadistica de las diferencias pequenas.
- Riesgo de alucinacion: no se documenta en la informacion disponible; es un riesgo inherente a los modelos de lenguaje y no se han publicado evaluaciones especificas de fidelidad.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se confirma el alcance multilingue.
- Longitud de contexto: no disponible, lo que impide planificar despliegues con ventanas largas sin verificacion previa.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4 y de los datasets de evaluacion (MIT en HumanEval y GSM8K).
- Dependencia de llama.cpp: el uso de decodificacion especulativa MTP, vision y `--ple` requiere una version de llama.cpp que soporte estas opciones; otras herramientas (vLLM, TGI) no se mencionan como compatibles con este GGUF.
- Modelo con cero descargas y cero likes en el momento de la ficha: no hay validacion de la comunidad ni informes independientes de calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/detectivevoke/Qwen4-35B-A3B-Pi-Hermes-Concise-UD-Q4_K_M-GGUF
- LoRA original de dymoo: https://huggingface.co/dymoo/Qwen4-35B-A3B-Pi-Hermes-Concise-LoRA
- GGUF base de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset HumanEval: https://huggingface.co/datasets/openai/openai_humaneval
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
