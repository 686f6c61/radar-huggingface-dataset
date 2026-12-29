# naturalis/OMNIDNA-ITS

## Resumen

OMNIDNA-ITS es un modelo de clasificación taxonómica de hongos basado en secuencias de la región ITS2 del ADN ribosomal, desarrollado por el Naturalis Biodiversity Center. Se construye sobre el encoder genómico Omni-DNA-20M (de zehui127) mediante fine-tuning supervisado y una cabeza de clasificación multi-nivel (MultiHeadTaxonomyModel) que predice simultáneamente cinco rangos taxonómicos: phylum, class, order, family y genus.

El modelo resuelve el problema de la asignación taxonómica jerárquica de hongos a partir de secuencias de ITS2, una tarea central en estudios de biodiversidad y metabarcoding ambiental. Frente a clasificadores taxonómicos tradicionales basados en alineamiento (como BLAST o clasificadores k-mer), emplea un transformer preentrenado sobre ADN, lo que permite capturar patrones de secuencia sin necesidad de alineamiento explícito y con una ventana de hasta 1024 tokens.

Es relevante porque combina un encoder genómico compacto (20M parámetros) con un dataset curado de más de 100.000 secuencias procedentes de UNITE, alcanzando métricas altas en rangos superiores (99,86 % de accuracy en phylum) y manteniendo un rendimiento razonable en genus (92,29 %), lo que lo hace viable para despliegue en infraestructura modesta. El modelo se publica bajo licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder transformer (Omni-DNA-20M) con cabeza de clasificación multi-nivel (MultiHeadTaxonomyModel) |
| Parámetros totales | 20M en el encoder base; parámetros adicionales de las cabezas no disponibles |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (max_seq_length usado en fine-tuning) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (etiqueta de la model card); entrada basada en secuencias ACGT |
| Licencia | MIT |
| Formato de pesos | PyTorch checkpoint (`omnidna_ITS.pt`, diccionario con `model_state_dict`, `encoder_name`, `num_classes_per_level`, `encoder_revision`) y `labelencoders.json` |

## Arquitectura y entrenamiento

El modelo envuelve el encoder Omni-DNA-20M en una clase personalizada `MultiHeadTaxonomyModel`, que requiere `trust_remote_code=True` para cargar el tokenizador y el modelo base. La cabeza multi-cabeza emite predicciones independientes para los cinco rangos taxonómicos (phylum, class, order, family, genus), con un número de clases por nivel definido en `num_classes_per_level` y mapeos deterministas de nombres a índices en `labelencoders.json`. El entorno requiere Python 3.10, `torch>=2.2,<2.5`, `transformers>=4.46`, `accelerate>=1.1` y `einops`.

El entrenamiento parte de un dataset curado derivado de UNITE (snapshot del 19 de febrero de 2025): de 1.500.000 registros brutos se eliminaron 27.694 entradas no fúngicas y se extrajo la subregión ITS2 mediante recorte con cebadores fITS7 (GTGARTCATCGAATCTTTG) e ITS4 (TCCTCCGCTTATTGATATGC), permitiendo hasta dos mismatches. Las secuencias se normalizaron a bases ACGT en mayúsculas, se filtraron con un máximo del 5 % de bases ambiguas y se limpiaron con el formato `default_v1`, obteniendo 199.126 secuencias fúngicas curadas que abarcan 18 phyla, 74 clases, 255 órdenes, 731 familias, 3.373 géneros y 15.146 especies. Tras deduplicación exacta (76.841 hashes únicos) y descarte de 7.632 hashes con anotaciones conflictivas (`conflict_policy: drop`), el conjunto sin conflictos quedó en 102.075 secuencias, particionadas por muestreo estratificado a nivel de familia en entrenamiento (81.123; 79,47 %), validación (9.744; 9,55 %) y test (11.208; 10,98 %). El fine-tuning se realizó durante 10 épocas con `max_seq_length=1024`.

## Capacidades

- Clasificación taxonómica jerárquica de secuencias ITS2 de hongos en cinco rangos simultáneos (phylum, class, order, family, genus).
- Predicción determinista mediante mapeos de etiquetas incluidos en el repositorio.
- Procesamiento de secuencias de ADN normalizadas (bases ACGT, hasta 1024 tokens).
- Integración como pipeline reproducible de MLOps mediante el repositorio `naturalis-taxonomy-classifier-mlops`.
- Carga mediante `transformers` y `trust_remote_code=True`, compatible con PyTorch y `accelerate`.
- No soporta generación de texto, tool calling, agentes ni capacidades multimodales: es un clasificador, no un modelo generativo conversacional.

## Casos de uso

- Metabarcoding ambiental: clasificar amplicones ITS2 obtenidos de muestras de suelo, agua o aire para caracterizar comunidades fúngicas a nivel de género, aprovechando la ventana de 1024 tokens y la predicción multi-rango en una sola pasada.
- Monitorización de biodiversidad fúngica: procesar conjuntos de secuencias de estudios ecológicos para asignar taxonomía estandarizada y alimentar bases de datos de biodiversidad del tipo UNITE.
- Control de calidad de anotaciones existentes: detectar discrepancias entre etiquetas taxonómicas previas y las predicciones del modelo, útil para curar datasets públicos.
- Diagnóstico fitosanitario y agrícola: identificar hongos asociados a muestras de cultivos o tejidos vegetales a partir de secuencias ITS2, con especial atención a rangos familia/género donde el modelo mantiene F1 alto.
- Análisis de microbiomas: enriquecer pipelines de análisis de comunidades microbianas con clasificación fúngica sin necesidad de alineamiento contra bases de referencia.
- Integración en pipelines MLOps de investigación: desplegar el checkpoint `omnidna_ITS.pt` junto con el código del repositorio para reproducir entrenamiento e inferencia en entornos controlados (Python 3.10, torch 2.2–2.4).
- Filtrado y triaje de secuencias: descartar o priorizar secuencias ambiguas en estudios a gran escala usando las probabilidades por rango como señal de confianza.

## Benchmarks y rendimiento

Resultados de validación tras 10 épocas de fine-tuning (`train_loss=3.6719`, `val_loss=4.1241`):

| Rango | Accuracy | Macro-F1 |
|---|---|---|
| phylum | 99,86 % | 0,9586 |
| class | 99,61 % | 0,9867 |
| order | 98,75 % | 0,9171 |
| family | 97,05 % | 0,8880 |
| genus | 92,29 % | 0,7579 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc., no aplicables a este modelo) ni comparativas frente a baselines en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; con un encoder de 20M parámetros y secuencia de 1024 tokens, la inferencia en precisión completa es compatible con GPUs de gama media, aunque no se han publicado cifras concretas.
- GPU recomendadas: no disponibles; por tamaño del modelo es previsible que funcione en GPUs consumer y profesionales sin necesidad de A100/H100.
- Compatibilidad con GPU consumer: no confirmada explícitamente; el tamaño del checkpoint (repo de 0,4 GB) sugiere que cabe en tarjetas con al menos unos pocos GB de VRAM.
- Opciones de despliegue: inferencia directa con PyTorch y `transformers` (`trust_remote_code=True`) más el código del repositorio `naturalis-taxonomy-classifier-mlops`; no se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI (el checkpoint es PyTorch, no GGUF).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se proporcionan en la información disponible modelos comparables directos para clasificación fúngica ITS2 con encoder genómico. Como referencia del encoder base:

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OMNIDNA-ITS (naturalis) | 20M (encoder) + cabezas | 1024 tokens | Clasificación taxonómica fúngica ITS2 (5 rangos) | MIT | Hugging Face (0 descargas, 0 likes en el momento del snapshot) |
| Omni-DNA-20M (zehui127) | 20M | No disponible | Encoder genómico base | No disponible en la información | Hugging Face |
| Clasificadores UNITE basados en BLAST/k-mer | No aplica | No aplica | Clasificación taxonómica fúngica | Variable | Herramientas públicas |

## Limitaciones y advertencias

- El modelo está especializado en ITS2 de hongos (Kingdom Fungi); no debe usarse con otras regiones genéticas ni con secuencias no fúngicas.
- La caída de rendimiento en genus (92,29 % accuracy, macro-F1 0,7579) indica mayor incertidumbre en rangos bajos; las predicciones de género deben tratarse con cautela.
- La model card reporta métricas solo en validación; no se publican métricas de test en la información disponible.
- Riesgo de sesgo derivado del dataset UNITE: la distribución taxonómica y geográfica del conjunto de entrenamiento condiciona el rendimiento en taxones poco representados.
- El uso requiere `trust_remote_code=True` y cargar el estado en la clase `MultiHeadTaxonomyModel` del repositorio externo; no es un uso estándar de `AutoModel`.
- La versión de `torch` está restringida (`>=2.2,<2.5`) y requiere Python 3.10, lo que puede complicar la integración en entornos más recientes.
- No se documentan cuantizaciones soportadas ni formatos GGUF/ONNX.
- La licencia MIT permite uso comercial, pero no se especifican términos adicionales sobre los datos de entrenamiento derivados de UNITE.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naturalis/OMNIDNA-ITS
- Modelo base: https://huggingface.co/zehui127/Omni-DNA-20M
- Repositorio de código y pipeline: https://github.com/naturalis/taxonomy-classifier-mlops
- Resultados de búsqueda web no relacionados con el modelo (dominios naturalis.fr, naturalis.website, cbcbiogard.fr): no aplicables, corresponden a entidades homónimas sin relación con el Naturalis Biodiversity Center ni con este modelo.
