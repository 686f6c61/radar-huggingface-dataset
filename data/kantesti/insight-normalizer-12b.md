# kantesti/insight-normalizer-12b

## Resumen

Kantesti Insight Normalizer 12B es un modelo de clasificación de texto especializado en normalización de pruebas de laboratorio: convierte nombres de analíticas tal y como los imprimen los laboratorios ("HGB", "Açlık kan şekeri", "S-Kreatinin", "Anti-HBs") en códigos LOINC, con una confianza calibrada y una respuesta de "necesita revisión" cuando no está seguro. Lo desarrolla Kantesti como fine-tuning de `google/gemma-4-12B-it`, y el repositorio incluye el selector de 12B fusionado junto con el paquete Python `kantesti_normalizer`.

El sistema combina dos etapas: una búsqueda léxica y un modelo de embeddings recuperan 10 términos candidatos, y después este modelo de 12B elige una letra de la lista o la opción "ninguno de estos". Al elegir de una lista cerrada, el modelo no puede devolver un código que no exista en la tabla LOINC. Es relevante porque aborda un cuello de botella real en interoperabilidad sanitaria (HL7 v2 a FHIR R4) y porque publica una evaluación externa sobre 1.125 ítems reales de laboratorio hospitalario anotados por el equipo MIT-LCP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tuning de `google/gemma-4-12B-it`, familia `gemma4_unified`) |
| Parametros totales | 12B (según el nombre del modelo y el modelo base; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 51 idiomas: en, ar, az, bg, bn, ca, cs, da, de, el, es, et, fa, fi, fr, he, hi, hr, hu, hy, id, it, ja, ka, kk, ko, lt, lv, mk, ms, nb, nl, pl, pt, ro, ru, sk, sl, sq, sr, sv, sw, th, tl, tr, uk, ur, uz, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del modelo base `google/gemma-4-12B-it` con relación `finetune`. La tarea efectiva es de selección sobre lista cerrada: dado un nombre de prueba y hasta 10 candidatos LOINC recuperados por la etapa de búsqueda, el modelo emite una elección (una letra de la lista o "ninguno de estos"). El pipeline declarado en Hugging Face es `text-classification`, aunque los tags incluyen `image-text-to-text`, lo que sugiere que el modelo base tiene capacidades multimodales.

Los datos de entrenamiento publicados en la model card son: el modelo de embeddings recuperador se entrenó sobre 102.944 códigos distintos (al menos una línea de entrenamiento por código); el selector de 12B se entrenó sobre 59.972 ejemplos que cubren 27.702 códigos; y 2.000 códigos se mantuvieron fuera de todo el entrenamiento para la prueba de códigos no vistos. La tabla de búsqueda cubre 105.173 términos LOINC 2.83 activos y de prueba (64.776 de laboratorio y 40.397 clínicos y de encuesta). La model card no detalla si hubo RLHF, DPO u otras técnicas de alineación.

## Capacidades

- Normalización de nombres de pruebas de laboratorio a códigos LOINC mediante selección sobre lista cerrada de candidatos.
- Salida con confianza calibrada, indicador `needs_review` y siguientes mejores candidatos.
- Conversión de mensajes HL7 v2 ORU a FHIR R4 Bundle (`convert_hl7`), con códigos que necesitan revisión escritos como sugerencia y nunca como código definitivo de la prueba.
- Conservación del texto original y del código local en la salida FHIR.
- Capacidad multilingüe: 51 idiomas declarados, con evaluación específica en 1.500 grafías multilingües retenidas.
- Modo ligero (`light=True`) que omite el modelo de 12B y usa solo la etapa de búsqueda.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada (el tag `image-text-to-text` sugiere multimodalidad en el modelo base, pero no se detalla).

## Casos de uso

- Normalización de catálogos de laboratorio: integrar el modelo en un pipeline de ingesta para mapear los nombres locales de un laboratorio (en cualquiera de los 51 idiomas soportados) a códigos LOINC, usando la confianza calibrada para enrutar a revisión humana los casos dudosos.
- Interoperabilidad HL7 v2 a FHIR R4: usar `convert_hl7` para transformar mensajes ORU de laboratorio en Bundles FHIR R4, manteniendo el texto original y el código local y marcando como sugerencia los códigos con `needs_review`.
- Enriquecimiento de historiales clínicos: normalizar pruebas de laboratorio de registros como MIMIC-IV para investigación, aprovechando que el modelo fue evaluado sobre ítems reales de ese conjunto anotados por MIT-LCP.
- Sistemas de alerta clínica: alimentar reglas de decisión con códigos LOINC consistentes, usando el umbral de confianza (0,87) para no disparar alertas sobre códigos no verificados.
- Auditoría de calidad de datos: detectar pruebas mal codificadas o no codificadas en bases de datos hospitalarias, con la opción de modo ligero para cribado masivo y el modelo de 12B solo en los casos ambiguos.
- Integración en plataformas de análisis de sangre: el propio caso de uso de Kantesti, donde la normalización a LOINC es el paso previo al análisis automatizado de resultados.

## Benchmarks y rendimiento

Conjunto hospitalario: 1.125 ítems reales de laboratorio de un hospital de EE. UU. (MIMIC-IV) con código LOINC elegido por el equipo MIT-LCP. Kantesti no creó las etiquetas ni entrenó con ellas. Otros 263 ítems del mismo hospital (20% fijo) se usaron para ajustar parámetros y no se cuentan en la evaluación.

| Sistema | Top-1 código exacto | IC 95% | Top-3 | Mismo componente |
|---|---|---|---|---|
| Búsqueda por palabras solo | 59,6% | 56,7% – 62,5% | 76,7% | 72,4% |
| bge-m3 sin fine-tuning | 29,2% | 26,7% – 32,0% | 48,8% | 58,5% |
| Modelo de embeddings con fine-tuning | 54,0% | 51,0% – 57,0% | 74,1% | 72,3% |
| Etapa de búsqueda (palabras + embeddings) | 61,0% | 58,2% – 63,9% | 81,2% | 78,0% |
| Búsqueda + Gemma 4 12B sin fine-tuning | 62,4% | 59,6% – 65,2% | 83,6% | 77,9% |
| Búsqueda + Insight Normalizer 12B (este sistema) | 63,5% | 60,6% – 66,2% | 86,0% | 78,4% |

La etapa de búsqueda coloca el código del experto entre los 10 candidatos en el 90,5% de los ítems. En ítems cuyo texto aparece también en las líneas de entrenamiento (nombres comunes como "Sodium"): 41,9%. Top-1 en ítems sin solapamiento alguno: 54,9% (n = 654).

Calibración y revisión (umbral 0,87 fijado para 95% de precisión en una mezcla de validación y el 20% hospitalario):

| Conjunto de prueba | Respondidos sin revisión | Correctos entre esos | Error de calibración (ECE) |
|---|---|---|---|
| Ítems hospitalarios | 40,4% | 89,4% | 0,077 |
| Multilingüe | 49,3% | 97,7% | 0,044 |
| Códigos no vistos | 77,8% | 99,8% | 0,056 |

Otros conjuntos construidos por Kantesti a partir de nombres LOINC con etiquetas basadas en reglas:

| Conjunto de prueba | n | Búsqueda por palabras | Búsqueda por embeddings | Etapa de búsqueda | Gemma 4 12B base | Este sistema |
|---|---|---|---|---|---|---|
| Multilingüe, grafías retenidas | 1.500 | 31,8% | 66,8% | 57,9% | 61,8% | 73,5% |
| Códigos nunca usados como respuesta de entrenamiento | 1.500 | 89,6% | 83,2% | 93,1% | 90,5% | 94,7% |

En líneas sin respuesta correcta en la lista o que no son pruebas de laboratorio, el sistema pidió revisión en el 98,0% de 600 casos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio es de 24,0 GB, lo que da una referencia aproximada del peso en precisión alta, pero el recuento de parámetros no está verificado y no se debe inferir VRAM a partir de él.
- GPU recomendadas: no disponible en la información proporcionada.
- ¿Cabe en GPU de consumo? No disponible en la información proporcionada.
- Opciones de despliegue: el paquete oficial `kantesti_normalizer` usa `transformers`, `accelerate`, `scipy`, `pandas`, `pyarrow` y `huggingface_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI. Los módulos `hl7` y `fhir` solo requieren la biblioteca estándar de Python.
- Latencia y throughput estimados: no disponible en la información proporcionada.
- Existe un modo ligero (`light=True`) que omite el modelo de 12B y usa solo la etapa de búsqueda, útil para entornos con menos recursos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Top-1 en conjunto hospitalario | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Insight Normalizer 12B | 12B | No disponible | 63,5% | Apache 2.0 | Hugging Face |
| Gemma 4 12B sin fine-tuning (con búsqueda) | 12B | No disponible | 62,4% | Apache 2.0 (modelo base) | Hugging Face |
| bge-m3 sin fine-tuning | No disponible | No disponible | 29,2% | No disponible | No disponible |
| Búsqueda por palabras solo | No aplica | No aplica | 59,6% | No aplica | No aplica |

No se dispone de comparativas con otros modelos de normalización LOINC en la información proporcionada.

## Limitaciones y advertencias

- La precisión Top-1 en el conjunto hospitalario es del 63,5%: el sistema no resuelve la normalización de forma autónoma y requiere revisión humana en una fracción significativa de casos.
- El techo de la etapa de búsqueda es del 90,5% (el código del experto entre los 10 candidatos): el modelo de 12B no puede corregir los ítems fuera de esa lista.
- La confianza calibrada tiene un error (ECE) de 0,044 a 0,077 según el conjunto; el umbral de 0,87 se fijó para 95% de precisión en validación, pero en ítems hospitalarios la precisión entre los respondidos sin revisión baja al 89,4%.
- El rendimiento en ítems cuyo texto aparece en el entrenamiento (41,9%) es inferior al de ítems sin solapamiento (54,9%), lo que indica riesgo de sobreajuste a nombres comunes.
- Los conjuntos multilingüe y de códigos no vistos fueron construidos por Kantesti con etiquetas basadas en reglas, no anotados por expertos externos, a diferencia del conjunto hospitalario.
- Sesgos conocidos: no disponible en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base (`google/gemma-4-12B-it`) puede tener condiciones propias que deben verificarse.
- El recuento de parámetros no está verificado y no se debe inferir el tamaño de los pesos ni la VRAM a partir de él.
- El modelo no puede devolver códigos fuera de la tabla LOINC 2.83; si la tabla no se actualiza, los códigos nuevos no estarán cubiertos.

## Enlaces

- Hugging Face: https://huggingface.co/kantesti/insight-normalizer-12b
- Página del modelo en Kantesti: https://www.kantesti.net/open-source/kantesti-normalizer-12b/
- Todos los modelos open source de Kantesti: https://www.kantesti.net/open-source/
- Kantesti AI blood test analysis: https://www.kantesti.net/
- DOI del artículo: https://doi.org/10.5281/zenodo.25566315
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
