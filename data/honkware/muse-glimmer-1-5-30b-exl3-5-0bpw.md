# Honkware/Muse-Glimmer-1.5-30B-exl3-5.0bpw

## Resumen

Muse-Glimmer-1.5-30B-exl3-5.0bpw es una cuantización EXL3 de 5,0 bits por peso del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicada por Honkware el 18 de diciembre de 2026. Empaqueta en un único repositorio de 20,9 GB los pesos cuantizados para ExLlamaV3, construidos con la herramienta pack-llama mediante asignación de bits sensible a la sensibilidad y un pulido posterior a la cuantización (H6, cinco bits por peso).

El interés práctico está en la relación entre huella de memoria y fidelidad: frente a la referencia en BF16 (PPL de 6,56 en el conjunto `wiki2` sin plantilla) el build de 5,0 bpw obtiene PPL de 6,58, un incremento del 0,22 %, y una divergencia KL de 0,0043. En el test `self-gen` multi-dominio la PPL pasa de 1,55 a 1,56 (+0,73 %). Con 15,6 GiB de VRAM estimada, el modelo cabe en tarjetas de 24 GB y permite ejecutar un modelo multimodal de más de 10.446 millones de parámetros de pesos en un entorno local.

La ficha se redacta a partir de los metadatos del Hub y de la model card del cuantizador; la información sobre arquitectura interna, contexto o datos de entrenamiento del modelo base no está disponible en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (no se detalla el diseño interno; no disponible) |
| Parametros totales | 10.446.330.240 en los pesos del repositorio (modelo base publicado como 30B; relación exacta no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 5,0 bpw (build H6); el mismo repositorio enlaza variantes a 2,5, 3,0, 3,25, 3,5, 4,0, 4,5 y 6,0 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors empaquetados en EXL3 (librería exllamav3) |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura del modelo base; únicamente indica que es un modelo multimodal con pipeline `image-text-to-text` orientado a vision y conversación, y que los pesos han sido cuantizados a EXL3 (ExLlamaV3) a 5,0 bits por peso con el ratio H6. El método empleado por Honkware combina asignación de bits basada en sensibilidad y un ajuste posterior a la cuantización con la herramienta pack-llama. No hay datos de tokens de entrenamiento, composición del dataset ni si el modelo base usó RLHF o DPO, porque el modelo base no está documentado en la información proporcionada.

Como cuantización, el aspecto técnico relevante es la fidelidad medida con `qbench` de ExLlamaV3: en `wiki2` (32 secuencias de 2048 tokens sin plantilla) la referencia BF16 arroja PPL 6,56 y este build 6,58 (+0,22 %), con KL 0,0043; en `self-gen` la referencia es 1,55 y este build 1,56 (+0,73 %), con KL 0,0071. Frente al build de 6,0 bpw (KL 0,0011 y +0,09 % en `wiki2`), la pérdida es marginal. La model card también anuncia emparejamiento con drafters DFlash-2 para decodificación especulativa dentro de ExLlamaV3 ≥ 1.7.6 o TabbyAPI.

## Capacidades

- Generación de texto conversacional multi-turno, con pipeline declarado `image-text-to-text` y etiqueta de visión.
- Comprensión de imagen y texto combinados (entrada image-text-to-text).
- No hay información sobre tool calling, agentes, matemáticas o capacidades específicas de razonamiento en la información disponible.
- No hay información sobre decodificación de audio o salida de imagen.
- Compatible con decodificación especulativa mediante los drafters DFlash-2 de Honkware (el repo apunta a un drafter de 1,3 GB a 2,8 bpw).
- Idiomas: no disponible.

## Casos de uso

- Descripción y análisis de imágenes en aplicaciones locales: el modelo acepta pares imagen-texto y ocupa 15,6 GiB en GPU, por lo que permite etiquetado o moderación visual sin salida a la nube en equipos con 24 GB de VRAM.
- Chat multimodal en escritorio con ExLlamaV3 o TabbyAPI: el build de 5,0 bpw conserva casi toda la calidad de referencia (ΔPPL +0,22 %) y se sirve mediante la API de ExLlamaV3, adecuada para un asistente conversacional local.
- Pipelines de OCR y extracción de información de documentos: convertir imágenes de facturas o formularios en texto estructurado dentro de un flujo de trabajo con el servidor ExLlamaV3.
- Generación asistida con decodificación especulativa: emparejar el modelo con un drafter DFlash-2 de 2,8 bpw (1,3 GB) para acelerar la producción de tokens en servidor según la tabla de aceptación publicada.
- Evaluación de cuantizaciones en investigación: el repositorio ofrece medidas KL y PPL de todas las variantes (2,5 a 6,0 bpw) contra referencia BF16, útil para estudiar el compromiso calidad-memoria en modelos multimodales cuantizados.
- Despliegue con presupuesto ajustado de memoria: comparar este build con la variante de 4,0 bpw (13,0 GiB) o 3,5 bpw (11,5 GiB) para ajustar el consumo de VRAM en tarjetas de 16 GB o de 24 GB compartidas con otros procesos.

## Benchmarks y rendimiento

Resultados de cuantización publicados por el autor (ExLlamaV3 `qbench` frente a BF16):

| Build | Huella | wiki2 KL | wiki2 PPL (Δ) | self-gen KL | self-gen PPL (Δ) |
|---|---|---|---|---|---|
| 2,5 bpw H6 | 13,1 GB / 8,3 GiB | 0,0655 | 6,89 (+4,98 %) | 0,1234 | 1,75 (+12,99 %) |
| 3,0 bpw H6 | 14,6 GB / 9,7 GiB | 0,0333 | 6,72 (+2,38 %) | 0,0633 | 1,64 (+5,95 %) |
| 3,25 bpw H6 | 15,4 GB / 10,5 GiB | 0,0297 | 6,71 (+2,17 %) | 0,0568 | 1,63 (+5,32 %) |
| 3,5 bpw H8 | 16,5 GB / 11,5 GiB | 0,0187 | 6,65 (+1,32 %) | 0,0334 | 1,59 (+2,97 %) |
| 4,0 bpw H8 | 18,1 GB / 13,0 GiB | 0,0102 | 6,61 (+0,69 %) | 0,0185 | 1,53 (-1,44 %) |
| 4,5 bpw H6 | 19,3 GB / 14,1 GiB | 0,0080 | 6,60 (+0,48 %) | 0,0153 | 1,57 (+1,55 %) |
| **5,0 bpw H6 (este)** | **20,9 GB / 15,6 GiB** | **0,0043** | **6,58 (+0,22 %)** | **0,0071** | **1,56 (+0,73 %)** |
| 6,0 bpw H6 | 24,1 GB / 18,5 GiB | 0,0011 | 6,57 (+0,09 %) | 0,0017 | 1,55 (+0,14 %) |

Referencia BF16: PPL 6,56 en `wiki2` (32×2048 tokens sin plantilla) y 1,55 en `self-gen`.

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K ni benchmarks de visión) en la información disponible.

## Requisitos de hardware

- VRAM estimada de inferencia: 15,6 GiB para los pesos (build H6 de 5,0 bpw); hay que añadir memoria para la caché KV, el contexto y el procesador de imágenes, por lo que el total puede superar los 16 GB con contextos largos.
- GPU recomendadas: tarjetas de 24 GB o más (RTX 4090, RTX 3090, L4, A100, H100). En tarjetas de 16 GB es probable que no quepa con contexto amplio y habría que bajar a 3,5-4,0 bpw (11,5-13,0 GiB).
- Cabe en GPU de consumo: sí, en modelos de 24 GB; en 16 GB solo con cuantizaciones inferiores o contextos reducidos.
- Opciones de despliegue: ExLlamaV3 (librería declarada) y TabbyAPI; la model card menciona compatibilidad con drafters DFlash-2 como `draft_model` en ExLlamaV3 ≥ 1.7.6 o TabbyAPI. No se indica soporte para llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: no disponible (la card solo publica la aceptación media de drafters especulativos, no tokens por segundo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Huella |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-exl3-5.0bpw (este) | 10.446.330.240 (pesos) | no disponible | EXL3, 5,0 bpw | Apache-2.0 | 20,9 GB / 15,6 GiB |
| Muse-Glimmer-1.5-30B-exl3-4.0bpw (Honkware) | 10.446.330.240 (pesos) | no disponible | EXL3, 4,0 bpw | Apache-2.0 | 18,1 GB / 13,0 GiB |
| Muse-Glimmer-1.5-30B-exl3-6.0bpw (Honkware) | 10.446.330.240 (pesos) | no disponible | EXL3, 6,0 bpw | Apache-2.0 | 24,1 GB / 18,5 GiB |
| Modelo original en BF16 (meta-models/Muse-Glimmer-1.5-30B) | no disponible | no disponible | BF16 | no disponible en esta ficha | no disponible |

No se dispone de datos de modelos comparables de terceros (mismo tamaño o misma tarea) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card del cuantizador no documenta sesgos del modelo base.
- Riesgo de alucinación: no evaluado en la información disponible.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache-2.0 para la cuantización, según los metadatos del Hub; conviene verificar la licencia del modelo base, cuyos metadatos no están en la información proporcionada.
- Advertencia de cuantización: se trata de un derivado cuantizado, no del modelo original; el cuantizador declara `inference: false` en la model card, y las variantes DFlash-2 requieren ExLlamaV3 ≥ 1.7.6 o TabbyAPI.
- El build no documenta todos los detalles de los parámetros: la ficha usa "30B" en el nombre pero el Hub reporta 10.446.330.240 parámetros de pesos; no hay explicación disponible de la discrepancia.
- No hay cobertura de todos los formatos de despliegue: solo EXL3/ExLlamaV3 y TabbyAPI están indicados; otros servidores (llama.cpp, vLLM, TGI) no están soportados según la información disponible.
- Baja tracción de la publicación: 298 descargas y 3 likes en el Hub, lo que implica poca validación comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-5.0bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Colección de variantes EXL3: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-6b25bb4c2d51fcef685abb9c
- Colección EXL3-SC (builds autocalibrados): https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-sc-6b273f9fa3e4fc79afbf9046
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- pack-llama: https://github.com/Honkware/pack-llama
- Drafter DFlash-2 2,8 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-2.8bpw
- Variantes individuales enlazadas en la model card: 2.5 bpw, 3.0 bpw, 3.25 bpw, 3.5 bpw, 4.0 bpw, 4.5 bpw y 6.0 bpw (mismo patrón de URL que el repositorio principal).
