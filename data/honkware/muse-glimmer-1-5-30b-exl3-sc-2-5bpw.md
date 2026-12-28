# Honkware/Muse-Glimmer-1.5-30B-exl3-SC-2.5bpw

## Resumen

Muse-Glimmer-1.5-30B-exl3-SC-2.5bpw es una cuantización EXL3-SC (ExLlamaV3, self-calibrated) del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicada por Honkware el 20 de diciembre de 2026. El pipeline declarado es `image-text-to-text`, por lo que el modelo base está orientado a tareas de visión-lenguaje además de generación de texto conversacional.

La cuantización se realiza a 2,5 bits por peso (configuración H5), con un tamaño de repositorio de 13,1 GB (8,3 GiB de VRAM según la model card), lo que permite ejecutar el modelo base en GPU de consumo con VRAM media-alta. El calibrado es self-calibrated: se generan trazas con el propio modelo y se usa una asignación de bits sensible a la sensibilidad de cada capa mediante la herramienta pack-llama.

Es relevante ahora porque las cuantizaciones a 2,5 bpw permiten llevar un modelo de 30B multimodal (6.519.236.992 parámetros según los metadatos del Hub) a un único acelerador consumer, con una degradación de perplejidad del 7,90 % frente a BF16 en `wiki2` y del 8,73 % en `self-gen`, y con soporte de decodificación especulativa mediante drafters DFlash-2.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base es multimodal image-text-to-text; la ficha de la cuantización no detalla la arquitectura interna) |
| Parámetros totales | 6.519.236.992 (metadatos del Hub; el nombre comercial indica 30B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | EXL3-SC a 2,5 bpw (H5); la colección del autor ofrece variantes SC de 2,0 a 6,0 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors cuantizados en formato EXL3 (exllamav3) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base ni sus datos de entrenamiento. Los metadatos indican que el modelo original es `meta-models/Muse-Glimmer-1.5-30B`, con pipeline `image-text-to-text`, lo que confirma capacidad de entrada imagen junto con texto y salida textual.

Sobre el proceso de cuantización sí hay información: la cuantización es EXL3-SC (self-calibrated) con ExLlamaV3 y pack-llama, a 2,5 bits por peso con configuración H5. El calibrado usa salidas generadas por el propio modelo (self-gen) en lugar de un corpus genérico, con asignación de bits sensible a la sensibilidad de cada tensor. La evaluación se realizó con la herramienta `qbench` de ExLlamaV3 frente a una referencia BF16, con una PPL de referencia de 6,56 en `wiki2` (32x2048, sin plantilla) y de 1,55 en `self-gen` (traza multidominio). El paquete incluye además soporte para decodificación especulativa mediante drafters DFlash-2 (`draft_model` en ExLlamaV3 >= 1.7.6 o TabbyAPI), con tasas de aceptación (tau) de 4,13 en modo greedy para el drafter de 2,8 bpw, equivalente al 100,3 % del BF16.

## Capacidades

- Procesamiento multimodal de tipo image-text-to-text: entrada de imagen y texto con salida de texto (según el pipeline declarado).
- Generación de texto conversacional y en formato multi-turno, según la etiqueta `conversational`.
- Soporte de decodificación especulativa mediante drafters DFlash-2 del mismo autor, con integración en ExLlamaV3 >= 1.7.6 y TabbyAPI.
- Ejecución optimizada en ExLlamaV3 mediante pesos EXL3 a 2,5 bpw.
- Capacidades de tool calling, agentes, razonamiento matemático o modo thinking: no disponibles en la información proporcionada.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Despliegue de un modelo multimodal de 30B en una única GPU consumer: la cuantización ocupa 13,1 GB (8,3 GiB de VRAM en la model card), lo que permite servir tareas de imagen-texto en tarjetas de 12 a 16 GB de VRAM con configuración ajustada.
- Atención visual automatizada en entornos con presupuesto de VRAM limitado: el modelo acepta imagen y texto y puede integrarse en flujos de descripción, clasificación o resumen de imágenes cuando no se dispone de GPU profesional.
- Generación aumentada por recuperación (RAG) multimodal sobre documentación escaneada: el pipeline image-text-to-text permite alimentar páginas de documentos como imagen y generar respuestas textuales en un servidor local.
- Asistentes conversacionales de texto con contexto de imagen en aplicaciones de escritorio: la licencia Apache 2.0 permite redistribuir el modelo en productos comerciales, y la etiqueta `conversational` indica soporte de conversación multi-turno.
- Aceleración mediante decodificación especulativa: combinado con un drafter DFlash-2 de 1,3 a 1,6 GB, se obtiene una tasa de aceptación tau de 4,11 a 4,13 en greedy (aproximadamente el 100 % del rendimiento BF16), reduciendo la latencia de generación sin pérdida de calidad medible.
- Evaluación comparativa de cuantizaciones para un modelo multimodal concreto: la colección del autor ofrece variantes SC de 2,0 a 6,0 bpw con métricas KL y PPL publicadas, lo que permite seleccionar el punto de equilibrio entre huella de memoria y calidad.
- Prototipado de investigación en visión-lenguaje en una estación de trabajo con una GPU de gama media-alta, evitando la necesidad de clústeres para inferencias exploratorias.

## Benchmarks y rendimiento

La model card publica métricas de cuantización frente a la referencia BF16 (PPL `wiki2` 6,56 y PPL `self-gen` 1,55), no resultados de benchmarks estándar como MMLU o HumanEval.

| Build | Huella | VRAM | KL wiki2 | PPL wiki2 (Δ) | KL self-gen | PPL self-gen (Δ) |
|---|---|---|---|---|---|---|
| SC 2,0 bpw (H4) | 11,4 GB | 6,7 GiB | 0,2161 | 7,78 (+18,47 %) | 0,1855 | 1,86 (+20,00 %) |
| SC 2,5 bpw (H5) | 13,1 GB | 8,3 GiB | 0,1019 | 7,08 (+7,90 %) | 0,0874 | 1,68 (+8,73 %) |
| SC 3,0 bpw (H5) | 14,6 GB | 9,7 GiB | 0,0518 | 6,81 (+3,74 %) | 0,0442 | 1,61 (+4,34 %) |
| SC 3,5 bpw (H6) | 16,2 GB | 11,2 GiB | 0,0263 | 6,68 (+1,82 %) | 0,0230 | 1,58 (+2,15 %) |
| SC 4,0 bpw (H6) | 17,8 GB | 12,7 GiB | 0,0151 | 6,63 (+0,97 %) | 0,0127 | 1,56 (+1,12 %) |
| SC 5,0 bpw (H6) | 20,9 GB | 15,6 GiB | 0,0049 | 6,59 (+0,40 %) | 0,0045 | 1,55 (+0,44 %) |
| SC 6,0 bpw (H6) | 24,1 GB | 18,5 GiB | 0,0013 | 6,58 (+0,20 %) | 0,0013 | 1,55 (+0,10 %) |

Rendimiento de decodificación especulativa con drafters DFlash-2:

| Drafter | Tamaño | tau greedy (% BF16) | tau t=0,6 (% BF16) |
|---|---|---|---|
| 2,8 bpw | 1,3 GB | 4,13 (100,3 %) | 3,74 (97,9 %) |
| 3,0 bpw | 1,3 GB | 4,12 (100,1 %) | 3,79 (99,2 %) |
| 4,0 bpw | 1,6 GB | 4,11 (99,9 %) | no disponible |

## Requisitos de hardware

- VRAM estimada: 8,3 GiB según la model card para la inferencia de esta cuantización de 2,5 bpw; el repositorio ocupa 13,1 GB en disco.
- GPU recomendadas: cualquier GPU con al menos 10-12 GB de VRAM para dejar margen a la caché KV y al contexto; la model card no especifica modelos concretos.
- Compatibilidad con GPU consumer: sí, cabe en tarjetas consumer de gama media-alta y alta (la model card indica 8,3 GiB de VRAM, por lo que tarjetas con 12 GB o más son las más adecuadas; en tarjetas de 8 GB el margen sería muy ajustado).
- Opciones de despliegue: ExLlamaV3 (librería declarada, `exllamav3`) y TabbyAPI, con soporte de `draft_model` para decodificación especulativa a partir de ExLlamaV3 1.7.6.
- Latencia y throughput: no disponibles. La model card solo publica la tasa de aceptación (tau) de los drafters DFlash-2, no tokens por segundo ni latencias medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / bpw | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Honkware/Muse-Glimmer-1.5-30B-exl3-SC-2.5bpw | 6.519.236.992 (según metadatos) | no disponible | EXL3-SC, 2,5 bpw | Apache 2.0 | Hugging Face (94 descargas, 0 likes) |
| Honkware/Muse-Glimmer-1.5-30B-exl3-SC-3.0bpw | no disponible (mismo base) | no disponible | EXL3-SC, 3,0 bpw | Apache 2.0 | Hugging Face |
| Honkware/Muse-Glimmer-1.5-30B-exl3-SC-4.0bpw | no disponible (mismo base) | no disponible | EXL3-SC, 4,0 bpw | Apache 2.0 | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B | no disponible | no disponible | BF16 (modelo base) | no disponible | Hugging Face |

Nota: la información disponible no incluye datos de rendimiento de modelos de terceros comparables, por lo que la comparativa se limita a variantes del mismo modelo y su base.

## Limitaciones y advertencias

- La degradación de calidad a 2,5 bpw es apreciable: el incremento de perplejidad es del 7,90 % en `wiki2` y del 8,73 % en `self-gen`, con KL de 0,1019 y 0,0874 respectivamente. Para tareas sensibles a la calidad conviene valorar las variantes de 3,0 bpw o superiores.
- La model card no documenta sesgos, riesgos de alucinación, limitaciones idiomáticas ni de contexto del modelo base; no hay información sobre estos puntos.
- La etiqueta `inference: false` en la model card indica que el repositorio no incluye una configuración de inferencia lista para usar; requiere ExLlamaV3 y la definición manual de parámetros.
- Al tratarse de una cuantización a baja precisión, el comportamiento en tareas de visión (detección fina, OCR, detalles de imagen) puede diferir más que en texto; no hay métricas de visión publicadas.
- La licencia Apache 2.0 del repositorio aplica a la cuantización; no se especifica en la información disponible la licencia del modelo base `meta-models/Muse-Glimmer-1.5-30B`, por lo que deben verificarse los términos del modelo original antes de uso comercial.
- El número de parámetros indicado en el nombre comercial (30B) no coincide con los 6.519.236.992 parámetros de los metadatos del Hub; la discrepancia no está explicada en la información disponible.
- El decodificador especulativo requiere un drafter DFlash-2 adicional de 1,3 a 1,6 GB y ExLlamaV3 >= 1.7.6; no es compatible con versiones anteriores.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-2.5bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Herramienta pack-llama: https://github.com/Honkware/pack-llama
- Colección EXL3-SC: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-sc-6b273f9fa3e4fc79afbf9046
- Colección EXL3 estándar: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-6b25bb4c2d51fcef685abb9c
- Variantes SC: 2,0 bpw (https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-2.0bpw), 3,0 bpw (https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-3.0bpw), 3,5 bpw (https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-3.5bpw), 4,0 bpw (https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-4.0bpw), 5,0 bpw (https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-5.0bpw), 6,0 bpw (https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-6.0bpw)
- Drafters DFlash-2: 2,8 bpw (https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-2.8bpw), 3,0 bpw (https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw), 4,0 bpw (https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw)
- TabbyAPI: no se proporciona enlace en la información disponible
