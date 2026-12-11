# iapp/OpenThai2.1-ASR-Edge-20261205

## Resumen

OpenThai2.1-ASR-Edge es un modelo de reconocimiento automatico del habla (ASR) para tailandes, desarrollado por iApp Technology (el proyecto OpenThai, anteriormente OpenThaiGPT), disenado especificamente para ejecutarse en CPU sin necesidad de GPU. Con 33,14 millones de parametros, es un modelo compacto que prioriza la eficiencia sobre la escala: transcribe una hora de audio en aproximadamente 33 segundos usando 8 hilos de una CPU de servidor Intel Xeon Platinum 8468, y un MacBook Pro procesa una grabacion de 60 minutos en 21 segundos.

El modelo emplea una arquitectura FastConformer con dos cabezas de salida (un transductor TDT y una cabeza CTC) sobre un encoder de 16 capas y 256 dimensiones, con una trama de salida cada 80 ms. Se entreno desde pesos aleatorios con aproximadamente 4.500 horas de habla tailandesa y se distribuye tanto en formato NeMo (.nemo) como en grafos ONNX que no requieren PyTorch, lo que facilita su despliegue en entornos de borde y sistemas sin aceleradores.

Su relevancia actual reside en la combinacion de tamano reducido (un unico archivo de 133 MB), consumo de memoria de unos 0,5 GB con ONNX Runtime y una tasa de error de caracteres del 16,45% ponderada en el leaderboard publico de ASR tailandes, frente al 22,70% de Typhoon ASR Edge, un modelo abierto de tamano y forma de red comparables. La licencia OpenThai Community License 1.1 permite uso comercial a organizaciones con ingresos anuales de hasta 10 millones de dolares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder de 16 capas, 256 de ancho, 4 cabezas de atencion) con doble cabeza: transductor TDT y CTC; clase NeMo `EncDecHybridRNNTCTCBPEModel` |
| Parametros totales | 33,14 millones (encoder 26,13 M, red de prediccion TDT 4,59 M, red conjunta 1,89 M, cabeza CTC 0,53 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; procesa la utterance completa (no es streaming); las utilidades incluidas cortan el audio largo en pausas |
| Tipos de cuantizacion | no disponible (pesos en 32 bits en el .nemo; grafos ONNX incluidos) |
| Idiomas soportados | tailandes (th) |
| Licencia | OpenThai Community License 1.1 (uso gratuito para investigacion y personal; comercial para organizaciones con ingresos anuales de hasta 10 M USD) |
| Formato de pesos | .nemo (133 MB, pesos de 32 bits, ambas cabezas); ONNX (encoder 115 MB + decodificador TDT 26 MB, o grafo CTC unico de 117 MB) |

## Arquitectura y entrenamiento

El modelo se basa en un encoder FastConformer de 16 capas, 256 dimensiones y 4 cabezas de atencion, que genera una trama de salida cada 80 ms. Sobre el encoder se montan dos cabezas: un transductor Token-and-Duration (TDT) y una cabeza CTC, lo que permite elegir entre mayor precision (TDT) o mayor velocidad (CTC, aproximadamente 1,7 veces mas rapido con una precision ligeramente inferior). El modelo procesa utterances completas y no esta disenado para streaming; para audio de cualquier duracion se incluyen scripts que cortan la grabacion en pausas y unen los textos resultantes.

El entrenamiento partio de pesos aleatorios y utilizo aproximadamente 4.500 horas de habla tailandesa. La model card no detalla la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables de forma directa en ASR). El tokenizador es un SentencePiece BPE de 2.048 piezas que cubre caracteres tailandeses, letras latinas y digitos. La entrada es audio mono a 16 kHz con 80 bandas log-mel, y la salida es texto tailandes sin puntuacion, con numeros escritos como palabras y terminos en ingles mayoritariamente en caracteres latinos.

## Capacidades

- Transcripcion de voz a texto en tailandes a partir de audio mono a 16 kHz.
- Decodificacion dual: cabeza TDT (mayor precision) y cabeza CTC (mayor velocidad).
- Ejecucion en CPU sin GPU, con soporte para ONNX Runtime sin dependencia de PyTorch.
- Procesamiento de audio de cualquier duracion mediante corte en pausas y union de textos (script `transcribe.py`).
- Manejo de variedades dialectales, incluido el dialecto isan (5,58% de CER en el conjunto de evaluacion correspondiente).
- Reconocimiento de habla leida, videos en linea, programas de television y reuniones con microfonos cercanos y lejanos.
- Soporte de numeros escritos como palabras y terminos en ingles en caracteres latinos.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo puramente ASR).
- No dispone de modo thinking, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion de reuniones corporativas: el modelo maneja grabaciones de reuniones con microfonos cercanos (21,17% CER) y, con microfonos lejanos, un 56,19% CER; adecuado para actas automaticas en entornos controlados con CPU de servidor a 110x tiempo real.
- Subtitulado de videos en linea y programas de television: con un 8,06% CER en TVSpeech y 12,60% en GigaSpeech 2, puede generar subtitulos en tailandes de forma local sin GPU, integrable en pipelines de postproduccion.
- Transcripcion de contenido educativo y habla leida: el 7,21% CER en FLEURS lo hace adecuado para digitalizar audiolibros, clases grabadas y material formativo en tailandes.
- Procesamiento de dialecto isan: con un 5,58% CER en el conjunto isan, cubre una necesidad poco atendida por modelos genericos, util para servicios publicos y medios regionales.
- Despliegue en dispositivos de borde y portatiles: al ocupar unos 0,5 GB de memoria con ONNX Runtime y no requerir GPU, puede ejecutarse en un MacBook Pro (60 minutos en 21 segundos) para transcripcion local y privada.
- Procesamiento por lotes a gran escala en servidores CPU: con 590x tiempo real en 8 nucleos usando ONNX Runtime y una clip por nucleo, es viable para archivar y transcribir grandes volumenes de audio sin coste de GPU.
- Atencion al cliente y centros de contacto: transcripcion de llamadas grabadas para analitica y control de calidad, siempre que la calidad del microfono sea razonable (evitar escenarios de microfono lejano).

## Benchmarks y rendimiento

Tasa de error de caracteres (CER, porcentaje de caracteres erroneos) segun el metodo del leaderboard publico de ASR tailandes, medido por el autor:

| Conjunto de evaluacion | OpenThai2.1 ASR Edge | Typhoon ASR Edge |
|---|---|---|
| FLEURS | 7,21 | no disponible |
| Isan | 5,58 | no disponible |
| TVSpeech | 8,06 | no disponible |
| GigaSpeech 2 | 12,60 | no disponible |
| Reuniones, microfono cercano | 21,17 | no disponible |
| Reuniones, microfono lejano | 56,19 | no disponible |
| Promedio ponderado | 16,45 | 22,70 |

Rendimiento en CPU (Intel Xeon Platinum 8468):

| Configuracion | Velocidad |
|---|---|
| 8 hilos, una clip a la vez, cabeza TDT | 110x tiempo real |
| 8 hilos, una clip a la vez, cabeza CTC | 185x tiempo real |
| ONNX Runtime, una clip por nucleo, 8 nucleos | 590x tiempo real |

Memoria: aproximadamente 560 MB con cabeza TDT y 480 MB con cabeza CTC usando ONNX Runtime. En el conjunto de desarrollo de 900 clips, la tasa de error con ONNX iguala la decodificacion NeMo (9,41% con TDT, 10,40-10,43% con CTC).

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para CPU. Memoria RAM estimada de unos 0,5 GB con ONNX Runtime (560 MB con TDT, 480 MB con CTC).
- GPU recomendadas: no requiere GPU; no se han publicado requisitos de GPU.
- Cabe en cualquier equipo consumer: portatiles Apple silicon (MacBook Pro transcribe 60 minutos en 21 segundos), CPUs de escritorio y servidores sin acelerador.
- Opciones de despliegue: NeMo Speech (version 3.1.0, commit `cf724ac`) con PyTorch CPU; ONNX Runtime con el runner `onnx/edge_onnx.py` (solo requiere NumPy, ONNX Runtime, SentencePiece y soundfile); scripts `transcribe.py` para audio largo.
- Latencia y throughput: 110x tiempo real con TDT y 185x con CTC en 8 hilos de Xeon Platinum 8468; 590x tiempo real con ONNX Runtime en 8 nucleos con una clip por nucleo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER ponderado (leaderboard tailandes) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenThai2.1 ASR Edge | 33,14 M | utterance completa (no streaming) | 16,45% | OpenThai Community License 1.1 | Hugging Face (iapp) |
| Typhoon ASR Edge | tamano y forma de red comparables (segun el autor) | no disponible | 22,70% | no disponible | arXiv 2611.39339 (referencia del autor) |
| Otros modelos ASR tailandeses | no disponible | no disponible | no disponible | no disponible | no disponible |

Segun el autor, la diferencia frente a Typhoon ASR Edge se concentra en reuniones, dialecto isan, habla leida y video en linea; en programas de television ambos modelos estan igualados y corren a la misma velocidad.

## Limitaciones y advertencias

- Solo soporta tailandes; no es multilingue.
- No es un modelo de streaming: procesa utterances completas y requiere corte previo del audio largo.
- La salida no incluye puntuacion; los numeros se escriben como palabras.
- Rendimiento muy degradado con microfonos lejanos (56,19% CER), lo que limita su uso en salas sin microfonos adecuados.
- Riesgo de alucinacion y errores en nombres propios, terminos tecnicos y audio con ruido o solapamiento de hablantes; no se han publicado evaluaciones de sesgo.
- Licencia OpenThai Community License 1.1: uso comercial limitado a organizaciones con ingresos anuales de hasta 10 millones de dolares; por encima de ese umbral se requiere licencia adicional.
- Entrenado con unas 4.500 horas de habla tailandesa; la model card no detalla la composicion del dataset ni posibles sesgos demograficos o dialectales.
- Requiere audio mono a 16 kHz; las herramientas incluidas gestionan el remuestreo y el corte, pero la integracion en produccion debe validarse con datos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iapp/OpenThai2.1-ASR-Edge-20261205
- Paper de referencia Typhoon ASR Edge: https://arxiv.org/abs/2611.39339
- Repositorio NeMo Speech (NVIDIA): https://github.com/NVIDIA-NeMo/Speech
- Proyecto OpenThai (anteriormente OpenThaiGPT): no disponible en la informacion proporcionada
- Web de iApp Technology: no disponible en la informacion proporcionada
