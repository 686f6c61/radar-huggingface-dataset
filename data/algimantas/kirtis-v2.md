# Algimantas/kirtis-v2

## Resumen

Kirtis-v2 es un modelo de clasificación de tokens basado en XLM-RoBERTa-large, especializado en la acentuación del lituano (*kirčiavimas*). Para cada palabra de una frase predice la sílaba tónica y su marca acentual dentro de un conjunto de 37 clases posibles. Lo desarrolla el autor Algimantas como parte del toolkit [`Algiras/kirtis`](https://github.com/Algiras/kirtis), y se presenta como una evolución afinada de [`kristijonas/banano-kirtis-v2`](https://huggingface.co/kristijonas/banano-kirtis-v2).

El modelo parte de un backbone XLM-RoBERTa-large de 558,9 millones de parámetros, de los cuales solo se entrenaron 100,8 millones (las capas inferiores quedaron congeladas). Se entrena sobre el corpus `meldynamics/lt-stressed-corpus` y sobre un inventario de formas aisladas derivado del léxico de *kirtis*, con un total de 35.986 frases y 12.000 ejemplos de palabras aisladas.

Su relevancia es acotada pero clara: resuelve una tarea lingüística muy específica (la marcación del acento tonal lituano) con una precisión alta en la reproducción de la capa de estrés del corpus de referencia, y está pensado para integrarse en pipelines de procesamiento del lituano escrito, no como un modelo generativo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa-large) para token classification |
| Parámetros totales | 558.878.757 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | lituano (lt) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder XLM-RoBERTa-large adaptado a clasificación de tokens con 37 etiquetas (sílaba tónica y marca acentual). Se afinó desde el checkpoint `kristijonas/banano-kirtis-v2`, congelando las capas inferiores y entrenando 100,8 de los 558,9 millones de parámetros.

Los datos de entrenamiento combinan dos fuentes. Por un lado, 35.986 frases deduplicadas de las filas anteriores a 98.000 de `meldynamics/lt-stressed-corpus`, de las cuales 1.057 se convirtieron a mayúsculas; el conjunto de desarrollo usa 1.500 frases de las filas 98.000 a 99.999. La capa de estrés de ese corpus es automática y no está verificada manualmente. Por otro lado, 12.000 ejemplos adicionales con 143.684 formas de palabra aisladas, muestreadas de 306.197 formas del léxico *kirtis* con un único patrón acentual, usando el inventario de formas de *Assessment Data of the Dictionary of Modern Lithuanian versus Joint Corpora* (Dadurkevičius, CLARIN-LT).

El entrenamiento se ejecutó durante 3.000 pasos en 2 épocas, y se conservó el checkpoint del paso 3.000 seleccionado por la media de exactitud de tokens en el dev de frases y en el dev de palabras. El script de entrenamiento está publicado en el repositorio del toolkit.

## Capacidades

- Clasificación de tokens a nivel de palabra para la acentuación lituana: predice sílaba tónica y marca acentual (37 clases).
- Procesamiento de frases completas (anotación contextual) y de palabras aisladas (hasta 12 palabras por entrada en la evaluación independiente).
- Manejo de palabras en mayúsculas (se entrenó con 1.057 frases convertidas a ALL-CAPS).
- Distinción de homógrafos y palabras no presentes en el léxico, con rendimiento medido por estrato.
- Capacidad multilingüe: limitada al lituano; no se documentan otros idiomas.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento; es un modelo discriminativo, no generativo.

## Casos de uso

- Anotación automática de corpus lituanos: aplicar el modelo sobre textos sin marcar para generar una capa de acentuación utilizable en estudios lingüísticos y en la construcción de recursos.
- Enriquecimiento de diccionarios y léxicos: dado un inventario de formas, predecir el patrón acentual de formas nuevas o no cubiertas por el léxico y revisar manualmente solo las de baja confianza.
- Preprocesado para TTS en lituano: la marca acentual y la sílaba tónica son información necesaria para una síntesis de voz correcta; el modelo puede alimentar el front-end fonético.
- Herramientas de aprendizaje de lituano: generar ejercicios de acentuación o verificar las respuestas del estudiante comparando con la predicción del modelo.
- Corrección y control de calidad de anotaciones: detectar discrepancias entre la capa de estrés de un corpus y la predicción del modelo para priorizar la revisión humana.
- Búsqueda y recuperación con sensibilidad al acento: normalizar o indexar formas acentuadas para motores de búsqueda en lituano que necesiten distinguir homógrafos.
- Integración en pipelines de PLN: como componente de token classification en flujos de procesamiento del lituano (junto a lematización o etiquetado morfológico).

## Benchmarks y rendimiento

Resultados publicados en la model card. Las comparaciones por pares usan test exacto de McNemar y bootstrap por conglomerados de frase; los intervalos son Wilson al 95%.

Dev de frases y dev de palabras (selección de checkpoint):

| Checkpoint | Tokens dev frase | Frases dev | ECE | Dev de palabras (lemas excluidos) |
|---|---|---|---|---|
| banano-kirtis-v2 (antes) | 17.033/17.220 (98,91%) | 1.324/1.500 (88,27%) | 0,0097 | 4.324/4.795 (90,18%) |
| kirtis-v2 (paso 3.000) | 17.183/17.220 (99,79%) | 1.465/1.500 (97,67%) | 0,0018 | 4.419/4.795 (92,16%) |

Evaluación independiente de palabras aisladas (argmax, 12 palabras por entrada):

| Sistema | Todas las formas | Formas en frases de entrenamiento | Formas no vistas |
|---|---|---|---|
| banano-kirtis-v2 | 4.324/4.800 (90,08%) | 1.048/1.080 (97,04%) | 3.276/3.720 (88,06%) |
| kirtis-v1 | 4.307/4.800 (89,73%) | 1.053/1.080 (97,50%) | 3.254/3.720 (87,47%) |
| kirtis-v2 | 4.419/4.800 (92,06%) | 1.055/1.080 (97,69%) | 3.364/3.720 (90,43%) |

Acuerdo con la capa de estrés del corpus (Suite 2: 7.138 frases, 80.222 tokens, documentos no vistos):

| Sistema | Acuerdo por token | IC 95% | Errores | Frases completas | IC 95% | ECE |
|---|---|---|---|---|---|---|
| Lexicon-Only | 78.058/80.222 (97,30%) | 97,19–97,41 | 2.164 | 5.406/7.138 (75,74%) | 74,73–76,72 | 0,0514 |
| LitLat-BERT ONNX | 71.788/80.222 (89,49%) | 89,27–89,70 | 8.434 | 2.609/7.138 (36,55%) | 35,44–37,67 | 0,0701 |
| banano-kirtis-v2 | 78.628/80.222 (98,01%) | 97,91–98,11 | 1.594 | 5.740/7.138 (80,41%) | 79,48–81,32 | 0,0169 |
| kirtis-v1 | 79.909/80.222 (99,61%) | 99,56–99,65 | 313 | 6.840/7.138 (95,83%) | 95,34–96,27 | 0,0020 |
| kirtis-v2 | 79.909/80.222 (99,61%) | 99,56–99,65 | 313 | 6.838/7.138 (95,80%) | 95,31–96,24 | 0,0019 |
| kirtis Ensemble | 79.882/80.222 (99,58%) | 99,53–99,62 | 340 | 6.814/7.138 (95,46%) | 94,95–95,92 | 0,0061 |
| kirtis Ensemble (v1) | 79.949/80.222 (99,66%) | 99,62–99,70 | 273 | 6.872/7.138 (96,27%) | 95,81–96,69 | 0,0045 |
| kirtis Ensemble (v2) | 79.947/80.222 (99,66%) | 99,61–99,70 | 275 | 6.869/7.138 (96,23%) | 95,76–96,65 | 0,0044 |

Desglose por estrato de léxico (acuerdo %; recuento en la cabecera): palabras regulares (79.031), ALL-CAPS (87), sin marca (1.104), homógrafos (6.650) y no presentes en el léxico (2.500):

| Sistema | Regulares | ALL-CAPS | Sin marca | Homógrafos | Fuera de léxico |
|---|---|---|---|---|---|
| Lexicon-Only | 97,38 | 88,51 | 92,66 | 88,71 | 51,92 |
| LitLat-BERT ONNX | 89,80 | 0,00 | 74,18 | 85,85 | 73,56 |
| banano-kirtis-v2 | 98,10 | 0,00 | 99,55 | 99,55 | 93,12 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia de orden de magnitud, un encoder de 558,9 M de parámetros en fp16 requiere alrededor de 1,1 GB solo para pesos; en fp32, unos 2,2 GB, a lo que hay que sumar activaciones y memoria del runtime.
- GPU recomendadas: no se especifican. Cualquier GPU con al menos unos pocos GB de VRAM debería poder alojar los pesos; para lotes grandes conviene una GPU de datacenter (A100, H100) o una consumer de gama alta (RTX 4090, RTX 3090).
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU moderna con 8 GB o más, aunque el dato no está confirmado en la información disponible.
- Opciones de despliegue: al ser un modelo de token classification de Hugging Face Transformers, es desplegable con la librería `transformers` (pipeline `token-classification`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que están orientadas a modelos generativos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Acuerdo token (Suite 2) | Licencia |
|---|---|---|---|---|---|
| kirtis-v2 | XLM-RoBERTa-large, token classification | 558,9 M | no disponible | 99,61% | CC-BY-4.0 |
| kirtis-v1 | XLM-RoBERTa-large, token classification | no disponible | no disponible | 99,61% | no disponible |
| banano-kirtis-v2 | XLM-RoBERTa-large, token classification | no disponible | no disponible | 98,01% | CC-BY-4.0 |
| LitLat-BERT ONNX | BERT lituano, token classification | no disponible | no disponible | 89,49% | no disponible |

Kirtis-v2 mejora a su modelo base (banano-kirtis-v2) tanto en el dev de frases (99,79% frente a 98,91%) como en el dev de palabras (92,16% frente a 90,18%) y en el acuerdo sobre documentos no vistos (99,61% frente a 98,01%). Frente a kirtis-v1, el rendimiento es prácticamente idéntico en la Suite 2, aunque v2 es algo mejor en formas no vistas del dev de palabras (90,43% frente a 87,47%).

## Limitaciones y advertencias

- La capa de estrés del corpus de entrenamiento es automática y no está verificada manualmente; el modelo aprende a reproducir esa anotación, no una verdad lingüística validada por expertos.
- El acuerdo del 99,61% en la Suite 2 mide concordancia con la capa automática del corpus en un único género (transcripciones parlamentarias), no exactitud real.
- El dev de palabras no es vocabulario no visto: 3.539 de sus 15.707 formas (22,5%) aparecen también en las 36.000 frases de entrenamiento, y sus etiquetas provienen de un léxico construido en gran parte sobre el mismo corpus.
- El rendimiento cae en palabras fuera del léxico (51,92% en Lexicon-Only, 93,12% en banano-kirtis-v2) y en palabras ALL-CAPS (0,00% en banano-kirtis-v2; no se publica el dato de kirtis-v2 en ese estrato).
- Solo cubre lituano; no se documenta soporte para otros idiomas.
- No es un modelo generativo: no sirve para generación de texto, código, matemáticas, tool calling ni agentes.
- Licencia CC-BY-4.0: permite uso comercial con atribución; conviene revisar los términos exactos antes de integrarlo en producción.
- No se publican datos de latencia, throughput ni requisitos de hardware; habría que medirlos en el entorno de destino.
- Riesgo de sobreajuste a la anotación automática del corpus y de degradación en géneros textuales distintos del parlamentario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Algimantas/kirtis-v2
- Modelo base: https://huggingface.co/kristijonas/banano-kirtis-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/meldynamics/lt-stressed-corpus
- Toolkit kirtis (GitHub): https://github.com/Algiras/kirtis
- Script de entrenamiento: https://github.com/Algiras/kirtis/blob/main/training/train_kirtis_v1.py
- Runner de benchmarks: https://github.com/Algiras/kirtis/blob/main/benchmarks/runner.py
- Inventario de formas (Dadurkevičius, CLARIN-LT): https://hdl.handle.net/20.500.11821/36
