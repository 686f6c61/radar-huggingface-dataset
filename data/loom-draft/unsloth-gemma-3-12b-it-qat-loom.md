# loom-draft/unsloth-gemma-3-12b-it-qat-loom

## Resumen

`loom-draft/unsloth-gemma-3-12b-it-qat-loom` es un paquete de despliegue para AMD Loom (el runtime de ROCm/hrx-system) generado a partir del checkpoint GGUF `gemma-3-12b-it-qat-UD-Q4_K_XL.gguf` de Unsloth, que a su vez deriva de Gemma 3 12B Instruct con cuantizacion consciente de la cuantizacion (QAT). No es un modelo nuevo: es una traduccion del GGUF a programas `.loom` y una tarjeta `model.json`, producida por la herramienta `loom-port` sin intervencion de un LLM en el bucle.

Su relevancia es de infraestructura mas que de modelado: permite ejecutar Gemma 3 12B en GPUs AMD via el stack Loom, con una API compatible OpenAI (`/v1/chat/completions`), en lugar de depender de llama.cpp. El paquete esta marcado como runtime en borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo todavia, y las mediciones de rendimiento y correctitud en Strix Halo (gfx1151) aun no se han vuelto a medir.

El modelo subyacente es un transformer denso de 12B parametros de la familia Gemma 3, con ventana de contexto de 40.960 tokens por peticion en esta configuracion de Loom, licencia MIT y pesos en formato GGUF cuantizado Q4_K_XL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 3 12B Instruct, checkpoint GGUF de Unsloth) |
| Parametros totales | 12B (segun el nombre del checkpoint base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens por peticion (preset de Loom) |
| Tipos de cuantizacion | Q4_K_XL (UD-Q4_K_XL, cuantizacion consciente de la cuantizacion del checkpoint base) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado como programas `.loom` y `weights.loom` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible OpenAI (`/v1/chat/completions`) |
| Entrada de imagen | No soportada por Loom (el modelo original si la tiene) |
| Tool calling / thinking / speculative decoding | No aplicable en esta configuracion |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 3 12B Instruct en su variante QAT (quantization-aware training), un transformer denso de 12.000 millones de parametros entrenado por Google y redistribuido por Unsloth como GGUF cuantizado en Q4_K_XL. La cuantizacion QAT implica que el modelo se entreno simulando la precision reducida durante el ajuste, de modo que la perdida de calidad al pasar a 4 bits es menor que en una cuantizacion post-entrenamiento ingenua.

El paquete en si no modifica los pesos: `loom-port` (commit `c78994a957`) genera programas `.loom` a partir del GGUF sin alterar el checkpoint, y anade `model.json`, `tokenizer.json`, `llm_config.json` e `info.json` con la configuracion y las mediciones. La build se hizo contra ROCm/hrx-system `4804a0259e` con backports del runtime de loom-port. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno via API compatible OpenAI.
- Ventana de contexto de 40.960 tokens por peticion, adecuada para documentos largos y conversaciones extensas.
- Generacion de codigo, razonamiento y matematicas heredadas de Gemma 3 12B Instruct (capacidades del modelo base; no se han verificado en esta configuracion de Loom).
- Capacidades multilingues del modelo base, aunque la lista de idiomas soportados no esta disponible en la informacion proporcionada.
- Tool calling / function calling: no aplicable en esta configuracion de Loom.
- Modo de razonamiento o thinking: no aplicable en esta configuracion de Loom.
- Entrada de imagen: no soportada por Loom, aunque el modelo original Gemma 3 si la tiene.
- Entrada/salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable.
- Muestreo (temperature, top_k, seed): estado no determinado segun la model card.

## Casos de uso

- Asistente conversacional local en GPUs AMD: el paquete expone `/v1/chat/completions` con 40.960 tokens de contexto, por lo que se puede integrar en clientes OpenAI-compatibles para chat multi-turno en hardware AMD sin depender de llama.cpp.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y 4.096 tokens de salida por peticion, sirve para resumir, extraer datos o responder preguntas sobre contratos, informes o documentacion tecnica de decenas de paginas.
- Prototipado en equipos Strix Halo: pensado para Ryzen AI Max+ 395 (gfx1151), permite desarrollar y probar flujos de inferencia con Gemma 3 12B en un portatil o mini-PC con GPU integrada AMD, siempre que se compile `loom-serve` desde el commit indicado.
- Evaluacion del stack Loom frente a llama.cpp: el paquete incluye un conjunto de gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) que sirven para validar la fidelidad del runtime frente a la referencia de llama.cpp sobre el mismo GGUF.
- Generacion de codigo asistida en entornos con requisitos de privacidad: al ejecutarse en local con un modelo de 12B y contexto largo, es adecuado para autocompletado y explicacion de codigo sin enviar datos a la nube, aunque sin tool calling no se integra en bucles de agente.
- Chat de atencion al cliente en un solo hilo: con concurrencia de 1 peticion concurrente, es viable para demos, pruebas internas o asistentes de un solo usuario, no para cargas concurrentes de produccion.
- Base para experimentacion con cuantizacion QAT: al partir de un GGUF Q4_K_XL entrenado con QAT, permite medir en Loom la degradacion real respecto a la referencia f32 mediante el gate `kl`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" y que todos los gates de correctitud figuran como "not yet re-measured".

| Aspecto | Estado |
|---|---|
| Rendimiento vs llama.cpp en Strix Halo (gfx1151) | No re-medido |
| Gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) | No re-medidos |
| Benchmarks estandar (MMLU, HumanEval, GSM8K) | No disponibles |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_XL de un modelo de 12B, lo que en la practica implica del orden de 7-8 GB de pesos, mas overhead de contexto para 40.960 tokens, que puede anadir varios GB adicionales en funcion de la implementacion de cache KV.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la model card.
- GPU recomendadas: no se listan otras GPU en la informacion proporcionada; el runtime es de ROCm/hrx-system, orientado a AMD.
- Cabe en GPU de consumo: si, en Strix Halo con memoria unificada; no hay datos para RTX 4090 u otras GPU de consumo en la informacion disponible.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde el commit `c78994a957` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) y Lemonade (`lemonade pull loom-draft/unsloth-gemma-3-12b-it-qat-loom`), aunque la model card advierte que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo todavia.
- Parametros de ejecucion recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones en GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).
- Latencia y throughput: no disponibles; las mediciones en Strix Halo no se han re-medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/unsloth-gemma-3-12b-it-qat-loom` | 12B denso | 40.960 tokens | `.loom` (Loom, AMD) | MIT | Paquete de runtime en borrador; sin tool calling ni vision en Loom |
| `unsloth/gemma-3-12b-it-qat-GGUF` | 12B denso | Segun runtime (GGUF) | GGUF (llama.cpp y afines) | MIT | Checkpoint de origen; soporta vision y tool calling segun el runtime |
| Gemma 3 12B Instruct (original de Google) | 12B denso | No disponible en la informacion proporcionada | Safetensors / varios | Gemma Terms of Use (no MIT) | Modelo base; incluye vision |

La comparativa se limita a estas tres entradas porque no se han proporcionado datos de otros modelos de la misma categoria. La diferencia clave entre el paquete Loom y el GGUF de Unsloth no esta en los pesos sino en el runtime: Loom renuncia a vision, tool calling y decodificacion especulativa en esta configuracion, a cambio de ejecucion nativa en AMD via hrx-system.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con loom-port `c78994a957` contra ROCm/hrx-system `4804a0259e`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia. Es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correctitud: todos los gates de correctitud y las mediciones de rendimiento en Strix Halo figuran como no re-medidos; no hay evidencia publicada de que la salida coincida con la referencia de llama.cpp.
- Sin tool calling ni modo de razonamiento: no apto para agentes, function calling ni flujos multi-paso que dependan de herramientas.
- Sin vision: el modelo original Gemma 3 acepta imagenes, pero Loom no lo soporta en este paquete.
- Concurrencia limitada a 1 peticion: no adecuado para cargas de servidor con multiples usuarios simultaneos.
- Muestreo no determinado: la model card marca el estado de `sampling` como "?"; el comportamiento de temperature, top_k y seed no esta verificado.
- Riesgo de alucinacion y sesgos: no hay evaluaciones publicadas en la informacion proporcionada para este paquete; deben asumirse los riesgos habituales de un modelo de 12B cuantizado a 4 bits.
- Licencia: el paquete declara MIT, pero el modelo subyacente es Gemma 3 de Google; conviene verificar las condiciones de uso del modelo base antes de un despliegue comercial.
- Repositorio de 0.0 GB y 51 descargas: el paquete es muy reciente (creado el 2026-12-15) y no tiene validacion de la comunidad.
- La busqueda web no devolvio informacion relevante sobre este paquete: los resultados corresponden a Loom (la herramienta de grabacion de pantalla) y a la marca textil Loom, no al runtime de AMD.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/unsloth-gemma-3-12b-it-qat-loom
- Checkpoint base: https://huggingface.co/unsloth/gemma-3-12b-it-qat-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
