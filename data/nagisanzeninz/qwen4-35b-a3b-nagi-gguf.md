# nagisanzeninz/Qwen4-35B-A3B-Nagi-GGUF

## Resumen

Qwen4-35B-A3B-Nagi-GGUF es un repositorio de cuantizaciones GGUF del modelo Qwen/Qwen4-35B-A3B, un transformer MoE de 56.376.690.560 parametros totales y 35.000 millones de parametros en el nombre comercial, con 256 expertos enrutados. Lo publica el usuario nagisanzeninz bajo la etiqueta de licencia apache-2.0 y el metodo propietario NAGI E27 (Imatrix-Anchored Correlation-Transport Schur-CDQ con asignacion de bits KKT por capa para 40 capas). Su relevancia reside en que ofrece tres niveles de cuantizacion (IQ2_XXS, Q2_K_XL e IQ4_XS) compatibles con llama.cpp sin kernels personalizados, con un shard de embeddings por capa (PLE) de 10,73 GiB compartido entre los tres niveles.

El repositorio ocupa 61,5 GB e incluye un proyector multimodal de vision opcional (mmproj-BF16.gguf, 861 MiB). Los niveles se distribuyen en carpetas independientes que combinan un nucleo GPU (911 tensores) con el shard PLE comun. El autor reporta mejoras de perplejidad y de IFEval frente a las cuantizaciones de Unsloth de referencia, aunque la ficha carece de benchmarks independientes del modelo base.

No hay informacion disponible sobre el pipeline de la tarea ni sobre los idiomas soportados en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con Gated DeltaNet, Hyper-Connections y Per-Layer Embeddings (PLE), segun la model card del autor |
| Parametros totales | 56.376.690.560 (metadatos del Hub); 35B nominales y 3B activos segun el nombre del modelo y la referencia al patron A3B |
| Parametros activos | aproximadamente 3.000 millones (inferido del sufijo A3B del nombre; dato no cifrado explicitamente) |
| Numero de expertos | 256 (segun la model card del autor) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS, Q2_K_XL, IQ4_XS (metodo NAGI E27), Q4 en el shard PLE, Q8_0 en tensores shexp y hc_up, BF16 en el proyector mmproj |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repo | 61,5 GB |
| Shard PLE compartido | 10,73 GiB en Q4, cargado automaticamente por llama.cpp |
| Tamanos de cada nivel (nucleo GPU) | IQ2_XXS: 11,55 GiB; Q2_K_XL: 15,05 GiB; IQ4_XS: 19,11 GiB |
| Proyector de vision | mmproj-BF16.gguf, 861 MiB, compatible de forma identica con los tres niveles |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B se describe en la model card del repositorio de cuantizacion como un MoE con 256 expertos, combinado con Gated DeltaNet (capa hibrida de redes delta), Hyper-Connections y Per-Layer Embeddings (PLE). El repositorio no detalla la composicion del dataset, el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO: no disponible.

La cuantizacion aplica un metodo desarrollado por el autor, NAGI E27, que se describe como Imatrix-Anchored Correlation-Transport Schur-CDQ junto con una asignacion exacta de bits KKT en 40 capas y una ley de contraccion adaptativa al bitrate denominada Boundary Law #35. El metodo conserva una compatibilidad bit a bit con llama.cpp sin modificar y con el proyector BF16. En Q2_K_XL se elevan los 120 tensores de expertos compartidos (shexp) a Q8_0; en IQ4_XS se convierten 80 tensores hc_up a Q8_0 con una perdida de guarda de 13,35% en las 40 capas. El autor reporta 40/40 capas aceptadas en IQ4_XS.

## Capacidades

- Generacion de texto conversacional en una unica o varias vueltas (tag conversational).
- Programacion y razonamiento: el repositorio etiqueta el modelo con coding y reasoning.
- Capacidades multimodales de vision mediante el proyector mmproj-BF16.gguf opcional.
- Incremento de contexto y razonamiento segun el modelo base Qwen4-35B-A3B; los detalles concretos no estan disponibles.
- Compatibilidad con endpoints: la etiqueta endpoints_compatible indica integracion con infraestructura de inferencia compatible con llama.cpp.
- Activacion eficiente tipo MoE: con unos 3.000 millones de parametros activos el coste de inferencia por token es inferior al de un modelo denso de 35B.
- Soporte de herramientas, agentes, pensamiento extendido, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Despliegue en GPU de consumo: el nivel IQ2_XXS (11,55 GiB de nucleo GPU mas 10,73 GiB de PLE) cabe en tarjetas de 12 GB VRAM con offload parcial a RAM, lo que permite ejecutar un MoE de 56B en equipos de sobremesa.
- Asistencia de programacion local: el modelo con etiqueta coding puede funcionar como autocompletado y generacion de funciones con llama-server, sin necesidad de GPU de servidor.
- Prototipado de agentes conversacionales en Mac de 24-32 GB: los tres niveles tienen los shards PLE autocargables en el mismo directorio, lo que simplifica el arranque en Apple Silicon.
- Inferencia de bajo coste por token con llama.cpp: los expertos activos (unos 3.000 millones) y el nivel Q2_K_XL de 15,05 GiB ofrecen el mejor compromiso de perplejidad confortable en entornos con 16 GB de VRAM.
- Extraccion de informacion de imagenes: el proyector mmproj-BF16.gguf es compatible de forma identica con los tres niveles, lo que permite clasificar, describir o resumir capturas de pantalla en un flujo local.
- Investigacion sobre cuantizacion de MoE: el repositorio publica comparativas de perplejidad y evaluacion IFEval frente a Unsloth, y904  el codigo y el informe en Zenodo, lo que lo convierte en material de estudio reproducible.
- Despliegue reproducquero en CI: el repo tiene etiquetas endpoints_compatible y llama.cpp, lo que facilita contenedores de prueba con peso fijado en GGUF.

## Benchmarks y rendimiento

Resultados reportados por el autor del repositorio (no verificados de forma independiente):

| Metric a | Nagi-E27-IQ2_XXS (11,55 GiB) | Unsloth UD-IQ2_XXS | Nagi-E27-Q2_K_XL (15,05 GiB) | Unsloth UD-Q2_K_XL | Nagi-E27-IQ4_XS (19,11 GiB) | Unsloth UD-IQ4_XS |
|---|---|---|---|---|---|---|
| WikiText-2 PPL | 7,8577 | 8,2221 | 7,5509 | 7,6569 | 7,7014 | 7,6934 |
| IFEval (prompt loose) | 87,15% | 80,72% | no disponible | no disponible | no disponible | no disponible |
| EvalPlus+ | 87,28% | 86,90% | no disponible | no disponible | no disponible | no disponible |

Notas del autor: en IQ2_XXS la mejora de PPL es de -0,3644 (-4,43%, mas de 4,5 sigma), cierra el 64,5% de la brecha frente al nivel Unsloth de 15,05 GiB, y la mejora de IFEval prompt loose es de +6,43 puntos (p = 0,029); tambien reporta +5,62 puntos en strict (31-17), 38,3% mas de prompts completados, -26,2% menos tokens y cero bucles. En Q2_K_XL, la PPL de 7,5509 supera en -0,1425 a la IQ4_XS de Unsloth (7,6934) en 4,06 GiB menos de VRAM. La comparacion usada es contra Unsloth, no contra el modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada de inferencia (solo nucleo GPU, sin contar el shard PLE):
  - IQ2_XXS: 11,55 GiB; con el PLE en GPU, aproximadamente 22,3 GiB, aunque el autor indica que el PLE puede residir en RAM.
  - Q2_K_XL: 15,05 GiB.
  - IQ4_XS: 19,11 GiB.
- GPU recomendadas segun el autor:
  - 12 GB VRAM: IQ2_XXS con offload del PLE a RAM.
  - 16 GB VRAM: Q2_K_XL.
  - 24 GB VRAM: IQ4_XS.
  - Mac de 24 GB: IQ2_XXS; Mac de 24-32 GB: Q2_K_XL; Mac de 32 GB: IQ4_XS.
- Cabe en GPU de consumo: si, en tarjetas de 12, 16 y 24 GB con los niveles indicados; el modelo base sin cuantizar (56B) no cabe en GPUs de consumo.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli) con carga automatica del shard PLE; no se documenta soporte de vLLM, TGI ni Ollama para este conjunto de archivos.
- Latencia y throughput: no disponible.
- Requisito adicional: los archivos -00002-of-00002.gguf deben colocarse en el mismo directorio que el shard 1 para que llama.cpp los cargue.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL (WT2 reportado) | Licencia | Formato |
|---|---|---|---|---|---|
| Nagi-E27-Q2_K_XL (este repo) | 56.376.690.560 totales, MoE 256 expertos | no disponible | 7,5509 | apache-2.0 | GGUF |
| Unsloth UD-Q2_K_XL | misma base Qwen4-35B-A3B | no disponible | 7,6569 | apache-2.0 | GGUF |
| Unsloth UD-IQ4_XS | misma base Qwen4-35B-A3B | no disponible | 7,6934 | apache-2.0 | GGUF |
| Qwen/Qwen4-35B-A3B (base sin cuantizar) | 56.376.690.560 totales | no disponible | no disponible | apache-2.0 | no disponible |

No se dispone de datos de otros modelos de la misma categoria fuera del ecosistema Qwen4 en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: no se documentan evaluaciones especificas ni deltas frente al modelo base sin cuantizar.
- Las cifras de benchmarks (PPL, IFEval, EvalPlus+) provienen del autor del repositorio y no de una evaluacion independiente; ademas, las comparaciones se hacen contra cuantizaciones de Unsloth, no contra el modelo base BF16.
- Cuantizacion agresiva: IQ2_XXS emplea cuantizacion de 2 bits con perdida inevitable de calidad frente a BF16; el propio autor recomienda Q2_K_XL sobre IQ4_XS para la mayoria de usuarios de 16-32 GB.
- Idioma y contexto: no se especifican idiomas soportados ni longitud de contexto en el Hub; hay que verificar la model card del modelo base para uso multilingue o de contexto largo.
- Compatibilidad: el repositorio solo garantiza llama.cpp sin kernels personalizados; la integracion con vLLM, TGI u Ollama no esta documentada.
- El shard PLE se carga automaticamente; si los dos archivos no estan en el mismo directorio la carga falla.
- Licencia apache-2.0 heredada del modelo base, con el caveat de que debe revisarse la model card original de Qwen/Qwen4-35B-A3B para restricciones adicionales.
- Datos de Hub: 0 descargas y 0 me gusta en el momento de la consulta; el repositorio se creo y actualizo el 2026-12-30, por lo que no existe validacion de la comunidad.
- No se ha documentado moderacion, filtrado de contenido ni comportamiento de seguridad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nagisanzeninz/Qwen4-35B-A3B-Nagi-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Carpeta del nivel IQ2_XXS: https://huggingface.co/nagisanzeninz/Qwen4-35B-A3B-Nagi-GGUF/tree/main/Nagi-E27-IQ2_XXS
- Carpeta del nivel Q2_K_XL: https://huggingface.co/nagisanzeninz/Qwen4-35B-A3B-Nagi-GGUF/tree/main/Nagi-E27-Q2_K_XL
- Carpeta del nivel IQ4_XS: https://huggingface.co/nagisanzeninz/Qwen4-35B-A3B-Nagi-GGUF/tree/main/Nagi-E27-IQ4_XS
- Proyector de vision (mmproj-BF16.gguf): https://huggingface.co/nagisanzeninz/Qwen4-35B-A3B-Nagi-GGUF/resolve/main/mmproj-BF16.gguf
- Repositorio de investigacion NAGI-QUANT: https://github.com/nagisanzenin/nagi-quant
- DOI Zenodo: https://doi.org/10.5281/zenodo.25729028
- Informe tecnico v3 (PDF): https://github.com/nagisanzenin/nagi-quant/blob/main/paper/nagi_quant_theory_v3.pdf
- Indice de experimentos: https://github.com/nagisanzenin/nagi-quant/blob/main/experiments/INDEX.md
- Prueba formal en Lean 4 (Pillar XXIV): https://github.com/nagisanzenin/nagi-quant/blob/main/formal/Pillar24_ImatrixAnchored_CorrelationTransport_KKTAllocation.lean
- Guia de niveles GGUF y hardware: https://github.com/nagisanzenin/nagi-quant/blob/main/docs/GGUF_MARKET_META_AND_HARDWARE_TIERS.md
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Hugging Face CLI: https://huggingface.co/docs/huggingface_hub/guides/cli
