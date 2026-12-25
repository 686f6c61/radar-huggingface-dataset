# Honkware/Muse-Glimmer-1.5-30B-exl3-SC-4.0bpw

## Resumen

Muse-Glimmer-1.5-30B-exl3-SC-4.0bpw es una cuantización de 4,0 bits por peso (4,0 bpw) del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicada por Honkware en formato EXL3-SC (self-calibrated) para el motor de inferencia ExLlamaV3. El modelo base es un modelo de imagen-texto-a-texto (pipeline `image-text-to-text`) con capacidades de visión, y esta versión cuantizada reduce el peso a 17,8 GB en disco (12,7 GiB de VRAM), lo que permite ejecutarlo en GPUs de consumo de gama alta.

La cuantización emplea calibración sobre las propias salidas del modelo (self-generated trace) con asignación de bits sensible a la sensibilidad de cada capa, mediante la herramienta pack-llama. Según la model card, la pérdida de calidad frente a la referencia BF16 es reducida: KL de 0,0151 y un incremento de perplejidad del 0,97 % en el conjunto general (wiki2), y KL de 0,0127 con +1,12 % de perplejidad en el dominio propio del modelo.

Es relevante porque demuestra que un modelo de 30B con visión puede desplegarse en una sola GPU consumer con 12,7 GiB de VRAM manteniendo una degradación inferior al 1 % en perplejidad, algo útil para entornos de desarrollo, prototipado y despliegues locales sin infraestructura de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (imagen-texto-a-texto); detalles internos no disponibles |
| Parametros totales | 8.875.407.744 (según metadatos del Hub; el nombre comercial indica 30B, discrepancia no aclarada en la información disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3-SC a 4,0 bpw (H6); la colección del autor incluye variantes de 2,0, 2,5, 3,0, 3,5, 4,0, 5,0 y 6,0 bpw |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | EXL3 (safetensors), librería `exllamav3` |

## Arquitectura y entrenamiento

La información disponible corresponde únicamente a la cuantización, no al entrenamiento del modelo base. El modelo original es Muse-Glimmer-1.5-30B de meta-models, con pipeline `image-text-to-text`, lo que implica un transformer multimodal con codificador de imagen y decodificador de texto. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset, ni si se aplicó RLHF o DPO.

La innovación técnica destacable de esta ficha es el proceso de cuantización: EXL3-SC (self-calibrated) calibra los pesos cuantizados usando las propias salidas generadas por el modelo en lugar de un corpus genérico, con asignación de bits sensible a la sensibilidad de cada capa (sensitivity-aware bit allocation) mediante pack-llama. El resultado son métricas de degradación muy bajas: frente a la referencia BF16 (PPL 6,56 en wiki2 y 1,55 en self-gen), esta build de 4,0 bpw obtiene PPL 6,63 (+0,97 %) y 1,56 (+1,12 %), con KL de 0,0151 y 0,0127 respectivamente. La model card también documenta borradores especulativos DFlash-2 (1,3-1,6 GB) compatibles con ExLlamaV3 >= 1.7.5 y TabbyAPI, con factores de aceleración tau de 4,11-4,13 en modo greedy respecto a BF16.

## Capacidades

- Generación de texto conversacional multi-turno (tag `conversational`).
- Comprensión de imágenes y texto combinados (pipeline `image-text-to-text`, tag `vision`).
- Razonamiento y generación de código: no confirmado explícitamente en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados en los metadatos).
- Decodificación especulativa mediante borradores DFlash-2 del mismo autor (hasta 4,13 tokens por paso en greedy).

## Casos de uso

- Asistente visual local en estación de trabajo: el modelo procesa imágenes y texto en una GPU consumer con 12,7 GiB de VRAM, adecuado para prototipos de descripción de imágenes, extracción de información de capturas o documentos escaneados sin depender de la nube.
- Chat conversacional con contexto visual: integrado en ExLlamaV3 o TabbyAPI, permite mantener conversaciones multi-turno donde el usuario adjunta imágenes, útil para soporte técnico con capturas de pantalla.
- Evaluación de cuantizaciones en pipelines de investigación: la ficha incluye métricas KL y PPL por nivel de bpw (2,0 a 6,0), lo que permite elegir el punto de equilibrio calidad/VRAM para experimentos reproducibles.
- Despliegue en equipos con 16 GB de VRAM: la build de 4,0 bpw ocupa 12,7 GiB, dejando margen para el contexto KV en GPUs como RTX 4080/4090 o A4000, con la variante de 3,0 bpw (9,7 GiB) como alternativa para GPUs de 12 GB.
- Aceleración de inferencia con decodificación especulativa: combinado con los borradores DFlash-2 (1,3-1,6 GB), se obtiene un factor tau de ~4,1 en greedy, reduciendo la latencia en aplicaciones interactivas.
- Servidor de inferencia ligero con TabbyAPI: compatible con ExLlamaV3 >= 1.7.5, permite exponer una API compatible con OpenAI para aplicaciones internas de visión y texto.
- Prototipado de agentes multimodales: aunque el soporte de tool calling no está confirmado, el pipeline image-text-to-text y la licencia Apache-2.0 facilitan experimentar con flujos que combinan percepción visual y generación de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo reporta métricas de fidelidad de la cuantización frente a BF16:

| Build | Huella | KL (wiki2) | PPL wiki2 (Δ) | KL (self-gen) | PPL self-gen (Δ) |
|---|---|---|---|---|---|
| SC 2.0 bpw (H4) | 11,4 GB / 6,7 GiB VRAM | 0,2161 | 7,78 (+18,47 %) | 0,1855 | 1,86 (+20,00 %) |
| SC 2.5 bpw (H5) | 13,1 GB / 8,3 GiB VRAM | 0,1019 | 7,08 (+7,90 %) | 0,0874 | 1,68 (+8,73 %) |
| SC 3.0 bpw (H5) | 14,6 GB / 9,7 GiB VRAM | 0,0518 | 6,81 (+3,74 %) | 0,0442 | 1,61 (+4,34 %) |
| SC 3.5 bpw (H6) | 16,2 GB / 11,2 GiB VRAM | 0,0263 | 6,68 (+1,82 %) | 0,0230 | 1,58 (+2,15 %) |
| **SC 4.0 bpw (H6)** | **17,8 GB / 12,7 GiB VRAM** | **0,0151** | **6,63 (+0,97 %)** | **0,0127** | **1,56 (+1,12 %)** |
| SC 5.0 bpw (H6) | 20,9 GB / 15,6 GiB VRAM | 0,0049 | 6,59 (+0,40 %) | 0,0045 | 1,55 (+0,44 %) |
| SC 6.0 bpw (H6) | 24,1 GB / 18,5 GiB VRAM | 0,0013 | 6,58 (+0,20 %) | 0,0013 | 1,55 (+0,10 %) |

Referencia BF16: PPL wiki2 = 6,56; PPL self-gen = 1,55. Evaluado con `qbench` de ExLlamaV3 (wiki2: 32x2048, sin plantilla).

Rendimiento de decodificación especulativa con borradores DFlash-2:

| Borrador | Tamaño | Greedy tau (% BF16) | t=0,6 tau (% BF16) |
|---|---|---|---|
| 2.8 bpw | 1,3 GB | 4,13 (100,3 %) | 3,74 (97,9 %) |
| 3.0 bpw | 1,3 GB | 4,12 (100,1 %) | 3,79 (99,2 %) |
| 4.0 bpw | 1,6 GB | 4,11 (99,9 %) | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: 12,7 GiB para los pesos en EXL3 a 4,0 bpw; hay que añadir la memoria del contexto KV, no cuantificada en la información disponible.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB), A4000 (16 GB) y GPUs superiores como A100 o H100 (estas últimas sobredimensionadas para este tamaño).
- Cabe en GPU consumer: sí, en GPUs con 16 GB o más de VRAM; para GPUs de 12 GB conviene la variante de 3,0 bpw (9,7 GiB) o inferior.
- Opciones de despliegue: ExLlamaV3 (>= 1.7.5 para decodificación especulativa) y TabbyAPI; no es compatible con llama.cpp, Ollama ni TGI por el formato EXL3.
- Latencia y throughput: no disponibles de forma absoluta; se documenta una aceleración de ~4,1 tokens por paso con borradores DFlash-2 en modo greedy.

## Comparativa con modelos similares

No hay datos de benchmarks estándar del modelo base ni de alternativas en la información proporcionada, por lo que la comparación se limita a características de la cuantización:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-exl3-SC-4.0bpw | 8.875.407.744 (metadatos) | No disponible | EXL3-SC 4,0 bpw | Apache-2.0 | Hugging Face (94 descargas, 1 like) |
| Muse-Glimmer-1.5-30B-exl3-SC-3.0bpw | Mismo base | No disponible | EXL3-SC 3,0 bpw | Apache-2.0 | Colección Honkware |
| Muse-Glimmer-1.5-30B-exl3-SC-6.0bpw | Mismo base | No disponible | EXL3-SC 6,0 bpw | Apache-2.0 | Colección Honkware |
| Muse-Glimmer-1.5-30B (BF16) | Mismo base | No disponible | safetensors | Apache-2.0 | meta-models |

No se dispone de información sobre modelos de otros autores comparables en tamaño o tarea.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser una cuantización, hereda los del modelo base, que no se documentan aquí.
- Riesgo de alucinación: no evaluado en la información disponible; las métricas de PPL no miden factualidad.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están declarados en los metadatos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base meta-models/Muse-Glimmer-1.5-30B, que no se detalla en la información disponible.
- Discrepancia de parámetros: el nombre indica 30B pero los metadatos del Hub reportan 8.875.407.744 parámetros; conviene confirmar el tamaño real antes de planificar recursos.
- Compatibilidad restringida: el formato EXL3 solo funciona con ExLlamaV3 y TabbyAPI; no es portable a llama.cpp, Ollama, vLLM ni TGI.
- La cuantización a 4,0 bpw introduce una degradación medible (+0,97 % PPL en wiki2); para tareas sensibles a la precisión, considerar 5,0 o 6,0 bpw.
- Modelo con muy poca tracción (94 descargas, 1 like) y creado en diciembre de 2026; no hay validación comunitaria extensa.
- La model card marca `inference: false` en los metadatos, lo que puede indicar que el autor no ha verificado la inferencia en el Hub.

## Enlaces

- Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-4.0bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Colección EXL3-SC: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-sc-6b273f9fa3e4fc79afbf9046
- Colección EXL3 estándar: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-6b25bb4c2d51fcef685abb9c
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- pack-llama: https://github.com/Honkware/pack-llama
- Borrador DFlash-2 2.8 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-2.8bpw
- Borrador DFlash-2 3.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw
- Borrador DFlash-2 4.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw
