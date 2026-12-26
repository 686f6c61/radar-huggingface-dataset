# kantesti/insight-normalizer-12b-lora

## Resumen
Kantesti Insight Normalizer 12B es un adaptador LoRA sobre el modelo base `google/gemma-4-12B-it`, orientado a la normalización de nombres de pruebas de laboratorio a códigos LOINC. Resuelve un problema de interoperabilidad sanitaria: las etiquetas reales que imprimen los laboratorios ("HGB", "Açlık kan şekeri", "S-Kreatinin") son muy heterogéneas y no coinciden con las nomenclaturas estandarizadas que exigen sistemas como HL7 v2 y FHIR R4.

El sistema combina una etapa de búsqueda (búsqueda léxica más un modelo de embeddings afinado) que propone 10 candidatos, y un selector de 12B de parámetros que elige una de esas opciones o devuelve "ninguno de estos". Incluye, además, una confianza calibrada y una señal de revisión humana. El adaptador está publicado en el repositorio `kantesti/insight-normalizer-12b-lora`, con licencia Apache 2.0 y soporte declarado para 51 idiomas.

Su relevancia actual reside en el enfoque híbrido sobre un vocabulario cerrado: al restringir la salida a los 105.173 términos LOINC activos y de ensayo indexados, el modelo no puede generar un código inventado, lo que lo hace atractivo para entornos clínicos con requisitos de trazabilidad y revisión médica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer `google/gemma-4-12B-it`; sistema de dos etapas: búsqueda de candidatos (léxica + embeddings) y selector de código |
| Parametros totales | No disponible (el modelo base declara 12B; el adaptador LoRA ocupa 0,3 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 51: en, ar, az, bg, bn, ca, cs, da, de, el, es, et, fa, fi, fr, he, hi, hr, hu, hy, id, it, ja, ka, kk, ko, lt, lv, mk, ms, nb, nl, pl, pt, ro, ru, sk, sl, sq, sr, sv, sw, th, tl, tr, uk, ur, uz, vi, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); existe modelo fusionado en `kantesti/insight-normalizer-12b` |

## Arquitectura y entrenamiento
El componente publicado es un adaptador LoRA que se carga sobre `google/gemma-4-12B-it`. No se describe en detalle la arquitectura interna del bloque base (se asume transformer, aunque la información disponible no la detalla). El flujo de inferencia es en dos etapas: un buscador combina coincidencia de palabras y un modelo de embeddings afinado para recuperar 10 candidatos del conjunto LOINC 2.83, y el selector de 12B elige entre ellos o responde que ninguno es válido.

El retriever de embeddings se entrenó sobre 102.944 códigos distintos, con al menos una línea de entrenamiento por código. El selector de 12B se entrenó con 59.972 ejemplos que cubren 27.702 códigos, dejando 2.000 códigos fuera de todo entrenamiento para la prueba de códigos no vistos. No se detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. La calibración de la confianza y el umbral de revisión (0,87) se fijaron sobre una mezcla de líneas de validación propias y un 20% fijo del conjunto hospitalario (263 ítems), nunca sobre el conjunto de test.

## Capacidades
- Normalización de nombres de pruebas de laboratorio a códigos LOINC, a partir de texto libre tal y como lo emiten los laboratorios.
- Salida restringida a vocabulario cerrado: índice de 105.173 términos LOINC 2.83 (64.776 de laboratorio y 40.397 clínicos y de encuestas).
- Confianza calibrada por predicción y señal `needs_review` cuando la seguridad es baja.
- Devolución de la lista de candidatos alternativos ("next best candidates") y de "ninguno de estos" cuando no hay coincidencia razonable.
- Conversión de mensajes HL7 v2 ORU a bundles FHIR R4 mediante el módulo `kantesti_normalizer.hl7` y `kantesti_normalizer.fhir`, con solo la biblioteca estándar de Python.
- En la salida FHIR, los códigos marcados para revisión se emiten como sugerencia y nunca como código del test; se conservan siempre el texto original y el código local.
- Multilingüe: 51 idiomas declarados, con prueba específica de variantes ortográficas retenidas (73,5% frente a 61,8% del Gemma 4 12B base).
- No se declaran capacidades de generación abierta, visión, audio ni tool calling nativo; el pipeline es `text-classification`.

## Casos de uso
- Integración de resultados de laboratorio en sistemas FHIR: pasar mensajes HL7 v2 ORU a bundles R4 con `convert_hl7`, con los códigos dudosos marcados como sugerencia y el texto original preservado, lo que permite conciliar un laboratorio concreto con un servidor FHIR central sin perder trazabilidad.
- Migración de catálogos locales a LOINC: recorrer los códigos internos de un LIS ya existentes y obtener para cada uno el código LOINC propuesto, su confianza y los candidatos alternativos, generando una cola de revisión priorizada para un técnico de laboratorio.
- Búsqueda de pruebas en aplicaciones clínicas: exponer la interfaz `map(texto, unit=..., specimen=...)` como servicio para que un profesional escriba "Açlık kan şekeri" en turco o "S-Kreatinin" y obtenga el código LOINC y su nombre canónico en milisegundos frente a una búsqueda por texto completa.
- Normalización de datos de investigación retrospectivos: mapear etiquetas heterogéneas de un repositorio hospitalario (como los ítems de MIMIC-IV usados en la evaluación) a LOINC para consolidar cohortes multimodales; los ítems con revisión obligatoria quedan separados del conjunto analítico.
- Enriquecimiento de mensajes en pipelinas de integración: en un broker de mensajes, aplicar la normalización como paso previo a la validación de esquemas, rechazando o marcando los estudios cuyo código no supere el umbral de 0,87.
- Control de calidad de catálogos de laboratorio: detectar pruebas duplicadas o mal codificadas comparando el código oficial frente al que devuelve el modelo, usando el campo de candidatos alternativos para revisar equivalencias dudosas.
- Aplicaciones de salud multilingüe: en un panel orientado a pacientes o a laboratorios de varios países, normalizar términos en cualquiera de los 51 idiomas declarados; la evaluación específica de variantes ortográficas es de 73,5% top-1, por lo que la revisión humana sigue siendo necesaria.

## Benchmarks y rendimiento
Conjunto hospitalario de 1.125 ítems reales de laboratorio (MIMIC-IV) con etiquetas elegidas por el equipo MIT-LCP, no usadas en entrenamiento:

| Sistema | Top-1 código exacto | IC 95% | Top-3 | Mismo componente |
|---|---|---|---|---|
| Solo búsqueda por palabras | 59,6% | 56,7 – 62,5% | 76,7% | 72,4% |
| bge-m3 sin afinar | 29,2% | 26,7 – 32,0% | 48,8% | 58,5% |
| Embeddings afinados | 54,0% | 51,0 – 57,0% | 74,1% | 72,3% |
| Etapa de búsqueda (palabras + embeddings) | 61,0% | 58,2 – 63,9% | 81,2% | 78,0% |
| Búsqueda + Gemma 4 12B base | 62,4% | 59,6 – 65,2% | 83,6% | 77,9% |
| **Búsqueda + Insight Normalizer 12B** | **63,5%** | 60,6 – 66,2% | 86,0% | 78,4% |

Otros conjuntos de prueba construidos por Kantesti a partir de nombres LOINC con etiquetas basadas en reglas:

| Conjunto | n | Palabras | Embeddings | Búsqueda | Gemma 4 12B base | Este sistema |
|---|---|---|---|---|---|---|
| Multilingüe, ortografías retenidas | 1.500 | 31,8% | 66,8% | 57,9% | 61,8% | **73,5%** |
| Códigos nunca usados como respuesta | 1.500 | 89,6% | 83,2% | 93,1% | 90,5% | **94,7%** |

Calibración y revisión (umbral 0,87, fijado para 95% de precisión):

| Conjunto | Respondido sin revisión | Correctos entre esos | Error de calibración (ECE) |
|---|---|---|---|
| Ítems hospitalarios | 40,4% | 89,4% | 0,077 |
| Multilingüe | 49,3% | 97,7% | 0,044 |
| Códigos no vistos | 77,8% | 99,8% | 0,056 |

Datos complementarios: la etapa de búsqueda coloca el código experto entre los 10 candidatos en el 90,5% de los ítems. El 41,9% de los ítems hospitalarios tienen texto que coincide con líneas de entrenamiento; excluyéndolos, el top-1 es de 54,9% (n = 654).

## Requisitos de hardware
- El adaptador descargado ocupa 0,3 GB; el peso mayor recae en el modelo base `google/gemma-4-12B-it`, de 12B de parámetros.
- VRAM estimada para el modelo base en precisión de 16 bits: alrededor de 24 GB, más el margen para caché KV y el retriever de embeddings; en cuantización de 8 bits, en torno a 12-13 GB; en 4 bits, alrededor de 7-8 GB. Estas cifras son estimaciones, no datos publicados.
- GPU recomendadas para inferencia en precisión completa: A100 40 GB, H100, L40S; en cuantización de 8 o 4 bits puede ejecutarse en RTX 4090 o RTX 3090.
- En GPU de consumo con 12 GB o menos solo es viable el modelo base cuantizado; no se publican builds GGUF del adaptador.
- Opciones de despliegue: el paquete `kantesti-normalizer` (vía `huggingface_hub` y `transformers`, más `accelerate`, `scipy`, `pandas`, `pyarrow`); el modo `light=True` omite el modelo de 12B y usa únicamente la etapa de búsqueda, lo que reduce drásticamente los requisitos. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Parámetros | Contexto | Resultado en conjunto hospitalario | Licencia |
|---|---|---|---|---|---|
| Insight Normalizer 12B (este) | Búsqueda de 10 candidatos + selector de 12B | 12B base + LoRA | No disponible | 63,5% top-1 | Apache 2.0 |
| Solo búsqueda por palabras | Búsqueda léxica | Sin parámetros | No aplica | 59,6% top-1 | No disponible |
| bge-m3 sin afinar | Embeddings generales | No disponible | No disponible | 29,2% top-1 | No disponible |
| Gemma 4 12B base | Modelo generalista sin adaptar | 12B | No disponible | 62,4% top-1 | No disponible en la información |

No se dispone de comparativas con otros normalizadores LOINC de terceros (por ejemplo, motores comerciales de terminología clínica) en la información proporcionada.

## Limitaciones y advertencias
- Techo de la etapa de búsqueda: el código experto está entre los 10 candidatos en el 90,5% de los ítems hospitalarios; por debajo de esa cifra el selector no puede acertar.
- Precisión real por debajo de dos tercios del top-1 exacto en el conjunto hospitalario, y del 54,9% cuando hay solapamiento con el texto de entrenamiento (n = 654). No apto para codificación automática sin revisión humana.
- El umbral de 0,87 se fijó para 95% de precisión nominal, pero la precisión medida entre los ítems respondidos sin revisión es de 89,4% en el conjunto hospitalario, con un ECE de 0,077.
- La versión previa, calibrada solo con líneas de validación propias, rendía por debajo de la etapa de búsqueda (56,8% frente a 59,5%) y no se publicó; esto sugiere sensibilidad alta a los hiperparámetros de calibración y de fusión de búsqueda.
- Los conjuntos multilingüe y de códigos no vistos están etiquetados por reglas a partir de nombres LOINC, no por expertos, a diferencia del conjunto hospitalario; las cifras de 73,5% y 94,7% deben interpretarse con esa cautela.
- El vocabulario está cerrado a LOINC 2.83; términos fuera de esa versión u otras terminologías (SNOMED, CPT) no se cubren.
- Riesgo de que líneas que no son pruebas de laboratorio o que carecen de respuesta correcta en la lista se codifiquen de forma incorrecta; el uso de la señal `needs_review` y del campo de candidatos es imprescindible en producción.
- Sesgos no documentados: no hay información sobre sesgos por idioma, origen geográfico del catálogo o representación de pruebas poco frecuentes.
- Licencia Apache 2.0 en el adaptador; sin embargo, las condiciones de uso del modelo base `google/gemma-4-12B-it` deben verificarse aparte antes de un despliegue comercial.

## Enlaces
- Hugging Face del adaptador: https://huggingface.co/kantesti/insight-normalizer-12b-lora
- Modelo fusionado: https://huggingface.co/kantesti/insight-normalizer-12b
- Página del modelo en kantesti.net: https://www.kantesti.net/open-source/kantesti-normalizer-12b/
- Repositorio de modelos open source de Kantesti: https://www.kantesti.net/open-source/
- Sitio principal: https://www.kantesti.net/
- DOI (Zenodo): https://doi.org/10.5281/zenodo.25566315
