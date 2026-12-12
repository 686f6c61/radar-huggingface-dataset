# GabrielReus/Qwen3.5-9b-loom

## Resumen

Qwen3.5-9b-loom es un paquete de despliegue para el checkpoint GGUF `Qwen3.5-9B-Q4_K_M.gguf` de unsloth, empaquetado por GabrielReus para el runtime Loom sobre GPUs AMD de la familia gfx1201 (clase 16 GB, como la RX 9070 XT y la RX 9070). No se trata de un modelo nuevo ni de un fine-tune: los pesos son los del Qwen3.5-9B original en cuantizacion Q4_K_M, y lo que aporta el paquete son los programas `.loom` y la tarjeta `model.json` que permiten servirlo con `loom-serve` y con Lemonade mediante un comando de descarga.

El modelo subyacente es un transformer denso de 9.000 millones de parametros con una ventana de contexto nativa de 262.144 tokens, capacidad de tool calling al estilo OpenAI, modo de razonamiento opcional (etiquetas think) y soporte de entrada de imagen en el modelo original. El paquete Loom expone la API `/v1/chat/completions`, activa decodificacion especulativa DFlash con profundidad 3 por defecto y limita el contexto servido a 37.888 tokens por peticion cuando se configura un presupuesto de memoria de 15.000.000.000 bytes en GPUs de 16 GB.

Su relevancia es fundamentalmente de infraestructura: demuestra que un GGUF de 9B puede servirse en una GPU de consumo AMD con un rendimiento de decodificacion que el autor situa entre un 63 % y un 129 % por encima de llama.cpp ROCm en las pruebas publicadas, gracias a un motor de inferencia alternativo (Loom/hrx) y a la decodificacion especulativa. Es un artefacto de evaluacion para el ecosistema AMD, no un modelo con mejoras de calidad respecto a su base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.5-9B); paquete de despliegue Loom sobre GGUF |
| Parametros totales | 9.000 millones (aproximado, segun el nombre del checkpoint) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos; 37.888 tokens por peticion en el paquete Loom con `--memory_bytes=15000000000` |
| Tipos de cuantizacion | Q4_K_M (unico peso incluido en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`Qwen3.5-9B-Q4_K_M.gguf`) empaquetado como programa Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

El paquete no documenta el entrenamiento del modelo base; toda la informacion de entrenamiento corresponde al Qwen3.5-9B de Qwen, del que solo se conoce lo implicito en el checkpoint de unsloth (cuantizacion Q4_K_M del modelo original). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica del paquete esta en el runtime. Loom sirve el GGUF con un motor propio (`hrx-loom[hf]==0.3.0`) que soporta decodificacion especulativa DFlash con profundidad 3, usando como drafter el modelo `magnitudedev/Qwen3.5-9B-DFlash-GGUF`. El paquete fija un presupuesto de memoria (`--memory_bytes`), tamanos de slab para estado (`--state_slab_bytes=4mib`) y pesos (`--weight_slab_bytes=64mib`), y permite espera activa en las finalizaciones de GPU (`completion_spin_ns=4294967295`), ajuste con el que se midieron las cifras de rendimiento. La API es compatible con OpenAI, incluyendo `tools`/`tool_calls` y el control de razonamiento mediante `chat_template_kwargs: {"enable_thinking": true|false}`.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento opcional (etiquetas think), desactivado por defecto y activable por peticion.
- Tool calling y function calling al estilo OpenAI (`tools` y `tool_calls` en la API).
- Decodificacion especulativa DFlash activada por defecto (profundidad 3) con el drafter de magnitudedev.
- Muestreo configurable: `temperature`, `top_p`, `top_k`, `seed`, `min_p`, `presence_penalty`, `frequency_penalty`, `repeat_penalty`.
- Procesamiento por lotes concurrente: la model card reporta pruebas con 4 streams en paralelo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la admite.
- Entrada y salida de audio: no aplicable.

## Casos de uso

- Servicio local de chat sobre GPU AMD de consumo: desplegar un asistente de texto con API compatible con OpenAI en una RX 9070 XT usando `loom-serve`, sin depender de CUDA ni de servicios en la nube.
- Evaluacion de motores de inferencia alternativos: comparar Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas peticiones para decidir el stack de serving en hardware AMD.
- Prototipado de agentes con tool calling: el soporte de `tools`/`tool_calls` permite construir flujos de agente que consulten APIs externas, con contexto de hasta 37.888 tokens por peticion.
- Procesamiento de documentos largos en local: la ventana nativa de 262.144 tokens y el rendimiento de prefill reportado (unos 4.700-5.400 tok/s en documentos de 1k a 32k) lo hacen util para resumir o extraer informacion de documentos extensos dentro del limite de memoria de la GPU.
- Razonamiento con modo think para tareas de analisis: activar `enable_thinking` en peticiones concretas para problemas que requieran cadena de razonamiento, manteniendolo desactivado en el resto para reducir latencia.
- Integracion en Lemonade: `lemonade pull GabrielReus/Qwen3.5-9b-loom` permite incorporar el modelo a un entorno de servidor local gestionado, util para demos y estaciones de trabajo con GPU AMD.
- Experimentacion con decodificacion especulativa: usar el drafter DFlash incluido para medir la tasa de aceptacion de tokens y el impacto en latencia frente a la decodificacion sin drafting.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (Loom frente a llama.cpp ROCm `llamacpp-rocm/8978`, mismo GGUF y misma maquina: Ryzen AI 9 HX 370 + Radeon 890M + RX 9070 XT, SlimbookOS 24.0):

| Metrica | Loom | Margen vs mejor llama.cpp | % de roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 127,8 | +63 % | 104 % |
| Decode tok/s, contexto 2k | 131,7 | no medido | 108 % |
| Decode tok/s, contexto 32k | 101,5 | no medido | 99 % |
| Prefill tok/s, documento 1k | 4908,6 | +77 % | 35 % |
| Prefill tok/s, documento 2k | 5189,8 | +73 % | 37 % |
| Prefill tok/s, documento 8k | 5423,3 | +88 % | 40 % |
| Prefill tok/s, documento 16k | 5154,0 | +102 % | 39 % |
| Prefill tok/s, documento 32k | 4709,2 | +129 % | 39 % |
| 4 streams, decode agregado tok/s | 318,9 | +92 % | 69 % |
| Tokens especulativos aceptados | no medido | no aplicable | no aplicable |

Notas metodologicas del autor: valores medianos de 1-6 sesiones; en las filas de un solo stream Loom usa DFlash profundidad 3 mientras llama.cpp corre sin drafting; la fila de 4 streams se midio con drafting desactivado en ambos motores; el roofline se estima con 640 GB/s de ancho de banda efectivo y 195 TFLOP/s en la RX 9070 XT. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el paquete esta pensado para GPUs de clase 16 GB (gfx1201, RX 9070 XT / RX 9070); el presupuesto de memoria configurado es de 15.000.000.000 bytes.
- GPU recomendadas: AMD Radeon RX 9070 XT y RX 9070 (gfx1201). No hay datos de funcionamiento en otras GPU AMD ni en NVIDIA.
- GPU de consumo: si, en la clase indicada; el contexto servido se limita a 37.888 tokens por peticion con ese presupuesto de memoria.
- Despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`), o Lemonade con `lemonade pull`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete concreto.
- Latencia y throughput: decodificacion de 127,8-131,7 tok/s en contexto corto y medio, 101,5 tok/s a 32k de contexto, prefill de 4.700-5.400 tok/s y 318,9 tok/s agregados con 4 streams, segun las mediciones del autor en la RX 9070 XT.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9b-loom (este paquete) | 9B | 262.144 nativo; 37.888 servido | GGUF Q4_K_M sobre Loom | MIT | Decodificacion especulativa DFlash; orientado a AMD gfx1201 16 GB |
| unsloth/Qwen3.5-9B-GGUF (base) | 9B | 262.144 | GGUF para llama.cpp y derivados | no disponible en la informacion | Mismo checkpoint sin empaquetar; sirve de referencia de calidad |
| llama.cpp ROCm (motor, mismo GGUF) | 9B | segun configuracion | GGUF | MIT (llama.cpp) | Referencia de rendimiento del autor: Loom le supera entre un 63 % y un 129 % en las filas medidas |

No se dispone de datos de benchmarks de calidad que permitan comparar el modelo con alternativas de la misma categoria mas alla del rendimiento de serving.

## Limitaciones y advertencias

- El paquete no modifica los pesos: la calidad, los sesgos y el riesgo de alucinacion son los del Qwen3.5-9B base, sobre el que no se aporta documentacion en esta ficha.
- Contexto servido limitado a 37.888 tokens por peticion en GPUs de 16 GB, muy por debajo de los 262.144 nativos; el contexto completo requiere mas memoria.
- Entrada de imagen no soportada por Loom aunque el modelo original la admite.
- Solo hay pesos en Q4_K_M; no se ofrecen otras cuantizaciones en el paquete.
- Rendimiento medido unicamente en una maquina concreta (Ryzen AI 9 HX 370 + RX 9070 XT); no hay datos para otras GPU.
- Las cifras de roofline marcadas con ‡ superan el techo modelado, lo que el propio autor atribuye a la estimacion del roofline; conviene tratarlas con cautela.
- La comparacion con llama.cpp no usa la misma configuracion de drafting en todas las filas (Loom con DFlash en un stream, ambos sin drafting en 4 streams), lo que limita la comparabilidad directa.
- Dependencia de un runtime poco extendido (`hrx-loom 0.3.0`) y de la integracion con Lemonade; no hay soporte documentado en vLLM, Ollama o TGI.
- Sin descargas ni likes en el momento de la consulta: ecosistema y validacion externa practicamente inexistentes.
- Licencia MIT declarada en el paquete; conviene verificar la licencia del checkpoint base de Qwen antes de un uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GabrielReus/Qwen3.5-9b-loom
- Checkpoint base: https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
- Drafter de decodificacion especulativa: https://huggingface.co/magnitudedev/Qwen3.5-9B-DFlash-GGUF
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Datos de rendimiento en bruto: `info.json` (referenciado en la model card, sin URL publica en la informacion disponible)
