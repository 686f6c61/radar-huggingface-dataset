# loom-draft/turintech-gemma-4-E4B-it-Artemis-loom

## Resumen

`loom-draft/turintech-gemma-4-E4B-it-Artemis-loom` es un paquete de despliegue para el runtime AMD Loom, no un modelo entrenado desde cero. Contiene programas `.loom` generados automaticamente con la herramienta `loom-port` a partir del checkpoint GGUF sin modificar `turintech/gemma-4-E4B-it-Artemis-GGUF` (variante Q4_0), junto con un `model.json` que actua como tarjeta del paquete. El modelo subyacente es un Gemma 4 E4B instruction-tuned en su version Artemis, aunque la model card del paquete no detalla arquitectura, parametros ni datos de entrenamiento del modelo base.

Su relevancia es acotada pero tecnica: demuestra el flujo de portado de un GGUF a Loom para GPU AMD Strix Halo (gfx1151, Ryzen AI Max+ 395), expone una API compatible con OpenAI (`/v1/chat/completions`) con 40.960 tokens de contexto por peticion y 4.096 tokens maximos de salida, y documenta explicitamente que es un "draft runtime": las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade aun no pueden servirlo, por lo que requiere compilar `loom-serve` desde un commit concreto de `loom-port`. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y un tamano de 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo subyacente Gemma 4 E4B; el paquete contiene programas Loom generados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_0 (checkpoint GGUF de origen `gemma-4-E4B-it-Artemis-Q4_0.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) y programas Loom (`program/*.loom`, `weights.loom`) |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | OpenAI-style `/v1/chat/completions` |
| Hardware objetivo | AMD Strix Halo (gfx1151), Ryzen AI Max+ 395 |
| Esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura ni el proceso de entrenamiento del modelo subyacente. Lo que si se documenta es el pipeline de generacion del paquete: los programas `.loom` se produjeron con `loom-port` en el commit `c78994a957`, compilado contra `ROCm/hrx-system` en el commit `4804a0259e` con backports de runtime de `loom-port`. La generacion se hizo "solo con el generador, sin LLM en el bucle" (the generator alone, no LLM in the loop). El checkpoint de origen es `turintech/gemma-4-E4B-it-Artemis-GGUF` en la revision `55c5a89`, y el archivo concreto es `gemma-4-E4B-it-Artemis-Q4_0.gguf`.

El paquete incluye `model.json` y `model.json.lock` (con hashes sha256 verificados por `loom-fetch`), `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md`. La tarjeta indica que las mediciones de rendimiento y las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aun no se han vuelto a medir en Strix Halo, por lo que no hay evidencia registrada de ninguna de ellas. No se mencionan datos sobre RLHF, DPO, numero de tokens de entrenamiento ni innovaciones como decodificacion especulativa (marcada como "not applicable").

## Capacidades

- Generacion de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, con un maximo de 4.096 tokens de salida por defecto.
- Concurrencia limitada a 1 peticion simultanea.
- Tool calling: estado "not determined" (sin determinar).
- Razonamiento / thinking: estado "not determined" (sin determinar).
- Reasoning effort: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no soportada por Loom (el modelo upstream si la tiene).
- Entrada/salida de audio: no soportada por Loom (el modelo upstream si la tiene).
- Muestreo (temperature, top_k, seed, etc.): estado "not determined" (sin determinar).
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue experimental en AMD Strix Halo: el paquete sirve para evaluar el runtime Loom sobre una APU Ryzen AI Max+ 395 (gfx1151) con el backend `amdgpu://` y las opciones `completion_spin_ns=4294967295` y `--pool_backing=fixed`, midiendo latencia y throughput frente a llama.cpp (aunque las mediciones aun no se han repetido).
- Integracion en pipelines compatibles con OpenAI: al exponer `/v1/chat/completions`, puede conectarse a clientes y orquestadores que ya hablan el formato de OpenAI sin adaptadores adicionales, siempre que se acepte el limite de una peticion concurrente.
- Prototipado de asistentes conversacionales con contexto largo: los 40.960 tokens por peticion permiten mantener conversaciones multi-turno o procesar documentos extensos en una sola llamada, con un tope de 4.096 tokens de respuesta.
- Evaluacion de portabilidad de GGUF a Loom: util para desarrolladores que quieran reproducir el flujo `loom-port` sobre otros checkpoints GGUF y comparar la salida greedy y las probabilidades top-5 contra la referencia de llama.cpp mediante las puertas `golden` y `compare`.
- Investigacion de runtime y kernels: los programas `program/*.loom` generados permiten inspeccionar y probar kernels contra implementaciones de referencia (`kernel_tests`) y medir la fidelidad numerica del siguiente token (`kl`) frente a una ejecucion f32 del mismo GGUF.
- Banco de pruebas de inferencia en GPU AMD: sirve como caso de estudio para medir el efecto de `completion_spin_ns` (espera activa de finalizaciones GPU) y `--pool_backing=fixed` (pool de memoria fijo) en el rendimiento del servidor `loom-serve`.
- Escenarios con modalidades adicionales: no recomendado para cargas que requieran imagen o audio, ya que Loom no las soporta en este paquete aunque el modelo upstream si las tenga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados para este paquete en Strix Halo (gfx1151) "not yet re-measured" y que todas las puertas de correccion aparecen sin medicion registrada. Tampoco hay datos de MMLU, HumanEval, GSM8K ni comparativas numericas con llama.cpp en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible. El checkpoint de origen es Q4_0, pero no se publica el tamano en bytes ni el consumo de memoria del runtime Loom.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con backend `amdgpu://`.
- Compatibilidad con GPU consumer: el paquete esta disenado para la APU Strix Halo; no se documenta soporte para NVIDIA, Apple Silicon ni otras GPU AMD.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`) o Lemonade (`lemonade pull loom-draft/turintech-gemma-4-E4B-it-Artemis-loom`). Las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir el paquete; hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Descarga de pesos: `loom-fetch huggingface:loom-draft/turintech-gemma-4-E4B-it-Artemis-loom:chat --output=gemma-4-E4B-it-qat-q4_0-unquantized`.
- Latencia y throughput: no disponibles (pendientes de volver a medir en Strix Halo).
- Concurrencia: 1 peticion concurrente por defecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/turintech-gemma-4-E4B-it-Artemis-loom` | no disponible | 40.960 tokens | sin mediciones registradas | MIT | paquete Loom draft, 0 descargas |
| `turintech/gemma-4-E4B-it-Artemis-GGUF` (modelo base) | no disponible | no disponible | no disponible | no disponible en esta ficha | GGUF publico en Hugging Face |
| llama.cpp sobre el mismo GGUF | no disponible | no disponible | referencia usada por las puertas `golden` y `compare` | no disponible | runtime ampliamente disponible |

La informacion proporcionada no incluye datos de parametros, contexto ni benchmarks de los modelos comparables, por lo que la comparativa se limita a lo documentado en la model card.

## Limitaciones y advertencias

- Estado "draft runtime": las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `c78994a957` de `loom-port`.
- Sin evidencia de correccion: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured". No hay garantia registrada de que la salida coincida con llama.cpp.
- Funcionalidades sin determinar: tool calling, razonamiento/thinking y muestreo figuran como "not determined".
- Modalidades no soportadas por Loom: imagen y audio, aunque el modelo upstream si las tenga.
- Concurrencia de 1 peticion: no apto para cargas de produccion con trafico concurrente sin escalado horizontal.
- Contexto y salida acotados: 40.960 tokens de entrada por peticion y 4.096 tokens de salida por defecto.
- Sesgos y alucinaciones: no hay informacion especifica en la model card; al ser un modelo de lenguaje, persiste el riesgo habitual de alucinacion, agravado por la ausencia de mediciones de calidad.
- Licencia MIT declarada en el paquete, pero no se detallan las condiciones del checkpoint de origen `turintech/gemma-4-E4B-it-Artemis-GGUF`; conviene verificar la licencia del modelo base antes de uso comercial.
- Repositorio sin traccion: 0 descargas y 0 likes, tamano de 0.0 GB, creado y actualizado el 2026-12-17; no hay evidencia de uso en comunidad.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento adecuado en castellano ni en otros idiomas.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/turintech-gemma-4-E4B-it-Artemis-loom
- Checkpoint base: https://huggingface.co/turintech/gemma-4-E4B-it-Artemis-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Herramienta loom-port (commit de referencia): https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/

Nota: los resultados de busqueda web devueltos corresponden a Loom (la herramienta de grabacion de video) y a la marca de ropa Loom, no al runtime AMD Loom, por lo que no se han incluido como enlaces relevantes.
