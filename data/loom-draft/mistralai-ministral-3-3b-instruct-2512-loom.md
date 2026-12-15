# loom-draft/mistralai-Ministral-3-3B-Instruct-2512-loom

## Resumen

`loom-draft/mistralai-Ministral-3-3B-Instruct-2512-loom` es un paquete de despliegue para el runtime AMD Loom (ROCm/hrx-system) generado a partir del checkpoint GGUF sin modificar `mistralai/Ministral-3-3B-Instruct-2512-GGUF` en cuantizacion Q4_K_M. No es un modelo nuevo ni un fine-tuning: es una reempaquetado del GGUF original en programas `.loom` y una tarjeta `model.json`, producido con la herramienta `loom-port` (commit `bbb57cca9b`) sin intervencion de ningun LLM en el proceso.

El paquete esta orientado a ejecutar Ministral 3 3B Instruct (diciembre de 2025) sobre GPUs AMD, en concreto el Ryzen AI Max+ 395 "Strix Halo" (gfx1151), exponiendo una API compatible con OpenAI en `/v1/chat/completions`. Su relevancia es acotada pero practica: permite servir el modelo en hardware AMD de consumo y APUs con memoria unificada sin depender de llama.cpp, y sirve como banco de pruebas del ecosistema Loom.

Se trata de un borrador de runtime: la model card advierte explicitamente que las versiones publicadas de `hrx-loom 0.3.0` y Lemonade aun no pueden servir estos programas, y que las mediciones de rendimiento y las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) no se han vuelto a medir para este paquete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (heredada del modelo base Ministral 3 3B Instruct) |
| Parametros totales | 3B (segun el nombre del modelo base) |
| Parametros activos | no aplica (no es MoE, segun la informacion disponible) |
| Longitud de contexto | 40.960 tokens por peticion (configurado en el preset del paquete) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` y `weights.loom` (origen: `Ministral-3-3B-Instruct-2512-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

El paquete no introduce entrenamiento ni modificacion de pesos: reutiliza el checkpoint `Ministral-3-3B-Instruct-2512-Q4_K_M.gguf` del repositorio `mistralai/Ministral-3-3B-Instruct-2512-GGUF` (revision `eb599d4`) y lo traduce a programas Loom generados por `loom-port`. La arquitectura subyacente es la del modelo base Ministral 3 3B Instruct de Mistral AI, de la que esta ficha no dispone de detalles tecnicos (tipo de atencion, composicion del dataset, uso de RLHF/DPO, numero de tokens de entrenamiento) en la informacion proporcionada.

La aportacion tecnica del paquete es de runtime, no de modelo: kernels generados para el backend ROCm/hrx-system, un preset de ejecucion con `max_tokens` de 4.096, soporte de concurrencia de 1 peticion simultanea, y opciones de despliegue como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). El paquete incluye `tokenizer.json`, `llm_config.json`, `model.json` con hashes sha256 de los ficheros fuente y `REPORT.md` con la metodologia de medicion.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno extensas.
- Salida maxima de 4.096 tokens por respuesta (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / thinking mode: no aplicable segun la model card.
- Decodificacion especulativa: no aplicable segun la model card.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en APUs AMD Strix Halo: el paquete expone una API compatible con OpenAI en `127.0.0.1:8080`, de modo que cualquier cliente que hable el protocolo de OpenAI puede conectarse sin cambios de codigo, aprovechando la memoria unificada del Ryzen AI Max+ 395.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por peticion, el modelo puede resumir, extraer informacion o responder preguntas sobre contratos, informes o codebases de tamano medio en una sola pasada.
- Prototipado de aplicaciones de chat sobre hardware AMD: util para desarrolladores que quieren validar prompts y flujos conversacionales en GPU AMD sin depender de CUDA ni de llama.cpp.
- Evaluacion del runtime Loom: el paquete actua como banco de pruebas para medir la fidelidad de los kernels generados frente a la referencia de llama.cpp (puertas `golden`, `compare`, `kl`, `logits`), aunque en esta publicacion las mediciones estan pendientes.
- Generacion de texto en entornos con requisitos de licencia permisiva: la licencia MIT del paquete facilita su integracion en productos comerciales, siempre que se respeten las condiciones del modelo base.
- Servicio de chat de baja concurrencia en local: con 1 peticion concurrente y 4.096 tokens de salida maxima, encaja en escenarios de uso personal o de equipo pequeno donde no se requiere escalado horizontal.
- Integracion via Lemonade: el paquete se puede descargar con `lemonade pull`, lo que facilita su incorporacion a flujos de trabajo que ya usan Lemonade como gestor de modelos (con la salvedad del borrador de runtime).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados para Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de correccion aparecen como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base es de 3B parametros en Q4_K_M, lo que en la practica se situa en el entorno de 2-3 GB de pesos, aunque la informacion proporcionada no confirma la cifra.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). No se mencionan otras GPU en la model card.
- Compatibilidad con GPU de consumo: el paquete esta disenado para APUs AMD con memoria unificada; no hay datos sobre RTX 4090, A100 ni H100.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), descarga con `loom-fetch`, y Lemonade (`lemonade pull`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Nota critica de despliegue: las versiones publicadas de `hrx-loom 0.3.0` y Lemonade no pueden servir estos programas todavia; es necesario compilar `loom-serve` desde el commit `bbb57cca9bfc4f265a3c8a32208d6b870b5eb941` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| `loom-draft/mistralai-Ministral-3-3B-Instruct-2512-loom` | 3B | 40.960 tokens | MIT | `.loom` (Loom / ROCm) | Borrador de runtime, mediciones pendientes |
| `mistralai/Ministral-3-3B-Instruct-2512-GGUF` | 3B | no disponible en esta ficha | MIT (segun el paquete) | GGUF | Modelo base sin modificar; runtime estandar (llama.cpp y similares) |
| Otros modelos de 3B en GGUF | no disponible | no disponible | no disponible | GGUF | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Borrador de runtime: las versiones publicadas de `hrx-loom 0.3.0` y Lemonade no sirven estos programas; hay que compilar `loom-serve` desde un commit concreto de `loom-port`.
- Mediciones ausentes: todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured" para Strix Halo, por lo que no hay evidencia registrada de fidelidad frente a llama.cpp.
- Tool calling no determinado: el soporte de function calling no esta verificado en este paquete.
- Sin vision: Loom no soporta entrada de imagen, aunque el modelo upstream si la tiene.
- Concurrencia limitada a 1 peticion simultanea, lo que restringe su uso en produccion con trafico paralelo.
- Salida maxima de 4.096 tokens por respuesta, inferior al contexto total de 40.960 tokens.
- Sin datos de idiomas soportados ni de sesgos conocidos en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es una caracteristica general de los modelos de 3B y debe mitigarse con verificacion externa.
- Licencia MIT del paquete, pero conviene revisar las condiciones del modelo base Mistral para uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0.0 GB, lo que sugiere que los artefactos pueden no estar completamente subidos o que la metadata no refleja el contenido real.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/mistralai-Ministral-3-3B-Instruct-2512-loom
- Modelo base en Hugging Face: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/bbb57cca9bfc4f265a3c8a32208d6b870b5eb941
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
