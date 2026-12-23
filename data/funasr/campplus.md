# funasr/campplus

## Resumen

CAM++ es un modelo de extraccion de embeddings de hablante desarrollado por el equipo de FunASR (dentro del ecosistema ModelScope). Su funcion es convertir un clip de audio de voz en un vector de 192 dimensiones que representa la identidad del hablante, lo que permite tareas de verificacion de hablante (speaker verification) y diarizacion (speaker diarization). No es un modelo generativo de texto: es un extractor de representaciones acusticas especializado.

El modelo se distribuye integrado en la libreria FunASR y se usa habitualmente como componente `spk_model` dentro de pipelines de reconocimiento automatico del habla (ASR) que etiquetan quien habla en cada segmento. Su relevancia actual radica en que permite construir sistemas de transcripcion con atribucion de hablante de forma abierta y con licencia Apache 2.0, sin depender de servicios propietarios.

La arquitectura declarada es CAM++ (Class-Aware Multi-scale), opera a 16 kHz y produce embeddings de 192 dimensiones. El modelo esta etiquetado para chino (zh) e ingles (en), aunque al tratarse de un extractor acustico su aplicabilidad linguistica depende mas de las condiciones de grabacion que del idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CAM++ (Class-Aware Multi-scale) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (procesa clips de audio; la ventana depende del segmento de entrada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (distribuido a traves de la libreria funasr; el ejemplo carga el checkpoint con `AutoModel`) |

## Arquitectura y entrenamiento

CAM++ es una red neuronal de tipo discriminativo disenada para extraer embeddings de hablante. El nombre hace referencia a su enfoque "Class-Aware Multi-scale", orientado a capturar informacion de identidad del hablante a multiples escalas temporales y frecuenciales. El modelo procesa audio muestreado a 16 kHz y devuelve un vector de 192 dimensiones por clip.

La model card no proporciona detalles sobre el numero de parametros, el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste como fine-tuning discriminativo o funciones de perdida especificas (por ejemplo, AAM-softmax). Tampoco se documenta si existe una fase de entrenamiento con datos multilingues mas alla de las etiquetas zh/en declaradas. Toda esta informacion debe considerarse no disponible a partir de la documentacion publicada.

## Capacidades

- Extraccion de embeddings de hablante de 192 dimensiones a partir de clips de audio mono-hablante.
- Verificacion de hablante mediante comparacion de embeddings con similitud coseno y un umbral calibrado sobre grabaciones representativas.
- Diarizacion de hablantes cuando se integra como `spk_model` en un pipeline FunASR junto con VAD (`fsmn-vad`), puntuacion (`ct-punc`) y ASR (`paraformer-zh`).
- Produccion de etiquetas de hablante por segmento, con marcas de inicio y fin en milisegundos derivadas de la deteccion de actividad de voz.
- Ejecucion en CPU, segun el ejemplo oficial, sin requerir GPU.
- No es un modelo de generacion de texto, razonamiento, codigo ni vision; no soporta tool calling ni modo de razonamiento extendido.

## Casos de uso

- Diarizacion en transcripciones de reuniones: integrado en un pipeline FunASR con VAD y ASR, el modelo asigna un identificador de hablante a cada segmento de voz, permitiendo generar actas o transcripciones atribuidas por participante.
- Verificacion de identidad en call centers: se extrae un embedding de referencia por cliente y se compara con el embedding del clip entrante mediante similitud coseno, con un umbral calibrado para reducir falsos positivos.
- Control de calidad de grabaciones: comparar embeddings de distintas tomas de un mismo locutor para detectar cambios de microfono, ruido o sustituciones de voz en un corpus de entrenamiento de ASR.
- Segmentacion de corpus para entrenamiento: agrupar automaticamente clips de audio por hablante antes de anotar o balancear un dataset de voz, usando clustering sobre los embeddings de 192 dimensiones.
- Analisis forense de audio: apoyar la comparacion entre grabaciones de referencia y grabaciones dubitadas, siempre como evidencia auxiliar y no como prueba concluyente.
- Sistemas de autenticacion de voz de baja criticidad: complemento a otros factores de autenticacion en entornos donde no se requiere seguridad biometrica de alto nivel.
- Indexacion y busqueda de archivos de audio: generar embeddings por segmento para recuperar intervenciones de un mismo hablante en un archivo historico de grabaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el ejemplo oficial se ejecuta en CPU (`device="cpu"`), lo que sugiere un modelo ligero.
- GPU recomendadas: no disponible; al ser un extractor de embeddings de audio, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superiores) seria suficiente, aunque no hay datos oficiales que lo confirmen.
- Cabe en GPU consumer: si, segun el diseno del modelo y su ejecucion en CPU documentada.
- Opciones de despliegue: libreria `funasr` con `AutoModel`; el pipeline completo de diarizacion con `paraformer-zh`, `fsmn-vad`, `ct-punc` y `campplus` ocupa aproximadamente 2 GB en disco segun la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Embedding | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CAM++ (funasr/campplus) | Extractor de embeddings de hablante | 192 dim | Audio 16 kHz | Apache 2.0 | Hugging Face y FunASR |
| Modelos de speaker verification de SpeechBrain (por ejemplo, ECAPA-TDNN) | Extractor de embeddings de hablante | 192 dim (segun variante) | Audio 16 kHz | Apache 2.0 (segun variante) | Hugging Face y SpeechBrain |
| Modelos de diarizacion como pyannote/embedding | Extractor de embeddings de hablante | 512 dim | Audio 16 kHz | Licencia especifica de pyannote | Hugging Face |

La comparativa se ofrece como referencia estructural; no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo; al operar sobre voz, puede verse afectado por sesgos derivados de la distribucion de los datos de entrenamiento (acentos, genero, edad, calidad de grabacion).
- Riesgo de confusion entre hablantes con timbres similares, especialmente en grabaciones con ruido o canales telefonicos; el umbral de decision debe calibrarse sobre datos representativos.
- Los identificadores de hablante generados en diarizacion son locales a cada grabacion; no son identidades persistentes entre archivos.
- Las marcas temporales de los segmentos provienen del VAD, por lo que un segmento puede abarcar varias frases y los limites no son exactos a nivel de palabra.
- El modelo esta etiquetado para zh y en; su comportamiento en otros idiomas no esta documentado.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar el cumplimiento de las licencias de los modelos auxiliares del pipeline (VAD, puntuacion, ASR) y de las normativas de proteccion de datos aplicables al tratamiento de voz.
- No se dispone de informacion sobre cuantizacion ni sobre formatos de pesos alternativos, lo que limita las opciones de optimizacion en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/funasr/campplus
- Repositorio FunASR en GitHub: https://github.com/modelscope/FunASR
- Guia de implementacion de FunASR: https://www.funasr.com/en/docs/speaker-emotion.html
- Modelo auxiliar de ASR citado en el ejemplo: https://huggingface.co/funasr/paraformer-zh
