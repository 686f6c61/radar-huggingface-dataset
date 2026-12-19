# aktor-lab/Muse-Glimmer-1.5-30B-EXL3-5.0bpw

## Resumen

Muse-Glimmer-1.5-30B-EXL3-5.0bpw es una cuantización EXL3 de 5,0 bits por peso del modelo multimodal Muse-Glimmer-1.5-30B, publicada por aktor-lab y construida con ExLlamaV3 v1.7.4 sobre el checkpoint base de meta-models. El modelo original combina un decodificador de texto denso de 27,86B parámetros con un codificador de visión ViT-G/14 de 1,92B, lo que da un total de 29,78B parámetros y una pipeline image-text-to-text (entrada de imagen y texto, salida de texto).

La relevancia de esta ficha reside en que el checkpoint cuantizado reduce el peso en disco a 21,009 GB (19,566 GiB) repartidos en 6 shards safetensors, con un consumo de VRAM para el decodificador de texto de 15,63 GiB, lo que lo sitúa en el rango utilizable de GPUs de 24-32 GB. Según el autor, la cuantización mantiene una divergencia KL media de 0,013946 y un 96,80% de top-1 frente a la referencia BF16 (PPL 8,4005), con un delta de perplejidad de -0,149%.

El checkpoint está pensado para despliegue con ExLlamaV3 en GPUs Blackwell y en plataformas DGX Spark, e incluye una torre de visión cuantizada a 6,0 bpw calibrada con imágenes que ahorra 2,15 GiB en disco y 2,19 GiB de VRAM respecto a la torre BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida: 52 capas (39 SWA-2048 con RoPE y 13 Global NoPE), GQA 32Q/2KV; codificador de visión ViT-G/14 |
| Parametros totales | 29,78B (27,86B texto denso + 1,92B visión) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (las capas SWA usan ventana de 2048 tokens; el contexto máximo no se especifica) |
| Tipos de cuantizacion | EXL3 5,0 bpw en el decodificador de texto (416 lineales), EXL3 6,0 bpw en lm_head y en la torre de visión; embeddings y 209 RMSNorm de texto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ExLlamaV3 EXL3), 6 shards, 18 archivos, 20.979.112.500 bytes de tensores |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 capas con un patrón híbrido de atención: 39 capas con atención de ventana deslizante de 2048 tokens y RoPE, y 13 capas globales sin codificación posicional rotatoria (NoPE). La atención usa GQA con 32 cabezas de consulta y 2 de clave/valor, lo que reduce el coste de la caché KV. El componente de visión es un ViT-G/14 de 1,92B parámetros, y el conjunto se expone como pipeline image-text-to-text.

La cuantización se realizó con ExLlamaV3 v1.7.4 (commit 813d9d3f) usando los parámetros `-cb mul1 -hb 6 -vb 6 -eb 16`, calibrada sobre 250 secuencias de 2048 tokens. El decodificador de texto se cuantizó a 5,0 bpw, la cabeza de salida `lm_head` a 6,0 bpw, los embeddings se mantuvieron en BF16 y los 209 tensores RMSNorm de texto quedaron exactos en BF16. La torre de visión se cuantizó a 6,0 bpw con calibración de imágenes (`vision-exl3-6bpw.safetensors`, 1,43 GiB, 1.709 claves, 300 lineales cuantizadas y 509 tensores BF16). La evaluación se hizo sobre 116 filas retenidas y 130.956 posiciones en 8 dominios frente a la referencia BF16 con PPL 8,4005. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno (etiqueta `conversational` en la model card).
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text, torre ViT-G/14).
- Razonamiento y generación de código: no disponible como capacidad verificada en la información proporcionada.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el campo de idiomas no está informado).
- Modo de razonamiento explícito (thinking): no disponible.

## Casos de uso

- Asistente multimodal de atención al cliente: el modelo acepta imagen y texto y genera respuestas conversacionales, por lo que puede atender consultas donde el usuario adjunta una captura, un recibo o una foto de producto, manteniendo el hilo de la conversación.
- Extracción de información de documentos escaneados: al combinar ViT-G/14 con el decodificador de texto, puede transcribir y resumir facturas, formularios o tickets en un flujo por lotes ejecutado en una GPU de 24-32 GB.
- Descripción y etiquetado automático de imágenes para catálogos: el modelo puede generar descripciones textuales de imágenes de producto para poblar metadatos o alt-text en un CMS.
- Moderación de contenido visual con contexto textual: el modelo puede evaluar una imagen junto con el texto que la acompaña y emitir una valoración en lenguaje natural, aprovechando la ventana deslizante de 2048 tokens por capa para entradas moderadas.
- Despliegue en estación de trabajo local con DGX Spark o GPU Blackwell: el checkpoint de 5,0 bpw con 15,63 GiB de VRAM de decodificador está dimensionado para ejecutarse en equipos de 24-32 GB, lo que permite prototipar aplicaciones multimodales sin infraestructura cloud.
- Evaluación comparativa de cuantizaciones: al publicarse una escalera de 5 niveles (3,0 a 6,0 bpw) con métricas KL, top-1 y PPL sobre el mismo conjunto de evaluación, el checkpoint sirve para medir el impacto de la cuantización en tareas de visión y texto antes de fijar un nivel para producción.
- Integración en pipelines de generación aumentada por recuperación con imágenes: el modelo puede recibir una imagen recuperada junto con fragmentos de texto y redactar una respuesta fundamentada, siempre que el contexto total respete la ventana disponible.

## Benchmarks y rendimiento

Los datos publicados corresponden a métricas de fidelidad de cuantización frente a la referencia BF16 (PPL 8,4005) sobre 116 filas retenidas y 130.956 posiciones en 8 dominios, no a benchmarks de tareas estándar como MMLU o HumanEval.

| Rung | Disco (GB / GiB) | Shards | VRAM texto | KL media | KL mediana | Top-1 | PPL (vs BF16 8,4005) |
|---|---:|---:|---:|---:|---:|---:|---:|
| 6,0 bpw | 24,154 / 22,495 | 7 | 18,65 GiB | 0,004116 | 0,000180 | 98,54% | 8,4079 (+0,088%) |
| 5,0 bpw (este repo) | 21,009 / 19,566 | 6 | 15,63 GiB | 0,013946 | 0,000877 | 96,80% | 8,3880 (-0,149%) |
| 4,0 bpw | 17,863 / 16,636 | 5 | 12,85 GiB | 0,026504 | 0,002352 | 95,39% | 8,4055 (+0,061%) |
| 3,5 bpw | 16,290 / 15,172 | 5 | 11,27 GiB | 0,041277 | 0,004390 | 93,79% | 8,4763 (+0,902%) |
| 3,0 bpw | 14,718 / 13,707 | 5 | 9,83 GiB | 0,066234 | 0,008619 | 92,19% | 8,5865 (+2,215%) |
| BF16 referencia | 59,553 (tensores) | - | 50,24 GiB | 0,000000 | 0,000000 | 100,00% | 8,4005 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para el decodificador de texto a 5,0 bpw: 15,63 GiB. La torre de visión cuantizada a 6,0 bpw ocupa 1,51 GiB de VRAM (frente a 3,69 GiB en BF16), con un ahorro de 2,19 GiB.
- Peso en disco: 21,009 GB (19,566 GiB) en 6 shards safetensors; el repositorio completo ocupa 27,4 GB.
- GPU recomendadas: el autor etiqueta el checkpoint para GPUs Blackwell y DGX Spark; por el perfil de VRAM (24-32 GB) encaja en tarjetas de esa gama, aunque no se enumeran modelos concretos en la información disponible.
- Cabe en GPU de consumo: sí, en el rango de 24-32 GB de VRAM sumando decodificador y torre de visión; no se especifican modelos de consumo concretos.
- Opciones de despliegue: ExLlamaV3 (librería declarada en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-EXL3-5.0bpw (este) | 29,78B (27,86B texto + 1,92B visión) | no disponible (SWA 2048) | EXL3 safetensors, 21,009 GB | Apache 2.0 | 5,0 bpw, KL media 0,013946, top-1 96,80% |
| Muse-Glimmer-1.5-30B-EXL3-6.0bpw | 29,78B | no disponible | EXL3 safetensors, 24,154 GB | Apache 2.0 | 6,0 bpw, KL media 0,004116, top-1 98,54%, 18,65 GiB VRAM texto |
| Muse-Glimmer-1.5-30B-EXL3-4.0bpw | 29,78B | no disponible | EXL3 safetensors, 17,863 GB | Apache 2.0 | 4,0 bpw, KL media 0,026504, top-1 95,39%, 12,85 GiB VRAM texto |
| meta-models/Muse-Glimmer-1.5-30B (BF16) | 29,78B | no disponible | BF16, 59,553 GB de tensores | no disponible en la información | Referencia, 50,24 GiB VRAM texto |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta una evaluación específica; el checkpoint es una cuantización del modelo base y hereda sus limitaciones, sin que se hayan publicado métricas de tareas que permitan cuantificarlo.
- Limitaciones de contexto e idioma: el contexto máximo no está informado y el campo de idiomas no está disponible; las capas SWA tienen ventana de 2048 tokens, lo que condiciona el comportamiento en entradas largas.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial con atribución y aviso de cambios; el modelo base figura como `meta-models/Muse-Glimmer-1.5-30B` sin licencia detallada en la información disponible, por lo que conviene verificar la del base antes de producción.
- Requiere ExLlamaV3 para cargar el formato EXL3; no es un checkpoint utilizable directamente con otras librerías de inferencia sin conversión.
- El recuento de parámetros está marcado como no verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM.
- La cuantización introduce una pérdida medible: a 5,0 bpw el top-1 baja al 96,80% frente al 100% de BF16; para tareas sensibles a la precisión conviene evaluar el rung de 6,0 bpw.
- El checkpoint tiene 26 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/aktor-lab/Muse-Glimmer-1.5-30B-EXL3-5.0bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Colección Muse-Glimmer-1.5-30B EXL3: https://huggingface.co/collections/aktor-lab/muse-glimmer-15-30b-exl3-6b25c3b6fa481a4771dceb0d
- Repositorio Hyperflare (motor y recetas): https://github.com/aktor-lab/Muse-Glimmer-1.5-30B-Hyperflare
- Rung 6,0 bpw: https://huggingface.co/aktor-lab/Muse-Glimmer-1.5-30B-EXL3-6.0bpw
- Rung 4,0 bpw: https://huggingface.co/aktor-lab/Muse-Glimmer-1.5-30B-EXL3-4.0bpw
- Rung 3,5 bpw: https://huggingface.co/aktor-lab/Muse-Glimmer-1.5-30B-EXL3-3.5bpw
- Rung 3,0 bpw: https://huggingface.co/aktor-lab/Muse-Glimmer-1.5-30B-EXL3-3.0bpw
- Sitio del autor: https://aktorlab.com
- Manifiesto de integridad: https://huggingface.co/aktor-lab/Muse-Glimmer-1.5-30B-EXL3-5.0bpw/blob/main/SHA256SUMS.txt
