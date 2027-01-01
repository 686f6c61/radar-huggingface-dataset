# ExclusiveMovies/mrex-sovereign-small-dialect-wce-s3-trained-800-20261226

## Resumen

mrex-sovereign-small-dialect-wce-s3-trained-800-20261226 es un checkpoint de clasificación de dialectos del árabe publicado por el usuario ExclusiveMovies. Se trata de una continuación del checkpoint `mrex-sovereign-small-dialect-wce-s3` (paso 1412), entrenada durante 800 pasos adicionales sobre el conjunto ArSarcasm-v2 con una función de pérdida de entropía cruzada balanceada por clase para las etiquetas msa, egypt, gulf y levant, con magreb a peso 1.0.

No es un modelo generativo: según la model card se describe como una "cabeza" de clasificación de dialectos ("dialect head") dentro de la familia que el autor denomina "sovereign-arabic-llm". El autor declara explícitamente que este checkpoint **no mejora** al checkpoint del que parte en el conjunto de test: la exactitud cae de 0.4317 a 0.3767 y el macro-F1 de 0.2135 a 0.1901. Además, no supera la línea base de clase mayoritaria en exactitud (0.3767 frente a 0.7743). El repositorio ocupa 0.1 GB y no tiene descargas ni likes en el momento de la consulta.

Su relevancia actual es, por tanto, limitada: sirve como registro documentado de un experimento de ajuste fino fallido y como referencia para entender los problemas de divergencia entre las particiones de desarrollo y test en ArSarcasm-v2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (descrito como "dialect head" sobre la familia sovereign-arabic-llm; el backbone no se especifica) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (entrenamiento con secuencia <= 64 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (clasificacion de dialectos: msa, egypt, gulf, levant, magreb) |
| Licencia | proprietary-exclusive-movies-ltd (licencia "other") |
| Formato de pesos | PyTorch (biblioteca declarada: pytorch); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del backbone ni el número de parámetros. La información disponible indica que se trata de una cabeza de clasificación de dialectos árabes, entrenada con entropía cruzada balanceada por clase (class-balanced CE) sobre las clases msa, egypt, gulf y levant, con la clase magreb a peso 1.0. El entrenamiento se realizó sobre ArSarcasm-v2 durante 800 pasos adicionales partiendo del checkpoint `mrex-sovereign-small-dialect-wce-s3` en el paso 1412.

Hiperparámetros declarados: optimizador AdamW con tasa de aprendizaje 3e-4, planificador OneCycle de 800 pasos, tamaño de lote 32, longitud de secuencia <= 64 y semilla 13. La pérdida evolucionó de 1.295518 en el primer lote a 0.762493 en el último, con una media de 0.912399 en los últimos 20 lotes. El autor señala una divergencia entre desarrollo y test: el split de desarrollo es una partición aleatoria de `training_data.csv`, mientras que el test es el fichero `testing_data.csv`, recogido de forma separada. No se menciona RLHF, DPO ni otras fases de alineamiento.

## Capacidades

- Clasificación de dialectos del árabe en cinco etiquetas: msa, egypt, gulf, levant y magreb.
- Entrada de texto de hasta 64 tokens durante el entrenamiento.
- Etiquetado supervisado con salida de clase (head de clasificación), no generación de texto.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta razonamiento multi-paso ni modo de pensamiento (etiquetas think).
- No se documenta capacidad multimodal (visión, audio) ni multilingüe fuera del árabe.
- No se documentan capacidades de generación de código, matemáticas o resumen.

## Casos de uso

- Filtrado previo de corpus árabes por dialecto: usar la cabeza de clasificación para etiquetar reseñas o tuits en msa, egypt, gulf o levant antes de entrenar modelos generativos, teniendo en cuenta que la exactitud es inferior a la línea base de clase mayoritaria.
- Análisis de sentimiento dialectal en redes sociales: combinar la etiqueta de dialecto con un modelo de sentimiento posterior sobre el mismo conjunto de datos de tipo ArSarcasm.
- Investigación sobre desbalanceo de clases: este checkpoint documenta explícitamente el efecto de una función de pérdida ponderada por clase y la divergencia dev/test, lo que lo hace útil como caso de estudio reproducible.
- Auditoría de experimentos de ajuste fino: el repositorio incluye métricas por clase (recall y precisión) y pérdidas por lote, útiles para comparar contra otros checkpoints de la misma serie.
- Detección de regresiones en pipelines de clasificación: sirve como ejemplo de referencia de un checkpoint que empeora el rendimiento respecto a su punto de partida, útil para diseñar controles de calidad en MLOps.
- Evaluación de la disponibilidad de dialectos raros: las cifras de levant (47 filas de test, declarado no medible) y magreb (2 filas de test, recall 0) permiten dimensionar la escasez de datos de ciertos dialectos en ArSarcasm-v2.

## Benchmarks y rendimiento

Datos publicados en la model card para el test tras los 800 pasos adicionales, junto con el checkpoint de partida:

| Metrica | Checkpoint base (paso 1412) | Este checkpoint (800 pasos) |
|---|---|---|
| Exactitud en test | 0.4317 | 0.3767 |
| Macro-F1 en test | 0.2135 | 0.1901 |
| Macro-F1 en dev | 0.2874 | 0.3294 |
| Recall de gulf en test | 0.2888 (93/322) | 0.1149 (37/322) |
| Linea base mayoritaria (exactitud) | 0.7743 | 0.7743 |

Rendimiento por clase en test tras el entrenamiento (recall / precision):

| Clase | Recall | Precision |
|---|---|---|
| msa | 0.4163 | 0.8539 |
| egypt | 0.3529 | 0.1932 |
| gulf | 0.1149 | 0.2681 |
| levant | 0.3830 | 0.0321 |
| magreb | 0 (2 filas de test, no medible) | 0 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0.1 GB, pero no se indica el tamaño del backbone ni el de la cabeza, por lo que no puede calcularse la huella real de memoria.
- GPU recomendadas: no disponibles. Por el tamaño del repositorio (0.1 GB), la inferencia probablemente quepa en cualquier GPU de consumo, pero es una estimación no confirmada por el autor.
- Cabe en GPU de consumo: probablemente sí, aunque no se especifica.
- Opciones de despliegue: solo se declara la biblioteca PyTorch; no hay indicación de formatos GGUF, ni de soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.
- Longitud de secuencia de entrenamiento: <= 64 tokens, lo que limita el coste por muestra en inferencia.

## Comparativa con modelos similares

| Modelo | Autor | Tarea | Exactitud en test | Macro-F1 en test | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| mrex-sovereign-small-dialect-wce-s3-trained-800-20261226 | ExclusiveMovies | Clasificacion de dialectos arabes | 0.3767 | 0.1901 | Proprietary (Exclusive Movies Ltd.) | Hugging Face |
| mrex-sovereign-small-dialect-wce-s3 (paso 1412) | ExclusiveMovies | Clasificacion de dialectos arabes | 0.4317 | 0.2135 | no disponible en la informacion proporcionada | Checkpoint de partida citado en la model card |
| Linea base de clase mayoritaria | - | Clasificacion de dialectos arabes | 0.7743 | no disponible | no aplica | Referencia del autor |

No se dispone de información sobre otros modelos comparables de clasificación de dialectos árabes en los datos proporcionados.

## Limitaciones y advertencias

- Regresión respecto al checkpoint de partida: la exactitud cae de 0.4317 a 0.3767 y el macro-F1 de 0.2135 a 0.1901 en test. El autor lo declara explícitamente.
- Inferior a la línea base mayoritaria en exactitud: 0.3767 frente a 0.7743. En la práctica, predecir siempre la clase más frecuente daría mejores resultados en esa métrica.
- Divergencia dev/test: el macro-F1 sube en dev (0.2874 a 0.3294) mientras cae en test. El split de dev es aleatorio sobre `training_data.csv`, mientras que el test proviene de `testing_data.csv`, recogido de forma separada. Las métricas de dev no son representativas del rendimiento real.
- Caída drástica de recall en gulf: de 0.2888 (93/322) a 0.1149 (37/322).
- Clases con muy pocos ejemplos de test: levant (47 filas) está declarado no medible y magreb (2 filas) tiene recall y precisión 0. No hay evidencia de que el modelo distinga estos dialectos.
- Precisión muy baja en egypt (0.1932) y levant (0.0321), lo que indica una proporción alta de falsos positivos en esas clases.
- Sesgos: no se documentan análisis de sesgo demográfico ni geográfico, pero el comportamiento por clase muestra un desbalance acusado en msa (precisión 0.8539) frente al resto.
- Longitud de contexto limitada a secuencias de 64 tokens en entrenamiento, lo que restringe el uso a fragmentos cortos.
- Riesgo de alucinación: no aplica como modelo generativo, pero la cabeza de clasificación puede asignar etiquetas de dialecto con confianza alta a textos ambiguos o de dialectos no representados.
- Licencia: propietaria de Exclusive Movies Ltd. (`proprietary-exclusive-movies-ltd`, etiqueta "other"). Se debe consultar el fichero LICENSE antes de cualquier uso, incluido el uso comercial o la redistribución.
- Uso en producción: no se recomienda sin una validación previa, dado que el propio autor declara que este checkpoint no mejora su punto de partida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ExclusiveMovies/mrex-sovereign-small-dialect-wce-s3-trained-800-20261226
- Fichero de licencia: https://huggingface.co/ExclusiveMovies/mrex-sovereign-small-dialect-wce-s3-trained-800-20261226/blob/main/LICENSE
- Checkpoint de partida citado en la model card: `mrex-sovereign-small-dialect-wce-s3` (paso 1412), sin URL directa en la información proporcionada
- Conjunto de datos ArSarcasm-v2: mencionado en la model card, sin URL directa en la información proporcionada
