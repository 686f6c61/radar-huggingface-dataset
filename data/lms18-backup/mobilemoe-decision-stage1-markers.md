# lms18-backup/mobilemoe-decision-stage1-markers

## Resumen

`lms18-backup/mobilemoe-decision-stage1-markers` es un checkpoint de la primera etapa ("Marker Alignment") de un proceso de ajuste tipo `jina-decision-v1` sobre el modelo base `facebook/MobileMoE-M-SFT`. El autor, `lms18-backup`, lo publica en Hugging Face como un modelo de decisión (*decision-model*) orientado a tareas de clasificación y puntuación sobre preguntas estructuradas. El repositorio se creó el 17 de diciembre de 2026 y su tamaño declarado es de 0,0 GB, lo que indica que el checkpoint no incluye pesos completos del backbone, sino únicamente los parámetros alineados.

Técnicamente, el backbone `facebook/MobileMoE-M-SFT` se mantiene congelado (dimensión `d=1024`) y solo se entrenan dos componentes: una tabla de marcadores de `267 × 1,024` y una cabeza de marcadores sin sesgo de `267 × 1,024`, con un total de 546.816 parámetros ajustados. El entrenamiento se detuvo en el paso 933 con una pérdida de validación de 0,9335 y una precisión de validación del 60,87 %. Es relevante ahora porque documenta un enfoque de alineación ligera y de bajo coste computacional para convertir un modelo MoE móvil en un clasificador de decisiones, aunque el propio checkpoint aún no tiene descargas ni validación externa publicada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone `facebook/MobileMoE-M-SFT` congelado (`d=1024`) con tabla de marcadores y cabeza de marcadores añadidas |
| Parametros totales | No disponible (el checkpoint reporta 546.816 parámetros alineados: 267 × 1.024 + 267 × 1.024) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | No disponible (tamaño del repositorio: 0,0 GB) |

## Arquitectura y entrenamiento

El modelo parte de `facebook/MobileMoE-M-SFT`, un backbone de tipo MoE con dimensión de modelo de 1024, que se mantiene congelado durante el proceso. Sobre esa representación se añaden dos matrices de marcadores de dimensión 267 × 1.024: una tabla de marcadores y una cabeza sin sesgo. El conjunto completo de parámetros entrenados asciende a 546.816, lo que supone un ajuste muy ligero respecto al backbone. El esquema sigue la metodología `jina-decision-v1`, definida en las etiquetas del repositorio como `stage1-marker-alignment`.

El entrenamiento utilizó el dataset `lms18-backup/mobilemoe-decision-v1-data` y finalizó en el paso 933, con una pérdida de validación de 0,9335 y una precisión de validación del 60,87 %. El desglose por tipo de pregunta muestra un rendimiento desigual: las preguntas `noul` alcanzan un 68,42 % de precisión (1.558 ejemplos), las de tipo `choice` un 58,38 % (1.175 ejemplos) y las de tipo `score` un 45,70 % (582 ejemplos). No se documentan en la información disponible el número de tokens de entrenamiento, la composición completa del dataset ni el uso de RLHF o DPO.

## Capacidades

- Clasificación y decisión sobre preguntas estructuradas de tres tipos: `choice`, `noul` y `score`.
- Alineación mediante marcadores sobre las representaciones del backbone `MobileMoE-M-SFT`.
- Aprendizaje de bajo coste: solo se ajustan 546.816 parámetros, lo que permite adaptar el backbone sin reentrenarlo.
- Decisión con puntuación (`score`), aunque con el rendimiento más bajo de los tres tipos evaluados (45,70 %).
- No se documentan capacidades de generación de texto libre, código, matemáticas, visión, tool calling, uso de agentes ni modo de razonamiento.

## Casos de uso

- Clasificación de consultas en un sistema de enrutamiento: el modelo puede asignar una pregunta a una de varias categorías (`choice`) antes de derivarla a un módulo posterior, gracias a la cabeza de marcadores entrenada para decisiones discretas.
- Detección de preguntas no respondibles: el tipo `noul` obtiene la mayor precisión (68,42 %), lo que lo hace adecuado como filtro previo para descartar consultas fuera de dominio en un pipeline de atención al cliente.
- Puntuación de calidad o relevancia: el tipo `score` permite emitir una valoración numérica, útil para ordenar candidatos en un sistema de recuperación o revisión interna, siempre que se acepte su precisión del 45,70 %.
- Adaptación barata a dominios concretos: al solo entrenar 546.816 parámetros con el backbone congelado, puede reajustarse con el dataset propio de un equipo sin GPU de gran memoria.
- Investigación sobre alineación de marcadores: sirve como referencia reproducible del esquema `jina-decision-v1` etapa 1 (paso 933, val loss 0,9335) para comparar metodologías de alineación ligera.
- Despliegue en entornos con recursos limitados: al heredar un backbone de la familia MobileMoE, el modelo apunta a escenarios móviles o de borde, aunque no se publican requisitos de memoria concretos.

## Benchmarks y rendimiento

Datos de validación reportados por el autor en la model card:

| Tipo de pregunta | Val Loss | Val Accuracy | Ejemplos |
|---|---:|---:|---:|
| `choice` | 1,2905 | 58,38 % | 1.175 |
| `noul` | 0,5424 | 68,42 % | 1.558 |
| `score` | 1,2599 | 45,70 % | 582 |
| Global | 0,9335 | 60,87 % | No disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; la model card solo declara 546.816 parámetros alineados y un repositorio de 0,0 GB, sin pesos completos del backbone.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `lms18-backup/mobilemoe-decision-stage1-markers` | 546.816 alineados (backbone no incluido en el repo) | No disponible | 60,87 % de precisión global en validación | No disponible | Hugging Face, 0 descargas |
| `facebook/MobileMoE-M-SFT` (modelo base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Otros checkpoints de decisión `jina-decision-v1` | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Precisión de validación moderada (60,87 % global) y especialmente baja en el tipo `score` (45,70 %), insuficiente para decisiones críticas sin revisión humana.
- No se publica licencia, por lo que el uso comercial queda sin aclarar y debe consultarse con el autor antes de cualquier despliegue.
- El repositorio no contiene aparentemente los pesos completos del backbone (tamaño 0,0 GB), de modo que la carga directa y la reproducibilidad no están garantizadas.
- No se documentan idiomas soportados; se desconoce el comportamiento multilingüe.
- No se documenta la longitud de contexto del backbone, lo que impide planificar entradas largas.
- Riesgo de alucinación no evaluado y sesgos no analizados en la información disponible.
- Checkpoint en etapa 1 (`stage1-marker-alignment`), por lo que se trata de un artefacto intermedio y no de un modelo final validado.
- Sin descargas ni validación externa publicada (0 descargas, 0 likes) en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/lms18-backup/mobilemoe-decision-stage1-markers
- Modelo base: https://huggingface.co/facebook/MobileMoE-M-SFT
- Dataset: https://huggingface.co/datasets/lms18-backup/mobilemoe-decision-v1-data
