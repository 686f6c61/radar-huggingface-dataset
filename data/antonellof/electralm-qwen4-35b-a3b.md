# antonellof/ElectraLM-Qwen4-35B-A3B

## Resumen

ElectraLM-Qwen4-35B-A3B es un adaptador LoRA (r=16) publicado por el usuario antonellof sobre el modelo base Qwen/Qwen4-35B-A3B, orientado a respuesta de preguntas de electronica e ingenieria electrica. Se trata del primer checkpoint entrenado del proyecto ElectraLM, cuyo objetivo declarado es construir un modelo especializado en electronica y un agente EDA capaz de razonar sobre circuitos, componentes, esquematicos y diseno de PCB, asi como pilotar KiCad.

El adaptador se entrena mediante SFT sobre el conjunto de datos theprint/Electronics-QA (2.516 registros sinteticos de QA de electronica analogica, licencia Apache-2.0) durante una sola epoca, con una perdida de entrenamiento que baja de 1,50 a 1,08. El modelo base es un MoE de 35.000 millones de parametros totales y 3.000 millones activos, con licencia Apache-2.0.

Su relevancia actual es limitada pero ilustrativa: demuestra un flujo de especializacion vertical (LoRA sobre un MoE grande) para un dominio tecnico concreto, aunque el propio autor reconoce que el adaptador es solo de texto y que no genera esquematicos, netlists ni layouts de PCB en esta version. El repositorio ocupa 0,2 GB, lo que confirma que solo contiene los pesos del adaptador y no el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen4-35B-A3B, un modelo MoE hibrido |
| Parametros totales | 35B en el modelo base; el adaptador LoRA tiene r=16, alpha=32, dropout=0,05 sobre todos los modulos lineales |
| Parametros activos | 3B (modelo base, MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el autor indica que el MoE hibrido de Qwen4 no es cuantizable a 4 bits con bitsandbytes y que se usa bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (adaptador y modelo base) |
| Formato de pesos | safetensors (adaptador PEFT); el modelo base se distribuye por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) hibrido con 35.000 millones de parametros totales y 3.000 millones activos por token. El autor senala que este MoE hibrido no es cuantizable a 4 bits con bitsandbytes, por lo que la inferencia se realiza en bf16. La adaptacion se hace con LoRA de rango 16, alpha 32 y dropout 0,05, aplicada a todos los modulos lineales.

El entrenamiento es un SFT de una sola epoca sobre theprint/Electronics-QA, un dataset sintetico de preguntas y respuestas de electronica analogica con 2.516 registros. La ejecucion completa dura aproximadamente 40 minutos en una unica GPU H200. La perdida de entrenamiento pasa de 1,50 a 1,08. No se menciona RLHF, DPO ni tecnicas de decodificacion especulativa. El prompt de ejemplo sigue el formato "### Instruction:" / "### Response:". El autor indica que se requieren las librerias tiktoken y xgrammar por el tokenizador personalizado de Qwen4.

## Capacidades

- Generacion de texto y respuesta a preguntas de electronica basica: ley de Ohm, divisores de tension, potencia (I²R) y calculos elementales de circuitos.
- Razonamiento paso a paso en tareas numericas sencillas de ingenieria electrica.
- Especializacion de dominio mediante LoRA sobre el modelo base, sin alterar el resto de capacidades del modelo original.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (depende del modelo base, no se documenta en el adaptador).
- Soporte de agentes y razonamiento multi-paso: no disponible; el roadmap menciona futuras etapas de tool-use con KiCad MCP, no implementadas en esta version.
- Capacidades multilingues: no disponible.
- Capacidades especiales: no dispone de vision, audio ni modo de pensamiento documentado. Es un adaptador exclusivamente de texto.

## Casos de uso

- Resolucion de ejercicios de circuitos basicos: el adaptador responde correctamente a problemas de ley de Ohm, divisores de tension y potencia disipada, con razonamiento paso a paso, lo que lo hace util como asistente docente en asignaturas de fundamentos de electricidad.
- Generacion de explicaciones tecnicas para principiantes: al estar afinado sobre QA de electronica analogica, puede producir respuestas didacticas sobre calculos elementales de corriente, tension y potencia en circuitos resistivos.
- Prototipado de asistentes de dominio: sirve como punto de partida para equipos que quieran construir un asistente de electronica sobre un MoE grande, reutilizando el flujo LoRA y el dataset theprint/Electronics-QA.
- Evaluacion de pipelines de especializacion vertical: permite medir el coste y el beneficio de un SFT de una epoca sobre un MoE de 35B, con un presupuesto de aproximadamente 40 minutos en una H200.
- Base para futuras etapas del proyecto ElectraLM: el roadmap contempla generacion de netlists, tool-use con KiCad MCP y un planificador multimodal de PCB; este adaptador es el punto de partida textual de esa cadena.
- Filtrado y pre-validacion de calculos electricos: puede usarse como primer nivel de comprobacion de resultados numericos sencillos antes de pasar a herramientas de simulacion o verificacion formal, siempre con supervision humana.

## Benchmarks y rendimiento

El autor reporta que el adaptador resuelve las 8 tareas elementales de circuitos del benchmark congelado `benchmarks/frozen/v0.json` con un evaluador numerico, en su mayoria con razonamiento paso a paso correcto. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Benchmark | Resultado | Notas |
|---|---|---|
| benchmarks/frozen/v0.json (8 tareas de circuitos) | 8/8 resueltas | Evaluador numerico; generacion greedy, 1 epoca |
| MMLU, HumanEval, GSM8K u otros | no disponible | No publicados en la informacion proporcionada |

## Requisitos de hardware

- VRAM estimada para inferencia: el autor indica que se necesita una GPU de clase H200 (>=80 GB) para ejecutar el modelo base en bf16 junto con el adaptador LoRA.
- GPU recomendadas: H200 (>=80 GB) para bf16; no se documentan alternativas cuantizadas porque el MoE hibrido de Qwen4 no es cuantizable a 4 bits con bitsandbytes.
- Cabe en GPU consumer: no disponible; con 35B totales y 3B activos en bf16, el peso completo ronda los 70 GB, por lo que no cabe en GPUs consumer de 24 GB sin tecnicas de cuantizacion no soportadas segun el autor.
- Opciones de despliegue: transformers con PEFT (PeftModel.from_pretrained) es el flujo documentado. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este adaptador. El roadmap menciona un futuro modelo GGUF de clase ~30B, no disponible todavia.
- Latencia y throughput: no disponible. El entrenamiento de 1 epoca tarda aproximadamente 40 minutos en una H200, pero no se reportan metricas de inferencia.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos en la informacion proporcionada. Como referencia estructural, se compara con el modelo base y con adaptadores LoRA genericos:

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ElectraLM-Qwen4-35B-A3B | 35B totales / 3B activos (base) + LoRA r=16 | no disponible | Electronica / EE (QA de texto) | Apache-2.0 | Hugging Face (adaptador PEFT, 0,2 GB) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Generalista | Apache-2.0 | Hugging Face |
| Adaptadores LoRA genericos sobre Qwen4 | 35B totales / 3B activos (base) + LoRA | no disponible | Variable segun dataset | Segun autor | Hugging Face |

No se identifican en la informacion proporcionada modelos comparables de dominio electronico con datos de rendimiento publicados.

## Limitaciones y advertencias

- El adaptador es exclusivamente de texto: no genera esquematicos, netlists ni layouts de PCB, y no renderiza imagenes de placas KiCad.
- No anade hechos de hojas de datos, ratings, pinouts ni footprints; sus salidas deben tratarse como razonamiento, nunca como especificaciones verificadas de componentes.
- Riesgo de alucinacion en datos tecnicos concretos (valores de componentes, referencias, tolerancias) no cubiertos por el dataset de entrenamiento.
- Sesgos conocidos: no disponibles en la informacion proporcionada; el dataset es sintetico y de un unico dominio (electronica analogica).
- Limitaciones de contexto e idioma: no disponibles; no se documenta la longitud de contexto efectiva ni los idiomas soportados.
- Restricciones de licencia: Apache-2.0 tanto en el adaptador como en el modelo base, lo que permite uso comercial con las obligaciones habituales de atribucion.
- Caveat de produccion: el MoE hibrido de Qwen4 no es cuantizable a 4 bits con bitsandbytes segun el autor, lo que obliga a bf16 y a GPUs de >=80 GB; el despliegue en entornos con recursos limitados no esta resuelto en esta version.
- El modelo se entrena con una sola epoca sobre 2.516 registros, por lo que la cobertura de temas de electronica es estrecha y centrada en circuitos resistivos elementales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/antonellof/ElectraLM-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de entrenamiento: theprint/Electronics-QA (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
- Benchmark congelado: benchmarks/frozen/v0.json (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada
