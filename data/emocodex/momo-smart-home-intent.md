# emocodex/momo-smart-home-intent

## Resumen

Momo Smart-Home Intent es un clasificador de intenciones en ingles disenado para el asistente de voz y calendario Momo, que se ejecuta integramente en una placa Orange Pi 4 Pro. Desarrollado por el usuario emocodex, el modelo convierte una frase (escrita o transcrita por Whisper) en una de 13 intenciones posibles: encender o apagar dispositivos, ajustar la luz ambiental RGB, consultar sensores y presencia, y gestionar un calendario. Incluye ademas una clase `unknown` para rechazar peticiones fuera de dominio.

Tecnicamente no es una red neuronal: es un pipeline de scikit-learn formado por un vectorizador TF-IDF (n-gramas de palabras de 1 a 2, TF sublineal) seguido de una regresion logistica con `C=8` y pesos de clase balanceados. El artefacto pesa aproximadamente 1 MB y la inferencia se ejecuta en milisegundos sobre CPU, sin GPU ni PyTorch.

Su relevancia radica en el enfoque: demuestra que para tareas de clasificacion de intenciones en un dominio cerrado y con vocabulario acotado, un modelo lineal clasico puede alcanzar un 96,6 % de exactitud en un conjunto de test de 786 frases, con un coste computacional y de despliegue minimo, lo que lo hace adecuado para dispositivos de borde con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TF-IDF (word 1-2 grams, TF sublineal) + regresion logistica, pipeline de scikit-learn |
| Parametros totales | No disponible (modelo lineal; el artefacto completo ocupa ~1 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (clasificacion por frase individual) |
| Tipos de cuantizacion | No aplica (se serializa en joblib; no hay pesos cuantizables) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | joblib (pickle de scikit-learn) |
| Libreria | scikit-learn (guardado con la version 1.9.1) |
| Numero de clases | 13 (12 intenciones + `unknown`) |
| Umbral de confianza | 0.45 (configurable via `meta.json`) |

## Arquitectura y entrenamiento

El modelo es un pipeline clasico de procesamiento de lenguaje natural: un vectorizador TF-IDF que extrae n-gramas de palabras de 1 a 2 con frecuencia de termino sublineal, seguido de un clasificador de regresion logistica con parametro de regularizacion `C=8` y pesos de clase balanceados. Todo el pipeline se empaqueta en un unico objeto serializado con joblib. No emplea embeddings, transformers ni tecnicas de atencion; la representacion de la frase es puramente lexica.

El conjunto de entrenamiento contiene 3.930 frases en ingles generadas por el script `train_intent.py` a partir de cinco fuentes: plantillas combinadas con vocabulario (entre 10 y 17 formulaciones por intencion multiplicadas por alias de dispositivos, colores y eventos de calendario), inyeccion de ruido (muletillas como "hey assistant" o "please", contracciones, mayusculas y puntuacion), expresiones idiomaticas escritas a mano (por ejemplo "I am melting in here" para encender el ventilador o "bedtime" para apagar todo), aproximadamente 1.200 frases fuera de dominio del dataset CLINC150 etiquetadas como `unknown` (eliminando las filas de tematica de calendario para evitar conflictos) y correcciones de usuario recogidas en tiempo de ejecucion mediante el endpoint `/teach` del servidor. La distribucion de clases esta fuertemente desbalanceada: `unknown` aporta 1.224 ejemplos frente a solo 10 de `help_query` o 12 de `status_query`.

Una innovacion practica del diseno es la separacion entre la prediccion de intencion y la extraccion de entidades: el modelo solo predice la intencion, mientras que el slot de dispositivo (luz, ventilador, television, timbre, luz ambiental), el color y las entidades de calendario (titulo, fecha, hora) se resuelven mediante reglas y un gazetteer en el codigo del proyecto, usando el vocabulario almacenado en `meta.json`. Ademas, el umbral de confianza de 0,45 permite que el asistente rechace actuar cuando no esta seguro, devolviendo `unknown`.

## Capacidades

- Clasificacion de texto en 13 intenciones de dominio cerrado: `turn_on`, `turn_off`, `mood_color`, `device_status`, `status_query`, `presence_query`, `weather_query`, `help_query`, `calendar_add`, `calendar_query`, `calendar_delete`, `calendar_move` y `unknown`.
- Gestion de calendario: anadir, consultar, eliminar y mover eventos a partir de frases en lenguaje natural.
- Control de dispositivos del hogar: encender y apagar dispositivos, ajustar el color de la luz ambiental y consultar su estado.
- Consulta de sensores y presencia: preguntas sobre temperatura interior y sobre si hay alguien en la habitacion.
- Rechazo de peticiones fuera de dominio mediante la clase `unknown` y un umbral de confianza configurable (0,45 por defecto).
- Comprension de lenguaje indirecto e idiomatico limitada al dominio entrenado (por ejemplo "bedtime" implica apagar todo).
- No soporta tool calling, ni razonamiento multi-paso, ni agentes, ni vision, ni audio, ni modo de pensamiento. El modelo solo realiza la clasificacion de intencion; la resolucion de slots y la ejecucion de acciones corresponden al codigo del proyecto.
- Monolingue: solo ingles.

## Casos de uso

- Asistente de voz domotico en placa de borde: el modelo se ejecuta en una Orange Pi 4 Pro sin GPU y clasifica en milisegundos la transcripcion de Whisper, lo que permite un bucle de reconocimiento y accion en tiempo real con un consumo de recursos minimo.
- Control de iluminacion y dispositivos por voz: las frases del usuario se mapean a `turn_on`, `turn_off` o `mood_color`, y el codigo del proyecto extrae el dispositivo y el color mediante reglas y gazetteer.
- Gestion de agenda personal por voz: las intenciones `calendar_add`, `calendar_query`, `calendar_delete` y `calendar_move` permiten crear, consultar, cancelar y reprogramar eventos dictados en lenguaje natural.
- Consulta de estado del hogar: las intenciones `device_status`, `status_query`, `presence_query` y `weather_query` responden a preguntas sobre dispositivos encendidos, presencia en la habitacion o temperatura interior.
- Filtro de seguridad para asistentes de voz: la clase `unknown` con umbral de confianza evita que el asistente ejecute acciones ante peticiones ambiguas o fuera de dominio, como "tell me a joke" o ruido de transcripcion.
- Clasificacion de comandos en sistemas embebidos con presupuesto de memoria minimo: al ocupar ~1 MB y no requerir PyTorch ni GPU, es adecuado para dispositivos con RAM y CPU limitadas donde un transformer no cabria.
- Prototipado rapido de interfaces conversacionales: el pipeline de scikit-learn se entrena y se reentrena en segundos con `train_intent.py`, lo que facilita iterar sobre el vocabulario y las plantillas antes de invertir en un modelo neuronal.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados de forma independiente). Evaluacion sobre un split estratificado 80/20 con `random_state=7` y 786 frases de test.

| Metrica | Valor |
|---|---|
| Exactitud (held-out) | 0.966 |
| F1 ponderado (weighted F1) | 0.964 |
| F1 macro | 0.801 |
| Precision media macro | 0.789 |
| Recall medio macro | 0.815 |

Desglose por intencion:

| Intencion | Precision | Recall | F1 | n test |
|---|---|---|---|---|
| calendar_add | 0.967 | 0.989 | 0.978 | 89 |
| calendar_delete | 0.972 | 0.972 | 0.972 | 36 |
| calendar_move | 1.000 | 1.000 | 1.000 | 48 |
| calendar_query | 0.971 | 1.000 | 0.986 | 34 |
| device_status | 0.912 | 1.000 | 0.954 | 52 |
| mood_color | 0.978 | 0.989 | 0.984 | 91 |
| turn_off | 0.967 | 0.967 | 0.967 | 91 |
| turn_on | 0.967 | 0.989 | 0.978 | 88 |
| unknown | 0.975 | 0.939 | 0.956 | 245 |
| presence_query | 0.750 | 0.750 | 0.750 | 4 |
| weather_query | 0.800 | 1.000 | 0.889 | 4 |
| help_query | 0.000 | 0.000 | 0.000 | 2 |
| status_query | 0.000 | 0.000 | 0.000 | 2 |

Las cuatro clases pequenas (`presence_query`, `weather_query`, `help_query`, `status_query`) tienen solo entre 2 y 4 frases de test, por lo que sus puntuaciones son ruidosas; las dos filas con F1 cero corresponden a 4 frases mal clasificadas en total.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB. El modelo es CPU-only y no utiliza GPU.
- GPU recomendadas: ninguna. No requiere GPU.
- Cabe en cualquier consumer GPU y, de hecho, en cualquier CPU moderna; el autor lo ejecuta en una Orange Pi 4 Pro.
- Memoria necesaria: aproximadamente 1 MB para el artefacto `intent.joblib`, mas el overhead de Python y scikit-learn.
- Opciones de despliegue: carga directa con `joblib.load` y `huggingface_hub.hf_hub_download`; no aplica vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de pesos neuronales. El proyecto incluye `example.py` como script minimo de descarga y prediccion.
- Latencia y throughput estimados: inferencia en milisegundos sobre CPU segun el autor; no se publican cifras concretas de latencia ni de throughput.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia cualitativa, este modelo se situa en la categoria de clasificadores de intenciones ligeros para asistentes de voz, donde las alternativas habituales serian clasificadores TF-IDF + regresion logistica o SVM entrenados con scikit-learn sobre datasets como CLINC150, o modelos transformer pequenos como DistilBERT o MiniLM afinados para clasificacion de intenciones. No obstante, no se han proporcionado resultados de esos modelos para establecer una comparacion numerica.

| Aspecto | Momo Smart-Home Intent | Alternativas de la misma categoria |
|---|---|---|
| Parametros | Modelo lineal (~1 MB) | No disponible |
| Contexto | Clasificacion por frase | No disponible |
| Rendimiento | 0.966 exactitud (held-out propio) | No disponible |
| Licencia | MIT | No disponible |
| Disponibilidad | Hugging Face, joblib | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; el entrenamiento con plantillas y vocabulario acotado puede limitar la generalizacion a formulaciones fuera de las plantillas generadas.
- Riesgo de alucinacion: al ser un clasificador de intenciones, no genera texto libre; el riesgo se traslada a la etapa de extraccion de slots por reglas, que puede asignar dispositivos o entidades incorrectos si la frase no encaja con el gazetteer.
- Limitaciones de contexto o idioma: solo ingles; el modelo clasifica frases individuales, no conversaciones multi-turno ni documentos largos. Las clases con pocos ejemplos (`help_query`, `status_query`, `presence_query`, `weather_query`) muestran rendimiento pobre o nulo en la evaluacion.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribucion y sin garantia.
- Caveat importante para produccion: los archivos `joblib` son pickles de Python y su carga puede ejecutar codigo arbitrario; solo deben cargarse desde fuentes de confianza. El modelo se guardo con scikit-learn 1.9.1, por lo que conviene usar la misma version menor para evitar avisos o errores de carga.
- El modelo predice unicamente la intencion; la resolucion de entidades (dispositivo, color, fecha, hora) depende del codigo del proyecto y de `meta.json`, no del modelo.
- El umbral de confianza de 0,45 es un parametro de despliegue que conviene recalibrar segun la tasa de rechazo aceptable en produccion.
- El conjunto de evaluacion es pequeno (786 frases) y las metricas no estan verificadas de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/emocodex/momo-smart-home-intent
- Codigo del proyecto: https://github.com/emomo81/Smart-Home-Automation
- Dataset CLINC150: https://huggingface.co/datasets/clinc_oos
