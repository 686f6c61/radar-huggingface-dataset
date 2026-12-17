# loom-draft/webAI-Official-TwIL-LM3-loom

## Resumen

`loom-draft/webAI-Official-TwIL-LM3-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `webAI-Official/TwIL-LM3`, en concreto el fichero `TwIL-LM3-Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y su proposito no es definir un modelo nuevo, sino empaquetar un modelo existente para ejecutarlo sobre GPUs AMD mediante el runtime hrx-loom (ecosistema ROCm/hrx-system).

El paquete se ha producido con la herramienta `loom-port` (commit `c78994a957`), sin intervencion de un LLM en el bucle de generacion, y esta orientado a hardware AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). La tarjeta declara una ventana de contexto de 40.960 tokens por peticion, un maximo de 4.096 tokens de salida y concurrencia de 1 peticion simultanea, con una API compatible con OpenAI (`/v1/chat/completions`).

Su relevancia es acotada y experimental: se trata de un runtime en estado de borrador ("draft runtime") que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servir, y cuyas mediciones de rendimiento y gates de correccion aun no se han vuelto a medir en Strix Halo. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete no describe la arquitectura del modelo base; se infiere transformer a partir del checkpoint GGUF, sin confirmacion en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint empaquetado: `TwIL-LM3-Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas Loom (`.loom`, `weights.loom`) con `model.json` |
| Modelo base | `webAI-Official/TwIL-LM3` (revision `8ae7690`) |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Runtime | hrx-loom (build desde `loom-port` commit `c78994a957`, ROCm/hrx-system `4804a0259e`) |
| Hardware objetivo | AMD Strix Halo (gfx1151), Ryzen AI Max+ 395 |
| Esquema de tarjeta | `loom-card/3`; generador de tarjeta `7742274` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base `webAI-Official/TwIL-LM3`, ni el numero de parametros, ni la composicion del dataset de entrenamiento, ni si se aplicaron tecnicas de RLHF o DPO. El unico dato estructural cierto es que el checkpoint original se distribuye en formato GGUF y que el paquete Loom se genera a partir de la variante cuantizada Q4_K_M.

Lo que si describe la tarjeta es la capa de ejecucion: `loom-port` traduce el checkpoint GGUF a programas `.loom` y un fichero `weights.loom`, junto con `tokenizer.json`, `llm_config.json` e `info.json`. El runtime hrx-loom expone una API compatible con OpenAI y permite opciones de ejecucion como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva por adelantado el pool de memoria en lugar de crecimiento elastico). No se declara soporte de decodificacion especulativa, atencion lineal ni otras innovaciones de inferencia: la tarjeta marca la decodificacion especulativa como "not applicable".

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`), con prompts de chat en formato de mensajes.
- Ventana de contexto de 40.960 tokens por peticion, adecuada para documentos largos y conversaciones multi-turno extensas.
- Limite de 4.096 tokens de salida por peticion (preset `max_tokens`).
- Concurrencia limitada a 1 peticion simultanea.
- Tool calling / function calling: estado "not determined"; no hay evidencia registrada.
- Razonamiento / modo thinking: estado "not determined"; no hay evidencia registrada.
- Razonamiento con esfuerzo configurable ("reasoning effort"): no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente conversacional local sobre Strix Halo: el paquete permite levantar un endpoint compatible con OpenAI en una maquina con Ryzen AI Max+ 395 y consumirlo desde clientes que ya hablan el protocolo de OpenAI, sin reescribir integraciones.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto por peticion se pueden resumir o extraer informacion de contratos, informes o expedientes que no caben en ventanas de 4k-8k, manteniendo los datos en el equipo.
- Evaluacion de runtime para ingenieria de inferencia: los gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`, `decision`) sirven para comparar la fidelidad numerica de Loom frente a llama.cpp sobre el mismo GGUF antes de adoptar el runtime.
- Banco de pruebas de portabilidad GGUF a Loom: util para desarrolladores que quieran validar el flujo `loom-port` -> `loom-fetch` -> `loom-serve` con un modelo pequeno y un checkpoint conocido antes de portar modelos mayores.
- Chat de proposito general en entornos sin GPU NVIDIA: al apoyarse en ROCm/hrx-system sobre gfx1151, cubre un nicho de despliegue en hardware AMD integrado que no tiene equivalente directo en CUDA.
- Integracion en Lemonade: el paquete esta pensado para `lemonade pull loom-draft/webAI-Official-TwIL-LM3-loom`, de modo que puede incorporarse al catalogo de modelos de Lemonade una vez que la version publicada de hrx-loom incluya la revision necesaria.
- Generacion de codigo o matematicas: no se puede recomendar con la evidencia disponible, ya que no hay benchmarks ni gates de calidad registrados para este paquete.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que los resultados de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "not yet re-measured", y que todos los gates de correccion aparecen como "not yet re-measured".

| Gate | Descripcion | Strix Halo |
|---|---|---|
| `kernel_tests` | Tests unitarios de los kernels generados frente a implementaciones de referencia | no medido |
| `golden` | Referencia de llama.cpp sobre el mismo GGUF: tokens greedy y top-5 log-probs, prompts cortos y documentos de 1k-32k | no medido |
| `compare` | Salida greedy frente a la referencia de llama.cpp, token a token | no medido |
| `kl` | Distancia de las probabilidades de siguiente palabra frente a la matematica exacta del modelo (ejecucion f32 del mismo GGUF) | no medido |
| `vision` | Entrada de imagen frente a llama.cpp con el mismo proyector | no medido |
| `consistency` | Peticiones concurrentes producen la misma salida que ejecutadas por separado | no medido |
| `spec` | Decodificacion especulativa activada da exactamente la misma salida que desactivada | no medido |
| `agent` | Bucle multi-turno de tool calling: renderizado exacto del prompt, reutilizacion de historial, tool calls validos | no medido |
| `agent_think_off` | Bucle de tool calling con thinking desactivado | no medido |
| `sampling` | temperature, top_k y seed se comportan segun lo especificado; distribucion del primer token coincide con llama.cpp | no medido |
| `logits` | Lectura de logits en host (`llm.logits`): argmax por fila a T=0, top-k frente a llama.cpp, texto greedy sin cambios | no medido |
| `decision` | Respuestas de decision (choice, score, noul probabilities) frente a llama.cpp | no medido |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El paquete usa un checkpoint Q4_K_M, pero la tarjeta no publica el tamano en bytes del modelo ni el consumo de memoria medido.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), a traves del dispositivo `amdgpu://` de hrx-loom.
- Compatibilidad con GPU NVIDIA o Apple Silicon: no disponible; el paquete esta generado para el backend ROCm/hrx-system.
- Cabida en GPU de consumo: no confirmado con mediciones; el hardware de referencia (Strix Halo) es un SoC con memoria unificada, no una GPU dedicada.
- Opciones de despliegue:
  - `loom-serve` de hrx-loom (instalacion con `pipx install "hrx-loom[hf]==0.3.0"`, aunque la tarjeta advierte de que esa version publicada no sirve estos programas y hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`).
  - Lemonade (`lemonade pull loom-draft/webAI-Official-TwIL-LM3-loom`), con la misma salvedad de version.
  - Descarga de artefactos con `loom-fetch huggingface:loom-draft/webAI-Official-TwIL-LM3-loom:chat --output=SmolLM3-3B`.
- Latencia y throughput estimados: no disponibles; las mediciones frente a llama.cpp en Strix Halo no se han vuelto a realizar.
- Nota de rendimiento: la tarjeta indica que las mediciones de rendimiento del paquete usan `completion_spin_ns=4294967295`, que mantiene la CPU ocupada mientras hay trabajo en GPU en vuelo.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de parametros, contexto ni rendimiento del modelo base `webAI-Official/TwIL-LM3` ni de alternativas comparables, por lo que no es posible construir una comparativa con cifras verificables. Como referencia estructural, el unico punto de comparacion mencionado en la tarjeta es llama.cpp ejecutando el mismo checkpoint GGUF, frente al cual el paquete Loom define sus gates de correccion y su comparativa de rendimiento (ambos pendientes de medicion).

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con `loom-port` `c78994a957` contra ROCm/hrx-system `4804a0259e`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia y hay que compilar `loom-serve` desde ese commit concreto.
- Sin evidencia de correccion: todos los gates (`golden`, `compare`, `kl`, `consistency`, `agent`, `sampling`, `logits`, `decision`, entre otros) figuran como "not yet re-measured"; no hay prueba registrada de que la salida coincida con la de llama.cpp sobre el mismo GGUF.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput en Strix Halo para este paquete.
- Concurrencia de 1 peticion: no es adecuado para servir cargas con varios usuarios simultaneos sin escalado horizontal.
- Limite de 4.096 tokens de salida por peticion, que puede quedarse corto en tareas de generacion larga.
- Tool calling y modo thinking sin determinar: no se debe asumir soporte de function calling ni de razonamiento extendido en produccion.
- Idiomas soportados no disponibles: no hay garantia documentada de calidad multilingue.
- Sesgos conocidos y riesgo de alucinacion: no disponibles; no hay evaluacion publicada en la informacion proporcionada.
- Licencia MIT declarada en la tarjeta del paquete, pero la licencia y las condiciones del modelo base `webAI-Official/TwIL-LM3` no se detallan en la informacion disponible; conviene verificarlas antes de un uso comercial.
- Dependencia de hardware: orientado a AMD Strix Halo (gfx1151) mediante ROCm/hrx-system; no hay soporte declarado para otras plataformas.
- El paquete no modifica el checkpoint: cualquier limitacion del modelo base (parametros, calidad, sesgos) se hereda integramente.
- El repositorio figura con 0 descargas, 0 likes y un tamano de 0.0 GB en los metadatos de Hugging Face, lo que sugiere un artefacto recien creado o sin contenido publicado verificable en el momento de la consulta.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/webAI-Official-TwIL-LM3-loom
- Modelo base: https://huggingface.co/webAI-Official/TwIL-LM3
- Repositorio ROCm/hrx-system (runtime Loom): https://github.com/ROCm/hrx-system
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Nota: las busquedas web realizadas devolvieron resultados sobre Loom (la herramienta de grabacion de video de Atlassian) y la marca de ropa Loom, sin relacion con este paquete; no se han encontrado enlaces adicionales relevantes.
