# loom-ai-org/citrinet-256-ls-loom

## Resumen

Citrinet-256-ls-loom es un export del modelo de reconocimiento automatico del habla (ASR) `nvidia/stt_en_citrinet_256_ls` de NVIDIA NeMo, un reconocedor CTC en ingles entrenado sobre LibriSpeech con aproximadamente 10 millones de parametros (9.757.298 exactos segun los safetensors). Lo publica la organizacion `loom-ai-org` como parte del ecosistema loom.cpp, un motor de inferencia alternativo que empaqueta el modelo en un unico fichero GGUF autodescriptivo que incluye las topologias del grafo, el tokenizador y el script controlador.

El modelo no introduce cambios en los pesos: la version F32 replica los parametros originales de NeMo, y el resto de ficheros son cuantizaciones derivadas. Su interes practico esta en el formato y el runtime: permite ejecutar un ASR CTC de NeMo sin depender del stack de PyTorch/NVIDIA NeMo, con un consumo de memoria muy bajo (13 MB en q8_0) y un rendimiento adecuado incluso en hardware de gama muy baja, como una Raspberry Pi Zero.

Es relevante para desarrolladores que necesitan transcripcion de audio en ingles en entornos con recursos limitados, despliegues embebidos o pipelines ligeros donde cargar un framework completo de deep learning resulta desproporcionado. Su alcance es deliberadamente acotado: reconocimiento de voz en ingles, salida en minusculas sin puntuacion y sin soporte multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Citrinet (red convolucional 1D con CTC), exportada a grafo loom.cpp en GGUF |
| Parametros totales | 9.757.298 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de inferencia gestionada por el driver) |
| Tipos de cuantizacion | F32 y q8_0 (incluidas en el repo) |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-4.0 |
| Formato de pesos | GGUF (F32 y q8_0); modelo base en NeMo |

## Arquitectura y entrenamiento

Citrinet es una arquitectura convolucional para ASR que combina convoluciones 1D con conexiones residuales y un cabezal CTC (Connectionist Temporal Classification) para alinear secuencias de audio con transcripciones sin necesidad de alineamientos forzados. La variante de 256 canales es la mas pequena de la familia, con unos 10 millones de parametros, pensada para inferencia de bajo coste.

El entrenamiento original de NVIDIA se realizo exclusivamente sobre LibriSpeech, un corpus de audiolibros en ingles leidos, lo que explica sus buenas cifras en ese dominio y su degradacion fuera de el. El export a loom.cpp no reentrena ni modifica los pesos en la version F32; las versiones cuantizadas aplican cuantizacion a los pesos de convolucion y proyeccion. No hay informacion sobre RLHF, DPO ni datos adicionales de ajuste, algo que tampoco aplica a un modelo CTC supervisado.

## Capacidades

- Reconocimiento automatico del habla en ingles con salida CTC.
- Transcripcion de audio mono a 16 kHz, en formato de lista de floats.
- Modo streaming: envio incremental de audio con actualizaciones parciales del texto y bandera `revised` cuando se reescribe texto previo.
- Inferencia por lotes sobre ficheros completos mediante `speech2text.infer`.
- Acceso al driver embebido (`model.infer`) para ajustar parametros no expuestos por la API de alto nivel.
- No soporta seleccion de idioma: cualquier argumento `language=` se ignora con aviso.
- No incluye tool calling, agentes, vision ni audio generativo; es exclusivamente ASR.

## Casos de uso

- Transcripcion de audiolibros y contenido leido en ingles: el modelo esta entrenado sobre LibriSpeech, por lo que rinde mejor en voz clara y ritmo pausado; ideal para digitalizar audiolibros o verificar narraciones.
- Subtitulado por streaming en aplicaciones de escritorio: la API `stream()` permite enviar audio en bloques de un segundo y mostrar el texto a medida que crece, adecuada para subtitulos en directo de voz leida.
- Despliegue en dispositivos embebidos: con 13 MB en q8_0 y un pico de 71 MB de memoria, cabe en una Raspberry Pi Zero y procesa 11 segundos de audio en 37 segundos, suficiente para dictado offline o registro de notas de voz.
- Preprocesado de pipelines de datos: transcribir grandes lotes de audio en ingles en servidores sin GPU, ya que el modelo es convolucional y ligero, para alimentar indices de busqueda o sistemas de analitica.
- Prototipado y evaluacion de runtimes: sirve como banco de pruebas para comparar el rendimiento de loom.cpp frente a NeMo, con la garantia de que la version F32 produce salida identica token a token en los 73 clips de test.
- Educacion e investigacion: modelo de referencia para estudiar arquitecturas CTC y cuantizacion, con licencia CC-BY-4.0 que permite uso academico y comercial con atribucion.
- Asistentes de voz locales: integrado en aplicaciones de escritorio o moviles que requieran transcripcion sin conexion y con huella de memoria minima.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son del propio autor del export:

| Metrica | F32 | q8_0 |
|---|---|---|
| Tasa de error de palabra (WER) en 73 clips de test | 9,39 % | 9,39 % |
| Transcripciones identicas token a token frente a F32 | 73/73 | 70/73 |
| Tamano del fichero | 40 MB | 13 MB |
| Tiempo de procesado de jfk.wav (11 s) en Raspberry Pi Zero | 64 s | 37 s |
| Pico de memoria en Raspberry Pi Zero | 96 MB | 71 MB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en F32 y en torno a 20-70 MB en q8_0; el modelo puede ejecutarse en CPU sin GPU.
- GPU recomendadas: cualquiera con soporte de loom.cpp; el modelo es tan pequeno que no requiere aceleracion dedicada. Funciona en CPU de escritorio, Raspberry Pi Zero y similares.
- Cabe en cualquier GPU consumer, incluida una GTX 1050 o una iGPU moderna; tambien en CPU.
- Opciones de despliegue: exclusivamente mediante loom.cpp y `loom-py-rt` (PyPI, version 1.0.0-rc17 o superior). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en Raspberry Pi Zero, q8_0 procesa 11 segundos de audio en 37 segundos (aproximadamente 0,3x tiempo real); en hardware de escritorio cabe esperar velocidades muy superiores, aunque no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | WER (LibriSpeech test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| citrinet-256-ls-loom | 9,76 M | ventana gestionada por driver | 9,39 % (73 clips) | CC-BY-4.0 | GGUF en HF, runtime loom.cpp |
| nvidia/stt_en_citrinet_256_ls | 9,76 M | ventana gestionada por NeMo | mismo modelo original | CC-BY-4.0 | NeMo en HF |
| citrinet-1024-loom (mencionado en la model card) | no disponible | no disponible | no disponible (mejor en conversacional/ruido) | no disponible | loom.cpp |
| whisper-small (referencia externa) | 244 M | 30 s | no disponible en esta informacion | MIT | transformers, whisper.cpp, etc. |

La comparativa con Whisper u otros ASR no se puede completar con datos de la informacion proporcionada; solo se dispone de la referencia interna al modelo base y a la variante citrinet-1024-loom, que segun el autor generaliza mejor fuera de LibriSpeech.

## Limitaciones y advertencias

- Entrenado solo con LibriSpeech: rinde mal en habla conversacional, con acentos marcados o ruido de fondo; el propio autor recomienda citrinet-1024-loom para esos casos.
- Salida en minusculas y sin puntuacion; los apostrofes se separan de la palabra (`frederick ' s`), lo que complica su uso directo en produccion sin postprocesado.
- Solo ingles: no admite seleccion de idioma y el argumento `language=` se ignora.
- Requiere loom 1.0.0-rc17 o superior para decodificar el tokenizador WordPiece (wpe) de NeMo; versiones anteriores rechazan el fichero con error de tokenizador no soportado.
- Riesgo de alucinacion: como todo modelo CTC, puede producir transcripciones plausibles pero incorrectas en audio degradado; no hay mecanismo de confianza documentado.
- Sesgos: no se documentan analisis de sesgo; al entrenarse sobre audiolibros, puede tener peor desempeno con voces no nativas o variedades dialectales.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; hay que conservar la atribucion a NVIDIA y a loom-ai-org.
- Ecosistema limitado: solo funciona con loom.cpp/loom-py-rt, lo que reduce la portabilidad frente a formatos mas extendidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-ai-org/citrinet-256-ls-loom
- Modelo base: https://huggingface.co/nvidia/stt_en_citrinet_256_ls
- Repositorio loom.cpp: https://github.com/loom-ai-org/loom.cpp
- Repositorio loom-exporter: https://github.com/loom-ai-org/loom-exporter
- Repositorio loom-py: https://github.com/loom-ai-org/loom-py
- Paquete PyPI loom-py-rt: https://pypi.org/project/loom-py-rt/
