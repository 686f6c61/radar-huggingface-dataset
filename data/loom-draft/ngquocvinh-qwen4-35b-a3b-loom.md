# loom-draft/ngquocvinh-Qwen4-35B-A3B-loom

## Resumen

`loom-draft/ngquocvinh-Qwen4-35B-A3B-loom` es un paquete de despliegue en formato Loom (`.loom` programs y una tarjeta `model.json`) para el checkpoint GGUF `Qwen4-35B-A3B-Q4_K_XL.gguf`, publicado por el usuario `ngquocvinh`. No es un modelo nuevo ni un fine-tune: es un artefacto de portabilidad que traduce los pesos GGUF originales a programas ejecutables por el runtime Loom de ROCm (repositorio `ROCm/hrx-system`), generado con la herramienta `loom-port` sin intervencion de un LLM en el bucle.

El modelo subyacente es un Qwen4 de 35 000 millones de parametros totales y 3 000 millones activos (nomenclatura A3B, propia de una arquitectura Mixture of Experts), afinado sobre el checkpoint base de `ngquocvinh` y cuantizado en `Q4_K_XL`. El paquete esta orientado a hardware AMD, en concreto al APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151), y expone una API compatible con OpenAI en `/v1/chat/completions`.

Su relevancia es acotada pero tecnica: demuestra la ruta de ejecucion de modelos GGUF grandes sobre GPUs AMD mediante un runtime alternativo a llama.cpp, con una bateria de puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `agent`, `sampling`, entre otras) que comparan la salida de Loom contra la referencia de llama.cpp. En el momento de la publicacion, ninguna de esas puertas tiene medicion registrada para Strix Halo y el runtime es un borrador que no puede servirse con la version publicada de `hrx-loom` 0.3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre A3B sugiere Mixture of Experts; no confirmado en la model card) |
| Parametros totales | 35 000 millones (segun el identificador `Qwen4-35B-A3B`) |
| Parametros activos | 3 000 millones (segun el identificador `A3B`) |
| Longitud de contexto | 40 960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_XL (GGUF); el paquete Loom no incluye otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`Qwen4-35B-A3B-Q4_K_XL.gguf`) convertido a programas Loom (`program/*.loom`, `weights.loom`) |
| Tokens maximos de salida | 4 096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | compatible con OpenAI (`/v1/chat/completions`) |
| Hardware objetivo | AMD Strix Halo (gfx1151), Ryzen AI Max+ 395 |
| Version de esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo subyacente, los datos de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO. Lo unico deducible es la nomenclatura del identificador (`Qwen4-35B-A3B`), que apunta a un transformer con capas Mixture of Experts de 35 000 millones de parametros totales y 3 000 millones activos por token, y la referencia a un checkpoint base de `ngquocvinh` que a su vez es un GGUF.

La innovacion tecnica del artefacto no esta en el modelo sino en la capa de ejecucion. `loom-port` (commit `c78994a957`) genera programas Loom a partir del GGUF sin modificar los pesos, compilados contra `ROCm/hrx-system` (commit `4804a0259e`) con backports de runtime. El paquete incluye `model.json` y `model.json.lock` con los ficheros fuente fijados por sha256, `tokenizer.json`, `llm_config.json`, `info.json` con las mediciones y `REPORT.md` con la metodologia. La tarjeta declara explicitamente que se trata de un runtime en borrador: la version publicada de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas todavia, y hay que compilar `loom-serve` desde el mismo commit de `loom-port` con Bazel (`bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`).

La decodificacion especulativa se marca como "no aplicable" en este paquete. El rendimiento frente a llama.cpp en Strix Halo aparece como "not yet re-measured": los resultados no se han vuelto a medir para esta publicacion.

## Capacidades

- Generacion de texto en chat multi-turno mediante API compatible con OpenAI.
- Contexto de 40 960 tokens por peticion, suficiente para documentos largos y conversaciones extensas.
- Capacidad de vision: el modelo original la tiene, pero Loom no la soporta; la fila `image input` figura como no soportada.
- Tool calling: estado "not determined" en la model card; no hay evidencia registrada.
- Razonamiento / modo thinking: estado "not determined"; la puerta `agent_think_off` existe pero no tiene medicion.
- Razonamiento con esfuerzo configurable (reasoning effort): estado "not determined".
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined"; la puerta `sampling` no tiene medicion registrada.
- Concurrencia: 1 peticion simultanea.
- Audio: no aplicable.
- Decodificacion especulativa: no aplicable en este paquete.

## Casos de uso

- Evaluacion de runtimes AMD en produccion: el paquete sirve para medir el rendimiento real de Loom frente a llama.cpp sobre Strix Halo con un modelo de 35 000 millones en Q4_K_XL. Es el caso de uso principal declarado por el autor, aunque las mediciones aun no se han publicado.
- Chat local en un APU Ryzen AI Max+ 395: con 40 960 tokens de contexto y una sola peticion concurrente, encaja en un asistente personal de un unico usuario sobre hardware de escritorio con memoria unificada, sin GPU discreta.
- Procesamiento de documentos largos: la ventana de 40 960 tokens permite resumir o extraer informacion de informes, contratos o articulos de hasta unas 30 000 palabras en una sola pasada, siempre que se acepte el limite de 4 096 tokens de salida.
- Banco de pruebas de correccion numerica: las puertas `kl`, `logits` y `compare` estan disenadas para validar que las probabilidades de Loom no se alejan mas del calculo exacto en f32 que las de llama.cpp; util para equipos que portan kernels a ROCm.
- Integracion en pipelines con cliente OpenAI: al exponer `/v1/chat/completions` en `127.0.0.1:8080`, se puede apuntar cualquier SDK compatible con OpenAI al servidor local para tareas de generacion de texto por lotes de un solo hilo.
- Prototipado de agentes con tool calling: pendiente de confirmacion, ya que la puerta `agent` no tiene medicion registrada; no es un caso de uso recomendado en produccion hasta que se publique evidencia.
- Desarrollo de kernels y portabilidad de modelos: el paquete documenta el flujo completo (`loom-fetch`, `loom-serve`, `model.json.lock` con sha256) y sirve como referencia para portar otros GGUF a Loom.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una tabla de puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) pero todas aparecen como "not yet re-measured" para Strix Halo. Tampoco hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Como referencia de orden de magnitud, un GGUF Q4_K_XL de 35 000 millones de parametros ocupa del orden de 18-20 GB en disco; el runtime Loom anade el pool de memoria del preset, que con `--pool_backing=fixed` se reserva por adelantado.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), APU con memoria unificada. No se mencionan A100, H100 ni RTX 4090.
- GPU de consumo: el paquete esta pensado para un APU con memoria unificada, no para GPUs discretas de consumo; no hay datos de compatibilidad con RTX 4090 ni similares.
- Despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"`), `loom-fetch` para descargar el paquete y Lemonade (`lemonade pull loom-draft/ngquocvinh-Qwen4-35B-A3B-loom`). La tarjeta advierte que la version publicada de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas y que hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port`.
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no documentadas para este paquete; el checkpoint GGUF original puede usarse con llama.cpp, pero el artefacto Loom no.
- Ajustes de ejecucion: `completion_spin_ns=4294967295` activa espera activa de finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` reserva el pool de memoria por adelantado.
- Latencia y throughput: no disponibles; las mediciones frente a llama.cpp en Strix Halo no se han vuelto a medir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| `loom-draft/ngquocvinh-Qwen4-35B-A3B-loom` | 35B totales / 3B activos | 40 960 | Loom (`.loom`), runtime `hrx-loom` en borrador | MIT | Publicado, sin mediciones |
| `ngquocvinh/Qwen4-35B-A3B-GGUF` (checkpoint base) | 35B totales / 3B activos | no disponible | GGUF, ejecutable con llama.cpp | no disponible en la informacion | Checkpoint de origen, commit `623475e` |
| Modelo Qwen4-35B-A3B original | 35B totales / 3B activos | no disponible | pesos originales | no disponible | No referenciado en la informacion |

No hay datos de rendimiento comparado con alternativas de la misma categoria, por lo que la comparativa se limita a formato, runtime y disponibilidad.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron contra una revision concreta de `ROCm/hrx-system` (`4804a0259e`) y no se pueden servir con `hrx-loom` 0.3.0 ni con Lemonade; hay que compilar `loom-serve` desde el commit indicado.
- Sin evidencia de correccion: las doce puertas de la tabla de correccion aparecen como "not yet re-measured". No hay prueba registrada de que la salida coincida con llama.cpp ni de que las probabilidades se ajusten al calculo en f32.
- Funcionalidades sin determinar: tool calling, razonamiento, reasoning effort y muestreo figuran como "not determined"; no deben asumirse en produccion.
- Vision no soportada: el modelo original acepta imagenes, pero Loom no; la puerta `vision` existe sin medicion.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4 096 tokens, lo que restringe escenarios de servidor multiusuario.
- Contexto de 40 960 tokens por peticion: no hay informacion sobre degradacion de calidad en ventanas largas ni sobre el metodo de extension de contexto.
- Idiomas no especificados: no se declara cobertura multilingue, por lo que no se debe asumir.
- Sesgos y alucinacion: no hay informacion sobre sesgos, datos de entrenamiento ni tasas de alucinacion.
- Licencia MIT declarada en la tarjeta, pero el checkpoint base de `ngquocvinh` no tiene licencia documentada en la informacion disponible; conviene verificar la cadena de licencias antes de uso comercial.
- Cero descargas y cero likes en el momento de la consulta: no hay validacion de la comunidad.
- La busqueda web no devuelve informacion relevante sobre este modelo; los resultados corresponden a productos homonimos (Loom de grabacion de video, Loom de ropa).

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/ngquocvinh-Qwen4-35B-A3B-loom
- Checkpoint GGUF base: https://huggingface.co/ngquocvinh/Qwen4-35B-A3B-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
