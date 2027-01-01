# ExclusiveMovies/mrex-camelbert-da-dialect-4class-restat-20261229

## Resumen

MR EX es un clasificador de dialectos del arabe con cuatro clases (msa, egypt, gulf y levant), obtenido mediante fine-tuning de CAMeL-Lab/bert-base-arabic-camelbert-da, un modelo BERT base preentrenado para arabe. Lo publica el usuario ExclusiveMovies en Hugging Face bajo una licencia propietaria denominada proprietary-exclusive-movies-ltd. El problema que aborda es la identificacion automatica del dialecto arabe de un texto, una tarea util para enrutado de contenidos, analisis de opiniones regionales y moderacion multilingue.

El modelo tiene 109.084.420 parametros y se distribuye en un unico fichero model.safetensors de 436.361.208 bytes (unos 0,4 GB en el repositorio). Se ha entrenado sobre los splits de dialecto de arsarcasm v2 (revision 26a3b6a94e32ea7919c38d29ac887118849560e1), con el split de desarrollo reestratificado segun la mezcla de clases del conjunto de test. Es relevante ahora porque ofrece una referencia concreta y reproducible (digests SHA-256 de datos y pesos) para una tarea donde los modelos multilingues genericos suelen fallar al separar dialectos arabes cercanos.

Los resultados publicados son modestos: en el test reservado de 1.000 filas, macro-F1 de 0,4698 frente a 0,2183 de un predictor constante (2,15 veces), y exactitud de 0,611 frente a una tasa de mayoria de 0,775. La clase levant tiene solo 16 filas y su F1 (0,2593) es meramente descriptivo. Sin embargo, el autor advierte explicitamente de que la exactitud no es la metrica adecuada para esta tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), fine-tuned desde CAMeL-Lab/bert-base-arabic-camelbert-da |
| Parametros totales | 109.084.420 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo card no declara idiomas; las clases objetivo son dialectos del arabe: msa, egypt, gulf, levant) |
| Licencia | proprietary-exclusive-movies-ltd (campo `license: other`, fichero LICENSE en el repo) |
| Formato de pesos | safetensors (model.safetensors, 436.361.208 bytes, sha256 e49482fbac695bf919fbc1fd22fe359bce0aaa71f98e8cecc1285308aa774b32) |
| Tarea (pipeline) | no disponible en metadatos del Hub; se carga como sequence classifier con 4 etiquetas |
| Tamano del repositorio | 0,4 GB |
| Fecha de creacion | 2026-12-29 |
| Ultima actualizacion | 2026-12-29 |

## Arquitectura y entrenamiento

El modelo es un transformer encoder tipo BERT con cabeza de clasificacion de secuencias de 4 etiquetas. Parte de CAMeL-Lab/bert-base-arabic-camelbert-da, un BERT base entrenado sobre corpus arabes dialectales y de arabe estandar moderno. El fine-tuning se realizo sobre los splits de dialecto de arsarcasm v2 en la revision 26a3b6a94e32ea7919c38d29ac887118849560e1, con el split de desarrollo reestratificado para reproducir la mezcla de clases del test.

El card documenta verificacion de integridad de los datos: training_data.csv con sha256 1da727eb763459f436c4e61f52c6a0bc63d5300af8fcc99b5675ae4616dae04a y testing_data.csv con sha256 0f0a77ba8a4a0a9370846a42a93a63244092f1fb30a909595b70e17e299bcf6c, comprobados contra esa revision el 2026-12-29. No se informa del numero de tokens de entrenamiento, de la composicion exacta del dataset ni de si hubo RLHF o DPO (en un modelo BERT de clasificacion no seria esperable). Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o attention linear. El autor indica que los pesos se descargaron de vuelta desde el repositorio a una cache vacia y se cargaron como sequence classifier, confirmando 109.084.420 parametros y 4 etiquetas.

## Capacidades

- Clasificacion de texto arabe en cuatro clases de dialecto: `msa`, `egypt`, `gulf` y `levant`.
- Salida como sequence classification (logits sobre 4 etiquetas); no es un modelo generativo.
- Capacidad de identificar arabe estandar moderno frente a variedades dialectales concretas.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni de razonamiento multi-paso.
- Capacidades multilingues: no disponibles fuera del ambito arabe declarado por las clases.
- No dispone de modo de pensamiento (thinking mode), vision ni audio.

## Casos de uso

- Enrutado de dialecto en un pipeline de analisis de sentimiento arabe: dado un texto, el clasificador asigna la variedad para seleccionar el modelo de sentimiento o las reglas de normalizacion adecuadas; es util porque las cuatro clases coinciden con los dialectos mas representados en redes sociales arabes.
- Analisis de resenas y opinion regional: para un agregador de opiniones de peliculas o productos en Oriente Medio, el modelo permite segmentar las resenas por dialecto y estudiar diferencias de valoracion regional sin anotacion manual exhaustiva.
- Moderacion de contenidos con sensibilidad dialectal: al detectar `levant` frente a `gulf`, un sistema de moderacion puede aplicar lexicos especificos por region y reducir falsos positivos sobre expresiones idiomaticas locales.
- Etiquetado asistido de corpus para investigacion: el modelo puede preetiquetar grandes colecciones de tuits o comentarios en cuatro categorias, y los investigadores revisan solo una fraccion; el card documenta el proceso de reestratificacion del dev para reproducibilidad.
- Filtrado de datos para entrenamiento de modelos generativos arabes: antes de agregar un corpus mixto a un entrenamiento, el clasificador permite separar el arabe estandar de los dialectos y balancear la mezcla por region.
- Deteccion de deriva linguistica en redes sociales: monitorizar la proporcion de cada dialecto a lo largo del tiempo en un flujo de publiqueaciones para estudiar cambios de registro o audiencia; el modelo ofrece una linea base cuantificable (macro-F1 0,4698).
- Clasificacion en lotes offline en entornos sin GPU: con 0,4 GB en safetensors y una arquitectura BERT base, es viable ejecutar la inferencia en CPU con un presupuesto moderado de memoria.

## Benchmarks y rendimiento

Resultados publicados en el test reservado de 1.000 filas (split de dialecto de arsarcasm v2, revision 26a3b6a94e32ea7919c38d29ac887118849560e1):

| Metrica | Valor |
|---|---|
| Macro-F1 | 0,4698 |
| Macro-F1 de predictor constante | 0,2183 (2,15x) |
| F1 clase msa | 0,7158 |
| F1 clase egypt | 0,4720 |
| F1 clase gulf | 0,4320 |
| F1 clase levant | 0,2593 (16 filas, solo descriptivo) |
| Macro-F1 con levant excluido del promedio | 0,5399 |
| Accuracy | 0,611 |
| Tasa de mayoria (accuracy de referencia) | 0,775 |

El propio autor advierte que la exactitud no es la metrica de veredicto para esta tarea, dado que la tasa de mayoria (0,775) supera la accuracy del modelo (0,611). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar, ya que el modelo no esta disenado para esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,44 GB solo para los pesos (436.361.208 bytes), mas activaciones de BERT base con secuencia corta; con secuencias de 128-512 tokens cabe con comodidad en menos de 2 GB en fp32.
- En fp16 o bf16 los pesos ocupan aproximadamente 0,22 GB; la cuantizacion int8 o int4 no esta documentada por el autor, aunque podria aplicarse con herramientas externas.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para cargas por lotes moderadas; una NVIDIA T4, L4, RTX 3060 o superior es suficiente. A100 y H100 no son necesarias y solo tendrian sentido para procesar volumenes muy grandes por lotes.
- Cabe en GPUs de consumo: si, en cualquier tarjeta con 2 GB o mas de VRAM, y tambien en CPU para cargas offline.
- Opciones de despliegue: inferencia directa con PyTorch o transformers (`AutoModelForSequenceClassification`); para serving de alta concurrencia puede usarse TGI (Text Generation Inference no aplica porque es un modelo de clasificacion) o un servidor propio con batching; llama.cpp/Ollama no soportan este formato nativamente sin conversion.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones. Como referencia cualitativa, un BERT base de 109 millones de parametros procesa decenas de cientos de secuencias por segundo en una GPU T4 con lotes de 16 a 32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento dialectal arabe | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MR EX (este modelo) | 109.084.420 | no disponible | macro-F1 0,4698 (4 clases, test 1.000 filas) | proprietary-exclusive-movies-ltd | Hugging Face, 4 descargas |
| CAMeL-Lab/bert-base-arabic-camelbert-da (modelo base) | ~109 millones | no disponible | no disponible; es modelo base de preentrenamiento, no clasificador | no disponible en esta ficha | Hugging Face, publico |
| MarcoNER / clasificadores de dialecto arabigo especializados (marco-dial-egy, MARBERT) | no disponible | no disponible | no disponible | no disponible | Hugging Face u otros repositorios publicos |
| Clasificador de dialecto de CAMeL Lab (sistema MADAR/XLM-R-based) | no disponible | no disponible | no disponible | no disponible | publico segun publicaciones de CAMeL Lab |

Nota: las filas de modelos comparables se han dejado con valores no disponibles porque la busqueda no ha devuelto datos verificados de benchmarks de esas alternativas; no se realizan afirmaciones numericas no contrastadas. El modelo base CAMeL-BERT es el antecesor directo y la unica comparacion estructural solida disponible.

## Limitaciones y advertencias

- Rendimiento modesto: macro-F1 de 0,4698 en el test y accuracy de 0,611, por debajo de la tasa de mayoria del 0,775. No debeutilizarse como unico filtro en produccion sin validacion adicional.
- Clase levant gravemente infrarepresentada: solo 16 filas en el test, con F1 de 0,2593, marcado como descriptivo por el propio autor. Las predicciones de esta clase no son fiables.
- Riesgo de desequilibrio: la macro-F1 con levant excluido (0,5399) muestra que el rendimiento global depende fuertemente de las clases msa y egypt.
- Licencia restrictiva: la licencia es propietaria (proprietary-exclusive-movies-ltd) y el Hub la cataloga como `license: other`; es imprescindible leer el fichero LICENSE del repositorio antes de cualquier uso comercial o redistribucion. No se garantiza uso libre.
- Idiomas no declarados: el modelo card no especifica la lista completa de idiomas soportados; las clases solo cubren cuatro variedades del arabe, por lo que textos en otros idiomas o en mezclas de codigos no estan cubiertos.
- Sin datos de contexto maximo: la longitud de contexto no esta documentada; BERT base suele admitir hasta 512 tokens, pero el autor no lo confirma y no se debe asumir.
- Riesgo de alucinacion: no aplica en un clasificador puro (no genera texto), pero los logits pueden dar aparente seguridad en textos ambiguos o muy cortos.
- Sesgos de entrenamiento: entrenado sobre arsarcasm v2, un corpus de tuits con la distribucion demografica y tematica de esa fuente; puede degradarse con textos formales, literarios o de registros no presentes en el dataset.
- Reproducibilidad documentada pero sin evaluacion externa: no hay evaluacion independiente ni comparativas publicadas con otros modelos de la misma tarea.
- Fecha de creacion muy reciente (2026-12-29) y con solo 4 descargas: no hay senales de uso ni validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ExclusiveMovies/mrex-camelbert-da-dialect-4class-restat-20261229
- Modelo base CAMeL-Lab/bert-base-arabic-camelbert-da: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-da
- Dataset arsarcasm v2 (referenciado en el model card, revision 26a3b6a94e32ea7919c38d29ac887118849560e1): https://huggingface.co/datasets/arbml/ArSarcasm-v2 (enlace de referencia no verificado en la busqueda; el card no proporciona URL directa)
- Fichero LICENSE del repositorio: https://huggingface.co/ExclusiveMovies/mrex-camelbert-da-dialect-4class-restat-20261229/blob/main/LICENSE
- Pesos model.safetensors: https://huggingface.co/ExclusiveMovies/mrex-camelbert-da-dialect-4class-restat-20261229/blob/main/model.safetensors
