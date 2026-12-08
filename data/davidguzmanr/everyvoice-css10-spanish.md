# davidguzmanr/EveryVoice-CSS10-Spanish

## Resumen

EveryVoice-CSS10-Spanish es un modelo de sintesis de voz (text-to-speech) para castellano de un solo hablante, desarrollado por davidguzmanr y publicado en Hugging Face. Se compone de dos etapas: un modelo acustico FastSpeech2 que convierte texto en espectrogramas mel y un vocoder HiFi-GAN que transforma esos espectrogramas en onda de audio a 22.050 Hz mono. Ambas etapas se entrenaron con el framework EveryVoice, en su version 0.3.1.

El modelo se entreno desde cero sobre CSS10, un corpus derivado de LibriVox que en su variante espanola contiene 22,78 horas de voz leida por un unico locutor de audiolibros. El modelo acustico se entreno durante 250.000 pasos y el vocoder se ajusto finamente sobre la salida del primero durante 100.000 pasos. No es un modelo basado en transformers generativos ni en difusion: es una arquitectura TTS clasica no autorregresiva, ligera y determinista.

Su relevancia actual es acotada pero concreta: ofrece una sintesis de voz en castellano con licencia CC0-1.0 (dominio publico), lo que permite uso comercial sin restricciones de atribucion, algo poco habitual en TTS neuronal. El repositorio ocupa 1,2 GB e incluye pesos, configuraciones y el codigo de preprocesamiento y entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastSpeech2 (acustico) + HiFi-GAN (vocoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (TTS por frase; sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en precision de entrenamiento) |
| Idiomas soportados | espanol (es) |
| Licencia | CC0-1.0 |
| Formato de pesos | checkpoints PyTorch `.ckpt` (feature_prediction.ckpt, vocoder.ckpt) |
| Frecuencia de muestreo de salida | 22.050 Hz mono |
| Libreria | everyvoice (>=0.3.1, <0.5) |
| Tamano del repositorio | 1,2 GB |

## Arquitectura y entrenamiento

El sistema sigue el esquema en dos fases habitual en TTS neuronal. El modelo acustico es un FastSpeech2 no autorregresivo que predice espectrogramas mel a partir de la secuencia de texto; al no usar autoregresion, la sintesis es rapida y estable en longitud. El vocoder es un HiFi-GAN que convierte mel en forma de onda. El vocoder no se entreno desde cero: se ajusto finamente durante 100.000 pasos sobre la salida del modelo acustico, lo que reduce el desajuste entre dominio de entrenamiento y de inferencia.

Los datos de entrenamiento provienen de CSS10 (variante espanola), 22,78 horas de habla leida por un unico locutor de LibriVox. El modelo acustico se entreno desde cero durante 250.000 pasos. El front-end de texto aplica normalizacion NFC, convierte la comilla tipografica en apostrofo recto, elimina comillas y colapsa espacios en blanco. La tabla de simbolos cubre los caracteres de las transcripciones mas la puntuacion `, . ? ! - ; : ' ¿ ¡`. El modelo no ha visto digitos, numeros romanos ni abreviaturas durante el entrenamiento. No se documenta uso de RLHF ni DPO.

## Capacidades

- Sintesis de voz en castellano de un unico hablante a 22.050 Hz mono.
- Control de duracion del habla mediante el parametro `duration_control` (valores mayores que 1 ralentizan, menores aceleran).
- Lectura literal del texto tal como esta escrito, conservando mayusculas.
- Manejo de puntuacion basica en espanol: coma, punto, interrogacion, exclamacion, guion, punto y coma, dos puntos, apostrofo y signos de apertura `¿` y `¡`.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- No soporta vision, audio de entrada ni modo thinking.
- Capacidad multilingue limitada al espanol.
- No soporta SSML ni etiquetas de control prosodico mas alla del control de duracion.

## Casos de uso

- Audiolibros y narracion de contenido largo: el modelo esta entrenado sobre voz de audiolibro (LibriVox), por lo que su timbre y prosodia encajan con narracion literaria; se trocearia el texto por frases y se concatenarian los WAV resultantes.
- Locucion para videos y podcasts: al ser licencia CC0, se puede generar voz en off para produccion comercial sin obligacion de atribucion ni pago de regalias.
- Sistemas de accesibilidad: lectura en voz alta de articulos o documentos para usuarios con discapacidad visual, ejecutable en CPU segun la model card.
- Asistentes de voz y contestadores: generacion de respuestas habladas en castellano en entornos de telefonia o IVR, con control de velocidad para adaptarse a distintos contextos.
- Prototipado de interfaces conversacionales: su ligereza frente a modelos generativos permite iterar rapido en el diseno de flujos de voz sin infraestructura GPU dedicada.
- Generacion de material didactico de idiomas: produccion de audios de pronunciacion controlada y repetible para ejercicios de espanol.
- Pruebas de regresion en pipelines de TTS: servir como linea base determinista y de bajo coste para comparar frente a modelos mas grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MOS, MCD ni metricas objetivas de inteligibilidad o naturalidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio pesa 1,2 GB e incluye pesos y estados de optimizador; los pesos efectivos de inferencia son una fraccion de ese total. Un modelo FastSpeech2 + HiFi-GAN de estas caracteristicas suele caber en menos de 2 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; no se especifican modelos concretos en la documentacion.
- Cabe en GPU de consumo: si, segun el diseno de la arquitectura; la model card confirma ejecucion en GPU y en CPU.
- Opciones de despliegue: la libreria `everyvoice` (version >=0.3.1 y <0.5) mediante el script de sintesis documentado. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a esta arquitectura.
- Latencia y throughput: no disponibles. La inferencia no autorregresiva de FastSpeech2 sugiere baja latencia, pero no hay cifras publicadas.
- Advertencia de version: no usar everyvoice 0.5.0, que convierte mal los checkpoints (version de modelo FastSpeech2 1.2) y produce audio corrupto o fallos de carga. Usar 0.3.1 a 0.4.1.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| EveryVoice-CSS10-Spanish | FastSpeech2 + HiFi-GAN | es | CC0-1.0 | Hugging Face, libreria everyvoice | Un solo hablante, 22,78 h de entrenamiento |
| Modelos de la serie EveryVoice (JSUT, KSS, INDspeech) | FastSpeech2 + HiFi-GAN | ja, ko, no disponible | no disponible | Hugging Face | Misma familia y mismo problema de compatibilidad con everyvoice 0.5.0 |
| TTS generativos multilingues de gran escala | transformer / difusion | multi | variable | Hugging Face | No disponibles en la informacion proporcionada para comparacion cuantitativa |

No se dispone de datos de benchmarks que permitan una comparacion de rendimiento con alternativas.

## Limitaciones y advertencias

- El modelo no ha visto digitos, numeros romanos ni abreviaturas: hay que escribirlos en palabras (`5 de mayo` como `cinco de mayo`, `Carlos IV` como `Carlos cuarto`, `Sr.` como `señor`). De lo contrario, esos caracteres se descartan o se leen mal.
- Los caracteres fuera del conjunto entrenado se eliminan en el front-end documentado, lo que puede alterar el texto de entrada.
- Un solo hablante: no hay control de identidad vocal ni de estilo.
- Riesgo de prosodia plana o errores de pronunciacion en palabras poco frecuentes, nombres propios y extranjerismos, dado el tamano del corpus (22,78 h) y la ausencia de benchmarks publicados.
- No soporta SSML ni marcado prosodico avanzado; solo control global de duracion.
- Incompatibilidad critica con everyvoice 0.5.0: puede producir audio ininteligible o fallar al cargar. Fijar la version a >=0.3.1, <0.5.
- La licencia CC0-1.0 elimina restricciones de uso comercial, pero no exime de responsabilidad sobre el contenido generado ni sobre el uso de la voz sintetizada.
- El audio de salida es mono a 22.050 Hz; para produccion musical o de alta fidelidad puede requerir remuestreo o postprocesado.
- No se documentan sesgos especificos, pero al entrenarse con un unico locutor de LibriVox, la voz refleja las caracteristicas de ese hablante y del dominio de lectura de audiolibros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidguzmanr/EveryVoice-CSS10-Spanish
- Repositorio EveryVoice: https://github.com/EveryVoiceTTS/EveryVoice
- Paper FastSpeech2: https://arxiv.org/abs/2006.04558
- Paper HiFi-GAN: https://arxiv.org/abs/2010.05646
