# lukab/ka-fastconformer-v2

## Resumen

ka-fastconformer-v2 es un modelo de reconocimiento automatico del habla (ASR) para georgiano, desarrollado por el usuario lukab a partir del modelo base de NVIDIA `stt_ka_fastconformer_hybrid_large_pc`. Se trata de un fine-tuning sobre 501 horas de habla georgiana, mayoritariamente espontanea extraida de YouTube y de conversaciones telefonicas de aplicacion, que busca resolver el problema de la transcripcion de habla no leida y de llamadas, un escenario donde el modelo base de NVIDIA (entrenado con habla leida de Common Voice y FLEURS) obtiene un WER de 0,456 frente al 0,246 de este modelo.

El modelo emplea una arquitectura FastConformer hibrida con dos decodificadores: Transducer (por defecto, mas preciso) y CTC (mas rapido). Con 115 millones de parametros y un repositorio de 1,4 GB, esta pensado para despliegues de transcripcion en produccion donde el georgiano es el idioma principal, incluyendo telefonia simulada con codecs G.711 y Opus, ruido de fondo y puntuacion basica.

Su relevancia actual radica en que cubre un idioma de bajos recursos como el georgiano con un rendimiento medido en condiciones realistas de telefonia y habla espontanea, y publica de forma transparente los conjuntos de evaluacion, las condiciones de degradacion y las limitaciones de las referencias utilizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer hibrida (encoder Conformer + decodificadores Transducer y CTC) |
| Parametros totales | 115 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | clips de entrenamiento de 1-25 s; ventanas de inferencia de hasta 30 s |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | georgiano (ka) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | NeMo (.nemo); no disponible confirmacion de safetensors o GGUF |
| Frecuencia de entrada | 16 kHz mono (remuestrear audio telefonico de 8 kHz) |
| Salida | letras georgianas, espacios y los signos `.`, `,`, `?`; numeros escritos como palabras; sin digitos ni letras latinas |
| Libreria | NeMo (`nemo_toolkit[asr]`) |
| Modelo base | nvidia/stt_ka_fastconformer_hybrid_large_pc |
| Tamano del repositorio | 1,4 GB |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/stt_ka_fastconformer_hybrid_large_pc`, un FastConformer hibrido de NVIDIA con dos cabezas de decodificacion: Transducer, que es la opcion por defecto y mas precisa, y CTC, que prioriza velocidad. El fine-tuning se realizo sobre 501 horas de habla georgiana, con una composicion dominada por habla espontanea de YouTube y conversaciones de llamadas de aplicacion grabadas. Los datasets citados en la model card son `Peacockery/georgian-asr-corpus-v0`, `google/fleurs`, `espnet/yodas3` y `basis-ai/basis-conversations-1500`.

Una innovacion destacable es el entrenamiento con lineas telefonicas simuladas, codecs VoIP (G.711 mu-law a 8 kHz y Opus a 8 kbps) y ruido de fondo, de modo que el modelo mantiene el rendimiento en llamadas reales. La model card no detalla el numero exacto de tokens de audio ni si se aplicaron tecnicas de RLHF o DPO; no disponible. El modelo escribe puntuacion basica (punto, coma e interrogacion) y normaliza los numeros como palabras.

## Capacidades

- Transcripcion de voz a texto en georgiano, con salida en alfabeto georgiano.
- Dos modos de decodificacion intercambiables: Transducer (mas preciso) y CTC (hasta 2.900x tiempo real en A100 frente a 670x del Transducer).
- Robustez ante condiciones telefonicas: G.711 mu-law a 8 kHz, Opus a 8 kbps y ruido de fondo con 6 voces a 10 dB SNR.
- Puntuacion automatica limitada a los signos `.`, `,` y `?`, con alta precision y baja exhaustividad.
- Normalizacion de numeros: se escriben como palabras, no como digitos.
- Procesamiento de audio largo mediante segmentacion en ventanas de hasta 30 s.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio multimodal; no disponible.

## Casos de uso

- Transcripcion de llamadas de atencion al cliente: el modelo fue entrenado con codecs telefonicos y ruido, por lo que puede transcribir conversaciones de call center en georgiano con un WER de 0,284 en linea telefonica limpia y 0,446 con ruido de fondo a 10 dB SNR.
- Subtitulado de contenido de YouTube en georgiano: con un WER de 0,246 en canales no vistos durante el entrenamiento, es adecuado para generar subtitulos automaticos de creadores y canales institucionales.
- Transcripcion de discursos y comparecencias publicas: en el conjunto de instituciones publicas (Banco Nacional de Georgia, ministerios, radiodifusora publica) obtiene un WER de 0,116, lo que lo hace util para archivo y accesibilidad de contenido oficial.
- Analitica de conversaciones de aplicaciones de voz: las llamadas de aplicacion grabadas en `basis-ai/basis-conversations-1500` son parte del entrenamiento, y el modelo puede alimentar pipelines de mineria de conversaciones y control de calidad.
- Generacion de actas y resumenes a partir de reuniones: combinado con un modelo de lenguaje, la transcripcion con puntuacion (aunque esparsa) sirve como entrada para resumen automatico y extraccion de acciones.
- Investigacion en ASR para lenguas de bajos recursos: el modelo y sus conjuntos de evaluacion publicados permiten reproducir y comparar experimentos de fine-tuning sobre georgiano.
- Transcripcion por lotes de archivos de audio largos: mediante ventanas de 30 s y el decodificador CTC, se puede procesar grandes volumenes de audio con un throughput de hasta 2.900x tiempo real en una A100.

## Benchmarks y rendimiento

Resultados de WER/CER del decodificador Transducer en conjuntos de prueba retenidos (canales o hablantes no vistos en entrenamiento), con transcripciones normalizadas sin puntuacion y numeros como palabras:

| Conjunto de prueba | Clips | WER / CER |
|---|---|---|
| YouTube, 7 canales, subtitulos de creadores | 1.952 (7,8 h) | 0,246 / 0,108 |
| YouTube conversacional, 10 canales (referencias: subtitulos automaticos de YouTube) | 2.905 (6,4 h) | 0,209 / 0,077 |
| Instituciones publicas (referencias: subtitulos automaticos de YouTube) | 3.000 (8,0 h) | 0,116 / 0,035 |
| FLEURS georgiano, test | 774 (2,3 h) | 0,115 / 0,027 |
| Common Voice georgiano, test (ver nota) | 3.000 (4,9 h) | 0,045 / 0,009 |
| Conversaciones de llamadas de aplicacion, 9 hablantes retenidos | 3.000 (3,5 h) | 0,630 / 0,399 |

Comparacion con el modelo base en los mismos clips: YouTube 0,456, FLEURS 0,124, Common Voice 0,039.

Degradacion telefonica simulada (WER del Transducer):

| Condicion | YouTube (subtitulos de creadores) | YouTube conversacional | FLEURS |
|---|---|---|---|
| Limpio | 0,246 | 0,209 | 0,115 |
| Linea telefonica: G.711 mu-law, 8 kHz, 300-3400 Hz | 0,284 | 0,237 | 0,141 |
| VoIP: Opus a 8 kbps | 0,308 | 0,261 | 0,177 |
| Linea telefonica + 6 voces de fondo a 10 dB SNR | 0,446 | 0,385 | 0,253 |

Puntuacion (F1 por signo y precision/recall/exhaustividad de cualquier signo en la posicion correcta):

| Conjunto de prueba | Clips | `.` F1 | `,` F1 | Precision / recall / F1 |
|---|---|---|---|---|
| Instituciones publicas | 2.053 | 0,53 | 0,50 | 0,93 / 0,41 / 0,57 |
| YouTube conversacional | 1.114 | 0,47 | 0,39 | 0,89 / 0,30 / 0,45 |
| YouTube, subtitulos de creadores | 1.281 | 0,30 | 0,29 | 0,68 / 0,20 / 0,31 |
| Common Voice (frases leidas) | 2.990 | 0,99 | 0,83 | 0,96 / 0,94 / 0,95 |

Velocidad: en una A100 PCIe de 40 GB con lotes de 32 clips, el Transducer alcanza unas 670x tiempo real y el CTC unas 2.900x. En una RTX 6000 Ada, una ventana de 30 s tarda unos 264 ms con Transducer y 40 ms con CTC.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 115 M de parametros, el modelo es muy ligero y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: NVIDIA A100 (40 GB) para procesamiento por lotes de alto throughput; RTX 6000 Ada para inferencia de baja latencia; cualquier GPU consumer reciente (RTX 4090, RTX 3090, etc.) es suficiente por el tamano del modelo.
- Cabe en GPU consumer: si, dado el reducido numero de parametros (115 M) y el repositorio de 1,4 GB.
- Opciones de despliegue: NeMo (`nemo_toolkit[asr]`) es la via documentada; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: 264 ms por ventana de 30 s con Transducer y 40 ms con CTC en RTX 6000 Ada; 670x y 2.900x tiempo real respectivamente en A100 con lotes de 32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | WER YouTube espontaneo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lukab/ka-fastconformer-v2 | 115 M | ventanas de hasta 30 s | 0,246 | CC-BY-4.0 | Hugging Face, NeMo |
| nvidia/stt_ka_fastconformer_hybrid_large_pc | no disponible | no disponible | 0,456 | no disponible en la informacion proporcionada | Hugging Face, NeMo |
| Otros modelos ASR para georgiano | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa disponible se limita al modelo base de NVIDIA, sobre el que se observa una mejora de 0,456 a 0,246 en WER sobre YouTube espontaneo y de 0,124 a 0,115 en FLEURS. No se dispone de datos de otros modelos ASR georgianos en la informacion proporcionada.

## Limitaciones y advertencias

- El WER en conversaciones de llamadas de aplicacion es muy alto (0,630), aunque las referencias son transcripciones automaticas sin corregir, por lo que el error real es inferior; aun asi, el habla espontanea multipartita sigue siendo mucho mas dificil que el resto de escenarios.
- La puntuacion es precisa pero esparsa: escribe solo entre un quinto y dos quintos de los signos presentes en las referencias, y casi nunca escribe el signo de interrogacion.
- La puntuacion baja en subtitulos de YouTube puede deberse en parte a la inconsistencia de las propias referencias.
- La puntuacion en Common Voice (0,95 F1) esta inflada porque el modelo base se entreno con Common Voice 17 y los splits se rebarajan entre versiones; no debe leerse como una medida justa.
- Las referencias de subtitulos automaticos de YouTube contienen errores propios, por lo que las filas correspondientes son aproximadas.
- En FLEURS se excluyeron las frases con digitos porque la copia utilizada tenia los numeros mal escritos.
- El modelo solo soporta georgiano; no se documentan capacidades multilingues.
- La salida no incluye digitos ni letras latinas, lo que puede requerir postprocesado para aplicaciones que necesiten numeros o terminos en otros alfabetos.
- El audio de entrada debe ser de 16 kHz mono; el audio telefonico de 8 kHz debe remuestrearse antes de la inferencia.
- No se documentan sesgos especificos ni riesgos de alucinacion mas alla de los errores propios de un sistema ASR.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; conviene revisar las condiciones de los datasets de entrenamiento citados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lukab/ka-fastconformer-v2
- Modelo base: https://huggingface.co/nvidia/stt_ka_fastconformer_hybrid_large_pc
- Paper de FastConformer (arXiv 2305.05084): https://arxiv.org/abs/2305.05084
- Paper de Transducer (arXiv 1510.08484): https://arxiv.org/abs/1510.08484
- Dataset Peacockery/georgian-asr-corpus-v0: https://huggingface.co/datasets/Peacockery/georgian-asr-corpus-v0
- Dataset google/fleurs: https://huggingface.co/datasets/google/fleurs
- Dataset espnet/yodas3: https://huggingface.co/datasets/espnet/yodas3
- Dataset basis-ai/basis-conversations-1500: https://huggingface.co/datasets/basis-ai/basis-conversations-1500
