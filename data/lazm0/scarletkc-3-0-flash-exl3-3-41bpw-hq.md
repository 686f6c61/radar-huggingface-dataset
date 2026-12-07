# Lazm0/ScarletKc-3.0-Flash-EXL3-3.41bpw-hq

## Resumen

ScarletKc-3.0-Flash-EXL3-3.41bpw-hq es una cuantizacion EXL3 (ExLlamaV3) del modelo ScarletKc/ScarletKc-3.0-Flash, un modelo de acompanamiento emocional multimodal (image-text-to-text) afinado sobre OpenUncensored/Qwen4-35B-A3B-Uncensored. La publica el usuario Lazm0 como artefacto de inferencia optimizado para ejecutarse en una unica GPU de 24 GB manteniendo contexto de 131.072 tokens, vision, decodificacion especulativa MTP y la tabla Engram (PLE) de 20,5B parametros en 8 bits transmitida desde disco.

El modelo base solo ajusto el 0,0290% de los parametros totales (capas de atencion y shared_expert) sobre el checkpoint Qwen4-35B-A3B-Uncensored, dejando congelados los 256 expertos enrutados del MoE, la torre de vision, la cabeza MTP y la tabla PLE. Esta cuantizacion aprovecha esa estructura: protege al 5,0 bpw todos los pesos afinados, calibra cada experto enrutado con Hessianos ponderados por afinidad y mantiene el resto del decodificador en 3,41 bpw.

Es relevante porque demuestra un empaquetado de inferencia de un MoE con atencion hibrida (QSA + Gated DeltaNet), vision y MTP que cabe en VRAM de consumo con un rendimiento medido de 95-133 tok/s en una RX 7900 XTX. El checkpoint upstream corresponde a la release inicial del 5 de diciembre de 2026; el autor anuncio un reentrenamiento posterior para corregir sesgos de longitud en DPO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (QSA full attention + Gated DeltaNet linear attention), con torre de vision y cabeza MTP especulativa |
| Parametros totales | 8.558.622.336 (safetensors del repositorio cuantizado); el modelo base declara 35B-A3B con tabla PLE de 20,5B adicional |
| Parametros activos | 3B (A3B, segun nomenclatura del modelo base) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | EXL3 3,41 bpw global; expertos enrutados a 3,50/3,00 bpw, atencion y shared_expert a 5,00 bpw, vision y MTP a 6,00 bpw, MTP expertos a 4,00 bpw, embeddings a 8,00 bpw, tabla PLE a 8,00 bpw |
| Idiomas soportados | en, zh, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, requiere ExLlamaV3 v1.7.0+) |

## Arquitectura y entrenamiento

El modelo base es un MoE con 256 expertos enrutados y 40 capas de decodificador, combinando capas de atencion completa QSA con indexers y capas de atencion lineal Gated DeltaNet. Incluye una torre de vision de 27 bloques con merger, una cabeza MTP (multi-token prediction) para decodificacion especulativa y una tabla Engram/PLE de 20,5B parametros que actua como memoria n-gram. El finetuning del autor original ajusto solo atencion y shared_expert (0,0290% de los parametros) sobre OpenUncensored/Qwen4-35B-A3B-Uncensored, probablemente con DPO, segun la nota sobre sesgo de longitud en DPO.

La cuantizacion EXL3 usa codebook `mul1` con ExLlamaV3 v1.7.0. Aplica calibracion Hessiana ponderada por afinidad por experto (`--moe_affinity_eps 0.01`) sobre 262.144 de 501.280 tokens por capa, usando la traza de autocalibracion de Qwen4. Los pesos afinados se protegen al 5,0 bpw. La tabla PLE en 8 bits (19,37 GiB) se transmite desde NVMe sin ocupar VRAM. El SQNR por capa medido en una A100-40GB oscila entre 40,1 dB y 58,0 dB, con errores proxy de shared_expert del orden de 1e-5 a 5e-5.

## Capacidades

- Generacion de texto conversacional orientada a acompanamiento emocional y roleplay.
- Entrada image-text-to-text: procesa imagenes mediante la torre de vision (soporta imagenes de hasta 4480x1440 en las pruebas del autor).
- Razonamiento multi-turno con contexto largo de 131.072 tokens.
- Decodificacion especulativa MTP integrada (hasta 4 tokens, `max_history=3`).
- Capacidades multilingues limitadas a ingles, chino y japones.
- Soporte de cuantizacion con offloading opcional de embeddings (`--embed_disk`) y de vision (`vision_offload`).
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.
- No se documenta modo thinking explicito ni etiquetas think en la model card.

## Casos de uso

- Acompanamiento emocional conversacional: el modelo esta afinado especificamente para este dominio y mantiene coherencia en dialogos multi-turno gracias a los 131.072 tokens de contexto, adecuado para aplicaciones de bienestar o chat de soporte emocional.
- Roleplay y narrativa interactiva: el ajuste sobre Qwen4-35B-A3B-Uncensored y el finetuning de atencion permiten respuestas de personaje largas; util en plataformas de ficcion interactiva.
- Analisis de imagenes con conversacion: al ser image-text-to-text, puede describir o comentar imagenes enviadas por el usuario dentro de una conversacion, util en apps de diario visual o asistencia multimodal.
- Despliegue en estacion de trabajo con GPU de 24 GB: el empaquetado EXL3 permite servir el modelo en una sola GPU de consumo con 131k de contexto, vision y MTP activos, lo que facilita prototipos locales sin infraestructura de datacenter.
- Servicio de chat de baja latencia: con 95-133 tok/s medidos en RX 7900 XTX, es viable para atencion conversacional en tiempo real con un solo usuario concurrente o pocos.
- Archivado y reproduccion de un checkpoint concreto: al fijar la release del 5 de diciembre de 2026, sirve para reproducir experimentos o evaluaciones sobre esa version exacta antes de que el autor publique el reentrenamiento.
- Investigacion sobre cuantizacion MoE: el recetario (afinidad por experto, proteccion de pesos afinados, PLE en disco) es un caso de estudio para quienes cuantizan modelos con expertos y tablas de embeddings grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos medidos son de rendimiento de inferencia en una RX 7900 XTX (ROCm 7.2.4) con ExLlamaV3 v1.7.0, contexto 131.072, cache KV Q4, MTP 4 bits, `vision_offload` y `--embed_disk`:

| Metrica | Valor medido |
|---|---|
| Tiempo de carga del modelo | 8,6 s |
| VRAM en reposo (131k + MTP + vision) | 19,78 / 23,98 GiB (4,21 GiB libres) |
| VRAM pico (imagen 4480x1440 + prompt 70k) | 21,25 / 23,98 GiB (2,74 GiB libres) |
| RAM del sistema (RSS) | 3,16-3,74 GiB |
| Decodificacion de prosa (MTP on) | 95,0 tok/s |
| Decodificacion de codigo (MTP on) | 132,9 tok/s |
| Tamano de shards en GPU | 15,96 GiB (15,45 GiB con `--embed_disk`) |
| Tabla PLE en disco | 19,37 GiB (0 GiB VRAM) |

## Requisitos de hardware

- VRAM estimada: aproximadamente 19,78 GiB en reposo con 131k de contexto, MTP y vision; pico de 21,25 GiB con imagen grande y prompt de 70k. Objetivo declarado: una GPU de 24 GB con margen para el compositor de escritorio.
- GPU recomendadas: RX 7900 XTX (medida por el autor, ROCm 7.2.4), NVIDIA A100-40GB (usada para calibracion), RTX 4090/3090 de 24 GB, y en general cualquier GPU de 24 GB o mas con soporte ExLlamaV3 v1.7.0+ (CUDA o ROCm/HIP).
- Cabe en GPU de consumo de 24 GB (RTX 4090, RTX 3090, RX 7900 XTX) siempre que se reserve el margen indicado y se use `--embed_disk` para los embeddings.
- Almacenamiento: NVMe SSD obligatorio para transmitir la tabla PLE de 19,37 GiB; no cabe en VRAM junto al resto.
- Opciones de despliegue: ExLlamaV3 v1.7.0+ directamente o TabbyAPI respaldado por ExLlamaV3 v1.7.0+. No es compatible con llama.cpp, Ollama ni vLLM en el formato EXL3.
- Latencia y throughput: 95,0 tok/s en prosa y 132,9 tok/s en codigo con MTP activo en RX 7900 XTX; carga en 8,6 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ScarletKc-3.0-Flash-EXL3-3.41bpw-hq (este) | 8,56B en safetensors cuantizados; base 35B-A3B | 131.072 | Apache 2.0 | Hugging Face, requiere ExLlamaV3 | Cuantizacion de un solo checkpoint, orientada a 24 GB |
| ScarletKc/ScarletKc-3.0-Flash (base) | 35B-A3B declarado | no disponible | Apache 2.0 | Hugging Face | Pesos BF16 originales; sin cuantizar |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B-A3B declarado | no disponible | no disponible | Hugging Face | Modelo sobre el que se afino el base |
| turboderp/Qwen4-35B-A3B-exl3 | 35B-A3B declarado | no disponible | no disponible | Hugging Face | Cuantizacion EXL3 de referencia; origen de la tabla PLE en 8 bits |

## Limitaciones y advertencias

- El checkpoint upstream es la release inicial del 5 de diciembre de 2026; el autor original anuncio el 6 de diciembre un reentrenamiento para corregir sesgo de longitud en DPO (respuestas largas/RP mas cortas), sobreajuste de identidad y exceso de particulas coloquiales en chino. Esta cuantizacion no incluye esas correcciones.
- Modelo orientado a acompanamiento emocional y contenido sin censura; puede generar respuestas inapropiadas o no alineadas con politicas de producto si no se filtran.
- Riesgo de alucinacion inherente a modelos generativos; no se han publicado evaluaciones de fidelidad en la informacion disponible.
- Cobertura linguistica limitada a ingles, chino y japones; no se documenta soporte de castellano.
- Requiere ExLlamaV3 v1.7.0+ y NVMe para la tabla PLE; no funciona en llama.cpp, Ollama ni vLLM, lo que restringe el ecosistema de despliegue.
- La VRAM en reposo (19,78 GiB) deja solo 4,21 GiB libres en una GPU de 24 GB; prompts o imagenes grandes pueden agotar la memoria (pico medido de 21,25 GiB).
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el checkpoint upstream pueden tener condiciones adicionales no detalladas en la informacion disponible; conviene verificar antes de produccion.
- Solo 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria independiente del recetario de cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lazm0/ScarletKc-3.0-Flash-EXL3-3.41bpw-hq
- Modelo base: https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash
- Commit de pesos BF16 inicial: https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash/commit/05fe86441813
- Snapshot del repositorio base: https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash/commit/4ecb61b56eab
- Anuncio de reentrenamiento: https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash/commit/7c9eeb30ff0b
- Modelo origen del finetuning: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Cuantizacion EXL3 de referencia (tabla PLE): https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI/
