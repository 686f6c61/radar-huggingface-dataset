# loom-draft/bartowski-Nanbeige_Nanbeige4.3-33B-loom

## Resumen

Este repositorio no contiene un modelo entrenado por el autor, sino un paquete de despliegue en formato Loom (`.loom`) generado a partir del checkpoint GGUF cuantizado `Nanbeige_Nanbeige4.3-33B-Q4_K_M.gguf`, publicado por bartowski a partir del modelo base Nanbeige4.3-33B. El paquete ha sido creado por el usuario loom-draft mediante la herramienta `loom-port` (commit `c78994a957`), que traduce el grafo del GGUF a programas Loom sin modificar los pesos, y va acompañado de un `model.json` con la configuración y las mediciones.

El objetivo es ejecutar el modelo en GPUs AMD mediante el runtime `hrx-loom` (proyecto ROCm/hrx-system), en concreto en el SoC AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), con una ventana de contexto configurada de 40.960 tokens por petición, un máximo de 4.096 tokens de salida y una concurrencia de 1 petición simultánea.

Es relevante porque documenta un camino alternativo a llama.cpp para servir modelos GGUF de 33B en hardware AMD integrado, aunque se trata de un runtime en estado de borrador: la versión publicada de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlo, y todas las puertas de correctitud y las mediciones de rendimiento figuran como "no re-medidas" en la fecha de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del GGUF base Nanbeige4.3-33B; el paquete solo contiene programas Loom generados) |
| Parametros totales | 33B (según el nombre del checkpoint base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición (según la tabla de características del paquete) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete Loom usa `weights.loom` generado a partir de ese GGUF |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Loom (`program/*.loom`, `weights.loom`) generado desde GGUF Q4_K_M; incluye `tokenizer.json`, `llm_config.json`, `model.json`, `info.json` y `REPORT.md` |
| Tamaño del repositorio | 0,0 GB reportado por Hugging Face |
| Concurrencia | 1 petición simultánea |
| Máximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Runtime | hrx-loom (ROCm/hrx-system), build de borrador; `loom-serve` compilado desde el commit `c78994a957` de loom-port |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo Nanbeige4.3-33B en la documentación proporcionada: el paquete no describe si es un transformer denso, un MoE o una arquitectura híbrida, ni detalla datos de entrenamiento, número de tokens, composición del dataset o fases de alineación (RLHF/DPO). Tampoco se documenta ninguna innovación técnica del modelo base.

Lo que sí se describe es la capa de despliegue: `loom-port` (generador automático, sin LLM en el bucle) compila el grafo del GGUF `Nanbeige_Nanbeige4.3-33B-Q4_K_M.gguf` (sha fijado en `model.json.lock`, commit `9beb684` del repo de bartowski) a programas Loom que ejecuta el runtime `hrx-loom`, construido sobre ROCm/hrx-system en el commit `4804a0259e`. El paquete se publica como borrador porque requiere backports del runtime que aún no están en la release 0.3.0 de hrx-loom ni en Lemonade; hasta que exista una release con esa revisión, hay que compilar `loom-serve` desde el mismo commit de loom-port con Bazel (`bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`).

Las banderas de ejecución documentadas son `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo y es la configuración usada en las mediciones de la tarjeta) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado en lugar de crecimiento elástico).

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`), con `model`, `messages` y renderizado de chat.
- Ventana de contexto de 40.960 tokens por petición, suficiente para documentos largos y conversaciones multi-turno extensas.
- Límite de 4.096 tokens de salida por respuesta (preset `max_tokens`).
- Tool calling: estado "no determinado" en la tabla de características del paquete.
- Razonamiento / modo thinking: estado "no determinado"; el paquete incluye una puerta de correctitud `agent_think_off` para el bucle de tool calling con thinking desactivado, pero sin medición registrada.
- Razonamiento con esfuerzo configurable: no aplica.
- Decodificación especulativa: no aplica en este paquete.
- Entrada de imagen: no aplica.
- Entrada/salida de audio: no aplica.
- Muestreo (temperature, top_k, seed, min_p, penalizaciones): estado "no determinado".
- Concurrencia: 1 petición simultánea.
- Capacidades multilingües: no disponibles (el repositorio no declara idiomas).

## Casos de uso

- Servicio de chat local en Strix Halo: el paquete se sirve con `loom-serve` en `amdgpu://` y expone `/v1/chat/completions`, de modo que cualquier cliente compatible con OpenAI puede consumirlo en una máquina con Ryzen AI Max+ 395 sin GPU discreta. Es adecuado para prototipos y uso personal, no para producción por el estado de borrador.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por petición, permite resumir, extraer información o responder preguntas sobre contratos, informes o código de varios miles de líneas en una sola pasada, siempre que la salida quepa en los 4.096 tokens configurados.
- Evaluación comparativa de runtimes: el paquete está pensado para medirse frente a llama.cpp con el mismo GGUF (`golden`, `compare`, `kl`), por lo que sirve para validar la fidelidad numérica de Loom frente a la referencia en tareas de generación greedy y distribución de siguiente token.
- Integración en Lemonade: una vez que una release de hrx-loom incluya la revisión necesaria, `lemonade pull loom-draft/bartowski-Nanbeige_Nanbeige4.3-33B-loom` permite desplegar el modelo como servidor local gestionado, útil para entornos de desarrollo en escritorio AMD.
- Investigación en compilación de grafos: al ser un paquete generado automáticamente por `loom-port`, es material de estudio para quien trabaja en traducción de GGUF a programas nativos y quiere inspeccionar `program/*.loom`, `llm_config.json` e `info.json`.
- Reproducción de resultados: `REPORT.md` documenta el setup, los comandos y el valor de cada ejecución, lo que permite reproducir las mediciones en otra máquina Strix Halo y comparar versiones del runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La sección "Performance vs llama.cpp" del paquete indica explícitamente que los resultados para Strix Halo (gfx1151) "no se han re-medido todavía", y todas las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured", es decir, sin evidencia registrada.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentación. Como referencia del checkpoint de origen, un GGUF Q4_K_M de 33B ocupa del orden de 19-20 GB de pesos, a lo que hay que sumar la caché KV para 40.960 tokens; el paquete no publica cifras propias.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada; es el único dispositivo mencionado en la tarjeta.
- Compatibilidad con GPU consumer: no se documenta soporte para RTX 4090, A100, H100 ni otras GPU; el runtime es específico de ROCm/hrx-system y el paquete está etiquetado `strix-halo`.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `c78994a957` de loom-port con Bazel), `loom-fetch` para descargar el paquete con verificación sha256, y Lemonade una vez disponible la release de hrx-loom con la revisión requerida. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI para este paquete concreto.
- Latencia y throughput: no disponibles; las mediciones de rendimiento frente a llama.cpp están pendientes de re-medición.
- Concurrencia: 1 petición simultánea, lo que limita el throughput agregado en escenarios de servidor.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del paquete Loom, por lo que la comparación se limita a aspectos de formato y despliegue.

| Aspecto | Este paquete (Loom, Q4_K_M) | GGUF original de bartowski | Runtime llama.cpp |
|---|---|---|---|
| Formato de pesos | `weights.loom` + `program/*.loom` | GGUF Q4_K_M | GGUF Q4_K_M |
| Runtime | hrx-loom (borrador, ROCm) | llama.cpp, Ollama, Lemonade, etc. | llama.cpp |
| Contexto configurado | 40.960 tokens | según configuración del usuario | según configuración del usuario |
| Concurrencia | 1 petición | configurable | configurable |
| Licencia | MIT | MIT (heredada) | MIT |
| Estado | Borrador, sin puertas de correctitud medidas | Publicado y estable | Publicado y estable |
| Hardware objetivo | Strix Halo (gfx1151) | CPU, CUDA, ROCm, Metal | CPU, CUDA, ROCm, Metal |

No hay información sobre modelos comparables de la misma categoría (33B, cuantización Q4_K_M) en la documentación proporcionada.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de un commit concreto de loom-port y requieren un build de `loom-serve` desde ese mismo commit; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavía.
- Sin evidencia de correctitud: ninguna de las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `agent`, `sampling`, `logits`, `decision`, entre otras) tiene medición registrada en la tarjeta, por lo que no hay garantía publicada de que la salida coincida con llama.cpp.
- Sin mediciones de rendimiento: no se han re-medido los resultados frente a llama.cpp en Strix Halo.
- Concurrencia limitada a 1 petición simultánea, lo que impide servir varios usuarios a la vez.
- Límite de 4.096 tokens de salida por respuesta, que puede truncar tareas de generación larga.
- Tool calling, razonamiento y muestreo figuran como "no determinados": no se debe asumir su funcionamiento en producción.
- Sin soporte de visión, audio ni decodificación especulativa en este paquete.
- Idiomas soportados no declarados; no hay información sobre cobertura multilingüe.
- Riesgo de alucinación y sesgos: no evaluados en la documentación; son inherentes al modelo base y no se han medido en este formato.
- Licencia MIT declarada en el paquete, heredada del checkpoint base; conviene verificar las condiciones del modelo Nanbeige4.3-33B original antes de uso comercial.
- El repositorio reporta un tamaño de 0,0 GB, lo que sugiere que los pesos pueden no estar subidos o se gestionan por referencia; verificar antes de intentar el despliegue.
- La búsqueda web no devolvió información técnica sobre el modelo Nanbeige4.3-33B ni sobre el ecosistema Loom: los resultados obtenidos corresponden a servicios y productos no relacionados (grabación de pantalla y moda), por lo que no se han usado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-Nanbeige_Nanbeige4.3-33B-loom
- Checkpoint base GGUF: https://huggingface.co/bartowski/Nanbeige_Nanbeige4.3-33B-GGUF
- Herramienta loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor local): https://lemonade-server.ai/docs/guide/install/
