# Algimantas/kirtis-v2

## Resumen

`Algimantas/kirtis-v2` es un modelo de clasificación de tokens basado en XLM-RoBERTa-large, especializado en la acentuación del lituano (kirčiavimas). Para cada palabra de una frase, el modelo predice la sílaba tónica y su marca de acento, distribuyendo la predicción entre 37 clases posibles. Lo desarrolla el autor Algimantas como parte del toolkit [`Algiras/kirtis`](https://github.com/Algiras/kirtis), y es un fine-tune del checkpoint [`kristijonas/banano-kirtis-v2`](https://huggingface.co/kristijonas/banano-kirtis-v2).

El modelo resuelve un problema muy concreto del procesado del lituano: la lengua escrita estándar no marca los acentos, pero muchas aplicaciones (síntesis de voz, diccionarios, enseñanza del idioma, normalización fonética) requieren conocer la sílaba tónica y el tono. Con 558,9 millones de parámetros totales, de los que solo 100,8 millones se entrenaron (las capas inferiores quedaron congeladas), kirtis-v2 se presenta como una versión refinada de su predecesor kirtis-v1, con mejoras medidas tanto en acuerdo con el corpus de referencia como en formas fuera de vocabulario.

La relevancia actual del modelo es doble: por un lado, ofrece una precisión de token del 99,61 % sobre transcripciones parlamentarias no vistas (Suite 2), y del 92,06 % en formas aisladas con lemas retenidos (word dev), superando a kirtis-v1 y al modelo base. Por otro, la model card documenta de forma inusualmente transparente las limitaciones del conjunto de evaluación, incluyendo el solapamiento entre el word dev y las frases de entrenamiento (22,5 % de las formas), lo que permite interpretar los resultados con rigor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa-large (transformer encoder), cabeza de token-classification |
| Parametros totales | 558.878.757 |
| Parametros activos | no aplica (no es MoE); 100,8 M entrenados, resto congelado |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors; el repo ocupa 2,3 GB) |
| Idiomas soportados | lituano (lt) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |
| Clases de salida | 37 (sílaba tónica + marca de acento) |
| Pipeline | token-classification |
| Modelo base | kristijonas/banano-kirtis-v2 |
| Dataset de entrenamiento | meldynamics/lt-stressed-corpus + léxico kirtis |
| Descargas | 43 |

## Arquitectura y entrenamiento

El modelo es un encoder XLM-RoBERTa-large con una cabeza de clasificación de tokens que emite 37 etiquetas por palabra (combinaciones de sílaba tónica y marca de acento). Se parte del checkpoint `kristijonas/banano-kirtis-v2` y se entrena únicamente la parte superior (100,8 M de 558,9 M de parámetros); las capas inferiores permanecen congeladas. El entrenamiento se realizó en 3.000 pasos sobre 2 épocas, y se conservó el checkpoint del paso 3.000, seleccionado por la media de exactitud de tokens en el dev de frases y en el dev de palabras.

Los datos de entrenamiento combinan dos fuentes. Por un lado, 35.986 frases deduplicadas de las filas por debajo de 98.000 de `meldynamics/lt-stressed-corpus` (1.057 de ellas convertidas a mayúsculas), con 1.500 frases de dev tomadas de las filas 98.000–99.999; la capa de acentuación de ese corpus es automática y no verificada manualmente, y 302 de 414.195 palabras acentuadas se descartaron por no poder mapearse a una etiqueta legal. Por otro, 12.000 ejemplos adicionales con 143.684 formas aisladas, muestreadas de 306.197 formas del léxico kirtis con un único patrón de acentuación; el inventario de formas proviene de *Assessment Data of the Dictionary of Modern Lithuanian versus Joint Corpora* (V. Dadurkevičius, CLARIN-LT, hdl 20.500.11821/36, CC BY 4.0), sin marcas de acento, y las etiquetas proceden del léxico. El 5 % de los lemas se reservó, con todas sus formas, como word dev. El script de entrenamiento es [`training/train_kirtis_v1.py`](https://github.com/Algiras/kirtis/blob/main/training/train_kirtis_v1.py).

## Capacidades

- Predicción de la sílaba tónica y de la marca de acento (37 clases) para cada palabra de una frase lituana.
- Clasificación de tokens a nivel de palabra con contexto oracional.
- Manejo de palabras en mayúsculas (se entrenó con 1.057 frases convertidas a ALL-CAPS).
- Tratamiento de homógrafos y de palabras no presentes en el léxico (el modelo base ya mostraba buen comportamiento en estas categorías, y kirtis-v2 lo mejora).
- Procesamiento de palabras aisladas además de frases completas (12 palabras por entrada en la evaluación standalone).
- No soporta tool calling, agentes, visión, audio ni generación de texto libre: es exclusivamente un etiquetador de tokens.
- Multilingüe: no; únicamente lituano.

## Casos de uso

- **Síntesis de voz en lituano**: el modelo proporciona la sílaba tónica y el tono necesarios para generar prosodia correcta en un TTS; con un 99,61 % de acuerdo a nivel de token en transcripciones parlamentarias, el número de errores prosódicos por frase es bajo.
- **Diccionarios y herramientas de aprendizaje del lituano**: permite añadir marcas de acentuación automáticamente a entradas léxicas y a textos de ejemplo, algo especialmente útil para estudiantes que necesitan la forma acentuada.
- **Normalización fonética de corpus**: en pipelines de investigación lingüística, kirtis-v2 puede enriquecer corpus sin acentos con la capa de acentuación, usando el modo standalone para listas de formas o el modo frase para texto continuo.
- **Preprocesado para reconocimiento de voz**: la acentuación predicha puede emplearse como característica adicional en el modelado de lenguaje fonético o en la desambiguación de homógrafos durante la transcripción.
- **Edición y corrección de textos lituanos**: integrado en un corrector o en un editor, el modelo puede señalar palabras cuya acentuación es ambigua o proponer la marca correcta según el contexto oracional.
- **Investigación en lingüística computacional del lituano**: el toolkit `Algiras/kirtis` y el modelo permiten reproducir los experimentos de la model card (Suites 1–3) y comparar con el léxico, LitLat-BERT y las versiones anteriores.
- **Generación de material didáctico**: a partir de un texto plano, el modelo produce la versión acentuada para ejercicios, transcripciones y materiales de enseñanza del lituano.

## Benchmarks y rendimiento

Los resultados publicados en la model card se agrupan en tres suites. La Suite 2 mide el acuerdo con la capa automática de acentuación de `meldynamics/lt-stressed-corpus` sobre 7.138 frases y 80.222 tokens de 5 documentos (filas desde 100.000), es decir, documentos no vistos del mismo género (transcripciones parlamentarias). Es acuerdo, no exactitud contra referencia humana.

| Sistema | Acuerdo por token | IC 95% | Errores | Frases completas | ECE |
|---|---|---|---|---|---|
| Lexicon-Only | 78.058/80.222 (97,30 %) | 97,19–97,41 | 2.164 | 5.406/7.138 (75,74 %) | 0,0514 |
| LitLat-BERT ONNX | 71.788/80.222 (89,49 %) | 89,27–89,70 | 8.434 | 2.609/7.138 (36,55 %) | 0,0701 |
| Banano-kirtis-v2 | 78.628/80.222 (98,01 %) | 97,91–98,11 | 1.594 | 5.740/7.138 (80,41 %) | 0,0169 |
| kirtis-v1 (standalone) | 79.909/80.222 (99,61 %) | 99,56–99,65 | 313 | 6.840/7.138 (95,83 %) | 0,0020 |
| kirtis-v2 (standalone) | 79.909/80.222 (99,61 %) | 99,56–99,65 | 313 | 6.838/7.138 (95,80 %) | 0,0019 |
| kirtis Ensemble | 79.882/80.222 (99,58 %) | 99,53–99,62 | 340 | 6.814/7.138 (95,46 %) | 0,0061 |
| kirtis Ensemble (kirtis-v1) | 79.949/80.222 (99,66 %) | 99,62–99,70 | 273 | 6.872/7.138 (96,27 %) | 0,0045 |
| kirtis Ensemble (kirtis-v2) | 79.947/80.222 (99,66 %) | 99,61–99,70 | 275 | 6.869/7.138 (96,23 %) | 0,0044 |

Desglose por clase de token y estrato léxico (acuerdo %, con el recuento en la cabecera):

| Sistema | Palabras regulares (79.031) | ALL-CAPS (87) | Sin marca (1.104) | Homógrafos (6.650) | Fuera de léxico (2.500) |
|---|---|---|---|---|---|
| Lexicon-Only | 97,38 | 88,51 | 92,66 | 88,71 | 51,92 |
| LitLat-BERT ONNX | 89,80 | 0,00 | 74,18 | 85,85 | 73,56 |
| Banano-kirtis-v2 | 98,10 | 0,00 | 99,55 | 99,55 | 93,12 |
| kirtis-v1 (standalone) | (datos truncados en la model card) | — | — | — | — |

En el word dev (lemas retenidos fuera de la lista de palabras, 4.795 formas) el checkpoint conservado alcanza 4.419/4.795 (92,16 %), frente a 4.324/4.795 (90,18 %) del modelo base. La model card advierte que este word dev no es vocabulario no visto: 3.539 de sus 15.707 formas (22,5 %) aparecen también en las 36.000 frases de entrenamiento. En la evaluación standalone con 12 palabras aisladas por entrada (4.800 formas puntuadas, incluyendo algunas que la métrica interna del script de entrenamiento excluye):

| Sistema | Todas las formas puntuadas | Formas presentes en frases de entrenamiento | Formas no presentes |
|---|---|---|---|
| Banano-kirtis-v2 | 4.324/4.800 (90,08 %) | 1.048/1.080 (97,04 %) | 3.276/3.720 (88,06 %) |
| kirtis-v1 | 4.307/4.800 (89,73 %) | 1.053/1.080 (97,50 %) | 3.254/3.720 (87,47 %) |
| kirtis-v2 | 4.419/4.800 (92,06 %) | 1.055/1.080 (97,69 %) | 3.364/3.720 (90,43 %) |

Las comparaciones pareadas usan la prueba exacta de McNemar y bootstrap por clúster de frases; los p-valores no se ajustan por comparaciones múltiples. Las filas desde 100.000 (Suite 2) y la referencia acentuada manualmente (Suite 3) no se usaron para entrenar ni para elegir el checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 2,3 GB en safetensors, lo que corresponde aproximadamente a 2,2 GB en fp32 para 558,9 M de parámetros; en fp16 serían unos 1,1 GB. Con overhead de activaciones y tokenizer, un presupuesto de 3–4 GB de VRAM es suficiente para lotes moderados.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 3060/4060 o superior es más que suficiente. Para procesar grandes volúmenes, A100, H100 o L4 aportan mayor throughput.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1660 6 GB, RTX 3050 8 GB, RTX 4090, etc.). También es viable en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` con `AutoModelForTokenClassification`; exportación a ONNX (el toolkit incluye un runner de benchmarks y LitLat-BERT se evaluó en ONNX); servidores de inferencia tipo TGI o vLLM para encoder-only no son el caso de uso típico, pero `transformers` + `pipeline("token-classification")` cubre la mayoría de escenarios. No se documentan pesos GGUF ni soporte de llama.cpp/Ollama.
- Latencia y throughput: no disponibles en la información proporcionada. Al ser un encoder de 558,9 M de parámetros con contexto corto, la latencia por frase debería ser de decenas de milisegundos en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Acuerdo token (Suite 2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| kirtis-v2 (este) | 558,9 M (100,8 M entrenados) | no disponible | Acentuación lituana (37 clases) | 99,61 % | CC-BY-4.0 | Hugging Face |
| kirtis-v1 | no disponible | no disponible | Acentuación lituana | 99,61 % | no disponible | Hugging Face (vía toolkit) |
| Banano-kirtis-v2 | 558,9 M | no disponible | Acentuación lituana | 98,01 % | CC-BY-4.0 | Hugging Face |
| LitLat-BERT ONNX | no disponible | no disponible | Acentuación lituana (variante) | 89,49 % | no disponible | ONNX |
| Lexicon-Only | no aplica | no aplica | Léxico de acentuación | 97,30 % | no disponible | Toolkit |

La comparación relevante es con kirtis-v1: ambos empatan en acuerdo por token en la Suite 2 (99,61 %), pero kirtis-v2 mejora en el word dev standalone (92,06 % frente a 89,73 %) y en formas no presentes en las frases de entrenamiento (90,43 % frente a 87,47 %). Frente al modelo base, la mejora es clara en todas las métricas. El ensemble del toolkit (léxico + dos modelos) alcanza el 99,66 % por token, ligeramente por encima de kirtis-v2 en solitario.

## Limitaciones y advertencias

- **Referencia automática, no humana**: la Suite 2 mide acuerdo con la capa automática de acentuación del corpus, no exactitud contra anotación humana verificada; los errores reales pueden ser mayores.
- **Solapamiento del word dev**: el word dev no es vocabulario no visto; el 22,5 % de sus formas aparecen en las frases de entrenamiento y las etiquetas del léxico provienen en gran parte del mismo corpus, lo que infla las cifras.
- **Dominio limitado**: la evaluación principal se hace sobre transcripciones parlamentarias; el rendimiento en otros géneros (literario, técnico, coloquial) no está medido.
- **Idioma único**: solo lituano; no se debe usar con otras lenguas bálticas ni con texto multilingüe.
- **37 clases cerradas**: 302 de 414.195 palabras acentuadas del corpus se descartaron por no poder mapearse a una etiqueta legal; el modelo no puede emitir marcas fuera de ese conjunto.
- **Riesgo de alucinación**: al ser un etiquetador, no genera texto libre, pero puede asignar una acentuación incorrecta a palabras desconocidas u homógrafos; la categoría "fuera de léxico" es la más débil (93,12 % en el modelo base, sin dato desglosado para kirtis-v2 en la información disponible).
- **Licencia CC-BY-4.0**: permite uso comercial con atribución; conviene revisar también la licencia del modelo base (`kristijonas/banano-kirtis-v2`, CC-BY-4.0) y del corpus y léxico de origen.
- **Sin soporte documentado de cuantización**: no hay pesos GGUF ni recetas de cuantización publicadas; el despliegue en entornos con restricciones de memoria requiere exportación propia.
- **Contexto no documentado**: la longitud máxima de secuencia no se especifica en la model card; XLM-RoBERTa-large admite hasta 512 tokens, pero conviene verificarlo antes de procesar documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Algimantas/kirtis-v2
- Modelo base: https://huggingface.co/kristijonas/banano-kirtis-v2
- Toolkit `Algiras/kirtis`: https://github.com/Algiras/kirtis
- Script de entrenamiento: https://github.com/Algiras/kirtis/blob/main/training/train_kirtis_v1.py
- Runner de benchmarks: https://github.com/Algiras/kirtis/blob/main/benchmarks/runner.py
- Dataset de entrenamiento: https://huggingface.co/datasets/meldynamics/lt-stressed-corpus
- Inventario de formas (Dadurkevičius, CLARIN-LT): https://hdl.handle.net/20.500.11821/36
- Paper asociado: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
