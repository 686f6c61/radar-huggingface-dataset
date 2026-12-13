# florian862-art/DeepSeek-V4.1-Flash-1017-STQ-Basalt

## Resumen

DeepSeek-V4.1-Flash-1017-STQ-Basalt es un conjunto de packs cuantizados de la familia STQ `PAIR1` para el motor de inferencia Basalt, derivados del modelo oficial deepseek-ai/DeepSeek-V4.1-Flash-1017. No se trata de un modelo entrenado desde cero, sino de una republicación comunitaria (autor florian862-art) que empaqueta los pesos del modelo base en formatos binarios optimizados para Basalt, una implementación orientada a GPU NVIDIA Blackwell con soporte CUDA y extensiones AVX2/AVX-512. El modelo base es un transformer de tipo Mixture of Experts (MoE) multimodal con vision y un mecanismo de decodificación especulativa denominado DSpark.

La relevancia de este repositorio radica en que ofrece tres perfiles de cuantización con distintos compromisos entre calidad, consumo de memoria y velocidad, todos ellos con una ventana de contexto nativa de 1 millón de tokens. El repositorio incluye tanto una cuantización directa desde los pesos MXFP4 del modelo oficial como repacks sin pérdida de expertos STQ ya calibrados por terceros (beamivalice/sushi). El tamaño total del repositorio es de 912,9 GB, aunque cada pack individual ocupa entre 254 y 279 GiB en disco.

El modelo está pensado para desarrolladores que necesitan desplegar un modelo MoE multimodal de gran escala en hardware de gama alta pero no necesariamente de centro de datos, con opciones que caben en configuraciones de 121-146 GiB de RAM+VRAM combinadas. La licencia es MIT y los idiomas declarados son inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision + DSpark speculative drafter) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE con 384 expertos enrutados por capa, 40 capas) |
| Longitud de contexto | 1.000.000 tokens (nativo) |
| Tipos de cuantizacion | STQ PAIR1 v8 per-expert (`pair1-w16-v1`); perfiles 1.75 bpw, 2.139 bpw y 2.750 bpw; backbone Unsloth Dynamic V3.1 (Q8_0, Q6_K, Q5_K, F32) |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | `.basalt` v2 (packs binarios propietarios del motor Basalt) |
| Capas | 40 |
| Expertos enrutados por capa | 384 |
| Tamano del repo | 912,9 GB |
| Libreria | basalt (v0.7.2+) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas y 384 expertos enrutados por capa, equipado con un proyector de vision y un drafter especulativo DSpark que acelera la decodificación. La ventana de contexto nativa es de 1 millón de tokens. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo original, ya que la model card del repositorio se centra exclusivamente en el proceso de cuantización y empaquetado.

La innovación técnica de este repositorio reside en el pipeline de cuantización STQ `PAIR1`. El pack de referencia `STQ-2.750bpw` se genera directamente desde los pesos MXFP4 de los expertos del modelo oficial, usando calibración Hessiana de 132K tokens con una cobertura del 99,9% de los expertos, Full-LDLQ con compensación secuencial de error SwiGLU y asignación de bitrate ponderada Loop-Core/Coda (n40/d42, n46/d48, n54/d56, media 2,7500 bpw). Los packs `STQ-1.75bpw-Q8Trunk` y `STQ-FullLoopCoda` son repacks sin pérdida de expertos STQ calibrados por beamivalice/sushi, con orden canónico de router BF16 (0..383). Todos los packs comparten un backbone no-experto de alta precisión Unsloth Dynamic V3.1: atención, expertos compartidos y embeddings en Q8_0, cabeza de salida en Q6_K, normas/routers/sinks en F32 y tabla Engram en Q5_K. El empaquetado `.basalt` v2 incluye el drafter especulativo DSpark en Q8_0, el proyector de vision en BF16 y el tokenizer.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto de hasta 1 millón de tokens.
- Procesamiento multimodal image-text-to-text mediante proyector de vision incluido en el pack.
- Decodificación especulativa DSpark para acelerar la generación (drafter Q8_0 incluido).
- Soporte de razonamiento encadenado y modos de "looping" (perfil FullLoopCoda optimizado para T=2).
- Capacidades multilingües limitadas a inglés y chino según los metadatos del modelo.
- Ejecución multi-GPU con modo `--gpu-mode peer` y `--gpu-mode split` en Basalt v0.7.2+.
- Compatibilidad con cuantización KV en fp8 (`--kv fp8`).
- No se documenta soporte explícito de tool calling o function calling en la información disponible.

## Casos de uso

- Despliegue de un MoE multimodal de contexto largo en estaciones de trabajo con 2× RTX 5070 Ti 16 GiB y 192 GiB de DDR5: el pack `STQ-1.75bpw-Q8Trunk` ocupa 121,0 GiB de RAM+VRAM combinadas sin spill, lo que permite ejecutar el modelo completo en hardware de gama alta consumer.
- Procesamiento de documentos extensos y conversaciones multi-turno: la ventana nativa de 1 millón de tokens permite ingerir libros completos, bases de código o historiales largos sin truncamiento.
- Análisis de imágenes con descripción textual: el pipeline image-text-to-text y el proyector de vision en BF16 permiten tareas de captioning, VQA o extracción de información de capturas y diagramas.
- Razonamiento encadenado con el perfil `STQ-FullLoopCoda`: su configuración híbrida (capas 0-23 a 1.75 bpw, capas 24-39 a 2.7 bpw) está optimizada para modo looping T=2, adecuada para tareas de razonamiento iterativo donde la calidad importa más que el throughput.
- Generación de código asistida en pipelines de CI/CD: el modelo alcanza 21/30 en LCB30 con el pack de 1.75 bpw y 57,2 t/s de media, suficiente para autocompletado y revisión en entornos de desarrollo.
- Servicio de inferencia de alta concurrencia: con `pp16384` de hasta 1.979 t/s en el pack de 1.75 bpw, es viable para prefill de prompts largos en aplicaciones de resumen o búsqueda aumentada.
- Prototipado e investigación en cuantización: los tres perfiles con métricas KLD-100 y PPL documentadas permiten estudiar el impacto de la cuantización en un MoE de gran escala con datos reproducibles.

## Benchmarks y rendimiento

Medidos en `2× RTX 5070 Ti 16 GiB` + `Intel Core Ultra 7 270K Plus` + `192 GiB DDR5`, Basalt `r19-stq`, KLD-100 con `basalt-bench --kld 100` (T=1, 100 chunks WikiText-2, 25.500 filas), referencia BF16 PPL 2,7314.

| Pack | RAM+VRAM | Disco | bpw medio | KLD-100 media | KLD-100 p99 | PPL (±SE) | Same Top-1 | pp16384 | tg struct/conv/prose | Looped T=2 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| UD-IQ2_XXS (ref.) | 161,4 GiB | 292 GiB | ~2,65 | 0,2408 | 2,53 | — | 85,50% | 1.875 t/s | 93 / 56,5 / 54,6 t/s | 43,2 t/s |
| UD-Q2_K_XL (ref.) | ~193,0 GiB | — | — | 0,1496 | — | 2,7380 ± 0,0341 | 88,58% | 1.712 t/s | 83,2 / 44,5 / 46,2 t/s | — |
| STQ-1.75bpw-Q8Trunk | 121,0 GiB | 254,09 GiB | 1,750 | 0,21532 | 2,5906 | 2,8691 ± 0,0364 | 86,23% | 1.979 t/s | 134,9 / 59,8-62,1 / 59,7-60,2 t/s | 48,6 t/s (LCB30: 21/30) |
| STQ-FullLoopCoda | 145,6 GiB | 278,73 GiB | 2,139 | 0,15183 | 1,7908 | 2,7332 ± 0,0343 | 88,56% | 1.563-1.588 t/s | 111,2 / 56,7 / 51,4-52,5 t/s | no disponible |

## Requisitos de hardware

- VRAM/RAM combinada: 121,0 GiB (pack 1.75 bpw), 145,6 GiB (FullLoopCoda) y aproximadamente 161-193 GiB para las referencias Unsloth.
- Disco: entre 254,09 GiB (1.75 bpw) y 278,73 GiB (FullLoopCoda), más 292 GiB para la referencia UD-IQ2_XXS.
- GPU validadas en la model card: 2× RTX 5070 Ti 16 GiB en modo split; el motor soporta modo peer multi-GPU.
- Cabe en GPU consumer: sí, con el pack de 1.75 bpw en configuraciones duales de 16 GiB más RAM del sistema (0% spill a 192 GiB DDR5).
- Motor de despliegue: Basalt v0.7.2+ exclusivamente (builds <= v0.7.1 no pueden cargar los packs). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: prefill pp16384 de 1.563-1.979 t/s; generación de 48,6-134,9 t/s según tarea y pack.
- Aceleración: requiere NVIDIA Blackwell con CUDA; también soporta AVX2/AVX-512 en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD-100 media | PPL | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017 STQ-1.75bpw-Q8Trunk | MoE 384 expertos/capa, 40 capas | 1M | 0,21532 | 2,8691 | MIT | Hugging Face (este repo) |
| DeepSeek-V4.1-Flash-1017 STQ-FullLoopCoda | MoE 384 expertos/capa, 40 capas | 1M | 0,15183 | 2,7332 | MIT | Hugging Face (este repo) |
| DeepSeek-V4.1-Flash-1017 UD-IQ2_XXS | MoE 384 expertos/capa, 40 capas | 1M | 0,2408 | no disponible | MIT (modelo base) | Hugging Face |
| DeepSeek-V4.1-Flash-1017 UD-Q2_K_XL | MoE 384 expertos/capa, 40 capas | 1M | 0,1496 | 2,7380 | MIT (modelo base) | Hugging Face |
| Sushi-STQ-1.75bpw (beamster) | MoE 384 expertos/capa, 40 capas | 1M | no disponible | no disponible | MIT | Hugging Face, motor Sushi (Apple Silicon) |

## Limitaciones y advertencias

- El pack `STQ-2.750bpw` está en validación: las pruebas extendidas de estabilidad multi-turno y razonamiento siguen en curso y se planea una build `v2`; descargar 317 GiB dos veces es un riesgo de coste.
- Compatibilidad estricta: solo funciona con Basalt v0.7.2 o superior; versiones anteriores no pueden cargar los ficheros.
- No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad del despliegue.
- Idiomas limitados a inglés y chino; no se declara soporte de castellano.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones de sesgo ni de seguridad.
- La licencia MIT aplica al empaquetado, pero conviene verificar las condiciones del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1017 para uso comercial.
- El repositorio ocupa 912,9 GB en total; el almacenamiento y el ancho de banda de descarga son un factor práctico relevante.
- Los benchmarks se midieron en una configuración concreta (2× RTX 5070 Ti, 192 GiB DDR5); el rendimiento en otro hardware puede diferir.
- No se documentan capacidades de tool calling ni de agentes multi-paso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/florian862-art/DeepSeek-V4.1-Flash-1017-STQ-Basalt
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Motor Basalt: https://github.com/jesdga95/basalt
- Release Basalt v0.7.3: https://github.com/jesdga95/basalt/releases/tag/v0.7.3
- PR #1793 (soporte PAIR1): https://github.com/jesdga95/basalt/pull/1793
- PR #2215 (multi-GPU peer): https://github.com/jesdga95/basalt/pull/2215
- PR #2422 (optimizaciones STQ): https://github.com/jesdga95/basalt/pull/2422
- Repositorio Sushi: https://github.com/beamivalice/sushi
- Página de beamster en Hugging Face: https://huggingface.co/beamster
- Sushi-STQ-1.75bpw: https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-1.75bpw
- Sushi-STQ-2.7bpw: https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-2.7bpw
- Discusión de validación: https://huggingface.co/florian862-art/DeepSeek-V4.1-Flash-1017-STQ-Basalt/discussions/1
