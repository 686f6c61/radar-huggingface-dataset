# ExclusiveMoviesOfficial/mrex-sovereign-small-dialect-wce-s3-trained-800-20261226

## Resumen

mrex-sovereign-small-dialect-wce-s3-trained-800-20261226 es una cabeza de clasificacion de dialectos arabigos continuada durante 800 pasos adicionales desde el checkpoint `mrex-sovereign-small-dialect-wce-s3` (paso 1412) sobre el corpus ArSarcasm-v2. Lo publica el usuario de Hugging Face ExclusiveMoviesOfficial bajo una licencia propietaria de Exclusive Movies Ltd., y se distribuye como repositorio PyTorch de unos 0,1 GB.

El objetivo declarado es clasificar texto arabe en cinco clases dialectales: arabe estandar moderno (msa), egipcio, golfo, levantino y magrebi. El propio autor documenta que este entrenamiento continuado empeora el checkpoint de partida en test (exactitud de 0,4317 a 0,3767) y que no supera la linea base de mayoria (0,7743), aunque mejora en el split de validacion (macro-F1 de 0,2874 a 0,3294).

Su relevancia practica es limitada: se trata de un artefacto de experimento con metricas pobres y una licencia propietaria restrictiva. Resulta util sobre todo como referencia metodologica sobre divergencia entre splits aleatorios y splits recogidos de forma independiente en tareas de clasificacion de dialecto arabe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (cabeza de clasificacion sobre un modelo base no especificado en la model card) |
| Parametros totales | no disponible (tamano del repositorio: 0,1 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrenamiento con secuencias de hasta 64 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (variedades dialectales: msa, egipcio, golfo, levantino, magrebi); otros idiomas no disponibles |
| Licencia | propietaria, `proprietary-exclusive-movies-ltd` (Exclusive Movies Ltd.) |
| Formato de pesos | pesos PyTorch (`library_name: pytorch`); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el modelo base. Lo que se documenta es el procedimiento de ajuste de la cabeza de clasificacion: 800 pasos adicionales de entrenamiento sobre ArSarcasm-v2, con entropia cruzada balanceada por clase sobre msa, egipcio, golfo y levantino, y magrebi con peso 1,0. Se uso AdamW con tasa de aprendizaje 3e-4, planificador OneCycle de 800 pasos, tamano de lote 32, secuencias de longitud menor o igual a 64 y semilla 13.

La perdida paso de 1,295518 en el primer lote a 0,762493 en el ultimo, con una media de 0,912399 en los ultimos 20 lotes. El autor senala explicitamente una divergencia entre splits heredada de la iteracion anterior (`wce-s2`): la validacion es un split aleatorio de `training_data.csv`, mientras que el test es el conjunto `testing_data.csv`, recogido de forma independiente. Esa divergencia explica que la macro-F1 de validacion suba mientras la de test baja.

## Capacidades

- Clasificacion de dialecto arabe en cinco etiquetas: msa, egipto, golfo, levantino y magrebi.
- Generacion de texto: no documentada; la model card solo describe el comportamiento como cabeza de clasificacion.
- Razonamiento, codigo y matematicas: no documentados.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al arabe en sus variedades dialectales.
- Capacidad especial: el entrenamiento emplea ponderacion de clases (class-balanced CE) para compensar el desequilibrio del corpus; no se mencionan modo de razonamiento, vision ni audio.

## Casos de uso

- Enrutado previo de texto arabe en un pipeline de procesamiento de lenguaje natural: el modelo etiqueta cada entrada con uno de los cinco dialectos para seleccionar despues un modelo o unas reglas especificas. Es viable como filtro aproximado, pero con la advertencia de que la exactitud en test (0,3767) es inferior a la linea base de mayoria.
- Auditoria de conjuntos de datos dialectales: aplicar el clasificador a un corpus para estimar su distribucion dialectal y detectar desequilibrios antes de entrenar otros modelos.
- Investigacion sobre calibracion y sesgo de clase: las metricas por clase publicadas (por ejemplo, recall de golfo de 0,1149 con 37 de 322 aciertos) sirven como caso de estudio de colapso de clases minoritarias.
- Deteccion de dominio o de registro: analizar la proporcion de arabe estandar frente a dialectos en conversaciones o resenas para segmentar el trafico.
- Analisis de opinion regional: clasificar resenas o comentarios por variedad antes de aplicar un analizador de sentimiento especifico de dialecto.
- Experimentacion academica sobre generalizacion de splits: reproducir el contraste entre validacion aleatoria y test recogido de forma independiente, que el autor documenta de forma detallada.
- Moderacion y clasificacion de contenido en contextos donde solo se necesita una senal debil de variedad linguistica, nunca como unica fuente de decision.

## Benchmarks y rendimiento

Metricas publicadas en la model card sobre ArSarcasm-v2 (test es `testing_data.csv`; validacion es un split aleatorio de `training_data.csv`):

| Metrica | Checkpoint de partida (wce-s3, paso 1412) | Este modelo (800 pasos extra) |
|---|---|---|
| Exactitud en test | 0,4317 | 0,3767 |
| Macro-F1 en test | 0,2135 | 0,1901 |
| Macro-F1 en validacion | 0,2874 | 0,3294 |
| Recall de golfo en test | 0,2888 (93/322) | 0,1149 (37/322) |
| Exactitud de la linea base de mayoria | no disponible en la card | 0,7743 |

Rendimiento por clase en test tras el entrenamiento:

| Clase | Recall | Precision |
|---|---|---|
| msa | 0,4163 | 0,8539 |
| egipto | 0,3529 | 0,1932 |
| golfo | 0,1149 | 0,2681 |
| levantino | 0,3830 | 0,0321 |
| magrebi | 0 | 0 (2 filas en test, no medible) |

El autor declara levantino como no medible con 47 filas de test. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,1 GB, lo que sugiere una huella pequena, pero el tamano real del modelo base y del grafo de computo no se especifica.
- GPU recomendadas: no disponible. Por el tamano del repositorio es previsible que cualquier GPU consumer reciente (incluso NVIDIA RTX 3060 de 12 GB o superiores) pueda albergar la inferencia; sin datos oficiales para confirmarlo.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del artefacto, aunque no hay cifras verificadas.
- Opciones de despliegue: el artefacto se distribuye como pesos PyTorch; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI. Al uso de PyTorch directo hay que anadir el preprocesador y la cabeza de clasificacion definidos por el autor.
- Latencia y throughput: no disponibles. La longitud de secuencia de entrenamiento es de hasta 64 tokens, lo que apunta a una carga muy ligera, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se han facilitado modelos comparables en la informacion disponible. La model card solo menciona su propio checkpoint de partida, `mrex-sovereign-small-dialect-wce-s3` (paso 1412), cuyas metricas se recogen en la tabla de benchmarks.

| Modelo | Parametros | Contexto | Test exactitud / macro-F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mrex-sovereign-small-dialect-wce-s3-trained-800-20261226 | no disponible | no disponible | 0,3767 / 0,1901 | propietaria (Exclusive Movies Ltd.) | Hugging Face, 0 descargas |
| mrex-sovereign-small-dialect-wce-s3 (paso 1412) | no disponible | no disponible | 0,4317 / 0,2135 | no disponible en la card | checkpoint referenciado por el autor |
| Otros clasificadores de dialecto arabe | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor reconoce que este modelo no es una mejora sobre el checkpoint de partida: la exactitud en test baja de 0,4317 a 0,3767 y la macro-F1 de 0,2135 a 0,1901.
- No supera la linea base de mayoria en exactitud: 0,3767 frente a 0,7743, lo que significa que predecir una sola clase es mas fiable que usarlo.
- Degradacion severa de la clase de golfo: recall cae de 0,2888 a 0,1149 (de 93 a 37 aciertos sobre 322 filas).
- Precision extremadamente baja en levantino (0,0321) y egipcio (0,1932); magrebi sin aciertos y con solo 2 filas de test.
- El autor declara la clase levantino como no medible con 47 filas de test, por lo que las metricas de esa clase no son interpretables.
- Divergencia entre validacion (split aleatorio de entrenamiento) y test (conjunto recogido de forma independiente): la mejora en validacion (macro-F1 de 0,2874 a 0,3294) no se traslada a test y puede inducir a error si se selecciona el modelo con la validacion.
- Sesgos probables derivados del desequilibrio de clases del corpus ArSarcasm-v2 y de la ponderacion aplicada; el comportamiento en dominios distintos al corpus de entrenamiento no esta documentado.
- Riesgo de alucinacion no aplicable en su uso como cabeza de clasificacion, pero cualquier uso generativo no esta respaldado por la documentacion.
- Longitud de contexto de entrenamiento limitada a 64 tokens: los textos mas largos requieren truncado y pueden degradar la prediccion.
- Licencia propietaria (`proprietary-exclusive-movies-ltd`): el uso comercial, la redistribucion y la modificacion estan sujetos a los terminos del archivo `LICENSE` del repositorio; hay que revisarlo antes de cualquier despliegue.
- Sin descargas ni valoraciones en Hugging Face en el momento de la consulta, y fecha de creacion del 25 de diciembre de 2026: no hay evidencia de uso ni validacion externa.
- No se especifica el modelo base ni los datos exactos de su preentrenamiento, lo que impide determinar las obligaciones de licencia subyacentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/mrex-sovereign-small-dialect-wce-s3-trained-800-20261226
- Licencia: archivo `LICENSE` incluido en el repositorio de Hugging Face (enlace directo no disponible)
- Corpus mencionado: ArSarcasm-v2 (no se incluye enlace en la model card; informacion no disponible)
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada
