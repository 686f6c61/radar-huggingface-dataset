# anujs/role-verifier-offer-small

## Resumen

role-verifier-offer-small es un cross-encoder de 142 millones de parámetros desarrollado por el usuario anujs, afinado a partir de `cross-encoder/nli-deberta-v3-small` (revisión `fa28048`). Su tarea es puntuar si un fragmento candidato marcado dentro de un documento corresponde al rol descrito en lenguaje natural. Está diseñado para un esquema fijo de carta de oferta con 13 campos, incluyendo pares que se confunden con facilidad: empleador frente a agencia de reclutamiento, hiring manager frente a firmante, aceptación frente a fecha límite del documento, y bonus de incorporación frente a ayuda por mudanza.

El modelo resuelve un problema de extracción de información con abstención: recibe una descripción de campo y unos 400 caracteres de contexto con el candidato marcado entre comillas angulares, y devuelve dos logits donde la etiqueta 1 indica que el candidato tiene el rol descrito. La pipeline de referencia puntúa cada ocurrencia de cada candidato del mismo tipo, se queda con la mejor y devuelve "sin coincidencia" cuando la puntuación cae por debajo de un umbral calibrado (0,97 en la pipeline de referencia con candidatos tipados de GLiNER2.5).

Es relevante ahora porque su autor publica una evaluación honesta y comparativa frente a LLMs locales de 4 a 9B, mostrando dónde gana (abstención, velocidad mediana en CPU) y dónde pierde (recall en cartas reales de la SEC, donde los LLMs locales le sacan 0,2 a 0,4 de F1). Es una release de investigación, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en DeBERTa-v2 (fine-tune de `cross-encoder/nli-deberta-v3-small`) |
| Parametros totales | 141.896.450 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de inferencia usa `max_length=256` con truncado `longest_first` |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 0,6 GB) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder de dos entradas: la descripción del campo en lenguaje natural y un fragmento de documento de unos 400 caracteres con el candidato marcado con comillas angulares. Sobre la arquitectura DeBERTa-v2 del modelo base, se añade una cabeza de clasificación binaria que produce dos logits. El modelo base es `cross-encoder/nli-deberta-v3-small`, ya entrenado para inferencia de lenguaje natural, lo que aporta una inicialización útil para comparar descripciones con pasajes.

El entrenamiento se realizó sobre 40.000 pares (9.135 positivos) generados a partir de 960 cartas de oferta sintéticas del generador G1, organizadas en familias de contraste con variantes base, intercambiadas y ausentes. Para cada campo se usaron siete descripciones de entrenamiento, disjuntas de las de evaluación; el par entrenamiento/evaluación más cercano tiene similitud Jaccard de 0,67. Los ajustes fueron 2 épocas, learning rate 3e-5, batch 16, semilla 0, sobre Apple M5 Pro (MPS) en 1.643 segundos. No se documenta RLHF ni DPO.

## Capacidades

- Clasificación binaria de pares (descripción de rol, contexto con candidato marcado): devuelve logits de dos clases donde la etiqueta 1 indica que el candidato cumple el rol descrito.
- Extracción de información con abstención: la pipeline de referencia combina candidatos tipados de GLiNER2.5 con el verifier y devuelve "sin coincidencia" cuando la mejor puntuación no supera el umbral calibrado (0,97 en la configuración de referencia).
- Resolución de roles confundibles en un esquema fijo de 13 campos de carta de oferta, incluyendo empleador frente a agencia de reclutamiento, hiring manager frente a firmante, aceptación frente a fecha límite del documento y bonus de incorporación frente a ayuda por mudanza.
- Selección de la ocurrencia correcta cuando un valor aparece varias veces en la carta: en el conjunto de prueba sintético eligió la ocurrencia portadora del rol en 1.854 de 1.854 casos.
- Capacidad multilingüe: no disponible; el modelo está declarado solo para inglés.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento extendido: es un clasificador de pares, no un modelo generativo.

## Casos de uso

- Extracción estructurada de cartas de oferta en pipelines de RRHH: el modelo puntúa cada candidato propuesto por un extractor de entidades tipado y se queda con el mejor por campo, abstiniéndose cuando la puntuación es baja. Es adecuado porque reduce los falsos positivos en campos ausentes (tasa de 0,080 frente a 0,661 del baseline GLiNER2.5-base en el test sintético).
- Verificación de campos en documentos con roles confundibles: para pares como empleador frente a agencia de reclutamiento o hiring manager frente a firmante, el cross-encoder compara la descripción del campo con el contexto marcado y discrimina entre candidatos del mismo tipo.
- Filtrado previo en pipelines de alto volumen en CPU: con latencia mediana de 0,74 s por carta y p95 de 3,63 s en CPU con el proponente tipado, sirve como primera pasada barata antes de invocar un LLM local de mayor tamaño.
- Anotación asistida en investigación sobre extracción de información: el autor publica el pipeline de referencia en el repositorio `nlu-regex` (`next_v2/experiment/verify.py`), lo que permite reproducir la evaluación y comparar contra baselines generativos.
- Selección de la ocurrencia correcta cuando un valor aparece repetido en el documento: el modelo acertó en 1.854 de 1.854 casos del test sintético, por lo que es útil en cartas donde el mismo nombre o fecha aparece en varios contextos.
- Componente de abstención en sistemas de extracción con umbral calibrado: la salida de dos logits permite fijar un umbral sobre datos de calibración y devolver "sin coincidencia" en lugar de forzar una extracción, algo crítico en documentos donde faltan campos.

## Benchmarks y rendimiento

Resultados medidos localmente por el autor sobre un test sintético de un generador distinto (G2), con umbral congelado en calibración:

| Pipeline | Recall | Peor de 7 descripciones | Falsos positivos en campos ausentes | F1 |
|---|---|---|---|---|
| GLiNER2.5-base (baseline) | 0,867 | 0,846 | 0,661 | 0,842 |
| GLiFormer 0.4B v1.5 (baseline, añadido 2026-12-04) | 0,771 | 0,689 | 0,502 | 0,795 |
| Candidatos tipados GLiNER + este verifier | 0,862 | 0,781 | 0,080 | 0,905 |
| Qwen3-0.6B afinado con los mismos datos, generativo (añadido 2026-12-05) | 0,963 | 0,948 | 0,013 | 0,972 |

Comparativa con LLMs locales en el mismo test (añadido 2026-12-01):

| Sistema | Recall | Peor descripción | Falsos positivos en ausentes | F1 | p50 / p95 s por carta |
|---|---|---|---|---|---|
| Candidatos tipados + este verifier (CPU) | 0,862 | 0,781 | 0,080 | 0,905 | 0,74 / 3,63 |
| qwen3.5:9b, extracción de carta completa (Ollama, GPU) | 0,960 | 0,937 | 0,185 | 0,953 | 8,27 / 10,38 |
| gemma4:e4b, extracción de carta completa | 0,929 | 0,891 | 0,390 | 0,909 | 3,58 / 4,30 |
| ministral-3:8b, eligiendo entre los mismos candidatos | 0,813 | 0,782 | 0,186 | 0,846 | 7,09 / 20,60 |

Cartas de oferta reales de la SEC (20 cartas EX-10 de 8-K, una por empresa, 2017 o posterior, descripción d1; etiquetas redactadas por Claude y revisadas por el autor, sin segundo anotador):

| Sistema | Recall | Falsos positivos en ausentes | F1 |
|---|---|---|---|
| Verifier de 142M (candidatos tipados, t=0,97) | 0,314 | 0,060 | 0,375 |
| Qwen3-0.6B afinado, tal cual | 0,440 | 0,179 | 0,484 |
| GLiNER2.5-base | 0,497 | 0,762 | 0,424 |
| qwen3.5:9b, extracción de carta completa | 0,766 | 0,071 | 0,759 |
| gemma4:e4b, extracción de carta completa | 0,771 | 0,155 | 0,750 |
| qwen3.5:4b, extracción de carta completa | 0,720 | 0,071 | 0,730 |
| ministral-3:8b, extracción de carta completa | 0,691 | 0,095 | 0,680 |

El autor señala que aceptar el valor en cualquier ocurrencia en lugar del span etiquetado eleva el recall como máximo 0,14 y no cambia el ranking, por lo que la diferencia no es un artefacto de puntuación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 141,9 millones de parámetros y pesos en safetensors, el repo ocupa 0,6 GB; la inferencia en CPU es viable y el autor reporta p50 de 0,74 s y p95 de 3,63 s por carta en CPU con 4 hilos usando el proponente tipado.
- GPU recomendadas: no disponibles en la model card. El autor entrenó en Apple M5 Pro con MPS; no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, por tamaño (142M parámetros), aunque no se documentan mediciones concretas en tarjetas como RTX 4090.
- Opciones de despliegue: el ejemplo de la model card usa `transformers` con `AutoTokenizer` y `AutoModelForSequenceClassification`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: p50 de 0,74 s y p95 de 3,63 s por carta en CPU con 4 hilos y el proponente tipado de GLiNER2.5, según la tabla comparativa del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| role-verifier-offer-small (este modelo) | 141,9M | No disponible (ejemplo con max_length=256) | Cross-encoder de verificación con abstención | Apache 2.0 | Hugging Face |
| cross-encoder/nli-deberta-v3-small (modelo base) | No disponible | No disponible | Cross-encoder NLI | No disponible | Hugging Face |
| GLiNER2.5-base | No disponible | No disponible | Extractor de entidades tipadas | No disponible | Usado como baseline por el autor |
| GLiFormer 0.4B v1.5 | ~0,4B | No disponible | Baseline de extracción | No disponible | Usado como baseline por el autor |
| Qwen3-0.6B afinado (role-gen-qwen3-0.6b-offer) | ~0,6B | No disponible | Generativo, afinado con los mismos datos | No disponible | Hugging Face (`nirmimite/role-gen-qwen3-0.6b-offer`) |

En el test sintético G2, el verifier de 142M obtiene F1 de 0,905 frente a 0,842 de GLiNER2.5-base y 0,795 de GLiFormer 0.4B v1.5, con una tasa de falsos positivos en campos ausentes de 0,080 frente a 0,661 y 0,502 respectivamente. El Qwen3-0.6B afinado con los mismos datos supera al verifier en todas las métricas del test sintético (F1 de 0,972). En cartas reales de la SEC, el verifier cae a F1 de 0,375 y queda por detrás de los LLMs locales de 4 a 9B (F1 entre 0,680 y 0,759).

## Limitaciones y advertencias

- No transfiere a campos no vistos: al dejar un par de campos fuera del entrenamiento, el recall de ese par cayó a aproximadamente 0,2.
- Se degrada con estilos de escritura nuevos: en un conjunto piloto con estilo distinto, el recall fue de 0,46, con una tasa baja de falsos positivos de 0,019.
- No transfiere a otros tipos de documento: en fechas de contratos de CUAD, el recall fue de 0,33.
- Entrenado solo con datos sintéticos: la model card afirma que no hay evaluación en cartas de oferta reales, aunque el autor publica más adelante una evaluación en 20 cartas reales de la SEC con F1 de 0,375; las etiquetas de esa evaluación fueron redactadas por Claude y revisadas por el autor, sin segundo anotador.
- En cartas reales de la SEC, los LLMs locales de 4 a 9B superan al verifier por 0,2 a 0,4 de F1, y qwen3.5:9b tiene una tasa de falsos positivos en campos ausentes (0,071) cercana a la del verifier (0,060).
- Licencia Apache 2.0: permite uso comercial, pero la release está marcada como investigación y el autor no documenta garantías de producción.
- Idioma: solo inglés; no hay evaluación en otros idiomas.
- Contexto: la model card no documenta la longitud máxima de contexto del modelo; el ejemplo usa 256 tokens con truncado `longest_first`, lo que puede recortar contexto en documentos largos.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: al ser un clasificador binario con abstención por umbral, el riesgo se traslada a la calibración del umbral; un umbral mal elegido produce falsos positivos o falsos negativos, no texto inventado.

## Enlaces

- Hugging Face: https://huggingface.co/anujs/role-verifier-offer-small
- Modelo base: https://huggingface.co/cross-encoder/nli-deberta-v3-small
- Dataset de entrenamiento: https://huggingface.co/datasets/nirmimite/role-contrast-offer-letters
- Baseline generativo afinado: https://huggingface.co/nirmimite/role-gen-qwen3-0.6b-offer
- Repositorio del pipeline de referencia: https://github.com/asadani/nlu-regex (script `next_v2/experiment/verify.py` y `edgar_prep.py` para descargar las cartas de la SEC desde EDGAR)
