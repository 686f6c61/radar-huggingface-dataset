# kingjones777/Qwen3.8-Flash-Next-ROCmFP4-STRIX_LEAN-GGUF

## Resumen

Qwen3.8-Flash-Next-ROCmFP4-STRIX_LEAN-GGUF es una cuantización GGUF del modelo Qwen3.8-Flash-Next (desarrollado por Qwen, del grupo Alibaba) publicada por el usuario kingjones777. El objetivo del repositorio no es otro que hacer viable la inferencia de un modelo de ~177.000 millones de parámetros en una GPU integrada AMD Ryzen AI Max+ 395 (Strix Halo, arquitectura gfx1151) con 128 GiB de memoria unificada, mediante una receta de cuantización mixta específica para ROCm denominada ROCmFP4.

La cuantización en sí (STRIX_LEAN) mezcla niveles de 4 y 5 bits con una media de 4,78 bits por peso y un peso total de 105,74 GB, lo que permite que el conjunto de pesos quepa en la memoria unificada del chip. Es relevante ahora porque demuestra que modelos de tamaño clase Qwen-Flash pueden ejecutarse localmente en hardware de consumo/preview AMD, si bien con requisitos no triviales: un fork específico de llama.cpp (ROCmFPX, de charlie12345 con parches de kingjones30), soporte de la arquitectura `qwen4exp` y tipos de tensor ROCmFP4 que el llama.cpp oficial todavía no reconoce.

El modelo base es conversacional, orientado a generación de texto, y el repositorio incluye una cabecera de predicción multi-token (MTP) para decodificación especulativa, con mejoras medidas del 27,7% en contexto corto. No se proporcionan datos sobre número de tokens de entrenamiento, composición del dataset, ni idiomas soportados más allá de las etiquetas del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4exp` (transformer; el nombre de arquitectura se infiere de la tag y del fork, no hay publicación oficial de detalles en la ficha) |
| Parametros totales | 176.943.899.520 (~177B, metadato del Hub) |
| Parametros activos | no disponible (la ficha no confirma explícitamente si es MoE, aunque la descripción de cuantización menciona "experts" y "shared experts") |
| Longitud de contexto | no disponible (la model card menciona pruebas con prompts de hasta 22.200 tokens y la tag `long-context`) |
| Tipos de cuantizacion | ROCmFP4 (4.25-4.5 bits/peso), Q5_1, Q5_K, Q6_K, FP32 para routers y capas recurrentes; media 4,78 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (`other`) |
| Formato de pesos | GGUF (con tipos de tensor ROCmFP4 no reconocidos por el Hub) |

## Arquitectura y entrenamiento

La arquitectura se declara como `qwen4exp`, un nombre que implica extensión de la familia Qwen4 y que, según la model card, requiere un fork de llama.cpp (ROCmFPX) para cargarse. La cuantización está compuesta explícitamente por "experts, attention, recurrent layers, feed-forward layers, shared experts", lo que indica dos rasgos estructurales: por un lado, existe un mecanismo de mezcla de expertos (MoE) con expertos compartidos; por otro lado, hay capas recurrentes, lo que apunta a una arquitectura híbrida (parte transformer, parte recurrente/SSM). Este último detalle es infrecuente en la familia Qwen clásica y compatible con el requerimiento de los parches `qwen4exp-qsa-checkpoint-fix.patch` y `qwen4exp-mtp-graph-fork.patch` que el autor distribuye con el repositorio.

El autor no publica en esta ficha el número de tokens de entrenamiento, la composición del dataset, ni detalles sobre RLHF/DPO. Sí se documenta una innovación operativa: el repositorio soporta decodificación especulativa con una cabecera de predicción multi-token (MTP) alojada en `kingjones777/Qwen3.8-Flash-Next-MTP-Heads-GGUF`. Se indica que el combiner del grafo MTP estaba defectuoso (media-pooling de los flujos de hyper-connection), que el parche `qwen4exp-mtp-graph.patch` lo corrige y que, con el head Q8_0, la aceptación sube y el rendimiento mejora un 27,7% en contexto corto. También se observa que el hiperparámetro `--spec-type draft-mtp` depende de ese parche.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y contexto extendido (tag `long-context`; el autor documenta pruebas con prompts de 14.400 a 22.200 tokens).
- Decodificación especulativa mediante cabecera MTP (predicción multi-token), con beneficio medido del 27,7% en contexto corto.
- Procesamiento rápido de prompts en GPU integrada AMD: 2.171 tok/s en un prompt de 8.192 tokens y 1.909 tok/s en prompts de 14.400-22.200 tokens (Super Roc 0.22.8, ROCm 7.13).
- Generación de tokens a 86,5 tok/s en Lemonade con Super Roc 0.26.6 (mediana de tres primeras peticiones, sin caché de prompt).
- Capacidades de tool calling / function calling: no disponibles en la información proporcionada.
- Agentes y razonamiento multi-paso: no disponible.
- Idiomas: no disponible.
- Modo thinking, visión, audio: no disponibles en la ficha.
- Compatibilidad con endpoints estándar (tag `endpoints_compatible`).

## Casos de uso

- Inferencia local de un modelo de ~177B en una máquina de sobremesa con Ryzen AI Max+ 395 (128 GiB): el conjunto de pesos cabe en memoria unificada gracias a la cuantización de 4,78 bits/peso, y el modelo se sirve vía `llama-server` del fork ROCmFPX, sin necesidad de GPU dedicada de datacenter.
- Asistente conversacional de documento largo: con prompts verificados de hasta ~22.000 tokens y 1.909 tok/s de prompt processing, el modelo puede analizar informes extensos, contratos o bases de código completas en un único turno.
- Punto de entrada para desarrolladores que quieran probar arquitecturas `qwen4exp` con pesos ROCmFP4 antes de que el llama.cpp upstream añada soporte, usando el fork y los parches provistos.
- Evaluación de hardware AMD para despliegues de IA on-premise: el repo sirve como referencia reproducible para medir throughput y latencia en gfx1151 y, mediante el "AMD Preview 1" del proyecto Super Roc, en RDNA 3/3.5/4.
- Prototipado de decodificación especulativa con MTP: los parches y cabeceras MTP permiten medir el beneficio real de speculative decoding en un modelo grande en hardware modesto (27,7% en contexto corto según el autor).
- Integración como backend de chat en Lemonade o cualquier frontend que hable con `llama-server`, reutilizando el servidor HTTP del fork.
- Uso como caso de estudio de cuantización mixta (ROCmFP4 + Q5 + Q6) para investigadores interesados en mantener coherencia numérica con routers y capas recurrentes en FP32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos cuantitativos publicados son de rendimiento operativo, recogidos en la model card del cuantizador:

| Metrica | Valor | Contexto |
|---|---|---|
| Prompt processing en 8.192 tokens | 2.171 tok/s | Super Roc 0.22.8, ROCm 7.13 |
| Prompt processing en 2.048 tokens | 2.063 tok/s | Super Roc 0.22.8, ROCm 7.13 |
| Prompt processing en 14.400-22.200 tokens | 1.909 tok/s | Lemonade, Super Roc 0.22.8 |
| Generación (mediana, 3 peticiones, sin caché) | 86,5 tok/s | Super Roc 0.26.6, Lemonade |
| Mejora por MTP (contexto corto) | +27,7% | Head Q8_0 + parche `qwen4exp-mtp-graph.patch` |
| Impacto de ROCm 10.2 vs 7.13 | ~8% menos en prompt processing | 1.909 vs 2.062 tok/s en Lemonade, 2026-12-20 |

Estas cifras están declaradas por el autor y no se han validado de forma independiente en la información proporcionada. Además, se advierte explícitamente de que los tres ficheros de este repositorio no se han medido con Super Roc.

## Requisitos de hardware

- VRAM/memoria necesaria: 105,74 GB de pesos (4,78 bits/peso de media), más overhead de KV cache (no publicado). Aptitud para 128 GiB de memoria unificada del Ryzen AI Max+ 395 (gfx1151).
- GPU objetivo primaria: AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151).
- GPUs AMD adicionales en preview: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152), RDNA 4 (gfx1200, gfx1201) mediante "AMD Preview 1" de Super Roc; sin cifras de rendimiento publicadas.
- Si la GPU tiene menos memoria que el modelo, parte de las capas puede quedar en memoria del sistema (con penalización de velocidad).
- Despliegue: obligatoriamente mediante el fork `kingjones30/ROCmFPX` de llama.cpp (branches `main`), compilado con `GGML_HIP=ON` y `GPU_TARGETS=gfx1151`. El llama.cpp oficial no carga estos tensores. Alternativa: Super Roc (release 0.22.7 o superior; en <0.22.6 había un fallo de cómputo parcial de prompt cuando otro proceso usaba la GPU).
- Compilación: `cmake -B build -DGGML_HIP=ON -DGPU_TARGETS=gfx1151 -DGGML_NATIVE=ON -DCMAKE_BUILD_TYPE=Release` y `cmake --build build --target llama-server llama-quantize -j$(nproc)`.
- Parches obligatorios antes de `cmake`: `qwen4exp-qsa-checkpoint-fix.patch` siempre, `qwen4exp-mtp-graph-fork.patch` si se usa `--spec-type draft-mtp`.
- Latencia y throughput estimados: ver sección de benchmarks. Prompt processing ~2.000 tok/s, generación ~86 tok/s en Strix Halo.

## Comparativa con modelos similares

| Aspecto | Este repositorio (Qwen3.8-Flash-Next ROCmFP4 STRIX_LEAN) | llama.cpp upstream con Qwen3.8-Flash-Next en GGUF | Super Roc con Qwen3.8-Flash-Next (hcq8, ssmf32) |
|---|---|---|---|
| Parametros del modelo base | ~177B | ~177B | ~177B |
| Precision | Mixta 4,78 bits/peso (ROCmFP4, Q5, Q6, FP32) | No aplica (falta soporte `qwen4exp`) | hcq8 + ssmf32 (referenciado en la ficha) |
| Contexto | no disponible (el repo menciona pruebas hasta 22.200 tokens) | no disponible | no disponible |
| Licencia | qwen-community-1.0 | qwen-community-1.0 | qwen-community-1.0 |
| Runtime | llama.cpp (fork ROCmFPX) | llama.cpp oficial (incompatible) | Super Roc, 0.26.6+ |
| Disponibilidad | Repo HF de kingjones777 (612 descargas, 15 likes) | N/A para este tipo de tensor | Modelo en repo superroc |

No hay datos en la información proporcionada que permitan comparar benchmarks de calidad con otros modelos de tamaño comparable (por ejemplo, versión FP16/BF16 del propio Qwen3.8-Flash-Next o cuantizaciones GGUF estándar), por lo que cualquier comparación numérica adicional queda como no disponible.

## Limitaciones y advertencias

- **Compatibilidad estricta**: el fichero no carga en llama.cpp upstream. El usuario debe compilar el fork ROCmFPX y aplicar los parches indicados; sin ellos el servidor fallará o el modelo no cargará.
- **Riesgo de cómputo incorrecto en versiones antiguas**: Super Roc <0.22.6 producía resultados erróneos en parte del prompt cuando otro proceso usaba la GPU; se recomienda >=0.22.7. La release 0.22.7 añadió vallas de ordenación en los kernels de máscaras de atención.
- **Regresión con ROCm 10.2**: el prompt processing se degrada ~8% frente a ROCm 7.13 (1.909 vs 2.062 tok/s). Se recomienda compilar contra ROCm 7.13.
- **Sin benchmarks de calidad**: no hay MMLU, HumanEval, GSM8K ni ningún otro dato publicado, por lo que la degradación de calidad introducida por la cuantización ROCmFP4 mixta no está cuantificada.
- **Riesgo de alucinación típico de modelos conversacionales grandes**: el autor no lo documenta, pero la ausencia de evals de calidad hace imposible medir el impacto real de la cuantización a 4,5 bits/peso en tareas de razonamiento.
- **Licencia**: `qwen-community-1.0` (etiqueta `other`). Es una licencia comunitaria con restricciones que no se detallan en la información proporcionada; el usuario debe consultar los términos del modelo base antes de uso comercial.
- **Idiomas**: no se publican listados oficiales en la ficha; no se garantiza un rendimiento multilingüe más allá del inglés y el chino que suele soportar la familia Qwen.
- **Tamaño de contexto**: no se publica la longitud máxima oficial; las pruebas del autor solo cubren prompts hasta ~22.200 tokens.
- **Cifras no verificadas por terceros**: todas las medidas de rendimiento son del autor (kingjones777) en su fork y en Super Roc; los tres ficheros de este repo no se han medido con Super Roc.
- **Hardware**: el modelo está calibrado para gfx1151. En otras GPUs AMD, aunque clasificadas como preview, no hay rendimiento publicado y podría infligir latencias mucho mayores por descarga de capas a RAM del sistema.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-ROCmFP4-STRIX_LEAN-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Cabeceras MTP (Qwen3.8-Flash-Next-MTP-Heads-GGUF): https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-MTP-Heads-GGUF
- Fork ROCmFPX (kingjones30): https://github.com/kingjones30/ROCmFPX
- ROCmFPX upstream (charlie12345): https://github.com/charlie12345/ROCmFPX
- Super Roc: https://github.com/kingjones30/superroc
- Sheet de modelos de Super Roc: https://github.com/kingjones30/superroc#models
- Release AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reporte de compatibilidad en otras GPUs AMD: https://github.com/kingjones30/superroc/issues/4
- Vídeo de demostración (incluido en el repo): https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-ROCmFP4-STRIX_LEAN-GGUF/resolve/main/media/qwen3.8-flash-next.mp4
