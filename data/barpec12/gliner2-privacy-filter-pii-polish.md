# barpec12/gliner2-privacy-filter-PII-polish

## Resumen

`barpec12/gliner2-privacy-filter-PII-polish` es un modelo de extracción de entidades (NER/PII) para polaco, construido sobre GLiNER2 y afinado a partir de `fastino/gliner2-privacy-filter-PII-multi`. Su encoder es `microsoft/mdeberta-v3-base` y el checkpoint completo pesa unos 307 millones de parámetros. Resuelve la detección de datos personales e identificadores sensibles en texto polaco mediante un esquema de etiquetas consultable en tiempo de inferencia: en lugar de una cabeza de clasificación fija, se le pasa una lista corta de etiquetas (persona, PESEL, IBAN, email, etc.) y el modelo devuelve spans con confianza.

Es relevante porque cubre identificadores específicos del contexto polaco y centroeuropeo (PESEL, NIP, REGON, KRS, matrículas, IBAN) que los modelos multilingües genéricos suelen detectar con baja precisión, y porque permite ajustar el punto de operación con perfiles de umbral calibrados (balanced, precision, privacy). No es un sistema de anonimización completo: está pensado como componente de detección previo a validadores por checksum y a pipelines de gobernanza de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER2 sobre encoder `microsoft/mdeberta-v3-base` (transformer encoder, extracción de spans guiada por esquema) |
| Parametros totales | 307.098.645 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | polaco (pl) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 1,2 GB) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma GLiNER2: un encoder transformer (`mdeberta-v3-base`) que codifica el texto y una consulta de etiquetas, de modo que las etiquetas compiten entre sí en la puntuación de spans. Esto implica que esquemas largos (por ejemplo, las 31 etiquetas canónicas del `taxonomy.json`) rinden peor que subconjuntos específicos de la tarea. La inferencia se realiza con la librería `gliner2` (`pip install gliner2`) y devuelve entidades con confianza y spans de caracteres.

El entrenamiento fue un fine-tune completo (sin LoRA) en FP32 sobre una AMD RX 7900 XTX, en tres etapas encadenadas: v2 (2 épocas desde el modelo base de Fastino), v3 (1 época desde v2) y v3-ep2 (1 época desde v3). Batch efectivo de 32 (8 × 4 de acumulación), longitud máxima 512 y learning rates diferenciados para encoder y tarea (v2: 1e-6 / 2e-5; v3: 5e-7 / 1e-5; v3-ep2: 2.5e-7 / 5e-6). El conjunto de entrenamiento tiene 96.260 filas, con positivos y unos 9.000 negativos de etiqueta vacía (6 consultas negativas vacías por fila positiva). La mezcla incluye `klusai/ds-kp-general-pl-50k` (CC-BY-4.0), `clarin-pl/kpwr-ner` (mapeo orientado a PII, sobremuestreo 5×), identificadores sintéticos polacos con checksum válido (PESEL, NIP, REGON, IBAN, tarjetas), celdas de base de datos aisladas, nombres polacos declinados y fragmentos sintéticos de estilo CEE. Los textos de test de EuroPriv y CEE-PII se excluyeron del entrenamiento mediante filtrado de fugas por coincidencia exacta de texto.

## Capacidades

- Extracción de entidades nombradas y PII en texto polaco, con 31 etiquetas canónicas definidas en `taxonomy.json`: `person`, `organization`, `first_name`, `last_name`, `date_of_birth`, `email`, `phone_number`, `address`, `street_address`, `city`, `state_or_region`, `postal_code`, `country`, `pesel`, `nip`, `regon`, `krs`, `id_card_number`, `passport_number`, `drivers_license_number`, `national_id_number`, `iban`, `bank_account`, `payment_card`, `account_id`, `ip_address`, `username`, `url`, `license_plate`, `health_condition`, `sensitive_date`.
- Esquema consultable en inferencia: se pasa un subconjunto de etiquetas y el modelo puntúa los spans correspondientes.
- Salida con confianza por span y spans de caracteres (`include_confidence=True`, `include_spans=True`).
- Umbrales por etiqueta mediante perfiles calibrados (`thresholds-balanced.json`, `thresholds-precision.json`, `thresholds-privacy.json`).
- Detección en prosa y en celdas de base de datos aisladas, incluyendo nombres polacos declinados (con menor rendimiento que las formas nominativas).
- No dispone de tool calling, modo de razonamiento, visión ni audio: es un extractor de spans, no un modelo generativo.

## Casos de uso

- Redacción de PII en corpus internos: pre-filtrar documentos polacos con un esquema reducido (`person`, `pesel`, `email`, `iban`) antes de aplicar reglas de enmascarado o seudonimización, usando el perfil balanced como punto de partida.
- Validación previa a checksum: usar el modelo como primera etapa que localiza candidatos a PESEL, NIP, REGON o IBAN, y confirmar después con validadores de dígito de control para reducir falsos positivos.
- Gobernanza de datos en bases de datos: aplicar el modelo sobre celdas aisladas (nombres, direcciones, identificadores) para clasificar columnas sensibles antes de exportaciones o migraciones.
- Cumplimiento RGPD en atención al cliente: detectar identificadores en transcripciones o correos polacos para decidir qué campos requieren tratamiento restringido, con umbrales ajustados por etiqueta.
- Anonimización de conjuntos de evaluación: limpiar textos antes de compartirlos con terceros o de publicarlos como datasets, combinando el perfil balanced con revisión humana en los spans de baja confianza.
- Enriquecimiento de NER en pipelines de investigación: extraer personas, organizaciones y localidades en textos polacos (mapeo de seis etiquetas compatible con KPWr) para tareas de análisis documental.
- Filtrado de documentos limpios: usar el perfil balanced para descartar documentos sin PII (FPR de documento limpio del 8,33% en CEE-PII PL) antes de procesos más costosos.

## Benchmarks y rendimiento

Protocolo: esquema gold por documento y spans exactos de caracteres. EuroPriv PL test completo (1.500 documentos), CEE-PII PL (385 documentos) y KPWr NER test IOB con mapeo de seis etiquetas (`person`, `organization`, `city`, `country`, `street_address`, `state_or_region`).

Perfil balanced (`thresholds-balanced.json`):

| Benchmark | Exact P | Exact R | Exact F1 | Overlap F1 | Clean-doc FPR |
|---|---|---|---|---|---|
| EuroPriv PL | 99,23% | 75,20% | 85,56% | 86,22% | n/a |
| CEE-PII PL | 84,79% | 90,28% | 87,45% | 88,08% | 8,33% |
| KPWr seis etiquetas | 91,90% | 82,92% | 87,18% | 88,91% | n/a |

Perfil precision (`thresholds-precision.json`, calibrado solo con `calib.jsonl`):

| Benchmark | Exact P | Exact R | Exact F1 | Overlap F1 | Clean-doc FPR |
|---|---|---|---|---|---|
| EuroPriv PL | 97,26% | 76,36% | 85,55% | 86,56% | n/a |
| CEE-PII PL | 72,07% | 96,98% | 82,69% | 84,53% | 41,67% |
| KPWr seis etiquetas | 86,29% | 89,94% | 88,08% | 90,52% | n/a |

Los tres perfiles se ajustaron sobre un split de calibración reservado, no sobre los tests gold. El autor advierte de que estos números no deben mezclarse con puntuaciones obtenidas con un umbral global único de 0,5.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,6-1,2 GB en FP32/BF16 para 307 millones de parámetros, más el overhead de activaciones; el repo ocupa 1,2 GB en disco.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; el modelo se entrenó en una AMD RX 7900 XTX, pero para inferencia basta una GPU consumer.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o inferiores con 4 GB o más.
- Opciones de despliegue: librería `gliner2` (vía `GLiNER2.from_pretrained`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que es un modelo de extracción de spans y no un modelo generativo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `barpec12/gliner2-privacy-filter-PII-polish` | 307 M | 512 tokens | GLiNER2 sobre mdeberta-v3-base, polaco | Apache 2.0 | Hugging Face |
| `fastino/gliner2-privacy-filter-PII-multi` | no disponible | no disponible | GLiNER2 multilingüe, modelo base del anterior | no disponible | Hugging Face |
| Modelos NER polacos tipo KPWr (p. ej. basados en HerBERT) | no disponible | no disponible | NER supervisado con etiquetas fijas | no disponible | Hugging Face / Clarin-PL |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No es una solución completa de anonimización ni de cumplimiento RGPD: es un componente de detección que debe combinarse con validadores por checksum (PESEL, NIP, REGON, IBAN) y revisión humana.
- Los esquemas largos y las etiquetas no utilizadas reducen precisión y recall; conviene consultar solo el subconjunto de etiquetas relevante para la tarea.
- Los nombres polacos declinados son más difíciles que las formas nominativas.
- `first_name` y `last_name` tienen soporte limitado en comparación con `person`.
- El perfil precision calibrado solo con `calib.jsonl` es muy orientado a recall en CEE-PII (FPR de documento limpio del 41,67%); para documentos de estilo CEE se recomienda el perfil balanced o recalibrar con negativos del dominio.
- Los umbrales del perfil precision quedan cerca de 0,05 para muchos identificadores estructurados porque el conjunto de calibración es fácil para esas etiquetas.
- Los ficheros train-tune y test IOB de KPWr comparten un pequeño número de frases idénticas, por lo que las puntuaciones en KPWr pueden estar ligeramente infladas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos en spans de baja confianza, especialmente con umbrales permisivos.
- Restricciones de licencia: Apache 2.0 permite uso comercial; el dataset KPWr requiere atribución a Clarin-PL / KPWr.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/barpec12/gliner2-privacy-filter-PII-polish
- Modelo base: https://huggingface.co/fastino/gliner2-privacy-filter-PII-multi
- Dataset `klusai/ds-kp-general-pl-50k`: https://huggingface.co/datasets/klusai/ds-kp-general-pl-50k
- Dataset `clarin-pl/kpwr-ner`: https://huggingface.co/datasets/clarin-pl/kpwr-ner
- Librería `gliner2`: `pip install gliner2` (no se proporciona URL en la información disponible)
