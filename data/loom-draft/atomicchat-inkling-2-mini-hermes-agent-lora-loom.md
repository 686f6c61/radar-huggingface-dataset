# loom-draft/AtomicChat-Inkling-2-Mini-Hermes-Agent-LoRA-loom

## Resumen

AtomicChat-Inkling-2-Mini-Hermes-Agent-LoRA-loom es un paquete de despliegue en formato Loom (programas `.loom` y un `model.json`) generado a partir del checkpoint GGUF `Inkling-2-Mini-Hermes-AD-Q4_K.gguf` del modelo AtomicChat/Inkling-2-Mini-Hermes-Agent-LoRA. No es un modelo nuevo: es una portabilidad del GGUF original al runtime Loom de AMD, orientado a GPUs ROCm y, en particular, al APU AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). El autor del paquete es `loom-draft` y la generacion se realizo con la herramienta loom-port (commit `85a695125d`), sin intervencion de un LLM en el bucle de generacion.

La relevancia de este paquete es de infraestructura mas que de modelado: permite ejecutar un modelo de la familia Inkling-2-Mini (orientado a agentes y tool calling) sobre hardware AMD mediante una API compatible con OpenAI (`/v1/chat/completions`), con un contexto declarado de 40.960 tokens por peticion y un maximo de 4.096 tokens de salida. El checkpoint base es un Q4_K de un modelo afinado con LoRA sobre Hermes Agent, por lo que sus capacidades esperadas son conversacion, razonamiento y llamadas a herramientas.

El estado del paquete es claramente de borrador: el runtime publicado (hrx-loom 0.3.0 y Lemonade) todavia no puede servirlo, las mediciones de rendimiento y las puertas de correccion no se han vuelto a medir en Strix Halo, y el repositorio ocupa 0,0 GB en el momento de la consulta. Debe tratarse como material experimental para evaluacion temprana, no como una opcion lista para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint GGUF de un modelo de la familia Inkling-2-Mini; arquitectura interna no detallada en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (segun la tabla de features del paquete Loom) |
| Tipos de cuantizacion | Q4_K (checkpoint `Inkling-2-Mini-Hermes-AD-Q4_K.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado como programas `.loom` y `weights.loom` para el runtime Loom |
| Modelo base | AtomicChat/Inkling-2-Mini-Hermes-Agent-LoRA (commit `9abe795`) |
| Generador del paquete | loom-port `85a695125d`, contra ROCm/hrx-system `cffb8e5e85` |
| Esquema de tarjeta | `loom-card/3` (generador `7742274`) |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Hardware objetivo | AMD Strix Halo (gfx1151), AMD Ryzen AI Max+ 395 |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base: no se indica si es un transformer denso, MoE o hibrido, ni el numero de capas, dimensiones o cabezas de atencion. Lo que si se documenta es el proceso de empaquetado: loom-port toma el GGUF `Inkling-2-Mini-Hermes-AD-Q4_K.gguf` del repositorio AtomicChat/Inkling-2-Mini-Hermes-Agent-LoRA (commit `9abe795`) y genera programas `.loom` junto con un `model.json` que actua como tarjeta de modelo, un `tokenizer.json`, un `llm_config.json` con la configuracion desde la que se generaron los programas y un `info.json` con las mediciones y evidencias de versiones.

El nombre del checkpoint base sugiere un ajuste fino con LoRA sobre un modelo Hermes Agent, orientado a flujos de agente y llamadas a herramientas, pero no se proporcionan datos de entrenamiento: ni numero de tokens, ni composicion del dataset, ni si hubo RLHF, DPO o alguna otra etapa de alineamiento. Tampoco se documentan innovaciones tecnicas del modelo como decodificacion especulativa (la tabla de features la marca como "not applicable") o atencion lineal. La innovacion del paquete es de runtime: ejecucion nativa en ROCm mediante Loom, con opciones de espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`) y asignacion fija del pool de memoria (`--pool_backing=fixed`).

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento y modo de pensamiento: la tabla de features del paquete indica "not applicable" para reasoning/thinking y "not determined" para reasoning effort; la puerta `agent_think_off` existe en el conjunto de pruebas, lo que sugiere que el modelo base maneja etiquetas think, aunque el estado en este paquete no esta confirmado.
- Tool calling / function calling: marcado como "not determined" en la tabla de features. Existe una puerta de correccion especifica (`agent`) para bucles multi-turno de llamadas a herramientas, pero no hay evidencia registrada.
- Agentes y razonamiento multi-paso: el modelo base pertenece a la linea Hermes Agent y el paquete incluye pruebas de bucle de tool calling; sin resultados medidos.
- Capacidades multilingues: no disponible.
- Entrada de imagen: no soportada por Loom en este paquete, aunque el modelo original la soporta (segun la propia tarjeta). Existe una puerta `vision` definida pero sin medir.
- Entrada/salida de audio: no aplicable.
- Muestreo: temperatura, top_k y semilla estan definidos en la puerta `sampling`, pero el soporte en este paquete figura como "not determined".
- Concurrencia: 1 peticion concurrente, con puerta `consistency` definida para verificar que peticiones concurrentes dan la misma salida que en ejecucion aislada.

## Casos de uso

- Evaluacion temprana de modelos de agente en hardware AMD: el paquete permite probar un modelo afinado para tool calling sobre un Ryzen AI Max+ 395 sin depender de CUDA, usando la API compatible con OpenAI. Es adecuado para equipos que quieren medir viabilidad de despliegue local en APUs AMD antes de comprometerse con un stack.
- Prototipado de asistentes conversacionales con contexto largo: con 40.960 tokens por peticion, se pueden mantener conversaciones multi-turno con documentos extensos adjuntos (por ejemplo, manuales tecnicos de decenas de miles de tokens) en un unico nodo local.
- Integracion en pipelines de agentes experimentales: la puerta `agent` del conjunto de pruebas esta disenada para validar renderizado exacto de prompts, reutilizacion de historial y validez de llamadas a herramientas frente a la referencia de llama.cpp; util para quien desarrolle agentes que necesiten verificar fidelidad de ejecucion.
- Generacion de codigo asistida en entornos sin GPU NVIDIA: al ejecutarse sobre ROCm/Loom, puede servir como backend local para extensiones de editor o scripts de autocompletado en estaciones de trabajo con grafica AMD, siempre que se asuma el estado de borrador del runtime.
- Analisis de documentos largos en local: con 40.960 tokens de contexto y un maximo de 4.096 tokens de salida, es util para resumenes, extraccion de entidades y preguntas sobre contratos o informes que no deben salir de la maquina.
- Banco de pruebas de cuantizacion Q4_K: el paquete expone puertas `golden`, `compare` y `kl` que comparan la salida de Loom con llama.cpp y con la matematica exacta en f32; es un caso de uso directo para investigadores que estudien el impacto de la cuantizacion Q4_K en la calidad de generacion.
- Validacion de conformidad de API: al exponer `/v1/chat/completions`, se puede usar como sustituto local en pruebas de integracion de aplicaciones que hablan el protocolo OpenAI, con la salvedad de la concurrencia limitada a 1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta del paquete indica explicitamente que los resultados para Strix Halo (gfx1151) "not yet re-measured", y todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. No se publica el numero de parametros del modelo, por lo que no puede calcularse el requisito de memoria a partir del Q4_K.
- GPU recomendadas: el unico objetivo documentado es AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), a traves del stack ROCm/hrx-system. No se mencionan A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no confirmada. Strix Halo es un APU de gama alta con memoria unificada; no hay informacion sobre otras GPU AMD o NVIDIA.
- Opciones de despliegue: Lemonade (`lemonade pull loom-draft/AtomicChat-Inkling-2-Mini-Hermes-Agent-LoRA-loom`) y `loom-serve` via `hrx-loom[hf]==0.3.0`. Con la version publicada de hrx-loom 0.3.0 y Lemonade no se puede servir el paquete: hay que compilar `loom-serve` desde el commit de loom-port `85a695125d` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI con este paquete (llama.cpp se usa solo como referencia de correccion, no como runtime del paquete).
- Latencia y throughput estimados: no disponibles. Las mediciones de rendimiento frente a llama.cpp no se han vuelto a realizar en Strix Halo.
- Notas de configuracion: `completion_spin_ns=4294967295` activa espera activa de finalizaciones en GPU (consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` reserva el pool de memoria por adelantado.

## Comparativa con modelos similares

| Aspecto | Este paquete (Inkling-2-Mini-Hermes-Agent-LoRA, Q4_K, Loom) | AtomicChat/Inkling-2-Mini-Hermes-Agent-LoRA (GGUF original) | Runtime llama.cpp sobre el mismo GGUF |
|---|---|---|---|
| Parametros | no disponible | no disponible | no disponible |
| Contexto | 40.960 tokens por peticion | no disponible | no disponible |
| Cuantizacion | Q4_K | Q4_K (`Inkling-2-Mini-Hermes-AD-Q4_K.gguf`) | Q4_K |
| Licencia | MIT | MIT | MIT (la del modelo) |
| Hardware objetivo | AMD Strix Halo / ROCm via Loom | Multiples backends | Multiples backends, incluidas GPU de consumo |
| Estado | Borrador; runtime publicado no lo sirve | Checkpoint de referencia | Referencia de correccion en las puertas del paquete |
| Rendimiento medido | no medido | no disponible | no disponible |

No se dispone de datos de parametros, contexto ni benchmarks de los modelos comparables para establecer una comparativa cuantitativa. Cualquier comparacion con otros modelos de la misma categoria (tamano o tarea de agente) queda como no disponible.

## Limitaciones y advertencias

- Estado de borrador: los programas se generaron contra una revision de ROCm/hrx-system (`cffb8e5e85`) que no esta incluida en hrx-loom 0.3.0 ni en Lemonade; es necesario compilar `loom-serve` desde el commit de loom-port indicado. El flujo rapido con Lemonade documentado en la tarjeta no funcionara con las versiones publicadas.
- Sin evidencia de correccion: ninguna de las doce puertas de correccion tiene medicion registrada en Strix Halo. No hay garantia verificada de que la salida coincida con llama.cpp ni con la matematica exacta del modelo.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput; la comparativa con llama.cpp queda pendiente.
- Concurrencia limitada a 1 peticion, lo que restringe el uso en produccion con varios usuarios simultaneos.
- Sin vision en este paquete: aunque el modelo original soporta entrada de imagen, Loom no la soporta aqui.
- Tool calling y razonamiento sin confirmar: la tabla de features marca tool calling, reasoning effort y muestreo como "not determined"; el uso como agente no debe asumirse sin validacion previa.
- Repositorio vacio en el momento de la consulta: tamano de 0,0 GB, 0 descargas y 0 likes, lo que impide verificar que los artefactos esten efectivamente publicados.
- Idiomas soportados no disponibles: no puede garantizarse calidad en castellano ni en otros idiomas distintos del que se valide empiricamente.
- Licencia MIT: permite uso comercial y modificacion, pero al derivar de un checkpoint con licencia MIT y de un runtime ROCm/hrx-system, conviene revisar las condiciones de las dependencias (hrx-system, loom-port) antes de distribuir.
- Riesgo de alucinacion: no evaluado; no hay datos de calidad de generacion del modelo base en la informacion proporcionada.
- Sesgos conocidos: no disponibles.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/AtomicChat-Inkling-2-Mini-Hermes-Agent-LoRA-loom
- Modelo base en Hugging Face: https://huggingface.co/AtomicChat/Inkling-2-Mini-Hermes-Agent-LoRA
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
