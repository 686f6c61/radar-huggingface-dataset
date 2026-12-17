# loom-draft/ibm-granite-granite-4.2-8b-loom

## Resumen

`loom-draft/ibm-granite-granite-4.2-8b-loom` es un paquete de ejecucion para la plataforma Loom (runtime de ROCm/hrx-system) generado a partir del checkpoint GGUF sin modificar `ibm-granite/granite-4.2-8b-GGUF` de IBM, en su cuantizacion Q4_K_M. No es un modelo nuevo ni un fine-tune: el autor (loom-draft) ha convertido los pesos originales de Granite 4.2 8B en programas `.loom` y un `model.json` mediante la herramienta `loom-port`, sin intervencion de ningun LLM en el proceso de generacion.

El interes de esta ficha radica en que documenta un caso de portabilidad de un modelo abierto a un runtime alternativo orientado a GPUs AMD (en concreto Strix Halo, gfx1151), con servidor compatible con la API de OpenAI. La model card advierte explicitamente de que se trata de un runtime en estado de borrador: la version publicada de hrx-loom 0.3.0 y Lemonade aun no pueden servir estos programas, y las mediciones de rendimiento y las puertas de correccion no se han vuelto a medir en Strix Halo. La licencia declarada es MIT y el modelo base es Granite 4.2 8B de IBM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del checkpoint base Granite 4.2 8B; no se detalla en la model card) |
| Parametros totales | no disponible (el identificador indica 8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (segun la tabla de features del paquete) |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint empaquetado: `granite-4.2-8b-Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como programas `.loom` y `weights.loom` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Version de esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura interna del modelo base en la model card de este paquete. El identificador `granite-4.2-8b` y la referencia al checkpoint `ibm-granite/granite-4.2-8b-GGUF` indican que se trata de un modelo de IBM de la familia Granite 4.2 con aproximadamente 8.000 millones de parametros, pero esta ficha no dispone de datos verificados sobre tipo de transformer, composicion del dataset, numero de tokens de entrenamiento ni si hubo RLHF o DPO.

Lo que si documenta la tarjeta es el proceso de empaquetado: `loom-port` (commit `c78994a957`) genera, a partir del GGUF original (revision `40810e1`), un conjunto de programas `.loom` y un fichero `weights.loom`, compilados contra ROCm/hrx-system (commit `4804a0259e`) con backports del propio loom-port. El paquete incluye `tokenizer.json`, `llm_config.json`, `info.json` con las mediciones y evidencias de gates, y `REPORT.md` con la metodologia de medida. No hay innovaciones de arquitectura ni de entrenamiento propias de este paquete: es un port de inferencia.

## Capacidades

- Generacion de texto conversacional a traves de un endpoint compatible con la API de OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por peticion, con un maximo de 4.096 tokens de salida.
- Soporte de tool calling: marcado como "not determined" en la tabla de features.
- Razonamiento / modo thinking: marcado como "not determined".
- Esfuerzo de razonamiento (reasoning effort): marcado como "not determined".
- Muestreo (temperature, top_k, seed, penalizaciones): marcado como "not determined" en la tabla de features.
- Decodificacion especulativa: no aplicable en este paquete.
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Capacidades multilingues: no disponibles (el campo de idiomas de Hugging Face esta vacio).
- Concurrencia: limitada a 1 peticion simultanea.

## Casos de uso

- Evaluacion de runtimes alternativos en GPU AMD: el paquete sirve para probar la pila Loom/hrx-system sobre Strix Halo (gfx1151) con un modelo abierto de 8B en Q4_K_M, comparando la salida greedy y las probabilidades del siguiente token frente a la referencia de llama.cpp registrada sobre el mismo GGUF.
- Asistente conversacional local en equipos con Ryzen AI Max+ 395: con 40.960 tokens de contexto por peticion y API compatible con OpenAI, se puede desplegar un chatbot de uso personal o de oficina en un portatil o mini-PC Strix Halo sin GPU dedicada.
- Prototipado de integraciones OpenAI: al exponer `/v1/chat/completions`, cualquier cliente que hable el protocolo de OpenAI puede apuntar a `http://127.0.0.1:8080` y validar flujos de aplicacion antes de migrar a un backend en produccion.
- Procesamiento de documentos largos: la ventana de 40.960 tokens permite resumir, extraer informacion o responder preguntas sobre documentos de hasta decenas de miles de tokens en una sola peticion, siempre que la salida se mantenga por debajo de 4.096 tokens.
- Banco de pruebas de correccion de kernels: las puertas `kernel_tests`, `golden`, `compare`, `kl`, `sampling` y `logits` descritas en la tarjeta estan pensadas para validar que los kernels generados reproducen el comportamiento de llama.cpp; el paquete es util como objeto de prueba para desarrolladores del runtime.
- Investigacion sobre portabilidad de modelos GGUF: al documentar el pipeline `loom-port` con commits y versiones fijadas, sirve como referencia reproducible para portar otros checkpoints GGUF a Loom.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica explicitamente que los resultados de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" para este paquete, y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". Una puerta sin ejecucion registrada no aporta evidencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El checkpoint es Q4_K_M de un modelo de 8B, pero la tarjeta no publica cifras de memoria del paquete Loom.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun las etiquetas `strix-halo` y la seccion de rendimiento de la tarjeta.
- Compatibilidad con GPU consumer: no disponible; la tarjeta solo menciona el dispositivo amdgpu de Strix Halo (`--device=amdgpu://?completion_spin_ns=4294967295`).
- Opciones de despliegue:
  - Lemonade: `lemonade pull loom-draft/ibm-granite-granite-4.2-8b-loom`, aunque la tarjeta advierte de que la version publicada de Lemonade aun no puede servir estos programas.
  - `loom-serve` de `hrx-loom==0.3.0` mediante `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch huggingface:loom-draft/ibm-granite-granite-4.2-8b-loom:chat --output=granite-4.2-8b`.
  - Runtime en borrador: es necesario compilar `loom-serve` desde el commit `c78994a957` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Opciones de ejecucion relevantes: `--pool_backing=fixed` reserva el pool de memoria por adelantado en lugar de usar backing elastico; `completion_spin_ns=4294967295` activa espera activa de finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo) y es el ajuste usado en las mediciones de la tarjeta.
- Latencia y throughput: no disponibles. La tarjeta no incluye cifras para este paquete.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del paquete Loom ni de especificaciones detalladas del modelo base en la informacion proporcionada, por lo que no es posible construir una comparativa cuantitativa fiable. A modo de referencia estructural:

| Aspecto | granite-4.2-8b-loom (este paquete) | granite-4.2-8b-GGUF (base IBM) | Runtime generico GGUF (llama.cpp) |
|---|---|---|---|
| Parametros | ~8B (segun identificador) | ~8B (segun identificador) | depende del modelo |
| Contexto | 40.960 tokens por peticion | no disponible | depende del modelo |
| Cuantizacion | Q4_K_M | Q4_K_M y otras del repo | amplia |
| Licencia | MIT | MIT (heredada) | variable |
| Formato | programas `.loom` + `weights.loom` | GGUF | GGUF |
| Estado | borrador, gates sin re-medir | checkpoint de referencia | maduro |
| Hardware objetivo | AMD Strix Halo (gfx1151) | multiplataforma | multiplataforma |

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de loom-port `c78994a957` y no pueden servirse con hrx-loom 0.3.0 ni con Lemonade en su version publicada; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: todas las puertas de correccion figuran como "not yet re-measured" en Strix Halo, por lo que no hay garantia registrada de que la salida coincida con la referencia de llama.cpp.
- Sin mediciones de rendimiento: no hay cifras de latencia ni throughput para este paquete.
- Capacidades sin determinar: tool calling, razonamiento/thinking, reasoning effort y muestreo aparecen como "not determined".
- Concurrencia limitada a una peticion simultanea, lo que descarta cargas de servidor con varios usuarios concurrentes.
- Salida maxima de 4.096 tokens por peticion, inferior a la ventana de contexto de 40.960 tokens.
- Sin soporte de vision ni de audio en este paquete.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingue sin verificar el modelo base.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el modelo base Granite 4.2 8B no tiene evaluacion de sesgos ni de alucinacion documentada en esta tarjeta.
- Restricciones de licencia: la tarjeta declara MIT, pero conviene verificar la licencia del checkpoint base `ibm-granite/granite-4.2-8b-GGUF` antes de uso comercial, ya que este paquete la hereda.
- Hardware restringido: orientado a AMD Strix Halo (gfx1151) y a la pila ROCm/hrx-system; no hay indicacion de soporte para GPUs NVIDIA ni para CPU.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/ibm-granite-granite-4.2-8b-loom
- Checkpoint base: https://huggingface.co/ibm-granite/granite-4.2-8b-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/

Nota: las busquedas web realizadas devolvieron resultados sobre Loom (la herramienta de grabacion de video de Atlassian) y la marca de ropa Loom, sin relacion con el runtime Loom de ROCm/hrx-system; no se han incluido como enlaces relevantes.
