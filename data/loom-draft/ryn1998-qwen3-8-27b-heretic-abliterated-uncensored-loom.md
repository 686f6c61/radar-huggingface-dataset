# loom-draft/Ryn1998-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom

## Resumen

`loom-draft/Ryn1998-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom` no es un modelo nuevo, sino un paquete de despliegue en formato Loom (programas `.loom` y una ficha `model.json`) generado por la herramienta `loom-port` a partir del checkpoint GGUF sin modificar `Ryn1998/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF` (variante `RVN-Q4_K_M.gguf`). Su proposito es servir ese GGUF de 27.000 millones de parametros sobre GPUs AMD mediante el runtime `hrx-loom` y, de forma indirecta, a traves de Lemonade.

El paquete es relevante porque documenta una comparativa medida frente a llama.cpp ROCm en un AMD Strix Halo con limite de potencia de 85 W, con ganancias de hasta el 46 % en prefill y una perdida de hasta el 4 % en decodificacion a 32k de contexto. Es, ademas, un ejemplo de empaquetado agnostico al backend que permite distribuir un modelo GGUF con ajustes de rendimiento preconfigurados.

Conviene tener presente que se trata de un runtime en estado de borrador: los programas se generaron contra una revision concreta de `hrx-system` y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlos sin recompilar `loom-serve`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del GGUF base; no se documenta en la ficha) |
| Parametros totales | 27B (segun el nombre del checkpoint base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (variante `RVN-Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado en programas `.loom` + `model.json`) |

## Arquitectura y entrenamiento

La ficha no describe la arquitectura interna del modelo base: no se indica si es un transformer denso, MoE o hibrido, ni el numero de capas, dimensiones de atencion o mecanismo de atencion. Lo unico deducible del identificador es que se trata de un modelo de 27.000 millones de parametros derivado de la familia Qwen3.8 y que ha pasado por un proceso de ajuste fino orientado a eliminar el rechazo de contenido ("Heretic-Abliterated-Uncensored"), del que tampoco se detallan datos de entrenamiento, numero de tokens, composicion del dataset ni si se empleo RLHF o DPO.

El paquete Loom en si no modifica los pesos: `loom-port` genera programas `.loom` y una ficha de modelo a partir del GGUF original, sin intervencion de un LLM en el bucle de generacion. La innovacion tecnica destacable no esta en el modelo, sino en el runtime: servidor compatible con la API de OpenAI (`/v1/chat/completions`), espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`), pool de memoria fijo (`--pool_backing=fixed`) y soporte de concurrencia limitada a una peticion simultanea. No se documenta decodificacion especulativa ni cabezal MTP en este GGUF.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI.
- Ventana de contexto de 40.960 tokens por peticion, con pruebas medidas hasta 32k.
- Salida maxima de 4.096 tokens por respuesta (valor del preset `max_tokens`).
- Concurrencia de una sola peticion simultanea.
- Tool calling: estado "no determinado" en la ficha.
- Razonamiento / modo thinking: estado "no determinado".
- Esfuerzo de razonamiento configurable: estado "no determinado".
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada y salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable (sin cabezal MTP ni drafter publicado para este modelo exacto).
- Multilingue: no disponible.

## Casos de uso

- Inferencia local en equipos AMD Strix Halo: el paquete esta optimizado y medido especificamente para estos aceleradores con limite de 85 W, por lo que es la via natural para ejecutar un modelo de 27B cuantizado en Q4_K_M en hardware de escritorio AMD.
- Procesamiento de documentos largos: con 40.960 tokens de contexto y un prefill de 492,9 tok/s en documentos de 1k y 302,9 tok/s en documentos de 32k, resulta adecuado para resumir, extraer informacion o responder preguntas sobre contratos, informes o expedientes extensos.
- Asistente conversacional de un solo usuario: la API compatible con OpenAI permite integrarlo en clientes existentes sin adaptadores, aunque la concurrencia limitada a una peticion lo restringe a escenarios de uso individual.
- Evaluacion comparativa de runtimes: sirve como banco de pruebas reproducible para medir Loom frente a llama.cpp ROCm con el mismo GGUF, el mismo runner y los mismos prompts.
- Prototipado de aplicaciones sobre Lemonade: el flujo `lemonade pull` y el endpoint `/v1/chat/completions` permiten montar una demo local de chat con pocos comandos.
- Investigacion sobre modelos sin censura: al estar basado en un checkpoint "uncensored", puede emplearse en estudios sobre comportamiento de rechazo, sesgos y seguridad de modelos abiertos, siempre que se asuman los riesgos asociados.

## Benchmarks y rendimiento

Mediciones publicadas en la ficha frente a llama.cpp ROCm `llamacpp-rocm/b1413`, mismo GGUF, mismo runner AMD DevLab Dispatch Strix Halo a 85 W y mismos prompts. Mediana de 3 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 13,4 | +1 % |
| Decode tok/s, contexto 2k | 13,2 | +1 % |
| Decode tok/s, contexto 32k | 11,0 | -4 % |
| Prefill tok/s, documento 1k | 492,9 | +44 % |
| Prefill tok/s, documento 2k | 513,2 | +46 % |
| Prefill tok/s, documento 8k | 508,5 | +43 % |
| Prefill tok/s, documento 16k | 429,2 | +25 % |
| Prefill tok/s, documento 32k | 302,9 | -5 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La seccion de correccion de la ficha indica "sin evidencia" para las puertas `kernel_tests`, `golden` y `compare`, y la puerta `kl` aparece truncada en la documentacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Un GGUF de 27B en Q4_K_M ocupa del orden de 15-17 GB de pesos, a lo que hay que sumar la cache KV para hasta 40.960 tokens de contexto.
- GPU recomendadas: AMD Strix Halo (APU con memoria unificada), unico hardware sobre el que se han publicado mediciones.
- GPU consumer: no hay datos para GPUs NVIDIA consumer (RTX 4090, etc.) ni para otras AMD; el paquete esta orientado al backend `amdgpu://` de Loom.
- Opciones de despliegue: `loom-serve` (via `hrx-loom` 0.3.0 o compilado desde el commit `85a695125d` de `loom-port`), Lemonade (`lemonade pull`). No se documenta soporte en vLLM, Ollama ni TGI para este paquete.
- Latencia y throughput: 13,4 tok/s de decode en prompt corto, 11,0 tok/s a 32k de contexto y entre 302,9 y 513,2 tok/s de prefill segun la longitud del documento, medidos a 85 W en Strix Halo.
- Concurrencia: una peticion simultanea; no se registraron mediciones de 4 streams.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ryn1998-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom | 27B (Q4_K_M) | 40.960 tokens | 13,4 tok/s decode, 513,2 tok/s prefill (Strix Halo, 85 W) | MIT | Paquete Loom en HF |
| Ryn1998/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF | 27B (Q4_K_M) | no disponible | Referencia llama.cpp ROCm en la misma comparativa | MIT (segun el paquete derivado) | GGUF en HF |
| llama.cpp ROCm `b1413` sobre el mismo GGUF | 27B (Q4_K_M) | 65.536 configurados en el benchmark | Hasta un 46 % menos en prefill, hasta un 4 % mas en decode a 32k | MIT | Runtime open source |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con `loom-port` `85a695125d` contra `hrx-system` `cffb8e5e85`; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos sin recompilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden` y `compare` figuran como "sin evidencia", por lo que no hay garantia publicada de que la salida coincida token a token con la referencia de llama.cpp.
- Modelo "uncensored": el ajuste fino del checkpoint base elimina mecanismos de rechazo, lo que incrementa el riesgo de generar contenido danino, sesgado o inexacto sin advertencia.
- Riesgo de alucinacion: no se han publicado evaluaciones de calidad ni de fidelidad factual.
- Concurrencia limitada a una peticion simultanea, lo que impide su uso como servidor multiusuario.
- Entrada de imagen no soportada por Loom aunque el modelo upstream si la tenga.
- Tool calling y modo de razonamiento sin determinar: no deben asumirse en produccion.
- La licencia MIT se declara en la ficha del paquete, pero no se detallan las condiciones del checkpoint base ni del modelo Qwen subyacente.
- Mediciones limitadas a un unico tipo de hardware (AMD Strix Halo a 85 W) y a un unico backend; los runners varian entre sesiones.
- El repositorio ocupa 0,0 GB segun los metadatos, lo que sugiere que los pesos no estan alojados en el propio repositorio y se obtienen mediante `loom-fetch`.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/Ryn1998-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom
- Checkpoint base GGUF: https://huggingface.co/Ryn1998/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF
- Repositorio `hrx-system` (ROCm): https://github.com/ROCm/hrx-system
- Generador `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50638585028
