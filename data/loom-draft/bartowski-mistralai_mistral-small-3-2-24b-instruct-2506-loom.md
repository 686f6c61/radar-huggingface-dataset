# loom-draft/bartowski-mistralai_Mistral-Small-3.2-24B-Instruct-2506-loom

## Resumen

Este repositorio no contiene un modelo nuevo, sino un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado a partir del checkpoint GGUF cuantizado Q4_K_M de `mistralai/Mistral-Small-3.2-24B-Instruct-2506`, en la version publicada por bartowski. Lo mantiene el usuario `loom-draft` y esta orientado a la ejecucion del modelo en GPUs AMD mediante el runtime hrx-loom, con especial atencion al chip AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El modelo subyacente es Mistral Small 3.2 24B Instruct 2506, un transformer denso de 24.000 millones de parametros de Mistral AI con capacidad de vision en su version original. El paquete Loom expone una API compatible con OpenAI (`/v1/chat/completions`) con una ventana de contexto configurada de 40.960 tokens por peticion, un maximo de 4.096 tokens de salida y concurrencia de una sola peticion.

Su relevancia es acotada: se trata de un runtime en estado de borrador (draft), con los gates de correccion aun sin re-medir y con la entrada de imagen no soportada por Loom, por lo que no es un artefacto listo para produccion. Resulta util como referencia tecnica para quienes experimentan con inferencia de GGUF sobre GPUs AMD y con el ecosistema Loom.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Mistral Small 3.2 24B Instruct 2506); empaquetado como programas Loom generados por loom-port |
| Parametros totales | 24B (segun el nombre del modelo base) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | MIT (segun los metadatos del repo y la model card) |
| Formato de pesos | Programas Loom (`program/*.loom`, `weights.loom`), derivados de un GGUF Q4_K_M; incluye `tokenizer.json`, `llm_config.json`, `model.json` |

## Arquitectura y entrenamiento

El modelo subyacente, Mistral Small 3.2 24B Instruct 2506, es un transformer denso de 24B parametros de Mistral AI. La informacion disponible en este repositorio no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden a la model card original de Mistral AI, no incluida aqui.

La innovacion tecnica de este repositorio no esta en el modelo sino en el empaquetado: `loom-port` (commit `c78994a957`) genera programas `.loom` y kernels a partir del GGUF sin modificar los pesos, apuntando al runtime ROCm/hrx-system (commit `4804a0259e`). El paquete se publica como runtime en borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo todavia, y es necesario compilar `loom-serve` desde el mismo commit de loom-port. La model card indica que se usaron backports del runtime de loom-port y que el generador se ejecuto sin un LLM en el bucle.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion y hasta 4.096 tokens de salida (preset `max_tokens`).
- Concurrencia de una sola peticion simultanea.
- Tool calling: estado "no determinado" en la model card del paquete.
- Razonamiento / thinking: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no soportada por Loom, aunque el modelo original de Mistral AI si la soporta.
- Entrada/salida de audio: no aplicable.
- Muestreo (sampling): estado "no determinado".
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de inferencia GGUF sobre GPUs AMD: el paquete permite ejecutar el checkpoint Q4_K_M de Mistral Small 3.2 24B en hardware AMD mediante hrx-loom y `loom-serve`, sirviendo como banco de pruebas para medir latencia y correccion frente a llama.cpp.
- Desarrollo de aplicaciones con API compatible con OpenAI: al exponer `/v1/chat/completions` en `127.0.0.1:8080`, se puede conectar un cliente existente (por ejemplo, un SDK de OpenAI) sin cambios de codigo para prototipar asistentes conversacionales.
- Procesamiento de documentos largos en un solo turno: con 40.960 tokens de contexto por peticion, el modelo puede resumir o responder preguntas sobre documentos extensos sin troceado previo.
- Experimentacion con el ecosistema Loom: sirve para validar el flujo `loom-fetch` + `loom-serve`, el formato `model.json` (schema `loom-card/3`) y los gates de correccion de loom-benchmark.
- Integracion con Lemonade: la model card documenta `lemonade pull` como via de despliegue, aunque advierte de que las versiones actuales de Lemonade aun no pueden servir este paquete.
- Generacion de codigo y texto tecnico en entornos de desarrollo local: el modelo base Mistral Small 3.2 24B Instruct 2506 esta orientado a instrucciones; con 4.096 tokens de salida y 40k de contexto puede asistir en tareas de programacion dentro de una estacion de trabajo con GPU AMD.
- Comparativa de rendimiento frente a llama.cpp: la model card define gates `golden`, `compare` y `kl` contra una referencia de llama.cpp sobre el mismo GGUF, utiles para estudios de fidelidad numerica del runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados para Strix Halo (gfx1151) "no se han re-medido todavia", y todos los gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia orientativa, un checkpoint de 24B en Q4_K_M ocupa del orden de 13-15 GB de pesos, pero la model card no publica medidas de memoria del paquete Loom.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con runtime ROCm/hrx-system.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el paquete esta generado para el backend `amdgpu://` de Loom.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `c78994a957` de loom-port mientras no exista release de hrx-loom con esa revision), `loom-fetch` para descarga, y Lemonade (`lemonade pull`) con la advertencia de que las versiones publicadas aun no sirven este paquete.
- Parametros de ejecucion documentados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles; la model card no incluye mediciones para este paquete.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| Este paquete (loom-draft, Mistral Small 3.2 24B Instruct 2506 Q4_K_M) | 24B denso | 40.960 tokens | Loom (.loom) sobre hrx-loom / ROCm | MIT | Borrador, gates sin re-medir |
| bartowski/mistralai_Mistral-Small-3.2-24B-Instruct-2506-GGUF | 24B denso | no disponible | GGUF (llama.cpp) | MIT (segun el paquete) | Publicado, es la fuente del paquete |
| Mistral Small 3.2 24B Instruct 2506 (original de Mistral AI) | 24B denso | no disponible en la informacion proporcionada | Pesos originales (safetensors) | no disponible en la informacion proporcionada | Modelo upstream, con soporte de vision |

La comparativa se limita a estas tres variantes del mismo modelo base; no se dispone de datos de rendimiento para contrastar con otras familias.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con loom-port `c78994a957` contra hrx-system `4804a0259e`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos, y hay que compilar `loom-serve` desde ese commit.
- Gates de correccion sin evidencia: todos los gates aparecen como "not yet re-measured", por lo que no hay verificacion publicada de fidelidad frente a llama.cpp.
- Entrada de imagen no soportada por Loom, aunque el modelo original de Mistral AI si la admite.
- Tool calling y sampling con estado "no determinado": no hay garantia documentada de que funcionen correctamente.
- Concurrencia limitada a una peticion simultanea, lo que restringe su uso en servicios con carga paralela.
- Limite de 4.096 tokens de salida por peticion (preset `max_tokens`).
- Contexto de 40.960 tokens por peticion, inferior al contexto nativo del modelo base segun la configuracion del paquete.
- Licencia MIT declarada en el repo, pero la licencia del modelo upstream de Mistral AI no se detalla en la informacion proporcionada; conviene verificar los terminos de Mistral AI antes de uso comercial.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card del paquete; son los propios de un modelo de lenguaje de 24B.
- El repositorio tiene 0 descargas y 0 likes, y un tamano de 0.0 GB en los metadatos, lo que sugiere que los pesos no estan subidos o no se han medido; no se puede confirmar la integridad del paquete desde los metadatos.
- La busqueda web realizada no devuelve informacion sobre este modelo: los resultados corresponden a Loom (la herramienta de grabacion de video) y a la marca de ropa Loom, sin relacion con el runtime.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-mistralai_Mistral-Small-3.2-24B-Instruct-2506-loom
- Modelo base GGUF (bartowski): https://huggingface.co/bartowski/mistralai_Mistral-Small-3.2-24B-Instruct-2506-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
