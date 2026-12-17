# loom-draft/SolsticeAI-Qwen4-35B-A3B-loom

## Resumen

SolsticeAI-Qwen4-35B-A3B-loom es un paquete de ejecucion en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por `loom-port` a partir del checkpoint GGUF sin modificar `SolsticeAI/Qwen4-35B-A3B-GGUF` (cuantizacion `UD-Q4_K_XL`). No es un modelo nuevo ni un fine-tuning: es un artefacto de compilacion/portado que traduce los pesos y la configuracion del modelo base a programas ejecutables sobre el stack ROCm/hrx-system, orientado a aceleradores AMD con arquitectura gfx1151 (Strix Halo, Ryzen AI Max+ 395).

El modelo subyacente es un Qwen4 de 35.000 millones de parametros totales con 3.000 millones activos (MoE, segun la nomenclatura A3B). El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), con contexto de 40.960 tokens por peticion, 4.096 tokens maximos de salida y concurrencia de 1 peticion. Su relevancia actual es acotada: se trata de un runtime en borrador (revision `c78994a957` de loom-port, construido contra hrx-system `4804a0259e`), no servible por las versiones publicadas de hrx-loom 0.3.0 ni por Lemonade sin recompilar `loom-serve`, y sin mediciones de rendimiento ni evidencia de gates de correccion registradas todavia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (segun nomenclatura A3B del modelo base; detalles internos no disponibles) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF de origen, 2 shards) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado como programas `.loom` y `weights.loom` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Esquema de tarjeta | loom-card/3 |
| Generador | loom-port `c78994a957` |
| Runtime objetivo | ROCm/hrx-system `4804a0259e` (gfx1151 / Strix Halo) |

## Arquitectura y entrenamiento

El paquete no documenta la arquitectura interna del modelo base mas alla de su identificador (`Qwen4-35B-A3B`), que indica un transformer con mezcla de expertos de 35B totales y 3B activos. La cuantizacion empleada es `UD-Q4_K_XL`, una variante de 4 bits con mezcla dinamica de precisiones (formato Unsloth Dynamic), distribuida en dos ficheros GGUF.

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni metodos de alineacion (RLHF/DPO). La innovacion tecnica del artefacto no reside en el modelo sino en el pipeline de portado: `loom-port` genera los kernels y programas Loom a partir del GGUF y de `llm_config.json` sin modelo en el bucle ("the generator alone, no LLM in the loop"), y `loom-fetch` verifica los sha256 de los ficheros fuente fijados en `model.json.lock`. El paquete incluye `tokenizer.json`, `llm_config.json`, `info.json` (mediciones y versiones) y `REPORT.md` (metodologia de medicion).

## Capacidades

- Generacion de texto conversacional mediante API estilo OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno extensas.
- Salida limitada a 4.096 tokens por respuesta.
- Tool calling: estado no determinado ("not determined") en la tarjeta.
- Razonamiento / modo thinking: estado no determinado.
- Esfuerzo de razonamiento (reasoning effort): estado no determinado.
- Muestreo (sampling): estado no determinado.
- Entrada de imagen: no soportada en Loom, aunque el modelo upstream si la tiene.
- Entrada/salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable en este paquete.
- Concurrencia: 1 peticion simultanea.
- Idiomas: no disponibles.

## Casos de uso

- Asistente local en equipos AMD Strix Halo: el paquete esta compilado especificamente para gfx1151 (Ryzen AI Max+ 395), lo que permite ejecutar un MoE de 35B en cuantizacion 4 bits en un APU con memoria unificada, sin GPU dedicada.
- Procesamiento de documentos largos en local: los 40.960 tokens de contexto permiten resumir, extraer informacion o responder preguntas sobre contratos, informes o codebases de tamano medio en una sola peticion.
- Evaluacion de runtimes alternativos a llama.cpp: el paquete existe para comparar el rendimiento y la fidelidad numerica de Loom frente a llama.cpp sobre el mismo GGUF, con gates definidos (golden, compare, kl, sampling, logits, decision).
- Desarrollo de kernels y tooling ROCm: al estar generado por loom-port, sirve como caso de prueba para validar la generacion de kernels y el backend hrx-system en hardware AMD.
- Chat de proposito general con privacidad de datos: al ejecutarse en local con API compatible con OpenAI, se puede integrar en herramientas que ya hablan ese protocolo sin enviar datos a la nube.
- Banco de pruebas de cuantizacion UD-Q4_K_XL: permite medir la degradacion de un MoE 35B-A3B en 4 bits dinamico frente a referencias en f32 mediante el gate `kl`.
- Prototipado de agentes multi-turno: el gate `agent` contempla bucles de tool calling multi-turno con reutilizacion de historial, aunque el soporte de tool calling en este paquete aun no esta determinado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que los resultados para Strix Halo "are not yet re-measured" y que todos los gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured", es decir, sin evidencia registrada.

## Requisitos de hardware

- VRAM/memoria estimada: no disponible en la tarjeta. Un MoE de 35B en Q4_K_XL ocupa del orden de 18-20 GB de pesos, pero el dato no esta confirmado en la informacion proporcionada.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada.
- Otras GPU: no disponible; el paquete esta generado para el backend `amdgpu://` de hrx-system.
- Cabe en GPU de consumo: si, en APUs Strix Halo con memoria unificada suficiente; no hay datos para GPUs NVIDIA o AMD discretas.
- Despliegue: Lemonade (`lemonade pull loom-draft/SolsticeAI-Qwen4-35B-A3B-loom`) o `loom-serve` directamente, con `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`. Requiere compilar `loom-serve` desde el commit `c78994a957` de loom-port con Bazel si se usa la version publicada de hrx-loom 0.3.0.
- Latencia y throughput: no disponibles (sin mediciones registradas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SolsticeAI-Qwen4-35B-A3B-loom | 35B totales / 3B activos | 40.960 tokens | Sin mediciones | MIT | Paquete Loom en borrador, solo AMD gfx1151 |
| SolsticeAI/Qwen4-35B-A3B-GGUF (base) | 35B totales / 3B activos | no disponible | Referencia llama.cpp para los gates | MIT | GGUF publico, ejecutable con llama.cpp |
| Qwen4-35B-A3B sin cuantizar | 35B totales / 3B activos | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

La comparativa se limita al modelo base y a su variante sin cuantizar porque la informacion proporcionada no incluye otros modelos de la misma categoria con datos verificables.

## Limitaciones y advertencias

- Runtime en borrador: el paquete no es servible con hrx-loom 0.3.0 ni con Lemonade sin recompilar `loom-serve` desde el commit `c78994a957` de loom-port; cualquier actualizacion del runtime puede romper la compatibilidad.
- Sin evidencia de correccion: ninguno de los gates (`golden`, `compare`, `kl`, `sampling`, `logits`, `decision`, `agent`, etc.) tiene ejecucion registrada, por lo que no hay garantia de que la salida coincida con la referencia de llama.cpp.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput en Strix Halo.
- Concurrencia de 1 peticion: no apto para cargas con multiples usuarios simultaneos.
- Sin vision: el modelo upstream soporta imagenes, pero Loom no; la capacidad se pierde en este paquete.
- Tool calling, thinking y sampling sin determinar: no se debe asumir su funcionamiento en produccion.
- Salida maxima de 4.096 tokens: limita respuestas largas y generacion de codigo extenso.
- Idiomas no documentados: no hay lista de idiomas soportados.
- Sesgos y alucinacion: no hay informacion especifica del modelo base en la documentacion proporcionada; al ser un modelo generativo de texto, el riesgo de alucinacion existe y no esta cuantificado.
- Licencia MIT: permite uso comercial, pero el modelo base y sus pesos pueden estar sujetos a condiciones adicionales no reflejadas en esta tarjeta.
- Hardware restringido: orientado a `amdgpu://` (gfx1151); no hay soporte documentado para otras plataformas.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/SolsticeAI-Qwen4-35B-A3B-loom
- Modelo base: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-GGUF
- Repositorio hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
