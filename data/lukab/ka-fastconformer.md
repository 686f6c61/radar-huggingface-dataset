# lukab/ka-fastconformer

## Resumen

ka-fastconformer es un modelo de reconocimiento automatico del habla (ASR) para georgiano desarrollado por el usuario lukab. Se trata de un ajuste fino del modelo de NVIDIA stt_ka_fastconformer_hybrid_large_pc, entrenado sobre 501 horas de habla georgiana, en su mayoria habla espontanea extraida de YouTube, ademas de conversaciones telefonicas grabadas en aplicaciones. El modelo esta disenado especificamente para funcionar bien en llamadas telefonicas y audio degradado, y produce transcripciones con puntuacion basica.

La arquitectura es un encoder FastConformer de 115 millones de parametros que alimenta dos decoders: un Transducer (el predeterminado, mas preciso) y un CTC (mas rapido). El modelo fue entrenado con lineas telefonicas simuladas, codecs VoIP y ruido de fondo para mejorar su robustez en condiciones reales de telefonia. La salida se limita a letras georgianas, espacios y los signos `.`, `,` y `?`, con los numeros escritos como palabras.

Su relevancia radica en que el modelo base de NVIDIA fue entrenado sobre habla leida (Common Voice y FLEURS), mientras que este ajuste fino aborda el habla espontanea y las conversaciones telefonicas, reduciendo el WER de 0,456 a 0,246 en habla espontanea de YouTube no vista durante el entrenamiento. Es un modelo especializado, ligero y con licencia CC-BY-4.0 que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer hibrido (encoder FastConformer + decoders Transducer y CTC) |
| Parametros totales | 115M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | clips de 1-25 s en entrenamiento; ventanas de hasta 30 s recomendadas en inferencia |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | georgiano (ka) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | NeMo (.nemo); tamano del repo 1,4 GB |
| Frecuencia de muestreo de entrada | 16 kHz mono (remuestrear audio telefonico de 8 kHz) |
| Vocabulario de salida | letras georgianas, espacios y los signos `.`, `,`, `?`; numeros como palabras; sin digitos ni letras latinas |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura FastConformer hibrida de NVIDIA NeMo: un encoder FastConformer que alimenta simultaneamente un decoder Transducer (predeterminado, mas preciso) y un decoder CTC (mas rapido, unos puntos menos preciso). El modelo base es nvidia/stt_ka_fastconformer_hybrid_large_pc, entrenado originalmente sobre habla leida de Common Voice y FLEURS.

El ajuste fino se realizo sobre 501 horas de habla georgiana, compuesta principalmente por habla espontanea de canales de YouTube no incluidos en los conjuntos de test, ademas de conversaciones telefonicas grabadas en aplicaciones. Los datasets empleados incluyen Peacockery/georgian-asr-corpus-v0, google/fleurs, espnet/yodas3 y basis-ai/basis-conversations-1500. Durante el entrenamiento se aplicaron simulaciones de lineas telefonicas (G.711 mu-law, 8 kHz, 300-3400 Hz), codecs VoIP (Opus a 8 kbps) y ruido de fondo con multiples voces, con el objetivo de robustecer el modelo frente a condiciones reales de telefonia. El modelo incorpora puntuacion en la salida, entrenada sobre transcripciones con marcas.

## Capacidades

- Transcripcion de voz a texto en georgiano, incluyendo habla espontanea y conversacional.
- Reconocimiento robusto en audio telefonico degradado: lineas G.711 mu-law a 8 kHz, VoIP Opus a 8 kbps y ruido de fondo con multiples voces.
- Generacion de puntuacion basica: escribe los signos `.`, `,` y `?` (este ultimo con muy baja frecuencia).
- Normalizacion de numeros: los escribe como palabras, sin digitos.
- Dos modos de decodificacion: Transducer (mas preciso) y CTC (mas rapido, aproximadamente 4,3 veces mas veloz en GPU A100).
- Procesamiento por ventanas de hasta 30 s para audio largo.
- No soporta tool calling, function calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion de llamadas de atencion al cliente: el modelo esta entrenado con simulaciones de lineas telefonicas y codecs VoIP, por lo que mantiene un WER de 0,284 en linea telefonica limpia (frente a 0,246 en audio limpio) y puede integrarse en sistemas de analitica de llamadas o generacion de actas.
- Subtitulado de contenido de YouTube en georgiano: con un WER de 0,246 sobre habla espontanea de creadores, es adecuado para generar subtitulos automaticos en canales georgianos, con la ventaja de producir puntuacion basica.
- Transcripcion de reuniones y conversaciones multipartitas: aunque las llamadas espontaneas multipartitas son mas dificiles (WER 0,630 con referencias automaticas sin corregir), el modelo puede usarse para generar borradores de transcripcion que luego se revisan.
- Analisis de contenido audiovisual de instituciones publicas: con un WER de 0,116 en videos de instituciones publicas (Banco Nacional de Georgia, ministerios, radiodifusora publica), es util para indexar y buscar en archivos audiovisuales oficiales.
- Procesamiento por lotes de archivos de audio largos: mediante ventanas de hasta 30 s y el decoder CTC, que alcanza aproximadamente 2.900x tiempo real en una A100, permite transcribir grandes volumenes de audio en pipelines de datos.
- Sistemas de dictado o notas de voz en georgiano: para audio de habla leida (FLEURS WER 0,115; Common Voice WER 0,045, aunque esta ultima cifra no es una evaluacion justa), el modelo ofrece transcripciones precisas con puntuacion.
- Investigacion en ASR de bajo recursos: como modelo de 115M parametros con licencia CC-BY-4.0, sirve como base para experimentos de ajuste fino en otras lenguas o dominios con recursos limitados.

## Benchmarks y rendimiento

Resultados del decoder Transducer (el predeterminado). WER es la proporcion de palabras erroneas y CER la de letras erroneas; menor es mejor. Todos los conjuntos de test son retenidos: sus canales o hablantes nunca aparecen en entrenamiento. Antes de puntuar, las transcripciones se normalizaron sin puntuacion y con numeros como palabras.

| Conjunto de test | Clips | WER / CER |
|---|---|---|
| YouTube, 7 canales, subtitulos de creadores | 1.952 (7,8 h) | 0,246 / 0,108 |
| YouTube conversacional, 10 canales (referencias: subtitulos automaticos de YouTube) | 2.905 (6,4 h) | 0,209 / 0,077 |
| Instituciones publicas (referencias: subtitulos automaticos de YouTube) | 3.000 (8,0 h) | 0,116 / 0,035 |
| FLEURS georgiano, test | 774 (2,3 h) | 0,115 / 0,027 |
| Common Voice georgiano, test (ver nota) | 3.000 (4,9 h) | 0,045 / 0,009 |
| Conversaciones de llamadas de app, 9 hablantes retenidos (referencias: transcripciones automaticas sin corregir) | 3.000 (3,5 h) | 0,630 / 0,399 |

Notas sobre los conjuntos: las referencias de subtitulos automaticos de YouTube contienen errores propios, por lo que esas filas son aproximadas. En FLEURS se excluyeron las frases con digitos. La puntuacion de Common Voice no es una evaluacion justa porque el modelo base se entreno con Common Voice 17 y los splits cambian entre releases. En las conversaciones de llamadas, las referencias son transcripciones automaticas sin corregir, por lo que el error real es menor. El modelo base sobre los mismos clips obtiene: YouTube 0,456, FLEURS 0,124, Common Voice 0,039.

Llamadas telefonicas simuladas (mismos clips degradados de forma identica, condicion sembrada por id de clip):

| Condicion | YouTube, subtitulos de creadores | YouTube conversacional | FLEURS |
|---|---|---|---|
| Limpio | 0,246 | 0,209 | 0,115 |
| Linea telefonica: G.711 mu-law, 8 kHz, 300-3400 Hz | 0,284 | 0,237 | 0,141 |
| VoIP: Opus a 8 kbps | 0,308 | 0,261 | 0,177 |
| Linea telefonica + 6 voces de fondo a 10 dB SNR | 0,446 | 0,385 | 0,253 |

Puntuacion (alineacion palabra a palabra; una marca cuenta como correcta si el mismo signo sigue a la misma palabra):

| Conjunto de test | Clips | F1 `.` | F1 `,` | Cualquier marca en el lugar correcto: precision / recall / F1 |
|---|---|---|---|---|
| Instituciones publicas | 2.053 | 0,53 | 0,50 | 0,93 / 0,41 / 0,57 |
| YouTube conversacional | 1.114 | 0,47 | 0,39 | 0,89 / 0,30 / 0,45 |
| YouTube, subtitulos de creadores | 1.281 | 0,30 | 0,29 | 0,68 / 0,20 / 0,31 |
| Common Voice (frases leidas) | 2.990 | 0,99 | 0,83 | 0,96 / 0,94 / 0,95 |

El modelo es preciso pero escaso: la mayoria de las marcas que escribe son correctas, pero solo escribe entre un quinto y dos quintos de las marcas de las referencias. Apenas escribe `?`.

Velocidad: en una NVIDIA A100 PCIe de 40 GB con lotes de 32 clips, el decoder Transducer alcanza aproximadamente 670x tiempo real y el CTC aproximadamente 2.900x. En una RTX 6000 Ada, una ventana de 30 s tarda unos 264 ms con Transducer y 40 ms con CTC.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 115M parametros el modelo es muy ligero y cabe holgadamente en GPUs de consumo (el repo pesa 1,4 GB).
- GPU recomendadas: NVIDIA A100 PCIe 40 GB (medida en la model card), RTX 6000 Ada (medida), y previsiblemente cualquier GPU consumer moderna con suficiente VRAM para el modelo y el lote.
- Cabe en GPU consumer: si, dado el tamano reducido del modelo; la model card no especifica modelos concretos de consumo.
- Opciones de despliegue: NeMo (nemo_toolkit[asr]) mediante `ASRModel.from_pretrained`; no se mencionan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: aproximadamente 670x tiempo real (Transducer) y 2.900x (CTC) en A100 PCIe 40 GB con lotes de 32; 264 ms (Transducer) y 40 ms (CTC) por ventana de 30 s en RTX 6000 Ada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | WER YouTube espontaneo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lukab/ka-fastconformer | 115M | ventanas de hasta 30 s, 16 kHz | 0,246 | CC-BY-4.0 | Hugging Face |
| nvidia/stt_ka_fastconformer_hybrid_large_pc (modelo base) | no disponible | ventanas de hasta 30 s, 16 kHz | 0,456 | no disponible en la informacion | Hugging Face |

No se dispone en la informacion proporcionada de otros modelos comparables de ASR en georgiano con datos de rendimiento. La comparativa principal es frente al modelo base de NVIDIA, sobre el que se observa una mejora sustancial en habla espontanea (0,456 a 0,246 WER) y una ligera mejora en FLEURS (0,124 a 0,115), mientras que en Common Voice el modelo base obtiene 0,039 frente a 0,045 (aunque esta comparacion no es justa por la posible contaminacion de datos).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; el entrenamiento se centra en habla de YouTube y conversaciones de app, lo que puede infrarepresentar otros registros o acentos.
- Riesgo de alucinacion: no se documenta explicitamente, pero como todo modelo ASR puede producir transcripciones erroneas, especialmente en audio degradado o conversaciones multipartitas (WER 0,630 en llamadas de app con referencias sin corregir).
- Limitaciones de contexto: el modelo fue entrenado con clips de 1-25 s; para audio largo debe cortarse en ventanas de hasta 30 s. La entrada debe ser 16 kHz mono; el audio telefonico de 8 kHz debe remuestrearse.
- Limitaciones de idioma: solo soporta georgiano (ka).
- Limitaciones de salida: solo letras georgianas, espacios y los signos `.`, `,`, `?`; no escribe digitos ni letras latinas; los numeros se escriben como palabras. Apenas escribe `?`.
- Puntuacion escasa: alta precision pero baja recall (escribe solo un quinto a dos quintos de las marcas de las referencias); parte de la baja recall se debe a la puntuacion inconsistente de los subtitulos.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribucion; debe verificarse el cumplimiento de los terminos de los datasets de entrenamiento.
- Caveats para produccion: las referencias de algunos conjuntos de test son subtitulos automaticos o transcripciones sin corregir, por lo que las cifras son aproximadas. La puntuacion en Common Voice no es una evaluacion justa por posible contaminacion con el entrenamiento del modelo base. El decoder CTC no fue evaluado en los conjuntos de test y es unos puntos menos preciso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lukab/ka-fastconformer
- Modelo base: https://huggingface.co/nvidia/stt_ka_fastconformer_hybrid_large_pc
- Paper FastConformer (arXiv:2305.05084): https://arxiv.org/abs/2305.05084
- Paper Transducer (arXiv:1510.08484): https://arxiv.org/abs/1510.08484
- Dataset Peacockery/georgian-asr-corpus-v0: https://huggingface.co/datasets/Peacockery/georgian-asr-corpus-v0
- Dataset google/fleurs: https://huggingface.co/datasets/google/fleurs
- Dataset espnet/yodas3: https://huggingface.co/datasets/espnet/yodas3
- Dataset basis-ai/basis-conversations-1500: https://huggingface.co/datasets/basis-ai/basis-conversations-1500
- NeMo toolkit: https://github.com/NVIDIA/NeMo
