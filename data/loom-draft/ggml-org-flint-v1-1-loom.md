# loom-draft/ggml-org-Flint-v1.1-loom

## Resumen

`loom-draft/ggml-org-Flint-v1.1-loom` es un paquete de despliegue para la plataforma Loom (runtime de inferencia sobre ROCm/AMD) que empaqueta el checkpoint GGUF `Flint-v1.1-Q4_K_M.gguf` del modelo base `ggml-org/Flint-v1.1-GGUF`. No es un modelo entrenado desde cero: es una conversión generada automáticamente con la herramienta `loom-port` (commit `40c6eb6cf9`) que produce programas `.loom`, un `model.json` y artefactos auxiliares (tokenizador, configuración y evidencias de validación) para servir el GGUF sin modificar en GPUs AMD, en concreto el APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El interés de este repositorio es de infraestructura más que de modelado: demuestra el flujo de portado de un GGUF de llama.cpp a un runtime alternativo basado en ROCm, con una API compatible con OpenAI (`/v1/chat/completions`). La model card advierte de que se trata de un runtime en borrador: los programas se generaron contra una revisión concreta de `ROCm/hrx-system` que aún no está incluida en la release pública `hrx-loom 0.3.0`, por lo que es necesario compilar `loom-serve` desde el mismo commit de `loom-port` para poder ejecutarlos.

El repositorio tiene 0 descargas y 0 likes, tamaño de 0.0 GB y fue creado el 15 de diciembre de 2026. La licencia declarada es MIT. No se dispone de información sobre arquitectura, parámetros, datos de entrenamiento ni benchmarks del modelo Flint-v1.1 en la información proporcionada; todos esos datos figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint GGUF de Flint-v1.1; arquitectura del modelo base no especificada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición (preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (única variante empaquetada) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`Flint-v1.1-Q4_K_M.gguf`) empaquetado como programas `.loom` + `weights.loom` |
| Modelo base | ggml-org/Flint-v1.1-GGUF @ `1b02bc8` |
| Runtime objetivo | Loom sobre ROCm/hrx-system (AMD gfx1151, Strix Halo) |
| API expuesta | OpenAI-style `/v1/chat/completions` |
| Concurrencia | 1 petición concurrente |
| Máximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Generador | loom-port `40c6eb6cf9`, card schema `loom-card/3` |

## Arquitectura y entrenamiento

No hay información sobre la arquitectura del modelo Flint-v1.1 ni sobre su proceso de entrenamiento en los datos proporcionados. El repositorio no contiene pesos entrenados por el autor: contiene la salida de `loom-port`, un generador que traduce el grafo de un GGUF de llama.cpp a programas `.loom` ejecutables sobre el runtime `hrx-system` de ROCm. Según la model card, la generación se hizo "solo con el generador, sin LLM en el bucle".

Los artefactos incluidos son `model.json` y `model.json.lock` (tarjeta y ficheros fuente con verificación sha256 por `loom-fetch`), `program/*.loom` y `weights.loom` (programas generados), `tokenizer.json`, `llm_config.json` (configuración desde la que se generaron los programas), `info.json` (mediciones, evidencias de gates y versiones) y `REPORT.md` (metodología de medición). El checkpoint fuente se descarga de `ggml-org/Flint-v1.1-GGUF` en la revisión `1b02bc8`.

## Capacidades

- Generación de texto en formato chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición.
- Salida limitada a 4.096 tokens por petición (preset `max_tokens`).
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / modo thinking: estado "no determinado"; el campo "reasoning effort" figura como no aplicable.
- Decodificación especulativa: no aplicable en este paquete.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, etc.): estado "no determinado".
- Concurrencia: 1 petición simultánea.
- Idiomas: no disponibles.

## Casos de uso

- Servicio de chat local en hardware AMD Strix Halo: el paquete está pensado para ejecutarse en el APU Ryzen AI Max+ 395 (gfx1151) con `loom-serve`, exponiendo un endpoint compatible con OpenAI en `127.0.0.1:8080`, lo que permite sustituir directamente a un servidor OpenAI en clientes existentes.
- Evaluación de la ruta de portado GGUF a Loom: el repositorio incluye `REPORT.md` e `info.json` con la metodología de medición y las evidencias de los gates de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`), por lo que sirve como banco de pruebas para comparar la fidelidad de Loom frente a llama.cpp sobre el mismo GGUF.
- Integración con Lemonade: el paquete se puede instalar con `lemonade pull loom-draft/ggml-org-Flint-v1.1-loom`, lo que facilita probarlo dentro de un gestor de modelos local sin configurar manualmente el runtime.
- Procesamiento de documentos largos de hasta 40k tokens: el preset admite 40.960 tokens de contexto por petición, adecuado para resúmenes o extracción de información sobre documentos extensos en una sola pasada, siempre que la salida quepa en 4.096 tokens.
- Prototipado de asistentes conversacionales en un solo hilo: con concurrencia de 1 petición, el paquete encaja en escenarios de demo o uso personal donde no se requiere paralelismo.
- Referencia para desarrolladores de runtimes alternativos: los ficheros `llm_config.json`, `tokenizer.json` y `program/*.loom` documentan cómo se traduce un GGUF Q4_K_M a programas Loom, útil para quien quiera portar otros checkpoints con `loom-port`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" para este paquete, y que todos los gates de corrección figuran como "not yet re-measured", es decir, sin evidencia registrada.

## Requisitos de hardware

- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), según la model card.
- VRAM estimada: no disponible (no se especifica el tamaño del checkpoint ni el consumo del pool de memoria).
- GPU recomendadas: no disponible; el paquete está orientado a AMD vía ROCm, no a NVIDIA.
- Cabe en GPU de consumo: no disponible; el único dispositivo referenciado es el APU Strix Halo.
- Opciones de despliegue: `loom-serve` (requiere compilarlo desde el commit `40c6eb6cf9` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), o Lemonade (`lemonade pull loom-draft/ggml-org-Flint-v1.1-loom`). Las releases publicadas de `hrx-loom 0.3.0` y Lemonade todavía no pueden servir estos programas.
- Ajustes de ejecución documentados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, usa CPU mientras hay trabajo en vuelo; es el ajuste con el que se midieron los datos de rendimiento de la tarjeta) y `--pool_backing=fixed` (reserva el pool de memoria del preset por adelantado en lugar de crecimiento elástico).
- Latencia y throughput: no disponibles (sin mediciones registradas).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de parámetros, contexto ni rendimiento de Flint-v1.1 ni de alternativas comparables, por lo que no es posible construir una comparativa fundamentada.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron contra una revisión de `ROCm/hrx-system` no incluida en `hrx-loom 0.3.0`; hasta que exista una release con esa revisión, hay que compilar `loom-serve` desde el commit indicado. Lemonade no puede servirlos todavía.
- Sin evidencias de corrección: todos los gates (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured"; un gate sin ejecución registrada no aporta evidencia.
- Sin mediciones de rendimiento: no hay comparativa medida frente a llama.cpp en Strix Halo para este paquete.
- Capacidades sin determinar: tool calling, razonamiento/thinking y muestreo aparecen como "not determined"; no deben asumirse en producción.
- Concurrencia limitada a 1 petición simultánea y salida máxima de 4.096 tokens por petición.
- Sin datos de idiomas, sesgos ni alucinación del modelo base Flint-v1.1 en la información disponible.
- Licencia MIT declarada en el paquete, pero la información no detalla condiciones adicionales del checkpoint fuente `ggml-org/Flint-v1.1-GGUF`; conviene verificarlas antes de uso comercial.
- Repositorio sin tracción: 0 descargas, 0 likes y tamaño de 0.0 GB, lo que sugiere que los artefactos pueden no estar completos o no haber sido validados por terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/ggml-org-Flint-v1.1-loom
- Checkpoint fuente: https://huggingface.co/ggml-org/Flint-v1.1-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
