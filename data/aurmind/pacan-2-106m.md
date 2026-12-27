# aurmind/PACAN-2-106M

## Resumen
PACAN-2-106M (nombre interno "Zheka «Kipish» Mukhin") es un modelo de generacion de texto en ruso desarrollado por aurmind (Dima Firsov) y entrenado desde cero, no derivado de ningun modelo preexistente. Con 106.355.840 parametros en FP32 y un contexto de 4.096 tokens, esta pensado como un experimento de bajo presupuesto (401 rublos de alquiler de una RTX 4090) para un asistente conversacional de estilo coloquial y con respuestas cortas.

Es relevante por su enfoque: un decodificador Transformer de 18 bloques y anchura 640 entrenado con 1.286.854.471 tokens de un corpus propio en ruso (fundamentalmente Wikipedia rusa, mas Pikabu, Tolstoy Digital, transcripciones, RuHeritage y Wikinews), seguido de varias fases de ajuste supervisado sobre instrucciones y dialogos de juego. No es un modelo de proposito general: el propio autor documenta que su rendimiento se concentra en reconocer situaciones de entrenamiento y que la generacion libre sobre tareas nuevas es muy limitada.

La model card es inusualmente honesta sobre las limitaciones: en una evaluacion de 20 preguntas con formulaciones nuevas sobre situaciones conocidas, el modelo acierta entre 16 y 18 casos, pero en 20 tareas fuera del conjunto de calibracion obtiene 0 respuestas utiles. Repite literalmente respuestas de entrenamiento en el 36,7% de 512 consultas, lo que indica un fuerte sobreajuste al conjunto de dialogo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only: 18 bloques, anchura 640, 10 cabezas de 64 dimensiones, mascara causal, RoPE, SwiGLU (anchura 1.920), RMSNorm |
| Parametros totales | 106.355.840 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (historial + consulta + respuesta) |
| Tipos de cuantizacion | No disponible; pesos publicados en FP32 |
| Idiomas soportados | Ruso (`ru`) |
| Licencia | No disponible |
| Formato de pesos | SafeTensors (`model.safetensors`), FP32 (425,4 MB); tokenizador en `tokenizer.json` |

Detalles adicionales de la arquitectura:

- Tokenizador: BPE a nivel de bytes propio, con vocabulario de 16.384 tokens.
- Empatillamiento (weight tying) entre el embedding de entrada y la proyeccion de salida.
- Parametros del repositorio: 0,4 GB; descargas y likes en el Hub: 0.
- Metadato de inferencia en la model card: `inference: false`.

## Arquitectura y entrenamiento
El modelo es un Transformer decoder-only de tamano pequeno (106M de parametros, 18 capas, 10 cabezas de atencion de 64 dimensiones, dimension de modelo 640). La MLP usa SwiGLU con anchura intermedia 1.920 y se aplica RMSNorm. La atencion es causal con codificacion posicional rotatoria (RoPE). El tokenizador es un BPE de bytes entrenado por el autor con vocabulario de 16.384 tokens, y se comparten los pesos del embedding y de la proyeccion de salida.

El entrenamiento fue por fases, documentado detalladamente en la model card:

1. Pretentrenamiento linguistico hasta el paso 78.544, iniciado en un Apple M5, continuado en Colab y finalizado en una RTX 4090. Vio 2.622.753 fragmentos y 1.286.854.471 tokens de su propio vocabulario. Fuentes principales: Wikipedia rusa (`wikimedia/wikipedia`), con mezcla de Pikabu (`aiplatforms/Pikabushnik-RuDataset`), Tolstoy Digital, transcripciones, RuHeritage y Wikinews.
2. Ajuste supervisado en el paso 80.962, con dos pasadas sobre 9.666 ejemplos seleccionados de `lksy/ru_instruct_gpt4`. El autor indica que esta version intermedia acerto 4 de 120 tareas de control y que por ello acoto la tarea a replicas cortas de juego.
3. Ajuste para llamadas y respuestas de juego en los pasos 81.520 y 81.602, con comparacion entre respuestas propias y ajenas (un esquema tipo preferencia/rechazo).
4. Version final en el paso 81.692, con 72 situaciones y cinco formulaciones por situacion con una respuesta autoria unica; dos pasadas de 360 ejemplos, 90 actualizaciones.

El autor publica la curva de NLL de validacion construida con 391 mediciones del pretentrenamiento y aclara que el humor se evaluo por separado. No se informa de tecnica de decodificacion especulativa, atencion lineal ni otras innovaciones; la model card simplemente especifica temperatura 0 para determinismo en los ejemplos y temperatura 0,4 en las evaluaciones.

## Capacidades
- Generacion de texto en ruso con frases cortas y estilo coloquial ("пацанский" registro).
- Dialogo conversacional de replicas breves, pensado como personaje de juego de mesa (вызовы и ответы, "challenges").
- Reconocimiento y respuesta a 72 situaciones de juego con formulaciones variadas, segun los datos de la model card.
- Generacion determinista con temperatura 0, util para demostrar la dependencia del contexto (el ejemplo del balon en las ramas frente a en el ascensor).
- Soporte de tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible; el autor no documenta ninguna capacidad de este tipo.
- Capacidades multilingues: solo ruso.
- Capacidades especiales (vision, audio, modo thinking): no disponible. No hay etiquetas think ni deliberacion explicita documentada.
- Capacidad de razonamiento general, matematicas, codigo: no documentada; el autor afirma que en tareas fuera del dominio calibrado las puntuaciones son 0.

## Casos de uso
- Personaje conversacional en un juego de mesa o de rol: el modelo esta ajustado con 72 situaciones de juego y cinco formulaciones por situacion, por lo que puede responder improvisaciones breves y con un tono marcado cuando el guion coincide con dominio de entrenamiento.
- Prototipos de chatbot en ruso con presupuesto minimo: los pesos FP32 ocupan 425,4 MB y pueden inferirse en un portatil Apple o en una GPU de consumo, lo que sirve para validar el pipeline de inferencia (tokenizador BPE propio, safetensors, generacion autoregresiva) antes de migrar a un modelo mayor.
- Investigacion educativa sobre sobreajuste y memorizacion: el autor publica cifras de repeticion literal (36,7% en 512 preguntas conocidas) y de contaminacion por memoria en 7.765 generaciones, lo que hace de este modelo un caso de estudio reproducible de memorizacion en modelos pequenos.
- Demostraciones de dependencia de contexto y sensibilidad a perturbaciones: cambiar una palabra (ramas por ascensor) muestra como un modelo entrenado sobre patrones reconoce la plantilla en lugar de leer el contexto; util en material docente sobre evaluacion de LLM.
- Generacion de respuestas breves para entornos offline: al no requerir servicios externos ni APIs, el modelo encaja en aplicaciones locales sin conexion, siempre que las prompts se restrinjan al dominio de juego o al estilo coloquial.
- Evaluacion comparativa de entrenamientos pequeños: con 106M de parametros y un costeاقع de 401 rublos en RTX 4090, sirve como linea base de referencia para experimentos de pretentrenamiento desde cero con corpus rusos y tecnicas de ajuste supervisado.

## Benchmarks y rendimiento
La model card no presenta benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Los unicos datos publicados son evaluaciones propias sobre preguntas de juego:

| Prueba de la version final | Respuestas adecuadas | Con humor |
|---|---:|---:|
| 20 situaciones conocidas con formulaciones nuevas | 16-17 | 15-16 |
| Otras 20 situaciones conocidas con formulaciones nuevas | 18 | 17 |
| Otras tareas fuera del conjunto de calibracion | 0 | 0 |

Notas de la metodologia: una tentativa por pregunta a temperatura 0,4; dos evaluadores LLM independientes sobre respuestas desordenadas; en la segunda prueba un tercer evaluador resolvio los casos dudosos. El autor aclara que en la segunda prueba los 18 aciertos coincidieron literalmente con las respuestas de entrenamiento, por lo que estas cifras miden reconocimiento de casos familiares y no generalizacion. No se evaluo la reaccion de jugadores humanos.

Datos adicionales de memorizacion publicados:

- 512 preguntas de juego conocidas: 188 repeticiones literales de la respuesta de entrenamiento (36,7%).
- De 4.975 generaciones evaluadas, dos contenian secuencias de 16 o mas tokens procedentes de fuentes externas: una de 29 repeticiones de un token sin letras ni digitos y otra de una palabra de 28 letras.
- En 320 probas nuevas en chat no se hallaron coincidencias de ocho tokens o mas con corpus externos verificados.
- Total de 7.765 generaciones analizadas en los dos modelos de la familia; no se encontraron citas textuales coherentes de 16 tokens o mas procedentes de fuentes externas cubiertas.

## Requisitos de hardware
- VRAM para inferencia: los pesos FP32 ocupan 425,4 MB; la memoria total necesaria incluye el contexto (4.096 tokens con vocabulario de 16.384 y anchura 640) y los buffers de atencion, pero no hay cifras publicadas. Una GPU de 2-4 GB deberia ser suficiente en FP32.
- GPU recomendadas: el autor lo entreno en una RTX 4090 (y comenzo en Apple M5 y Colab), pero para inferencia no es necesario ningun hardware especial.
- GPU de consumo: cabe con holgura en cualquier NVIDIA RTX de 8 GB o superior, e incluso en portatiles sin GPU; el autor ofrece demos en navegador (`https://aurmind.ru/pacan/` y chat con ambos modelos).
- Opciones de despliegue: la model card indica Python 3.12, `uv` y descarga manual de `run.py`, `model.safetensors` y `tokenizer.json` via "Files and versions"; el metadato del Hub marca `inference: false`, por lo que la inferencia directa en Hugging Face no esta habilitada. No se mencionan vLLM, llama.cpp, Ollama ni TGI; el propio autor implementa el script de inferencia en Python/NumPy segun las etiquetas del repositorio (`numpy`).
- Latencia y throughput: no disponibles. No se publican mediciones de velocidad de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vocabulario | Rendimiento | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|---|
| PACAN-2-106M | 106,4M | 4.096 | 16.384 | Reconocimiento de 72 situaciones de juego; 0 en tareas fuera de calibracion | No disponible | Hugging Face (`aurmind/PACAN-2-106M`) |
| PACAN-1-10M (Sidorych) | 10,6M | 256 | 8.192 | Segun el autor, olvida el contexto tras varias replicas; sin cifras publicadas | No disponible | Hugging Face (`aurmind/PACAN-1-10M`) |
| Alternativas rusas de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La model card solo compara con PACAN-1-10M del mismo autor; no se identifican modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias
- Sobreajuste fuerte a las 72 situaciones de entrenamiento: 188 de 512 respuestas (36,7%) repiten literalmente una respuesta de entrenamiento, y las tareas fuera del dominio calibrado obtuvieron 0 aciertos.
- Alucinacion y generacion incoherente: la model card reconoce que el modelo "pierde facilmente" conversaciones largas aunque el limite tecnico sea 4.096 tokens.
- Memorizacion de datos de entrenamiento: se detectaron secuencias de hasta 29 repeticiones de un token y una palabra de 28 letras procedentes de fuentes externas en generaciones; el propio autor advierte que otros prompts pueden dar resultados distintos.
- No es un modelo de proposito general: no hay resultados de razonamiento, matematicas, codigo ni instrucciones fuera de juego.
- Idioma: solo ruso; no hay evaluaciones en castellano ni en otras lenguas.
- Licencia no especificada: el Hub no publica licencia y la model card remite a `DATA_SOURCES.md` para las condiciones de uso. No puede asumirse uso comercial sin revisar ese documento.
- Capacidades de agente, tool calling y function calling no soportadas ni documentadas.
- Los rankings de humor se basan en evaluadores LLM, no en usuarios humanos; el autor no midio la reaccion de jugadores reales.
- `inference: false` en el Hub: no se puede usar el widget de inferencia directo, hay que descargar los archivos y ejecutar `run.py`.
- El impacto de aprendizaje se documento en un solo hardware y con una semilla; no se reportan multiples ejecuciones ni intervalos de confianza para las metricas de linguabiolinguistico.

## Enlaces
- Hugging Face: https://huggingface.co/aurmind/PACAN-2-106M
- Demo en navegador: https://aurmind.ru/pacan/
- Chat con ambos modelos: https://aurmind.ru/pacan/#chat
- Historia del entrenamiento: https://aurmind.ru/pacan/training/
- Coste de la GPU: https://aurmind.ru/pacan/cost/
- Explicacion del decodificador: https://aurmind.ru/pacan/engineering/
- PACAN-1-10M: https://huggingface.co/aurmind/PACAN-1-10M
- Fuentes y condiciones de uso (fichero local del repositorio): `DATA_SOURCES.md`
- Dataset de pretentrenamiento principal: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset de mezcla (Pikabu): https://huggingface.co/datasets/aiplatforms/Pikabushnik-RuDataset
- Dataset de ajuste supervisado: https://huggingface.co/datasets/lksy/ru_instruct_gpt4
