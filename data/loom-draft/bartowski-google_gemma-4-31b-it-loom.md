# loom-draft/bartowski-google_gemma-4-31B-it-loom

## Resumen

`loom-draft/bartowski-google_gemma-4-31B-it-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF cuantizado `google_gemma-4-31B-it-Q4_K_M.gguf` publicado por bartowski, que a su vez deriva del modelo Google Gemma 4 31B en su variante instruct. No es un modelo nuevo ni un fine-tuning: los pesos son los del GGUF original, sin modificar, y lo que aporta el repositorio es una compilacion de los programas de inferencia para el runtime Loom sobre GPUs AMD (ROCm/hrx-system).

El paquete esta orientado a ejecutar el modelo en hardware AMD, en particular el APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151), a traves de `loom-serve` o Lemonade, exponiendo una API compatible con OpenAI (`/v1/chat/completions`). Su relevancia es de nicho: permite servir un modelo de 31B en cuantizacion Q4_K_M sobre hardware AMD integrado sin depender de llama.cpp, aunque el propio autor lo marca como runtime en borrador.

El repositorio es de diciembre de 2026, tiene 0 descargas y 0 likes, y su tamano declarado es de 0.0 GB, lo que sugiere un paquete incompleto o de metadatos. La mayoria de las puertas de correccion y las mediciones de rendimiento figuran como "not yet re-measured".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el paquete no describe la arquitectura del modelo base; se infiere transformer a partir de la familia Gemma, sin confirmacion en la informacion proporcionada) |
| Parametros totales | 31B (segun el nombre del modelo base `gemma-4-31B-it`) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el paquete Loom genera programas `.loom` y `weights.loom` a partir de ese checkpoint |
| Idiomas soportados | No disponible |
| Licencia | MIT (declarada en el repo); la licencia del modelo base Gemma no se detalla en la informacion proporcionada |
| Formato de pesos | GGUF de origen (`google_gemma-4-31B-it-Q4_K_M.gguf`) empaquetado como programas `.loom` y `weights.loom`; incluye `tokenizer.json` y `llm_config.json` |

Otras especificaciones del preset Loom:

| Parametro | Valor |
|---|---|
| Tokens maximos de salida | 4.096 (`max_tokens` del preset) |
| Concurrencia | 1 peticion concurrente |
| API | Estilo OpenAI `/v1/chat/completions` |
| Dispositivo | `amdgpu://` (AMD ROCm), probado en gfx1151 (Strix Halo) |
| Version de runtime | hrx-loom 0.3.0 no puede servir el paquete; requiere compilar `loom-serve` desde el commit `40c6eb6cf9` de loom-port |
| Esquema de tarjeta | `loom-card/3` |
| Generador | loom-port `40c6eb6cf9` sobre ROCm/hrx-system `4804a0259e` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Gemma 4 31B ni su proceso de entrenamiento: no se indican numero de tokens, composicion del dataset, ni si hubo RLHF, DPO u otras tecnicas de alineacion. Lo unico documentado es el proceso de empaquetado: `loom-port` (en su commit `40c6eb6cf9`, sin LLM en el bucle) genera programas `.loom` y `weights.loom` a partir del GGUF `google_gemma-4-31B-it-Q4_K_M.gguf` de bartowski (revision `619aca7`), compilados contra ROCm/hrx-system `4804a0259e` con backports del runtime.

El paquete incluye un conjunto de puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) disenadas para comparar la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF, incluyendo pruebas de probabilidades de siguiente palabra frente a una ejecucion en f32 del mismo checkpoint. Sin embargo, todas las puertas figuran en el estado "not yet re-measured" para Strix Halo, por lo que no hay evidencia registrada de correccion en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con un maximo de 4.096 tokens de salida.
- Soporte de tool calling: estado "not determined" en la tabla de caracteristicas del paquete.
- Razonamiento / modo thinking: estado "not determined"; el campo "reasoning effort" figura como no aplicable.
- Decodificacion especulativa: no aplicable en este paquete.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada y salida de audio: no soportadas por Loom, aunque el modelo upstream las tiene.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Concurrencia: 1 peticion simultanea.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio local de chat sobre hardware AMD Strix Halo: el paquete permite levantar un endpoint compatible con OpenAI en un APU Ryzen AI Max+ 395 mediante `loom-serve` o Lemonade, util para prototipos de asistente conversacional sin GPU dedicada.
- Evaluacion comparativa de runtimes: sirve para medir el rendimiento y la fidelidad numerica de Loom frente a llama.cpp sobre el mismo GGUF Q4_K_M, usando las puertas `golden`, `compare` y `kl` descritas en la tarjeta.
- Integracion en pipelines existentes compatibles con OpenAI: al exponer `/v1/chat/completions`, se puede apuntar un cliente ya existente al endpoint local cambiando la URL base, con un limite de 40.960 tokens de contexto y 4.096 de salida.
- Procesamiento de documentos largos de hasta ~40k tokens: el preset admite contextos de esa longitud, adecuado para resumen o extraccion sobre documentos extensos en una unica peticion.
- Desarrollo de kernels y compiladores para AMD: el repositorio incluye `program/*.loom`, `llm_config.json` e `info.json`, utiles como caso de estudio de generacion automatica de programas de inferencia para ROCm.
- Pruebas de regresion de inferencia: las puertas de consistencia, muestreo y logits permiten validar que una implementacion concreta reproduce la distribucion de siguiente token de una referencia en f32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La seccion "Performance vs llama.cpp" de la tarjeta indica explicitamente que los resultados para este paquete en Strix Halo (gfx1151) "are not yet re-measured", y todas las puertas de correccion figuran sin medicion registrada.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia de orden de magnitud, un checkpoint de 31B en Q4_K_M ocupa aproximadamente 18-20 GB de pesos, pero el paquete no publica cifras de memoria.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), unico dispositivo mencionado en la tarjeta.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el paquete esta compilado para `amdgpu://` (ROCm) y no se documenta soporte para otras plataformas.
- Opciones de despliegue: `loom-serve` (requiere compilar desde el commit `40c6eb6cf9` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), Lemonade (`lemonade pull loom-draft/bartowski-google_gemma-4-31B-it-loom`), y `loom-fetch` para descargar el paquete. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete concreto.
- Ajustes de ejecucion documentados: `--pool_backing=fixed` para reservar el pool de memoria por adelantado y `completion_spin_ns=4294967295` para espera activa de finalizacion en GPU (consume CPU mientras hay trabajo en vuelo).
- Latencia y throughput: no disponibles; no se han publicado mediciones para este paquete.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/bartowski-google_gemma-4-31B-it-loom` | 31B | 40.960 tokens (preset Loom) | Paquete Loom (`.loom`), runtime hrx-loom en borrador | MIT (repo) | Publicado, 0 descargas, runtime no soportado por hrx-loom 0.3.0 |
| `bartowski/google_gemma-4-31B-it-GGUF` | 31B | No disponible en la informacion proporcionada | GGUF; ejecutable con llama.cpp y derivados | No disponible en la informacion proporcionada | Publicado (modelo base del paquete) |
| Google Gemma 4 31B instruct (upstream) | 31B | No disponible en la informacion proporcionada | Pesos originales; soporta imagen y audio segun la tarjeta | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada |

La comparativa se limita a estas tres referencias porque la informacion proporcionada no incluye datos de otros modelos de 31B ni mediciones que permitan comparar rendimiento.

## Limitaciones y advertencias

- Runtime en borrador: la tarjeta advierte de que los programas se generaron con loom-port `40c6eb6cf9` y que la version publicada hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured" en Strix Halo.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput frente a llama.cpp para este paquete.
- Capacidades multimodales deshabilitadas: el modelo upstream soporta imagen y audio, pero Loom no; no se debe asumir vision ni audio en produccion.
- Tool calling y razonamiento sin determinar: ambos figuran como "not determined", por lo que no hay garantia de que funcionen correctamente en flujos de agentes.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens, lo que restringe escenarios de alto trafico.
- Tamano del repositorio declarado de 0.0 GB y 0 descargas: posible paquete incompleto o sin pesos publicados; conviene verificar los archivos antes de desplegar.
- Licencia: el repo declara MIT, pero la licencia del modelo base Gemma no se detalla en la informacion proporcionada; para uso comercial hay que comprobar los terminos del modelo upstream.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento multilingue.
- Sesgos y riesgo de alucinacion: no se documentan en la informacion proporcionada; son aplicables los riesgos habituales de un modelo de lenguaje de 31B cuantizado a Q4_K_M, incluida la perdida de precision por cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/bartowski-google_gemma-4-31B-it-loom
- Modelo base GGUF: https://huggingface.co/bartowski/google_gemma-4-31B-it-GGUF
- Repositorio loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/

Nota: los resultados de busqueda web devueltos corresponden a Loom (la herramienta de grabacion de video) y a la marca de ropa Loom, y no guardan relacion con el runtime Loom para AMD descrito en esta ficha.
