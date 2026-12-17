# loom-draft/ibm-granite-granite-4.2-3b-loom

## Resumen

`loom-draft/ibm-granite-granite-4.2-3b-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `ibm-granite/granite-4.2-3b-GGUF` de IBM, en su cuantizacion `Q4_K_M`. No es un modelo nuevo ni un fine-tune: es una reempaquetado del modelo Granite 4.2 3B de IBM para ejecutarse sobre el runtime Loom, orientado a GPUs AMD (en concreto Strix Halo, gfx1151), generado con la herramienta `loom-port` sin intervencion de un LLM en el bucle.

El paquete expone un servidor compatible con la API OpenAI (`/v1/chat/completions`) mediante `loom-serve`, con una ventana de contexto de 40.960 tokens por peticion, un maximo de 4.096 tokens de salida y concurrencia de 1 peticion. Su relevancia es de infraestructura mas que de modelado: permite servir un modelo abierto de 3B en hardware AMD integrado con un runtime alternativo a llama.cpp, aunque en el momento de publicar la ficha se trata de un runtime en estado de borrador y las mediciones de rendimiento y correctitud en Strix Halo aun no se han vuelto a medir.

La licencia declarada es MIT, heredada del modelo base, y el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Granite 4.2 3B; el paquete no detalla la arquitectura interna) |
| Parametros totales | no disponible (el nombre del modelo indica 3B) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado en programas `.loom` + `weights.loom` |
| Tamano maximo de salida | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Modelo base | `ibm-granite/granite-4.2-3b-GGUF` @ commit `c40945d` |

## Arquitectura y entrenamiento

El paquete no aporta informacion sobre la arquitectura del modelo base ni sobre su entrenamiento: no se indican numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO. Lo unico documentado es que se parte del checkpoint GGUF `granite-4.2-3b-Q4_K_M.gguf` de IBM sin modificar, identificado por el commit `c40945d`, y que el paquete se genera con `loom-port` (commit `c78994a957`), construido contra ROCm/hrx-system `4804a0259e` con backports del runtime de `loom-port`.

La innovacion tecnica relevante no esta en el modelo sino en el runtime: Loom compila programas especificos para el checkpoint (`program/*.loom`, `weights.loom`) que ejecutan la inferencia sobre GPU AMD mediante el stack ROCm/hrx-system. La tarjeta incluye un conjunto de gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) que comparan la salida de Loom frente a llama.cpp sobre el mismo GGUF, pero todos figuran como "not yet re-measured" en Strix Halo. El paquete declara explicitamente que la decodificacion especulativa, la entrada de imagen y la entrada/salida de audio no son aplicables.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno.
- Salida maxima de 4.096 tokens por respuesta.
- Tool calling: estado "not determined" en la tarjeta; no hay evidencia registrada.
- Razonamiento / modo thinking: estado "not determined"; no hay evidencia registrada.
- Esfuerzo de razonamiento (reasoning effort): estado "not determined".
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined"; el gate `sampling` no se ha vuelto a medir.
- Capacidades multilingues: no disponible.
- Vision, audio y decodificacion especulativa: no aplicables segun la tarjeta.
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Asistente conversacional local en equipos con GPU AMD Strix Halo: el paquete se sirve con `loom-serve` o Lemonade y expone un endpoint compatible con OpenAI, por lo que puede conectarse a clientes existentes sin adaptar el codigo de la aplicacion.
- Procesamiento de documentos largos en local: la ventana de 40.960 tokens permite resumir, extraer informacion o responder preguntas sobre documentos de decenas de miles de tokens sin fragmentacion agresiva.
- Evaluacion de runtimes alternativos a llama.cpp: los gates de correctitud (`golden`, `compare`, `kl`, `sampling`, `logits`) estan disenados para comparar token a token la salida de Loom frente a llama.cpp sobre el mismo GGUF, lo que convierte al paquete en una pieza de banco de pruebas para ingenieros de runtime.
- Integracion en prototipos con Lemonade: `lemonade pull loom-draft/ibm-granite-granite-4.2-3b-loom` permite desplegar el modelo en un flujo gestionado, util para demos y entornos de desarrollo.
- Generacion de texto en entornos con restricciones de licencia: al ser MIT, el paquete puede incorporarse a productos comerciales sin obligaciones de atribucion mas alla de las del propio MIT.
- Pipelines de chat de un solo usuario: con concurrencia de 1 peticion y 4.096 tokens de salida, encaja en escenarios de asistente personal o herramienta de escritorio donde no se requiere servir a multiples usuarios simultaneos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que los resultados para Strix Halo (gfx1151) "are not yet re-measured" y que todos los gates de correctitud figuran como "not yet re-measured". No hay cifras de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El checkpoint es Q4_K_M de un modelo de 3B, pero la tarjeta no publica cifras de memoria.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la seccion de rendimiento de la tarjeta.
- Compatibilidad con GPUs NVIDIA o consumer: no disponible; el paquete esta construido contra ROCm/hrx-system y usa `--device=amdgpu://`.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`) y Lemonade (`lemonade pull`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Nota de runtime: las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles; las mediciones en Strix Halo no se han vuelto a realizar.
- Ajustes de ejecucion documentados: `completion_spin_ns=4294967295` (espera activa de finalizaciones en GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| `loom-draft/ibm-granite-granite-4.2-3b-loom` | 3B (segun nombre) | 40.960 tokens | Loom (`.loom`), runtime `loom-serve` / Lemonade | MIT | Borrador, sin mediciones en Strix Halo |
| `ibm-granite/granite-4.2-3b-GGUF` | 3B (segun nombre) | no disponible | GGUF, runtime llama.cpp y compatibles | MIT | Checkpoint base publicado |
| `granite-4.2-3b-Q4_K_M.gguf` (mismo checkpoint) | 3B (segun nombre) | no disponible | GGUF Q4_K_M | MIT | Referencia usada en los gates de Loom |

Los datos de parametros, contexto y rendimiento de los modelos comparables no estan disponibles en la informacion proporcionada; la comparativa se limita a formato, runtime y estado de publicacion.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas provienen de `loom-port` `c78994a957` y no pueden servirse con hrx-loom 0.3.0 ni con Lemonade publicados; hay que compilar `loom-serve` desde ese commit.
- Sin evidencia de correctitud: todos los gates (`kernel_tests`, `golden`, `compare`, `kl`, `sampling`, `logits`, `agent`, etc.) figuran como "not yet re-measured" en Strix Halo. Un gate sin ejecucion registrada no aporta evidencia.
- Tool calling, razonamiento, modo thinking, esfuerzo de razonamiento y muestreo estan marcados como "not determined".
- Concurrencia limitada a 1 peticion simultanea, lo que descarta escenarios de servidor multiusuario.
- Salida maxima de 4.096 tokens por respuesta.
- Solo se documenta soporte para GPU AMD (amdgpu) via ROCm/hrx-system; no hay informacion sobre NVIDIA, CPU u otros backends.
- Sesgos conocidos, riesgo de alucinacion y limitaciones idiomaticas: no disponibles en la informacion proporcionada.
- Licencia MIT: permite uso comercial sin restricciones adicionales, pero conviene verificar la licencia del checkpoint base `ibm-granite/granite-4.2-3b-GGUF` en su propio repositorio.
- El repositorio tiene 0 descargas y 0 likes, y no se ha publicado pipeline ni idiomas soportados en los metadatos de Hugging Face.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/ibm-granite-granite-4.2-3b-loom
- Checkpoint base: https://huggingface.co/ibm-granite/granite-4.2-3b-GGUF
- Generador `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Los resultados de busqueda web devueltos corresponden a Loom (herramienta de grabacion de video) y Loom (marca de ropa), sin relacion con este paquete; no se han incluido.
