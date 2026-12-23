# kantesti/insight-normalizer-12b-lora

## Resumen

Kantesti Insight Normalizer 12B (LoRA adapter) es un adaptador PEFT de tipo LoRA entrenado sobre el modelo base `google/gemma-4-12B-it`. Su función es la normalización de nombres de pruebas de laboratorio clínico a códigos LOINC, el estándar de terminología para observaciones clínicas. El adaptador se publica como repositorio separado del modelo fusionado (`kantesti/insight-normalizer-12b`) y está orientado a pipelines de interoperabilidad sanitaria, con soporte explícito para HL7 v2 y FHIR R4.

El sistema completo combina una etapa de búsqueda (búsqueda léxica más un modelo de embeddings afinado) que recupera 10 candidatos, seguida de este modelo de 12B que selecciona una opción de la lista cerrada o responde "ninguno de estos". El modelo no genera códigos libres: al elegir de una lista cerrada, no puede devolver un código que no exista en la tabla LOINC 2.83. El adaptador está entrenado sobre 59.972 ejemplos que cubren 27.702 códigos.

Su relevancia radica en que aborda un problema real de interoperabilidad sanitaria: los laboratorios imprimen nombres heterogéneos ("HGB", "Açlık kan şekeri", "S-Kreatinin") que deben mapearse a códigos estándar. El sistema reporta una precisión Top-1 exacta del 63,5 % sobre 1.125 ítems reales de hospital anotados por expertos externos (MIT-LCP, MIMIC-IV), con una confianza calibrada que permite marcar casos para revisión humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder `google/gemma-4-12B-it` |
| Parametros totales | 12B en el modelo base; el adaptador LoRA ocupa 0,3 GB en disco |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio contiene pesos safetensors del adaptador LoRA) |
| Idiomas soportados | 51 idiomas: en, ar, az, bg, bn, ca, cs, da, de, el, es, et, fa, fi, fr, he, hi, hr, hu, hy, id, it, ja, ka, kk, ko, lt, lv, mk, ms, nb, nl, pl, pt, ro, ru, sk, sl, sq, sr, sv, sw, th, tl, tr, uk, ur, uz, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-4-12B-it`, un transformer decoder de 12.000 millones de parámetros. La tarea se formula como clasificación sobre una lista cerrada de candidatos: la etapa de búsqueda (búsqueda léxica más un modelo de embeddings afinado) recupera 10 términos candidatos y el modelo de 12B elige una letra de la lista o la opción "ninguno de estos". El repositorio contiene únicamente el adaptador LoRA; el modelo fusionado se distribuye por separado.

El entrenamiento del selector de 12B se realizó sobre 59.972 ejemplos que cubren 27.702 códigos LOINC. El modelo de embeddings recuperador se entrenó sobre 102.944 códigos distintos, con al menos una línea de entrenamiento por código. Se reservaron 2.000 códigos fuera de todo entrenamiento para evaluar la generalización a códigos no vistos. La tabla de búsqueda contiene 105.173 términos LOINC 2.83 activos y de prueba (64.776 de laboratorio, 40.397 clínicos y de encuesta). El umbral de confianza (0,87) se fijó para obtener un 95 % de precisión sobre una mezcla de líneas de validación y un 20 % de la muestra hospitalaria.

## Capacidades

- Normalización de nombres de pruebas de laboratorio a códigos LOINC mediante selección sobre lista cerrada de candidatos.
- Clasificación de texto con salida estructurada: código, nombre LOINC, confianza calibrada, indicador `needs_review` y siguientes mejores candidatos.
- Conversión de mensajes HL7 v2 ORU a bundles FHIR R4 (módulos `kantesti_normalizer.hl7` y `kantesti_normalizer.fhir`, que solo requieren la biblioteca estándar de Python).
- Detección de casos fuera de dominio: pide revisión en el 98,0 % de 600 casos sin respuesta correcta en la lista o que no son pruebas de laboratorio.
- Capacidad multilingüe: 51 idiomas declarados, con evaluación por idioma en ortografías excluidas del entrenamiento y del índice de búsqueda.
- Modo ligero (`light=True`) que omite el modelo de 12B y usa solo la etapa de búsqueda.
- No se documenta soporte de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Normalización de resultados de laboratorio en integración hospitalaria: el sistema mapea nombres locales ("HGB", "S-Kreatinin") a códigos LOINC, manteniendo siempre el texto original y el código local, lo que permite trazabilidad en pipelines de interoperabilidad.
- Conversión de mensajes HL7 v2 a FHIR R4: la función `convert_hl7` transforma mensajes ORU en bundles FHIR R4; los códigos marcados para revisión se escriben como sugerencia y nunca como código definitivo de la prueba.
- Enriquecimiento de historiales clínicos electrónicos: al normalizar a LOINC se habilita la consulta agregada entre laboratorios con terminologías distintas.
- Revisión humana asistida: la confianza calibrada y el indicador `needs_review` permiten enrutar solo los casos dudosos a un codificador humano (en la muestra hospitalaria, el 40,4 % se responde sin revisión con un 89,4 % de acierto).
- Procesamiento multilingüe de informes: con 51 idiomas declarados, puede normalizar nombres de pruebas en informes de laboratorio en distintos idiomas; en la evaluación multilingüe con ortografías reservadas alcanza un 73,5 % Top-1.
- Codificación de pruebas poco frecuentes: la evaluación sobre códigos nunca usados como respuesta de entrenamiento alcanza un 94,7 % Top-1, lo que lo hace adecuado para catálogos amplios con colas largas.
- Validación previa a la carga en almacenes de datos clínicos: la etapa de búsqueda ligera (`light=True`) permite filtrar y preclasificar grandes volúmenes antes de invocar el modelo de 12B.

## Benchmarks y rendimiento

Conjunto hospitalario: 1.125 ítems reales de laboratorio de un hospital de EE. UU. (MIMIC-IV) con código LOINC elegido por el equipo MIT-LCP; no usados para entrenar.

| Sistema | Top-1 exacto | IC 95 % | Top-3 | Mismo componente |
|---|---|---|---|---|
| Solo búsqueda léxica | 59,6 % | 56,7 % – 62,5 % | 76,7 % | 72,4 % |
| bge-m3 sin afinar | 29,2 % | 26,7 % – 32,0 % | 48,8 % | 58,5 % |
| Modelo de embeddings afinado | 54,0 % | 51,0 % – 57,0 % | 74,1 % | 72,3 % |
| Etapa de búsqueda (léxica + embeddings) | 61,0 % | 58,2 % – 63,9 % | 81,2 % | 78,0 % |
| Búsqueda + Gemma 4 12B sin afinar | 62,4 % | 59,6 % – 65,2 % | 83,6 % | 77,9 % |
| **Búsqueda + Insight Normalizer 12B** | **63,5 %** | 60,6 % – 66,2 % | 86,0 % | 78,4 % |

La etapa de búsqueda coloca el código del experto entre los 10 candidatos en el 90,5 % de los ítems. Sobre ítems sin solapamiento textual con las líneas de entrenamiento, el Top-1 es del 54,9 % (n = 654).

Calibración y revisión:

| Conjunto de prueba | Respondidos sin revisión | Correctos entre ellos | Error de calibración (ECE) |
|---|---|---|---|
| Ítems hospitalarios | 40,4 % | 89,4 % | 0,077 |
| Multilingüe | 49,3 % | 97,7 % | 0,044 |
| Códigos no vistos | 77,8 % | 99,8 % | 0,056 |

Otros conjuntos construidos por Kantesti a partir de nombres LOINC con etiquetas basadas en reglas:

| Conjunto de prueba | n | Búsqueda léxica | Búsqueda embeddings | Etapa de búsqueda | Gemma 4 12B base | **Este sistema** |
|---|---|---|---|---|---|---|
| Multilingüe, ortografías reservadas | 1.500 | 31,8 % | 66,8 % | 57,9 % | 61,8 % | **73,5 %** |
| Códigos nunca usados como respuesta | 1.500 | 89,6 % | 83,2 % | 93,1 % | 90,5 % | **94,7 %** |

Top-1 por idioma (ortografías excluidas de entrenamiento e índice de búsqueda, n = 100 por idioma): azerbaiyano 79,0 % (Top-3 85,0 %), búlgaro 84,0 % (90,0 %), bengalí 17,0 % (18,0 %), catalán 86,0 % (93,0 %), checo 83,0 % (92,0 %), danés 88,0 % (95,0 %), alemán 77,0 % (91,0 %), griego 62,0 % (69,0 %), inglés (resto de datos no disponible en la información proporcionada).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 12B parámetros; en precisión completa (bf16) se estiman en torno a 24 GB de VRAM, y en cuantización 4 bits en torno a 7-8 GB. El adaptador LoRA añade solo 0,3 GB en disco.
- GPU recomendadas: A100, H100, L40S o similares para el modelo en bf16; RTX 4090 (24 GB) puede alojar el modelo en bf16 al límite o con cuantización.
- Cabe en GPU de consumo: sí, con cuantización 4 bits en GPUs de 8-12 GB; en bf16 requiere una GPU de 24 GB o superior.
- Opciones de despliegue: la librería PEFT y `transformers` con `accelerate` son el camino documentado en la model card; no se documentan configuraciones específicas para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (Top-1 hospitalario) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kantesti Insight Normalizer 12B (sistema completo) | 12B + retriever | No disponible | 63,5 % | Apache 2.0 | Hugging Face (adaptador y modelo fusionado) |
| Gemma 4 12B-it sin afinar + búsqueda | 12B | No disponible | 62,4 % | Apache 2.0 | Hugging Face |
| Etapa de búsqueda sola (léxica + embeddings) | No disponible | No disponible | 61,0 % | Apache 2.0 | Incluida en el paquete kantesti_normalizer |
| bge-m3 sin afinar | No disponible | No disponible | 29,2 % | No disponible | Hugging Face |

La ganancia del adaptador sobre el modelo base sin afinar es de 1,1 puntos porcentuales en Top-1 exacto sobre el conjunto hospitalario (62,4 % a 63,5 %), y de 11,7 puntos sobre la etapa de búsqueda sola en el conjunto multilingüe (57,9 % a 73,5 %).

## Limitaciones y advertencias

- La precisión Top-1 exacta sobre ítems hospitalarios reales es del 63,5 %; el sistema está diseñado para asistir la codificación con revisión humana, no para sustituirla.
- El modelo no puede corregir errores de la etapa de búsqueda: si el código correcto no está entre los 10 candidatos (9,5 % de los ítems hospitalarios), el modelo no puede acertar.
- La evaluación en bengalí es muy baja (17,0 % Top-1), muy por debajo del resto de idiomas evaluados; conviene revisar el rendimiento por idioma antes de desplegar en mercados concretos.
- Los conjuntos multilingüe y de códigos no vistos fueron construidos por Kantesti con etiquetas basadas en reglas, no anotados por expertos humanos independientes, a diferencia del conjunto hospitalario.
- El umbral de confianza (0,87) y otros hiperparámetros se ajustaron sobre un 20 % de la muestra hospitalaria; aunque la medición final se hizo sobre el 80 % restante, existe riesgo de sobreajuste a ese dominio concreto.
- Riesgo de alucinación mitigado por la selección sobre lista cerrada, pero el sistema puede asignar un código incorrecto con confianza alta en nombres ambiguos o abreviaturas locales no representadas.
- En la salida FHIR, los códigos marcados para revisión se escriben como sugerencia y nunca como código definitivo de la prueba; el texto original y el código local se conservan siempre.
- La licencia Apache 2.0 del adaptador no exime de verificar los términos del modelo base `google/gemma-4-12B-it` para uso comercial.
- La longitud de contexto no está documentada en la información disponible.

## Enlaces

- Repositorio del adaptador LoRA: https://huggingface.co/kantesti/insight-normalizer-12b-lora
- Modelo fusionado: https://huggingface.co/kantesti/insight-normalizer-12b
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Logo del proyecto: https://huggingface.co/kantesti/insight-normalizer-12b-lora/resolve/main/assets/kantesti-logo.png
