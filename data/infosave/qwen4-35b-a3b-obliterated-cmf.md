# infosave/Qwen4-35B-A3B-OBLITERATED-cmf

## Resumen

Qwen4-35B-A3B-OBLITERATED-cmf es una versión cuantizada en formato CMF del modelo Qwen4-35B-A3B-OBLITERATED de OBLITERATUS, que a su vez es una edición "abliterated" (eliminación de rechazos) del Qwen4-35B-A3B de Qwen. Se trata de un modelo de mezcla de expertos (MoE) con 35 000 millones de parámetros totales y aproximadamente 3 000 millones activos por token, más una tabla de embeddings de n-gramas de 20 500 millones de parámetros.

El repositorio, publicado por infosave, distribuye el modelo en dos ficheros CMF independientes para `cortiq`, un motor de inferencia escrito en Rust que no requiere Python ni frameworks de aprendizaje automático. Existe una variante `q4tp` de 31,4 GB pensada para caber en una GPU de 24 GB y una variante `q8_2f` de 56,5 GB para mayor fidelidad al modelo original.

Su relevancia estriba en que ofrece un MoE de gran tamaño con licencia Apache 2.0 ejecutable en hardware de consumo y de gama profesional mediante `cortiq`, con una decodificación especulativa opcional (cabeza de borrador `.mtp.cmf`) que duplica la velocidad de decodificación en GPUs como la NVIDIA L4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con Gated DeltaNet, hyper-connections y tabla de embeddings de n-gramas |
| Parametros totales | 35 B (aprox.) + 20,5 B de tabla de embeddings de n-gramas |
| Parametros activos | ~3 B por token |
| Longitud de contexto | 32 768 tokens por defecto (`CMF_MAX_SEQ`); el modelo base se ha probado con prompts de hasta 6 000 tokens |
| Tipos de cuantizacion | `q4tp` (expertos enrutados, compartidos y tabla n-grama) + `q8_2f` (atención, Gated DeltaNet, embeddings, `lm_head`) + f16 (hyper-connections, normas, routers); variante `q8_2f` completa |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (ficheros propietarios de `cortiq`); tamaños: 31,4 GB (`q4tp`), 56,5 GB (`q8_2f`), 0,52 GB y 0,91 GB (cabezas `.mtp.cmf`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen4-35B-A3B: un transformer de mezcla de expertos con Gated DeltaNet en lugar de atención convencional en parte de las capas, hyper-connections para el enrutamiento de estados residuales y una tabla de embeddings de n-gramas de gran tamaño (20,5 B de parámetros) añadida al modelo base. La cuantización `q4tp` aplica 4 bits a los expertos enrutados y compartidos y a la tabla de n-gramas, mientras que `q8_2f` mantiene en f16 las hyper-connections, normas y routers.

Según la model card del modelo base, los pesos fueron editados sin fine-tuning adicional para eliminar los mecanismos de rechazo ("abliterated"). No se han publicado datos sobre el corpus de entrenamiento, el número de tokens ni la existencia de fases de RLHF o DPO en la información disponible.

## Capacidades

- Generación de texto en inglés con soporte de modo de razonamiento configurable (`--reasoning-effort xhigh|high|low|off`, por defecto `high`) y modo directo sin razonamiento (`--no-think`).
- Generación de código, con capacidad demostrada en ejemplos de Python y Rust.
- Razonamiento multi-paso mediante la plantilla de chat oficial de Qwen4.
- Tool calling y function calling mediante la API de Responses (`/v1/responses`) con formato OpenAI `tool_calls`, streaming y `previous_response_id`.
- Soporte de agentes: la API `/v1/responses` permite flujos de agentes con funciones.
- Decodificación especulativa mediante la cabeza `.mtp.cmf`, que acelera la decodificación greedy (y en Mac a cualquier temperatura).
- Plantilla de chat oficial de Qwen4 incorporada en los ficheros.
- No se documentan capacidades de visión ni de audio.

## Casos de uso

- Asistente de código en producción: el modelo genera funciones (por ejemplo, `merge_intervals` en Python) y puede integrarse en pipelines de revisión mediante la API compatible con OpenAI, con modo `--no-think` para respuestas directas de baja latencia.
- Agentes autónomos con herramientas: la API `/v1/responses` con `previous_response_id` y `tool_calls` permite construir agentes multi-paso que llaman a funciones externas.
- Chat multisesión de contexto largo: el contexto por defecto de 32 768 tokens (`CMF_MAX_SEQ`) permite conversaciones extensas, y en Mac se ha medido la lectura de prompts de 6 000 tokens a 540–610 tok/s.
- Despliegue en GPU de consumo: la variante `q4tp` (31,4 GB) cabe en una NVIDIA L4 de 24 GB y decodifica a 81–111 tok/s con cabeza de borrador, adecuada para servicios locales en estaciones de trabajo.
- Inferencia en portátil Apple Silicon: la variante `q4tp` decodifica a 52 tok/s en MacBook Pro M5 con 32 GB y a 10 tok/s en Mac M4 con 24 GB, cubriendo prototipado y desarrollo local sin GPU dedicada.
- Servidor local con interfaz web: `cortiq serve` expone `/v1/chat/completions`, `/v1/completions`, `/v1/models` y una web con chat, prueba de velocidad y autoajuste de parámetros.
- Evaluación de modelos sin censura: al tratarse de una variante abliterated, resulta útil para investigación sobre comportamiento de modelos y alineación, con las cautelas legales descritas abajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí reporta mediciones de calidad y velocidad:

| Metrica | Valor |
|---|---|
| Perplejidad vs Qwen4-35B-A3B (q4tp, 1 024 tokens) | +2,2 % en prosa inglesa; +1,5 % en código Rust |
| Decodificación NVIDIA L4 (24 GB), q4tp con borrador | 81–111 tok/s |
| Decodificación NVIDIA L4 (24 GB), q4tp sin borrador | 47–58 tok/s |
| Lectura de prompt (5 289 tokens), L4 | 2,7 s |
| Decodificación Tesla V100 / RTX PRO 6000 Blackwell (q8_2f) | 190 / 483 tok/s |
| Decodificación MacBook Pro M5 (32 GB), Metal | 52 tok/s (código), 45 tok/s (prosa, temp. 0,7) |
| Lectura de prompt (6 000 tokens), Mac M5 | 540–610 tok/s |
| Decodificación Mac M4 (24 GB, sin caber en memoria) | 10 tok/s |
| Consumo de memoria L4 en pico | 20,8 GiB |

## Requisitos de hardware

- VRAM para `q4tp`: ~21 GiB en pico en una NVIDIA L4 de 24 GB; requiere al menos 24 GB para cargar en GPU sin swap.
- VRAM para `q8_2f`: 56,5 GB de fichero; la model card indica que necesita 64 GB de memoria o más.
- GPUs recomendadas según mediciones: NVIDIA L4 (24 GB), Tesla V100, RTX PRO 6000 Blackwell; en Apple Silicon, MacBook Pro M5 con 32 GB.
- Cabe en GPU de consumo: no hay datos directos para RTX 4090 u otras; la L4 de 24 GB lo ejecuta con `q4tp`. En Mac M4 de 24 GB el fichero supera la memoria y decodifica a 10 tok/s.
- Motor de despliegue: `cortiq` exclusivamente (Rust, sin Python); `cargo install cortiq-cli --features cuda` para CUDA o `cargo install cortiq-cli` para Vulkan, DX12 o Metal. Requiere cortiq 0.9.29 o superior (0.9.59 en Mac). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- API servida: OpenAI-compatible en `/v1/chat/completions`, `/v1/completions`, `/v1/models` y `/v1/responses`; el servidor escucha por defecto en `127.0.0.1:8080` sin autenticación.
- Latencia y throughput: ver tabla de benchmarks (81–111 tok/s en L4 con borrador, 190–483 tok/s en V100 y RTX PRO 6000 con `q8_2f`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Decodificacion (L4 24 GB) | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED-cmf (`q4tp`) | 35 B (3 B activos) + 20,5 B embeddings | 32 768 | 81–111 tok/s (borrador) | Apache 2.0 | CMF |
| Qwen4-35B-A3B-OBLITERATED (base sin cuantizar) | 35 B (3 B activos) + 20,5 B embeddings | no disponible | no disponible | Apache 2.0 | safetensors (no disponible) |
| Qwen4-35B-A3B (original) | 35 B (3 B activos) + 20,5 B embeddings | no disponible | no disponible | Apache 2.0 (según el repo) | no disponible |

No se dispone de datos de rendimiento de los modelos base en la información proporcionada; la model card solo informa de que la perplejidad de esta versión cuantizada en `q4tp` es un 2,2 % mayor en prosa inglesa y un 1,5 % mayor en Rust respecto al `q4tp` del modelo base.

## Limitaciones y advertencias

- Modelo "abliterated": se han eliminado los mecanismos de rechazo, por lo que puede producir contenido que los modelos alineados rechazarían. No se ha publicado un análisis de riesgos ni de contenido dañino.
- Solo soporta inglés (`en`): no hay capacidades multilingües documentadas.
- Riesgo de alucinación inherente a un modelo de 35 B con 3 B activos; no se han publicado evaluaciones de fiabilidad factual.
- La cuantización `q4tp` degrada la perplejidad (+2,2 % prosa, +1,5 % Rust) respecto al base; `q8_2f` requiere 64 GB de memoria.
- El formato CMF solo lo lee `cortiq`, un motor en Rust sin Python ni ecosistema estándar (no es compatible con vLLM, llama.cpp, Ollama ni TGI), lo que limita la portabilidad y la integración.
- `cortiq serve` no verifica API key por defecto; debe mantenerse en `127.0.0.1` o protegerse externamente.
- El tamaño del repositorio (89,4 GB) implica descargas por fichero individual; el fichero `q4tp` no cabe en Mac de 24 GB (10 tok/s con swap).
- La decodificación especulativa con `.mtp.cmf` en CUDA solo se usa en modo greedy; en Mac funciona a cualquier temperatura.
- Licencia Apache 2.0: permite uso comercial, pero no exime de las obligaciones de responsabilidad sobre contenido generado por una variante sin rechazos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/infosave/Qwen4-35B-A3B-OBLITERATED-cmf
- Modelo base cuantizado: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del motor CMF: https://github.com/infosave2007/cmf
- Documentación del servidor: https://github.com/infosave2007/cmf/blob/master/docs/SERVER.md
- Versión no obliterated cuantizada (referencia de cabezas): https://huggingface.co/infosave/Qwen4-35B-A3B-cmf
- Perfil del autor: https://huggingface.co/infosave
- Crate `cortiq-core`: https://crates.io/crates/cortiq-core
