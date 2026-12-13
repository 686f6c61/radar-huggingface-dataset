# Hnin/Fined_Grain_NER_ATC

## Resumen

Fined_Grain_NER_ATC es un modelo de reconocimiento de entidades nombradas (NER) de grano fino, especializado en comunicaciones de control de tráfico aéreo (ATC). Lo desarrolla Hnin Yadana Lwin y se distribuye bajo licencia Apache 2.0. Resuelve un problema muy concreto: convertir transcripciones de voz ATC en entidades operativas estructuradas (indicativos de llamada, altitudes, rumbos, velocidades, frecuencias, puntos de ruta y pistas), lo que habilita tareas posteriores de validación de fraseología OACI, comprobación automática de cumplimiento de instrucciones y analítica de gestión del tráfico aéreo.

Técnicamente es un modelo de clasificación de tokens basado en la librería Transformers, orientado a inglés aeronáutico y entrenado con los corpus ATCO2, ATCOSIM y UWB-ATCC. El repositorio ocupa 2,7 GB, un tamaño coherente con un transformer de tamaño medio con pesos en precisión completa o media; la model card no especifica el número de parámetros ni la arquitectura base exacta.

Su relevancia actual radica en la escasez de modelos abiertos específicos de dominio aeronáutico: la mayoría de soluciones NER generalistas fallan con la fraseología compacta y los identificadores alfanuméricos del ATC. Este modelo está pensado como componente de un pipeline ASR + NER para automatizar el análisis de comunicaciones aire-tierra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer para clasificación de tokens (modelo base no especificado) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos compatibles con cuantización estándar de Transformers) |
| Idiomas soportados | Inglés (fraseología aeronáutica) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors/binario de Transformers (no se detalla en la model card) |

## Arquitectura y entrenamiento

La model card describe el modelo como un clasificador de tokens de tipo fine-grained NER, es decir, un transformer encoder con una cabeza de clasificación por token que etiqueta cada subpalabra con una categoría de entidad aeronáutica. No se detalla el checkpoint base, el número de capas ni la dimensión oculta; el tamaño del repositorio (2,7 GB) sugiere un modelo de rango medio, pero no permite inferir parámetros con precisión.

El entrenamiento se realizó sobre los corpus ATCO2, ATCOSIM y UWB-ATCC, conjuntos de referencia en investigación de reconocimiento de voz ATC. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset, el esquema de etiquetado final ni si se aplicaron técnicas de ajuste como RLHF o DPO (poco habituales en NER). La model card incluye una nota del propio autor indicando que la lista de entidades debe actualizarse para coincidir con el esquema exacto de etiquetas, lo que indica que el esquema publicado puede no estar completamente sincronizado con los pesos.

## Capacidades

- Extracción de entidades de grano fino en transcripciones ATC: CALLSIGN, ALTITUDE/FLIGHT_LEVEL, HEADING/TRACK, SPEED, FREQUENCY, WAYPOINT/NAVAID y RUNWAY.
- Clasificación de tokens con agregación de subpalabras mediante `aggregation_strategy="simple"` en el pipeline de Transformers.
- Procesamiento de fraseología aeronáutica en inglés, incluyendo números deletreados y códigos alfanuméricos de aeronaves.
- Integración directa en pipelines ASR + NER para estructurar comunicaciones voz-a-texto.
- No soporta tool calling, razonamiento multi-paso, agentes ni modalidades de visión o audio de forma nativa.
- Capacidad multilingüe limitada al inglés aeronáutico; no se declaran otros idiomas.

## Casos de uso

- Validación de fraseología OACI: el modelo etiqueta cada instrucción y readback para comprobar que el piloto repite correctamente altitud, rumbo y frecuencia, detectando desviaciones en auditorías de seguridad.
- Comprobación automática de cumplimiento: combinado con datos de trayectoria de vuelo, permite verificar si la aeronave ejecutó la altitud o el rumbo asignado comparando la entidad extraída con la telemetría.
- Analítica de gestión del tráfico aéreo: agregación de frecuencias, pistas y puntos de ruta mencionados por sector para estudiar carga de trabajo del controlador y patrones de instrucción.
- Enriquecimiento de transcripciones ASR: post-procesado de salidas de reconocimiento de voz ATC para estructurar la conversación en campos consultables en bases de datos.
- Detección de anomalías operativas: identificación de instrucciones con valores atípicos (p. ej., niveles de vuelo incoherentes con el sector) para revisión humana.
- Investigación en lingüística aeronáutica: extracción masiva de entidades de corpus ATCO2/ATCOSIM para estudios de variabilidad de fraseología y entrenamiento de modelos posteriores.
- Asistencia a torres de control en formación: análisis de simulaciones ATCOSIM para evaluar la precisión de las readbacks de alumnos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión al desconocerse el número de parámetros; el repositorio de 2,7 GB sugiere que la inferencia en FP16 requiere del orden de 3-6 GB de VRAM, y en cuantización de 8 bits aproximadamente la mitad.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16 (RTX 3060/4060 en adelante); A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: previsiblemente sí en RTX 3060, RTX 4060, RTX 4070 y superiores, así como en Apple Silicon con suficiente memoria unificada.
- Opciones de despliegue: pipeline `token-classification` de Transformers, TorchScript/ONNX para producción, y servidores de inferencia compatibles con modelos de clasificación de tokens (TGI no soporta clasificación de tokens de forma nativa; vLLM está orientado a generación).
- Latencia y throughput: no disponibles; al ser un encoder de clasificación, la latencia por frase corta debería ser de milisegundos en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Tarea | Dominio | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fined_Grain_NER_ATC | NER de tokens | ATC (aviación) | no disponible | Apache 2.0 | Hugging Face |
| dslim/bert-base-NER | NER de tokens | General (PER, ORG, LOC, MISC) | 512 tokens (BERT base) | MIT | Hugging Face |
| Jean-Baptiste/roberta-large-ner-english | NER de tokens | General | 512 tokens | MIT | Hugging Face |
| Modelos NER ATC propietarios | NER de tokens | ATC | no disponible | Propietaria | No públicos |

La comparativa con alternativas generalistas es cualitativa: los modelos NER generalistas no cubren las categorías aeronáuticas (niveles de vuelo, frecuencias, pistas) y este modelo está especializado en ese esquema. No se dispone de datos de rendimiento comparativo entre ellos en la información proporcionada.

## Limitaciones y advertencias

- La model card advierte explícitamente que la lista de entidades debe actualizarse para coincidir con el esquema exacto de etiquetas; el esquema publicado puede no reflejar los pesos reales.
- El modelo solo procesa inglés aeronáutico; no se declaran otros idiomas ni variantes de fraseología no inglesa.
- Depende de transcripciones ASR de calidad: errores de reconocimiento de voz en números o indicativos degradan directamente la extracción de entidades.
- Riesgo de alucinación de entidades en texto ambiguo o fuera de dominio, habitual en clasificadores de tokens con pocos datos de entrenamiento.
- Sesgos potenciales derivados de los corpus ATCO2, ATCOSIM y UWB-ATCC: pueden sobrerrepresentar determinadas regiones, acentos o procedimientos y generalizar peor en otros espacios aéreos.
- No se especifican métricas de evaluación ni validación externa, lo que dificulta estimar su fiabilidad en producción.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la ausencia de documentación sobre el checkpoint base impide verificar obligaciones heredadas de dicho checkpoint.
- No apto para uso operacional crítico sin supervisión humana: la validación de instrucciones ATC tiene implicaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hnin/Fined_Grain_NER_ATC
- Paper: https://www.researchgate.net/publication/410743874_Fine-Grained_Named_Entity_Recognition_for_ATC_Communications
- Dataset ATCO2: https://huggingface.co/datasets/Jzuluaga/atco2_corpus_1h
- Dataset ATCOSIM: https://www.spsc.tugraz.at/databases-and-tools/atcosim-air-traffic-control-simulation-speech-corpus.html
- Dataset UWB-ATCC: https://github.com/nikolakr/ATC-ASR
