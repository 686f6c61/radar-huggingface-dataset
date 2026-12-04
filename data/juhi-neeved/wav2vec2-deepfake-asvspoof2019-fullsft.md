# juhi-neeved/wav2vec2-deepfake-asvspoof2019-fullsft

## Resumen

wav2vec2-deepfake-asvspoof2019-fullsft es un detector de deepfakes de voz construido sobre wav2vec 2.0 base y afinado de forma supervisada completa (los 94,6 millones de parametros se entrenan) sobre el conjunto ASVspoof 2019 Logical Access. Lo desarrolla el usuario juhi-neeved a partir del modelo MelodyMachine/Deepfake-audio-detection-V2, y su tarea es clasificar un fragmento de audio de 16 kHz como `real` (bonafide) o `fake` (sintetizado o convertido de voz).

El modelo resuelve un problema acotado pero relevante: la deteccion de ataques de sintesis y conversion de voz (spoofing) en entornos de verificacion de hablante. Frente al modelo base, que obtiene un EER del 18,95 % en el split de evaluacion de ASVspoof 2019 LA, este afinamiento completo baja hasta el 0,50 % de EER y el 99,50 % de exactitud, con mejoras especialmente grandes en ataques como A07, A10, A12, A15 y A16.

Es relevante ahora porque el ecosistema de deteccion de audio sintetico esta creciendo con los sistemas de clonacion de voz modernos, y este modelo sirve como referencia de como un SFT completo sobre un dataset clasico puede saturar las metricas dentro de su dominio. Conviene leerlo, sin embargo, como un resultado de laboratorio: el propio autor advierte que el rendimiento cae fuera de ASVspoof 2019 y con sistemas de clonacion posteriores a 2018.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec 2.0 base (encoder convolucional + transformer) con cabeza de clasificacion binaria |
| Parametros totales | 94.569.090 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | clips de 4 segundos a 16 kHz (ventana de entrenamiento); audio mas largo requiere ventanas solapadas |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado con ASVspoof 2019 LA, corpus en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,4 GB |
| Pipeline | audio-classification |
| Etiquetas de salida | `real` (bonafide), `fake` (spoof) |

## Arquitectura y entrenamiento

La arquitectura es wav2vec 2.0 base, un modelo de representacion de voz auto-supervisado compuesto por un encoder convolucional que procesa la forma de onda cruda a 16 kHz y una pila de capas transformer que produce representaciones contextuales. Sobre esa base se anade una cabeza de clasificacion que distingue entre audio bonafide y audio sintetizado o convertido. El modelo parte de MelodyMachine/Deepfake-audio-detection-V2 y se reentrena por completo: los 94,6 M de parametros participan en el ajuste supervisado.

El entrenamiento usa un subconjunto balanceado del split de train de Bisher/ASVspoof_2019_LA: 2000 clips bonafide y 2000 spoof, cubriendo los ataques A01 a A06. La validacion emplea 500 clips bonafide y 500 spoof del split de desarrollo. Se realizan 3 epocas con batch size 8, optimizador AdamW, warmup lineal del 10 % y decaimiento posterior, con tasas de aprendizaje por capas: 1e-06 para el encoder convolucional, 5e-06 para el transformer y 2e-05 para la cabeza. Como aumentacion de datos se aplican ganancia aleatoria, ruido aditivo entre 10 y 40 dB de SNR y filtrado paso bajo aleatorio. La evolucion del EER de validacion fue 0,50 %, 0,30 % y 0,60 % en las tres epocas, con exactitudes de 99,20 %, 99,60 % y 99,50 % respectivamente.

## Capacidades

- Clasificacion binaria de audio de voz en `real` (bonafide) y `fake` (sintetizado o convertido de voz).
- Deteccion de ataques de sintesis y conversion de voz del corpus ASVspoof 2019 LA (A01 a A19 en evaluacion).
- Procesamiento de clips de 4 segundos a 16 kHz; para audio mas largo se recomienda puntuar ventanas solapadas de 4 segundos y promediar.
- Integracion directa con el pipeline `audio-classification` de Transformers.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- No dispone de capacidades de vision, audio generativo ni modo thinking.
- Capacidades multilingues no documentadas; el corpus de entrenamiento es en ingles.

## Casos de uso

- Verificacion de locutor en sistemas de autenticacion por voz: el modelo puede actuar como segunda capa de defensa que marque como `fake` un audio de entrada antes de que el sistema de verificacion de hablante lo procese, aprovechando su EER del 0,50 % en el dominio ASVspoof 2019.
- Filtrado de audios en plataformas de contenido: puntuar clips cortos de 4 segundos y promediar ventanas solapadas para marcar posibles voces sinteticas en subidas de usuario, siempre como senal de alerta y no como decision automatica.
- Analisis forense de audio en entornos controlados: usar la puntuacion `real`/`fake` como indicio preliminar en un flujo de peritaje, combinado con otras tecnicas, dado que el propio autor advierte que una puntuacion alta de `real` no prueba que el audio sea humano.
- Investigacion en anti-spoofing: servir como linea base reproducible sobre ASVspoof 2019 LA para comparar tecnicas de aumentacion, tasas de aprendizaje por capas o estrategias de fine-tuning completo frente a parcial.
- Deteccion de voces clonadas en grabaciones de call center: procesar segmentos de 4 segundos de llamadas entrantes y agregar las puntuaciones por ventana para priorizar revisiones humanas en casos de riesgo.
- Docencia y demostraciones de deteccion de deepfakes de audio: el modelo es pequeno (0,4 GB) y se carga con el pipeline de Transformers, lo que facilita su uso en talleres y practicas sin infraestructura pesada.
- Evaluacion de la robustez de otros detectores: al estar afinado de forma completa sobre un corpus clasico, permite medir cuanto se degrada el rendimiento al pasar de ASVspoof 2019 a audio real comprimido o a sistemas de clonacion modernos.

## Benchmarks y rendimiento

Evaluacion sobre una muestra balanceada de 2000 clips del split de evaluacion de ASVspoof 2019 LA, con ataques A07 a A19 no vistos en entrenamiento. Menor EER es mejor.

| Modelo | EER | Exactitud (umbral 0,5) |
|---|---|---|
| Modelo base (MelodyMachine/Deepfake-audio-detection-V2) | 18,95 % | 70,05 % |
| Este modelo (SFT completo) | 0,50 % | 99,50 % |

Desglose por ataque (aproximadamente 75 clips falsos por ataque, cifras aproximadas):

| Ataque | Clips falsos | EER modelo base | EER SFT completo |
|---|---|---|---|
| A07 | 79 | 31,72 % | 0,05 % |
| A08 | 74 | 1,18 % | 0,00 % |
| A09 | 81 | 0,00 % | 0,00 % |
| A10 | 88 | 52,14 % | 1,12 % |
| A11 | 69 | 0,10 % | 0,00 % |
| A12 | 75 | 26,43 % | 0,10 % |
| A13 | 84 | 2,84 % | 0,00 % |
| A14 | 78 | 11,52 % | 0,00 % |
| A15 | 70 | 24,39 % | 0,05 % |
| A16 | 75 | 41,02 % | 0,30 % |
| A17 | 82 | 7,16 % | 0,00 % |
| A18 | 70 | 0,15 % | 0,10 % |
| A19 | 75 | 25,42 % | 0,05 % |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,4 GB de pesos; con activaciones y buffers de audio, menos de 1 GB en la practica.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para lotes pequenos.
- GPU recomendadas para procesamiento por lotes a escala: A100, H100 o L4; para uso individual basta una GPU de gama media.
- Opciones de despliegue: pipeline `audio-classification` de Transformers, exportacion a ONNX, o servidores de inferencia compatibles con modelos de audio de Transformers. No se documentan recetas especificas para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | EER en ASVspoof 2019 LA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| juhi-neeved/wav2vec2-deepfake-asvspoof2019-fullsft | 94,6 M | clips de 4 s a 16 kHz | 0,50 % | no disponible | Hugging Face |
| MelodyMachine/Deepfake-audio-detection-V2 (modelo base) | no disponible | no disponible | 18,95 % | no disponible | Hugging Face |
| AASIST y variantes (referencia clasica de anti-spoofing) | no disponible | audio de longitud variable | no disponible en esta ficha | no disponible | repositorios academicos |

Las cifras de AASIST y otras alternativas no se han incluido porque no estan en la informacion proporcionada; la comparacion directa solo puede hacerse con rigor frente al modelo base.

## Limitaciones y advertencias

- Entrenado y evaluado unicamente con ASVspoof 2019, compuesto por grabaciones de estudio limpias y sistemas de sintesis de alrededor de 2018; el rendimiento cae con audio real de telefonia, audio comprimido de redes sociales y sistemas de clonacion modernos.
- Una puntuacion alta de `real` significa que el modelo no encontro artefactos que reconoce, no que el audio sea demostrablemente humano.
- El autor advierte explicitamente de no usar el modelo como unica evidencia para tomar decisiones sobre personas.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- Idiomas soportados no documentados; el corpus de entrenamiento es en ingles, por lo que el comportamiento en otras lenguas es incierto.
- Entrenamiento sobre un subconjunto de 4000 clips (2000 bonafide y 2000 spoof) y 3 epocas; el EER de validacion empeora en la tercera epoca (0,60 % frente a 0,30 % de la segunda), lo que sugiere cierto sobreajuste.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si hay riesgo de falsos negativos y falsos positivos fuera del dominio de entrenamiento.
- No se documentan sesgos especificos por genero, edad o acento; al entrenarse con ASVspoof 2019, hereda las caracteristicas demograficas de ese corpus.
- No es un modelo generativo: no produce texto ni razonamiento, solo una etiqueta y una puntuacion de clasificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/juhi-neeved/wav2vec2-deepfake-asvspoof2019-fullsft
- Modelo base: https://huggingface.co/MelodyMachine/Deepfake-audio-detection-V2
- Dataset de entrenamiento: https://huggingface.co/datasets/Bisher/ASVspoof_2019_LA
