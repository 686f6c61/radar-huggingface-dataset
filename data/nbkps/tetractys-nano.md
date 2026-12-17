# nbKPS/Tetractys-Nano

## Resumen

Tetractys Nano (v3.0) es un modelo de clasificación y toma de decisiones calibrada desarrollado por nbKPS, construido como un finetune de `google/gemma-4-E2B-it` de Google DeepMind. A diferencia de un modelo conversacional, Nano v3 no genera texto libre: lee en una sola pasada el estado completo (texto y, opcionalmente, imagen, audio, vídeo o PDF multipágina), una rúbrica o política y un conjunto de hasta 26 opciones candidatas, y devuelve probabilidades calibradas sobre las letras `A`..`Z` a través de la cabeza `choice_lm` acoplada al `lm_head`, con 0 tokens generados.

El modelo conserva el backbone multimodal completo de Gemma 4 E2B (35 capas de texto, torre de visión y torre de audio) y añade cinco "órganos" operativos nativos en un único archivo safetensors: `choice`, `noul` (sí/no con negación), `score` (escala ordinal), `route` (enrutado a flotas de modelos) y `urgency` (triaje de urgencia en 5 niveles). Su propuesta diferencial es la ausencia total de dependencias Python en inferencia: se sirve con runtimes en C++20 (`annul_nano_serve`) o Rust (`kith-incubator`), sin PyTorch ni pickle, con licencia Apache-2.0 íntegra.

Es relevante ahora porque propone un patrón alternativo a la generación con cadena de pensamiento para tareas de decisión de baja latencia y alta determinismo: en lugar de producir prosa razonada, puntúa opciones en una pasada con calibración explícita (`tau = 9.26`), lo que encaja en puertas de política, enrutado de herramientas y triaje operativo donde la latencia y la reproducibilidad importan más que la fluidez del texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Gemma 4 E2B: 35 capas de texto, hidden_size 1536, MQA 8:1, atención híbrida deslizante/global con head_dim 256 y global_head_dim 512, 20 capas KV compartidas, PLE 256, GeGLU de doble ancho, final_logit_softcapping 30.0) + torre de visión y torre de audio |
| Parametros totales | 5.104.337.477 (según metadatos del Hub); 1.954 tensores base (1.951 BF16 + 3 F32) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | 4096 tokens (`max_seq=4096`) |
| Tipos de cuantizacion | Sin cuantización Q4; pesos BF16 y F32 (embeddings mapeados en host) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors` + `config.json` + `tokenizer.json`), formato de bundle `nano-v3-gemma4-safetensors` |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it` y conserva 1.819 tensores byte a byte idénticos al original, incluidos los 1.411 tensores de las torres de visión y audio y las capas 0 a 6. Sobre las capas 7 a 14 (proyecciones q/k/v/o) y 15 a 34 (q/o/gate/up/down) se han plegado 132 proyecciones con LoRA de rango 32, de modo que no queda ningún tensor LoRA en tiempo de ejecución. Se añaden tres tensores F32 propios de la cabeza de decisión (`choice_lm.e_letters` de forma [26, 1536], `choice_lm_on` y `choice_lm.log_tau` con `tau = 9.26`) y se omiten 60 tensores k_proj/v_proj/k_norm de las capas superiores KV compartidas (15 a 34), innecesarios en la pasada única con `T = 1`.

La innovación central es la cabeza `choice_lm`: en lugar de decodificar tokens, extrae los logits de las letras `A`..`Z` desde el `lm_head` acoplado y los escala por la temperatura calibrada `tau`, devolviendo distribuciones de probabilidad calibradas en una sola pasada. El modelo soporta de forma nativa cinco modalidades dentro del mismo bundle de decisión (`media[]` en `/v1/decide`): texto, imagen (PNG nativo o `rgb24`), audio (WAV nativo o `pcm_f32` a 16 kHz), vídeo con audio sincronizado (extraído con `ffmpeg` local) y PDF multipágina (rasterizado con `pdftoppm` o `mutool`), sin servicios externos de OCR ni ASR. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO en el finetune.

## Capacidades

- Clasificación calibrada de opciones únicas en una pasada, con hasta 26 candidatos (`A`..`Z`) y 0 tokens generados.
- Decisión binaria con manejo de negación mediante el órgano `noul` (sí/no + negación).
- Puntuación ordinal según rúbrica mediante el órgano `score`, con ajuste `score_trim_tilt`.
- Enrutado declarativo a flotas de modelos mediante el órgano `route` (marginalización sobre perfiles de flota).
- Triaje de urgencia en 5 niveles mediante el órgano `urgency`, con puerta determinista de disparo y hechos (`facts`).
- Inspección multimodal fundamentada: imagen, audio, vídeo con audio sincronizado y PDF multipágina en la misma pasada.
- Puertas de política y enrutado entre uso de herramientas y abstención.
- Capacidad multilingüe limitada al inglés.
- No es un asistente conversacional ni un generador de prosa o código extenso; no se documenta soporte de tool calling en el sentido habitual de function calling generativo, sino enrutado de decisiones.

## Casos de uso

- Puertas de política en producción: el modelo evalúa en una pasada si una petición cumple una rúbrica editable por el operador y devuelve la probabilidad calibrada de cada opción, lo que permite fijar umbrales reproducibles sin generar texto.
- Enrutado de consultas a flotas de modelos: con el órgano `route`, Nano decide a qué modelo mayor derivar una petición (por ejemplo, derivaciones simbólicas densas o OCR complejo) en función de perfiles de flota declarativos, actuando como primera etapa de un pipeline jerárquico.
- Triaje de urgencia en atención al cliente: el órgano `urgency` clasifica tickets en 5 niveles con disparadores deterministas, adecuado para colas de soporte donde la latencia y la consistencia entre ejecuciones son críticas.
- Inspección documental multimodal: el modelo lee PDF multipágina rasterizado o imágenes PNG junto con una rúbrica y puntúa opciones directamente, sin depender de servicios externos de OCR.
- Moderación y abstención: el órgano `noul` permite decidir sí/no con negación sobre contenido o peticiones, útil como filtro previo antes de invocar un modelo generativo.
- Evaluación automática por rúbrica: el órgano `score` puntúa respuestas o artefactos en una escala ordinal, aprovechable en pipelines de evaluación de calidad donde se requiere calibración explícita.
- Despliegue en entornos sin Python: al servirse con runtimes C++20 o Rust sobre Metal, Vulkan o CPU, encaja en appliances on-premise y sistemas embebidos donde no se admite un stack PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento proporcionado es la paridad numérica entre runtimes: `max|Δp| = 0.000660` entre `annul_nano_serve` (C++20) y el motor de referencia en Rust. Se reportan también consumos de memoria: 3.890 GB de GPU en Apple Metal y 4.034 GB de GPU en AMD Vulkan RDNA4, con embeddings mapeados en host y 10.2 GB en disco.

## Requisitos de hardware

- VRAM estimada: 3.890 GB de GPU en Apple Metal y 4.034 GB en AMD Vulkan RDNA4 según el autor; el repo ocupa 10.2 GB en disco (embeddings mapeados en host, sin cuantización Q4).
- GPU recomendadas: Apple Silicon con Metal, AMD RDNA4 con Vulkan, y GPU NVIDIA/Intel vía Vulkan en el runtime Rust; no se detallan modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, según las cifras de memoria reportadas para Metal y Vulkan RDNA4, aunque no se enumeran tarjetas específicas.
- Opciones de despliegue: `annul_nano_serve` (C++20, repositorio `Kith-Precision-Services/annul`) y `kith-incubator serve-nano` (Rust, repositorio `Kith-Precision-Services/kith-incubator`) sobre Metal, Vulkan y CPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor destaca 0 tokens generados por decisión como principal ventaja de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tetractys Nano v3 | 5.104.337.477 | 4096 | Clasificación calibrada en una pasada, multimodal, runtimes C++20/Rust | Apache-2.0 | Hugging Face y OnPremModels |
| google/gemma-4-E2B-it | No disponible en la informacion | No disponible en la informacion | Modelo base instructivo multimodal de Google DeepMind | No disponible en la informacion | Hugging Face |
| Alternativas de clasificación dedicadas | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables adicionales en la documentación proporcionada; el único punto de referencia claro es su modelo base, `google/gemma-4-E2B-it`, del que hereda el backbone multimodal y al que sustituye la generación libre por la cabeza de decisión `choice_lm`.

## Limitaciones y advertencias

- No es un asistente conversacional ni un generador de código o prosa extensa: emite probabilidades calibradas, no texto de varios párrafos.
- Contexto acotado a 4096 tokens de entrada.
- Derivaciones simbólicas de varios pasos y OCR visual denso superan su capacidad de pasada única; el propio autor recomienda derivar esos casos a un modelo de razonamiento mayor mediante el órgano `route`.
- Soporte de idiomas limitado al inglés.
- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Gemma 4 E2B, hereda los sesgos del modelo base no documentados aquí.
- Riesgo de alucinación: el modelo no genera texto libre, pero la calibración de probabilidades depende de la temperatura `tau` y de las rúbricas introducidas por el operador; no se documentan evaluaciones de fiabilidad fuera de la paridad entre runtimes.
- Restricciones de licencia: Apache-2.0 en el bundle publicado, si bien el modelo base `google/gemma-4-E2B-it` tiene su propia licencia que conviene verificar antes de uso comercial.
- Caveat de producción: el modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, con fecha de creación en diciembre de 2026; la madurez y el soporte de la comunidad son limitados.
- Los runtimes requieren compilación nativa (C++20 o Rust) y no se ofrece integración estándar con frameworks Python habituales.

## Enlaces

- Hugging Face: https://huggingface.co/nbKPS/Tetractys-Nano
- OnPremModels: https://onpremmodels.com/models/tetractys-nano
- Runtime C++20 (annul): https://github.com/Kith-Precision-Services/annul
- Especificación multimodal: https://github.com/Kith-Precision-Services/annul/blob/main/docs/design/gemma4-multimodal/SPEC.md
- Runtime Rust (kith-incubator): https://github.com/Kith-Precision-Services/kith-incubator
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base: google/gemma-4-E2B-it (referenciado en la model card; sin URL directa en la información disponible)
