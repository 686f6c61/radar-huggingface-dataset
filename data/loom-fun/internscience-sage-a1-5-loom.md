# loom-fun/InternScience-Sage-A1.5-loom

## Resumen

Sage-A1.5-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por el usuario loom-fun a partir del checkpoint GGUF sin modificar `InternScience/Sage-A1.5-Q4_K_M-GGUF`. No se trata de un modelo nuevo ni de un fine-tune de pesos: los pesos son los del modelo base cuantizado en Q4_K_M, y el valor anadido del paquete esta en la configuracion optimizada para dos aceleradores AMD concretos, el Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la Radeon AI PRO R9700 (gfx1201, 32 GB). El pipeline declarado es image-text-to-text, de modo que el modelo base es multimodal (vision y texto), aunque no se detalla su arquitectura interna.

El paquete se genera con el flujo de trabajo loom-skills y se sirve mediante `loom-serve` (distribucion `hrx-loom[hf]` version 0.3.0), con soporte de decodificacion especulativa basada en MTP (multi-token prediction) y un modo de pensamiento opcional que se desactiva por defecto en los ejemplos de la model card. La relevancia actual es de nicho pero clara: ofrece una via de inferencia medida y comparada contra llama.cpp (ROCm y Vulkan) sobre hardware AMD de consumo y de estacion de trabajo, con cifras publicas de decode, prefill y multi-stream.

El repositorio tiene 71 descargas, 0 likes y un tamano declarado de 0,0 GB (el paquete referencia el GGUF externo en lugar de duplicarlo). La licencia es MIT. No se publican en la informacion disponible ni el numero de parametros, ni la longitud de contexto nativa, ni los idiomas soportados del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; el paquete Loom no especifica transformer, MoE ni hibrida) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como spec nativa; las mediciones cubren contextos de hasta 32k tokens y llama.cpp se configura con `-c 65536` |
| Tipos de cuantizacion | Q4_K_M (GGUF), unica incluida en el paquete |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `model.json` |
| Modelo base | InternScience/Sage-A1.5-Q4_K_M-GGUF |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB) |
| Runtime | `loom-serve` (hrx-loom 0.3.0), tambien via Lemonade |
| Decodificacion especulativa | Si, MTP, profundidad de borrador 3 en Loom |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base (tipo de transformer, atencion, posible mezcla de expertos) ni sobre su proceso de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO). La model card del paquete Loom no describe el modelo en si, sino el empaquetado y el rendimiento del runtime. Lo unico deducible con rigor es que el checkpoint es multimodal (etiqueta image-text-to-text), que existe un modo de pensamiento conmutable mediante `chat_template_kwargs` (`enable_thinking`) y que el modelo incorpora una cabeza o mecanismo MTP que Loom aprovecha para decodificacion especulativa.

La innovacion tecnica documentada pertenece al runtime, no al modelo: `loom-serve` con espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`) y reserva de memoria fija (`--pool_backing=fixed`), que son los ajustes usados en las mediciones. El paquete incluye dos presets (`chat` para Strix Halo y `chat-r9700` para la R9700) con comandos de descarga y servicio listos para copiar.

## Capacidades

- Generacion de texto y conversacion multi-turno a traves de una API compatible con `/v1/chat/completions`.
- Procesamiento de imagen y texto (pipeline image-text-to-text), es decir, entrada de imagenes junto a prompts de texto.
- Modo de pensamiento opcional, desactivable con `enable_thinking: false` en la plantilla de chat.
- Decodificacion especulativa con MTP: en las pruebas de Loom se acepto el 55 % de los tokens propuestos por el borrador.
- Servicio multi-stream: el paquete documenta rendimiento agregado con 4 peticiones paralelas.
- Capacidades de tool calling, function calling, agentes, matematicas o codigo: no disponibles en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Despliegue local en Strix Halo: un equipo con Ryzen AI Max+ 395 puede servir el modelo con `loom-serve` usando el preset `chat`, con 87,7 tok/s de decode en prompt corto, suficiente para asistentes interactivos en estacion de trabajo sin GPU dedicada.
- Procesamiento de documentos largos en la R9700: el preset `chat-r9700` esta pensado para la GPU de 32 GB; con prefill de 2106 a 2671 tok/s en documentos de 8k a 32k tokens, encaja en tareas de resumen o extraccion sobre documentos extensos.
- Analisis de imagenes con preguntas en lenguaje natural: al ser un modelo image-text-to-text, sirve para describir capturas, extraer texto de imagenes o responder preguntas sobre diagramas enviando la imagen y el prompt en la misma peticion.
- Servicio concurrente para pequenos equipos: con 4 streams y 171,1 tok/s agregados en Strix Halo, puede atender varias sesiones de chat simultaneas en un unico nodo AMD.
- Evaluacion comparativa de runtimes AMD: el paquete incluye metodologia y margenes frente a llama.cpp ROCm y Vulkan, por lo que es util como referencia reproducible para decidir el motor de inferencia en hardware AMD.
- Integracion via Lemonade: con `lemonade pull loom-fun/InternScience-Sage-A1.5-loom` se incorpora a un servidor Lemonade existente, lo que facilita prototipos y demos sobre la misma maquina.
- Razonamiento con modo pensamiento: para tareas que se beneficien de cadena de razonamiento, se puede activar `enable_thinking` en la plantilla, aunque no hay datos publicados sobre la ganancia de calidad.

## Benchmarks y rendimiento

Rendimiento de inferencia del paquete Loom frente a llama.cpp en Strix Halo (gfx1151), mismo GGUF y mismos prompts; medianas de 3 sesiones (4 streams: mediana de 2):

| Metrica | Loom | Margen vs mejor llama.cpp | % de roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 87,7 | +23 % | 57 % |
| Decode tok/s, contexto 2k | 74,5 | +7 % | 54 % |
| Decode tok/s, contexto 32k | 69,4 | -9 % | 43 % |
| Prefill tok/s, documento 1k | 2204,4 | +84 % | 26 % |
| Prefill tok/s, documento 2k | 2490,5 | +94 % | 29 % |
| Prefill tok/s, documento 8k | 2671,6 | +107 % | 35 % |
| Prefill tok/s, documento 16k | 2435,1 | +107 % | 35 % |
| Prefill tok/s, documento 32k | 2106,1 | +112 % | 37 % |
| 4 streams, decode agregado tok/s | 171,1 | +22 % | 38 % |
| Tokens borrador aceptados (especulativa) | 55 % | n/a | n/a |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: no disponible de forma explicita; el checkpoint es Q4_K_M y el preset especifico para la R9700 asume 32 GB. En Strix Halo se usa memoria unificada del sistema.
- GPU soportadas segun la model card: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- GPU consumer: no se documenta soporte para RTX 4090 ni otras GPU NVIDIA; el paquete esta construido sobre la pila ROCm/AMD.
- Despliegue: `loom-serve` (hrx-loom 0.3.0, instalable con `pipx install "hrx-loom[hf]==0.3.0"`) o Lemonade (`lemonade pull`). No se menciona soporte de vLLM, TGI, Ollama ni llama.cpp como motores de este paquete, aunque llama.cpp se usa como referencia comparativa.
- Ajustes recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- Throughput medido: 87,7 tok/s de decode en prompt corto y hasta 2671,6 tok/s de prefill en Strix Halo; 171,1 tok/s agregados con 4 streams.
- Latencia: no disponible como metrica directa; puede inferirse de los tok/s anteriores.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros modelos comparables de la misma categoria; el unico punto de comparacion documentado es el propio runtime llama.cpp (ROCm y Vulkan) ejecutando el mismo GGUF, cuyos margenes se recogen en la tabla de rendimiento.

## Limitaciones y advertencias

- El paquete no modifica los pesos: cualquier limitacion de calidad, sesgo o alucinacion del modelo base Sage-A1.5 se hereda intacta, y no se documentan en la informacion disponible.
- Soporte limitado a dos aceleradores AMD concretos (gfx1151 y gfx1201); no hay evidencia de funcionamiento en NVIDIA, Intel ni otras GPU AMD.
- El rendimiento medido depende de ajustes no triviales (`completion_spin_ns=4294967295` consume CPU mientras hay trabajo en GPU; `--pool_backing=fixed` reserva memoria por adelantado).
- Las cifras comparativas frente a llama.cpp no son una comparacion en igualdad estricta de condiciones: mismas prompts y tipo de runner, pero trabajos distintos y llama.cpp medido en fecha anterior (2026-11-13 frente a 2026-12-01); el margen de ruido admitido es de +-3 %.
- En contexto de 32k el decode de Loom queda un 9 % por debajo del mejor llama.cpp, por lo que la ventaja no es uniforme.
- La licencia MIT se declara a nivel de paquete; conviene verificar la licencia del checkpoint base antes de uso comercial.
- El repositorio tiene un tamano declarado de 0,0 GB y depende de la descarga del GGUF base desde Hugging Face, lo que anade una dependencia externa al despliegue.
- No hay informacion sobre idiomas soportados, por lo que el rendimiento en castellano no esta verificado.

## Enlaces

- Paquete Loom en Hugging Face: https://huggingface.co/loom-fun/InternScience-Sage-A1.5-loom
- Modelo base GGUF: https://huggingface.co/InternScience/Sage-A1.5-Q4_K_M-GGUF
- Repositorio del runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia llama.cpp ROCm (DevLab Dispatch): https://github.com/loom-fun/loom-skills/actions/runs/43376548212/job/131724300401
- Ejecucion de referencia Loom (DevLab Dispatch): https://github.com/loom-fun/loom-skills/actions/runs/46569061104
