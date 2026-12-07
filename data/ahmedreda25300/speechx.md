# AhmedReda25300/SpeechX

## Resumen

SpeechX es un clasificador de audio multi-tarea desarrollado por AhmedReda25300 a partir del codificador de Whisper-base de OpenAI. El modelo predice simultaneamente el genero del hablante y el idioma del audio en una sola pasada hacia delante, reutilizando el extractor de caracteristicas log-mel de Whisper (80 bins) y descartando por completo el decodificador. Con 20,6 millones de parametros, es un modelo muy ligero orientado a tareas de enrutamiento previo y etiquetado rapido de audio.

Su relevancia practica esta en la relacion entre precision y coste computacional: alcanza un 97,75 % de exactitud en clasificacion de genero y un 87,16 % de top-1 (97,10 % de top-5) en identificacion de idioma sobre 109 clases, con una latencia de 18,6 ms por clip en una GPU NVIDIA L4. Esto lo hace util como paso de pre-procesamiento en pipelines de ASR, analitica de call centers o auditoria de datasets, donde decidir el idioma antes de invocar un modelo de transcripcion grande reduce coste y latencia.

El modelo se distribuye en formato safetensors con pesos en fp16 (39 MB), licencia Apache-2.0 y carga nativa en Hugging Face mediante `auto_map` y `trust_remote_code`. No es un modelo generativo: su salida son dos cabezas lineales sobre un embedding de 512 dimensiones, una para genero (2 clases) y otra para idioma (109 clases).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador transformer de Whisper-base con dos cabezas lineales de clasificacion (pooling temporal medio) |
| Parametros totales | 20.647.535 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa clips cortos de audio a 16 kHz; ventana dependiente del extractor de Whisper) |
| Tipos de cuantizacion | fp16 (pesos publicados); fp32 para inferencia en CPU; el autor sugiere int8 como opcion para CPU en tiempo real |
| Idiomas soportados | 109 idiomas en la cabeza de identificacion de idioma (entrenado con 106 idiomas) |
| Licencia | Apache-2.0 (Whisper-base subyacente MIT; audio de Common Voice CC0) |
| Formato de pesos | safetensors (con codigo personalizado, `trust_remote_code`) |

## Arquitectura y entrenamiento

SpeechX sigue una arquitectura encoder-only sobre Whisper-base. El audio de entrada (mono, 16 kHz) pasa por el extractor de caracteristicas log-mel de Whisper (80 bins), luego por el codificador de Whisper-base de 20,6 millones de parametros en fp16, y finalmente por un pooling medio sobre el eje temporal que produce un embedding de 512 dimensiones. Sobre ese embedding se aplican dos cabezas lineales independientes: `Linear(512 → 2)` para genero y `Linear(512 → 109)` para idioma. El decodificador de Whisper no se utiliza en ningun punto.

El entrenamiento se realizo sobre 423.772 clips de audio en 106 idiomas (presumiblemente derivados de Common Voice, dado el etiquetado del modelo), con un conjunto de validacion de 50.000 clips estratificado en 108 idiomas. Se entrenaron 3 epocas con AdamW en bf16 y un scheduler OneCycle, usando una tasa de aprendizaje de 1e-4 para las cabezas y 1e-5 para el codificador. La innovacion principal es la eficiencia: ambas predicciones se obtienen en una sola pasada hacia delante, sin necesidad de dos modelos separados ni de decodificacion autoregresiva.

## Capacidades

- Clasificacion de genero del hablante (2 clases: female/male) con 97,75 % de exactitud en validacion.
- Identificacion de idioma sobre 109 clases con 87,16 % de top-1 y 97,10 % de top-5.
- Inferencia multi-tarea en una sola pasada: genero e idioma se predicen simultaneamente.
- Salida con confianza: el metodo `predict` devuelve probabilidades por clase y un top-k de idiomas.
- Procesamiento por lotes (batch) con throughput de 270 clips/s en GPU L4.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo generativo).
- No tiene modo de pensamiento (thinking), vision ni audio generativo.
- Capacidad multilingue limitada a la clasificacion de 109 idiomas, no a generacion de texto.

## Casos de uso

- Enrutamiento previo en pipelines de ASR: clasificar el idioma de cada clip antes de enviarlo al modelo de transcripcion adecuado, evitando cargar modelos multilingues grandes para audios de un solo idioma. La latencia de 18,6 ms por clip permite hacerlo en tiempo real.
- Analitica de call centers: etiquetar automaticamente llamadas por idioma y genero del hablante para segmentar metricas, enrutar a agentes o auditar la cobertura linguistica del servicio.
- Auditoria y etiquetado de datasets de audio: procesar grandes volumenes de clips (270 clips/s en GPU) para verificar la distribucion de idiomas y genero antes de entrenar otros modelos.
- Perfilado de asistentes de voz: detectar el idioma y el genero del usuario en los primeros milisegundos de interaccion para adaptar respuestas o seleccionar voces TTS.
- Filtrado y control de calidad en plataformas de contenido: clasificar clips subidos por usuarios para moderacion o para enrutar a revision humana segun el idioma detectado.
- Pre-procesamiento en dispositivos con CPU: con cuantizacion int8 o destilacion a whisper-tiny, el autor sugiere su uso para LID/genero en tiempo real sin GPU, util en entornos embebidos o de bajo coste.
- Investigacion linguistica: analisis de distribuciones de idioma y genero en corpus de habla, con la ventaja de que la salida top-k permite estudiar confusiones entre idiomas cercanos.

## Benchmarks y rendimiento

Resultados de validacion sobre 50.000 clips (datos de la model card):

| Tarea | Metrica | Valor |
|---|---|---|
| Genero (2 clases) | Accuracy | 97,75 % |
| Genero (2 clases) | Precision macro | 97,52 % |
| Genero (2 clases) | Recall macro | 97,63 % |
| Genero (2 clases) | F1 macro | 97,58 % |
| Idioma (109 clases) | Top-1 accuracy | 87,16 % |
| Idioma (109 clases) | Top-1 (66 idiomas con F1 >= 70 %) | 89,96 % |
| Idioma (109 clases) | Top-5 accuracy | 97,10 % |
| Idioma (109 clases) | F1 macro | 68,66 % |

F1 por idioma destacados: arabe 0,900; ingles 0,864; espanol 0,841; frances 0,859; aleman 0,858; italiano 0,844; portugues 0,794; ruso 0,806; turco 0,852; persa 0,832; urdu 0,839; hindi 0,659; japones 0,949; coreano 0,941; chino mandarin 0,880; indonesio 0,892; suajili 0,928; polaco 0,825; ucraniano 0,851.

Latencia:

| Dispositivo | Modo | Latencia |
|---|---|---|
| NVIDIA L4 (fp16) | clip individual (carga + features + forward) | 18,6 ms (54 clips/s) |
| NVIDIA L4 (fp16) | batch 64 | 237 ms/lote (270 clips/s) |
| CPU (8 hilos, fp32) | clip individual | 317 ms (3,2 clips/s) |

No se han publicado comparaciones directas con otros modelos de LID o clasificacion de genero en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 (pesos de 39 MB mas activaciones y buffers del extractor de features); en la practica cabe en cualquier GPU con al menos 2 GB.
- GPU recomendadas: NVIDIA L4 (referencia del autor), T4, A10, A100, H100; cualquier RTX consumer (RTX 3060 en adelante) es mas que suficiente.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas, incluidas las de portatiles con 4 GB de VRAM.
- Opciones de despliegue: carga nativa con `AutoModel.from_pretrained(..., trust_remote_code=True)` en Transformers; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no es un modelo generativo, por lo que estos servidores no aplican directamente). Para CPU se sugiere int8 o destilacion.
- Latencia y throughput: 18,6 ms por clip y 270 clips/s en batch 64 sobre L4 fp16; 317 ms por clip en CPU de 8 hilos en fp32.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpeechX | 20,6 M | Genero + idioma (109 clases) | clips de audio 16 kHz | Apache-2.0 | Hugging Face |
| Whisper-base (OpenAI) | 74 M | Transcripcion multilingue | audio 16 kHz | MIT | Hugging Face |
| Modelos de LID dedicados (p. ej. VoxLingua107) | variable | Identificacion de idioma | audio | variable | Hugging Face / papers |
| Clasificadores de genero sobre embeddings (p. ej. ECAPA-TDNN) | variable | Genero / speaker | audio | variable | SpeechBrain, etc. |

No se dispone de resultados comparativos publicados entre SpeechX y estas alternativas en la informacion proporcionada. La ventaja estructural de SpeechX frente a Whisper-base es el coste (20,6 M frente a 74 M parametros) y la especializacion en clasificacion en lugar de transcripcion; frente a clasificadores dedicados, la ventaja es la doble tarea en una sola pasada.

## Limitaciones y advertencias

- El modelo no es generativo: no produce texto, codigo ni razonamiento; cualquier uso que requiera generacion esta fuera de su alcance.
- Idiomas con menos de 50 clips de entrenamiento son poco fiables; el F1 macro de idioma (68,66 %) es notablemente inferior al top-1, lo que indica un desequilibrio fuerte entre clases.
- El hindi tiene un F1 bajo (0,659) pese a ser un idioma de gran volumen; conviene validar por idioma antes de desplegar.
- La clasificacion de genero es binaria (female/male) y no contempla identidades no binarias; puede producir errores en voces ambiguas o fuera de la distribucion de entrenamiento.
- Riesgo de sesgo: el rendimiento depende de la composicion de Common Voice, con posible infrarepresentacion de ciertos acentos, edades y condiciones de grabacion.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Whisper es MIT y el audio de Common Voice es CC0; conviene revisar las condiciones de las fuentes de datos si se redistribuye.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del autor; auditar el codigo antes de usarlo en produccion.
- En CPU en fp32 la latencia (317 ms/clip) no es apta para tiempo real sin cuantizacion o destilacion.
- No se han publicado datos de robustez frente a ruido, musica de fondo o audio telefónico de baja calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AhmedReda25300/SpeechX
- Whisper-base de OpenAI (modelo base): https://huggingface.co/openai/whisper-base
- Common Voice (dataset de audio, CC0): https://commonvoice.mozilla.org/
- Repositorio de Transformers (carga nativa): https://github.com/huggingface/transformers
- No se han encontrado en la informacion disponible papers, blogs, repositorios ni demos adicionales del autor.
