# F1k80/nlp-gateway-qwen3-1.7b-pii-lora

## Resumen

El modelo `F1k80/nlp-gateway-qwen3-1.7b-pii-lora` es un adaptador LoRA de extracción de datos personales (PII) construido sobre el modelo base Qwen3-1.7B, desarrollado por el autor independiente F1k80. Su función es identificar y extraer menciones literales de entidades sensibles —PERSON, EMAIL, PHONE, ADDRESS, CASE_REF y FINANCIAL_ID— en texto en inglés, árabe y mezcla de ambos idiomas, devolviendo objetos JSON con los campos type, text y occurrence. No es un servicio de anonimización autónomo, sino un componente dentro de una pasarela de atención al cliente de un supuesto comercio minorista ficticio.

El adaptador se entrenó con QLoRA en cuantización NF4, rango 16 y alpha 32, durante una época sobre un corpus de 1937 elementos de entrenamiento (3874 vistas de prompt) y 300 de desarrollo. Los datos proceden de ventanas sintéticas de PII financiera en inglés (Gretel) y de ventanas en árabe (Sitr), complementadas con plantillas de mensajes de un dominio de equipo ficticio. El resultado medido es una mejora sustancial del micro F1 frente al modelo base en la tarea de extracción, especialmente en inglés.

La relevancia del adaptador radica en su enfoque acotado: en lugar de prometer una solución integral de privacidad, se presenta como una pieza evaluada con un benchmark congelado de 100 casos y 180 turnos, con métricas A/B reproducibles. Es un ejemplo de adaptación PEFT de bajo coste (17,4 millones de parámetros entrenables) para una tarea de cumplimiento normativo concreta, con licencia Apache 2.0 y un tamaño de repositorio de 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (el adaptador entrena 17.432.576 parámetros; el base Qwen3-1.7B ronda los 1.700 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (presupuesto de secuencia de entrenamiento: 1536 tokens) |
| Tipos de cuantizacion | Entrenado con QLoRA en NF4; el adaptador es compatible con los formatos que admita el base (no detallado) |
| Idiomas soportados | Inglés (en) y árabe (ar), incluida mezcla de ambos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen/Qwen3-1.7B en la revisión concreta `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`, un transformer decoder-only de la familia Qwen3. El entrenamiento emplea PEFT con QLoRA: cuantización NF4 del modelo base, rango LoRA 16, alpha 32, una época, presupuesto de secuencia de 1536 tokens y 243 pasos de optimizador reales. Solo se entrenan 17.432.576 parámetros, lo que mantiene el coste computacional muy bajo y permite distribuir únicamente el adaptador (0,1 GB de repositorio).

El corpus combina ventanas filtradas de PII financiera sintética en inglés del dataset `gretelai/synthetic_pii_finance_multilingual`, ventanas en árabe de `mabahboh/sitr-arabic-pii` y mensajes de plantilla de un dominio de equipo ficticio. La pérdida de entrenamiento fue de 0,04333 y la de validación de 0,03494. La evaluación se realizó sobre un benchmark congelado de 100 casos y 180 turnos con decodificación restringida y prompt versionado; el A/B mantiene fijos base, prompt, decodificación y casos, variando solo la activación del adaptador. No se menciona RLHF ni DPO; el ajuste es supervisado sobre la tarea de extracción.

## Capacidades

- Extracción literal de entidades PII tipadas: PERSON, EMAIL, PHONE, ADDRESS, CASE_REF y FINANCIAL_ID.
- Salida estructurada en JSON con campos type, text y occurrence.
- Procesamiento de texto en inglés, árabe y mensajes mixtos árabe-inglés.
- Extracción por turno en conversaciones multi-turno (el benchmark evalúa 180 turnos en 100 casos).
- Integración como componente de una pasarela de soporte con decodificación restringida y validación de offsets sobre el texto fuente.
- Generación de texto conversacional heredada del base Qwen3-1.7B (pipeline text-generation), aunque el adaptador está especializado en extracción.
- No se documentan capacidades de tool calling, agentes autónomos, visión ni audio para este adaptador.

## Casos de uso

- Enmascarado previo de PII en tickets de soporte: el adaptador detecta correos, teléfonos y direcciones en mensajes de clientes antes de que se registren en un sistema, permitiendo redactarlos o tokenizarlos con reglas posteriores.
- Cumplimiento de privacidad en atención al cliente bilingüe: en entornos con clientes arabófonos e anglófonos, extrae identificadores financieros y referencias de caso para alimentar flujos de consentimiento y retención de datos.
- Auditoría de conversaciones históricas: se ejecuta sobre transcripciones multi-turno para localizar menciones de datos personales que deban purgarse o clasificarse según políticas internas.
- Preprocesado para anonimización en pipelines ETL: la salida JSON tipada se consume por un motor de sustitución que reemplaza cada span exacto, usando los offsets validados contra el texto fuente.
- Detección de fugas de datos en respuestas de agentes: como validador de salida, comprueba que las respuestas generadas por otro modelo no incluyan PII no autorizada antes de enviarlas al usuario.
- Clasificación y enrutado de casos: las referencias CASE_REF y FINANCIAL_ID extraídas permiten asociar un mensaje entrante al expediente correcto en un CRM.
- Investigación sobre PEFT aplicado a privacidad: sirve como referencia reproducible de adaptación LoRA de bajo coste con benchmark congelado y métricas A/B documentadas.

## Benchmarks y rendimiento

Resultados de extracción medidos sobre el benchmark congelado de 100 casos y 180 turnos (coincidencia literal exacta de spans tipados):

| Extractor | Casos | Turnos | Precision | Recall | Micro F1 | Macro F1 |
|---|---:|---:|---:|---:|---:|---:|
| Base | 100 | 180 | 65,65% | 27,22% | 38,48% | 36,17% |
| Adaptado | 100 | 180 | 73,71% | 58,54% | 65,26% | 64,52% |

Desglose por idioma:

| Idioma | Micro F1 base | Micro F1 adaptado | Recall adaptado |
|---|---:|---:|---:|
| Árabe | 32,18% | 38,58% | 29,23% |
| Inglés | 44,68% | 85,71% | 88,64% |
| Mixto | 37,65% | 61,86% | 55,56% |

Extracción exacta por turno: 45/180 antes de la adaptación y 82/180 después. Extracción estricta de todos los turnos: 8/100 y 28/100 casos. Cambio pareado: +20,0 puntos porcentuales (intervalo bootstrap al 95% por caso: +11,0 a +30,0 puntos).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador sobre Qwen3-1.7B, el requisito lo determina el modelo base. En FP16 el base ronda los 3,4 GB de pesos; en cuantización de 4 bits puede situarse en torno a 1-2 GB, pero no se aportan cifras oficiales.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño del base, es plausible su ejecución en GPUs de consumo, pero el autor no lo documenta.
- Cabe en GPU de consumo: no confirmado oficialmente; el tamaño del base (1,7 mil millones de parámetros) y del adaptador (0,1 GB) lo hacen viable en teoría, pero falta validación publicada.
- Opciones de despliegue: carga con Transformers (modelo base fijado por revisión) y PEFT para el adaptador; el autor exige el prompt de extracción versionado y la validación de offsets del repositorio del proyecto. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con otros adaptadores o modelos de extracción de PII en la información proporcionada. La única comparación documentada es contra el propio modelo base sin adaptador (ver sección de benchmarks). Cualquier comparación con alternativas como modelos NER especializados o adaptadores PII de otros autores quedaría fuera de los datos disponibles.

| Modelo | Parametros | Contexto | Micro F1 (benchmark propio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B base | ~1,7 mil millones | No disponible | 38,48% | Apache 2.0 (según base) | Público |
| Este adaptador | 17,4 M entrenables sobre base | No disponible | 65,26% | Apache 2.0 | Público (0 descargas) |
| Alternativas PII | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El recall en árabe es bajo (29,23%), lo que supone una limitación sustancial para uso real en ese idioma.
- Los identificadores no vistos, las variantes ortográficas del árabe y las categorías sensibles no soportadas pueden provocar fallos de extracción.
- Una interpretación incorrecta del estado local (slots, mapeos por caso) puede generar errores en el flujo completo.
- El adaptador no debe usarse por sí solo para aprobar divulgaciones de información en producción; requiere validación y supervisión humana.
- No se ha evaluado la memorización de pesos; el uso con datos personales reales queda fuera del alcance declarado.
- El benchmark no fue revisado de forma ciega e independiente: hubo una revisión primaria antes del congelado y una segunda revisión en consenso (89 casos sin cambios, 11 corregidos por adjudicación).
- Los resultados del extractor no garantizan la corrección completa del flujo ni constituyen una garantía de privacidad.
- El modelo es experimental y su licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías; el repositorio tiene 0 descargas y 0 likes, sin validación comunitaria.
- Solo se distribuyen el adaptador, su tokenizer/configuración y evidencias agregadas; no se incluyen textos crudos ni predicciones, lo que limita la reproducibilidad externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/F1k80/nlp-gateway-qwen3-1.7b-pii-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio del proyecto: https://github.com/F1k80/NLP_Project
- Commit del benchmark pre-entrenamiento verificado: https://github.com/F1k80/NLP_Project/commit/33024cc22163da82ff46c7d0c9544bbb344e81a4
- Data card del proyecto: https://github.com/F1k80/NLP_Project/blob/main/DATA_CARD.md
- Recibo de la segunda revisión: https://github.com/F1k80/NLP_Project/blob/main/verification/second_review_status.json
- Dataset Gretel PII finance: https://huggingface.co/datasets/gretelai/synthetic_pii_finance_multilingual
- Dataset Sitr árabe PII: https://huggingface.co/datasets/mabahboh/sitr-arabic-pii
