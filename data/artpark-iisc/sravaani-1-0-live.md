# ARTPARK-IISc/SraVaani-1.0-live

## Resumen

SraVaani-1.0-live es un modelo de reconocimiento automatico del habla (ASR) en streaming desarrollado por ARTPARK-IISc, orientado a lenguas indicas y a escenarios de code-switching con ingles. Se construye sobre una arquitectura FastConformer con decodificacion TDT (Token-and-Duration Transducer) y mecanismos cache-aware que permiten transcripcion incremental en tiempo real sin necesidad de reprocesar el audio completo en cada paso.

El modelo cubre 22 idiomas (21 lenguas indicas mas ingles: asames, bengali, bodo, dogri, gujarati, hindi, kannada, konkani, maithili, malayalam, manipuri, marati, nepali, oriya, punyabi, sanscrito, santali, sindhi, tamil, telugu y ingles) y esta publicado con licencia MIT, aunque el acceso al repositorio esta restringido y requiere aceptar condiciones en Hugging Face. Con un tamano de repositorio de aproximadamente 1.0 GB, esta pensado para despliegues de transcripcion de baja latencia en contextos multilingues del subcontinente indio, un nicho historicamente mal cubierto por los modelos ASR generalistas.

Su relevancia actual radica en la combinacion de streaming nativo, cobertura amplia de lenguas de bajos recursos y soporte explicito de code-switching, tres requisitos habituales en aplicaciones de atencion al cliente, subtitulado en directo y asistentes de voz en India que los modelos ASR convencionales no resuelven de forma conjunta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificacion TDT (Token-and-Duration Transducer), cache-aware para streaming |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio en streaming, sin ventana de texto fija) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 22: as, bn, brx, doi, gu, hi, kn, kok, mai, ml, mni, mr, ne, or, pa, sa, sat, sd, ta, te, en |
| Licencia | MIT |
| Formato de pesos | no disponible (repositorio de 1.0 GB en transformers con custom_code) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura FastConformer, variante optimizada del Conformer que reduce el coste computacional mediante subsampling agresivo y atencion con kernels eficientes. Sobre el encoder se aplica un decodificador TDT, que predice conjuntamente tokens y duraciones, lo que permite emitir transcripciones parciales de forma incremental y reducir el numero de pasos de decodificacion frente a un transducer clasico.

La caracteristica diferencial es el diseno cache-aware: el encoder mantiene estados en cache entre fragmentos de audio, de modo que el modelo procesa ventanas cortas de audio de forma continua sin recalcular el historial completo. Esto habilita inferencia en streaming con latencia baja, adecuada para transcripcion en directo. El modelo esta etiquetado como feature-extraction y automatic-speech-recognition, y el repositorio incluye codigo personalizado (custom_code) para cargar la arquitectura en transformers.

No se dispone en la informacion proporcionada de datos sobre el numero de horas de entrenamiento, la composicion del dataset, el uso de tecnicas de aumento de datos o si hubo etapas de ajuste fino supervisado adicionales. El identificador de arXiv asociado al modelo es 2608.08235, que presumiblemente contiene el detalle del entrenamiento y la evaluacion.

## Capacidades

- Reconocimiento automatico del habla en 22 idiomas, con enfasis en lenguas indicas de distintos recursos y familias (indoarias, dravidicas, austroasiaticas, tibeto-birmanas).
- Transcripcion en streaming con decodificacion incremental cache-aware, apta para audio en tiempo real.
- Soporte de code-switching, en particular combinaciones de lenguas indicas con ingles, frecuentes en habla real en India.
- Salida a nivel de token con marcas de duracion (TDT), util para alineamiento temporal y subtitulado.
- Extraccion de caracteristicas acusticas (pipeline feature-extraction) para tareas posteriores.
- No se documentan capacidades de traduccion, diarizacion de hablantes, puntuacion automatica ni deteccion de emociones en la informacion disponible.
- No se documenta soporte explicito de tool calling ni de agentes; es un modelo puramente de ASR.

## Casos de uso

- Subtitulado en directo de television y eventos: el modo streaming con cache permite emitir transcripciones parciales con latencia baja mientras el audio llega en tiempo real, sin esperar a que termine la locucion.
- Atencion al cliente telefonica en India: el modelo reconoce llamadas donde el hablante alterna hindi, tamil, bengali o marati con ingles, un patron habitual que los ASR monolingues transcriben mal.
- Asistentes de voz para servicios publicos: transcripcion de consultas en lenguas regionales de bajos recursos (bodo, santali, manipuri, konkani) para enrutar solicitudes en centros de atencion ciudadana.
- Generacion de actas y notas de reunion multilingues: el modelo procesa audio de reuniones con participantes de distintos estados y produce texto base para resumen posterior con un LLM.
- Indexacion y busqueda de archivos de audio: transcripcion por lotes de grabaciones historicas en lenguas indicas para hacerlas buscables en archivos de radio, universidades o administraciones.
- Accesibilidad en tiempo real: transcripcion de clases, conferencias o videollamadas para personas con discapacidad auditiva, con cobertura de lenguas que los modelos comerciales no ofrecen.
- Analisis de calidad en call centers: alimentar pipelines de analitica con transcripciones alineadas temporalmente para medir tiempos de respuesta, palabras clave y cumplimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio referencia el articulo arXiv:2608.08235, que previsiblemente contiene las evaluaciones en conjuntos como FLEURS, Common Voice o Vaani, pero los numeros no constan en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision. Con un repositorio de 1.0 GB, la huella en memoria de los pesos ronda ese orden de magnitud; el consumo real depende de la longitud de la cache de streaming y del tamano de lote.
- GPU recomendadas: no se especifican en la informacion disponible. Por el tamano del modelo, es razonable esperar ejecucion en GPU consumer de gama media-alta (RTX 3090, RTX 4090) y en GPU de datacenter (A100, H100) para despliegues con muchas sesiones concurrentes.
- Cabe en GPU consumer: si, previsiblemente, dado el tamano de 1.0 GB del repositorio, aunque no hay confirmacion oficial en los datos disponibles.
- Opciones de despliegue: al estar integrado en transformers con custom_code, el despliegue natural es mediante la libreria transformers; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles. El diseno cache-aware y TDT esta orientado a baja latencia, pero no se aportan cifras de RTF ni de latencia en milisegundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / modalidad | Idiomas indicos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SraVaani-1.0-live | no disponible (repo 1.0 GB) | Audio en streaming, cache-aware | 21 lenguas indicas + ingles | MIT | Gated en Hugging Face |
| Whisper large-v3 (OpenAI) | 1550 M | Audio por ventanas de 30 s, no streaming nativo | Cobertura parcial y desigual | MIT | Abierto |
| IndicWhisper (AI4Bharat) | no disponible | Audio por ventanas | Lenguas indicas principales | no disponible | Abierto en Hugging Face |
| Conformer indico generico | variable | Audio offline | Variable | variable | Variable |

La comparativa detallada con numeros de WER no esta disponible en la informacion proporcionada. Cualitativamente, la ventaja de SraVaani-1.0-live frente a Whisper es el streaming nativo y la cobertura de lenguas de muy bajos recursos; frente a IndicWhisper, el soporte de decodificacion incremental y de code-switching explicito.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de descargar los pesos, lo que anade un paso administrativo en pipelines automatizados.
- Licencia MIT: permite uso comercial y modificacion, pero conviene revisar las condiciones adicionales que se aceptan al desbloquear el repositorio, ya que pueden imponer obligaciones no recogidas en la licencia.
- Riesgo de alucinacion en ASR: como todo modelo de transcripcion, puede generar palabras plausibles en segmentos con ruido, acentos marcados o audio de baja calidad; no se documentan tasas de alucinacion.
- Cobertura desigual entre idiomas: lenguas con muchos datos (hindi, tamil, telugu, bengali) previsiblemente rinden mejor que lenguas de muy bajos recursos (bodo, santali, manipuri, konkani), aunque no se aportan cifras por idioma.
- Dependencia de codigo personalizado: la carga requiere confiar en el codigo incluido en el repositorio (custom_code), lo que implica revisar su procedencia antes de desplegar en produccion.
- Sin datos de robustez: no se documenta el comportamiento con solapamiento de hablantes, musica de fondo, telefonia de banda estrecha ni ruido ambiental.
- Modelo solo de ASR: no realiza traduccion, diarizacion ni puntuacion; esas funciones requieren modelos adicionales en el pipeline.
- Fecha de creacion del repositorio: 2026-12-09, con ultima actualizacion 2026-12-15; el modelo es reciente y puede carecer de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/ARTPARK-IISc/SraVaani-1.0-live
- Articulo asociado (referencia en tags): https://arxiv.org/abs/2608.08235
- Organizacion ARTPARK-IISc en Hugging Face: https://huggingface.co/ARTPARK-IISc
