# hamza-talal/pyvo-v1.5

## Resumen

Pyvo 1.5 es un clasificador de audio binario de muy pequeno tamano (209.089 parametros, 840.674 bytes en formato ONNX) disenado para detectar voz sintetica en arabe egipcio. Lo desarrolla el usuario de Hugging Face hamza-talal como sucesor experimental de Pyvo 1.4, y su proposito es funcionar como anti-spoofing: dada una grabacion de voz, devuelve una puntuacion de probabilidad de que la muestra haya sido generada por un motor de sintesis en lugar de ser voz real.

La innovacion respecto a su predecesor es puramente arquitectonica: sustituye el unico bloque stem 3x3 por tres ramas convolucionales paralelas (1x1, 3x3 y 5x5) que se concatenan, seguidas de tres etapas convolucionales de 96 canales y una cabeza de pooling que combina media y desviacion tipica del mapa de caracteristicas final. La intencion es capturar artefactos espectrales de distintos motores TTS a multiples escalas simultaneamente.

El modelo es relevante por su perfil de despliegue: un unico fichero ONNX de menos de 1 MB, inferencia en CPU con latencia mediana de 7,77 ms por ventana de 4,0375 segundos, licencia Apache 2.0 y un contrato de preprocesado estrictamente documentado. Esta pensado para filtrado a gran escala de audio arabe egipcio, no como detector multilingue de uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN multi-escala (ramas paralelas 1x1, 3x3 y 5x5 + 3 etapas convolucionales de 96 canales + cabeza media/std) |
| Parametros totales | 209.089 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 64.600 muestras a 16 kHz (404 frames mel, ~4,04 s) |
| Tipos de cuantizacion | no disponible (se distribuye como ONNX float32) |
| Idiomas soportados | arabe egipcio (entrenado sobre corpus arabe egipcio; tags `arabic`, `egyptian-arabic`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`pyvo_multiscale_4386.onnx`, 840.674 bytes) |

## Arquitectura y entrenamiento

La red es una CNN puramente convolucional sin encoder preentrenado ni detector previo: se inicializa desde cero. La entrada es un log-mel de forma `[batch, 1, 64, 404]` (64 bins mel HTK de 20 a 7.600 Hz, ventana Hann periodica de 512 puntos, hop 160, STFT centrada con padding por reflexion, logaritmo natural de las energias mel mas `1e-6`). La normalizacion por clip (media y desviacion tipica) esta integrada dentro del grafo ONNX, a diferencia de Pyvo 1.4 donde se aplica fuera. Las tres ramas paralelas del stem producen 12 canales (1x1), 24 (3x3) y 12 (5x5), que se concatenan a 48; siguen tres etapas de 96 canales con max pooling y una cabeza que agrega media y desviacion tipica del mapa final. La salida `fake_prob` es un sigmoide del logit, no una probabilidad calibrada.

El entrenamiento usa AdamW con learning rate 2e-5, weight decay 1e-4, BatchNorm congelado, lotes de 64 clips reales y 32 sinteticos por paso, durante 4.386 pasos (dos epocas sembradas del manifiesto). De los 209.089 parametros, 83.953 se transfirieron desde Pyvo 1.4 donde las formas coinciden. El corpus de voz real son 182.574 clips de 10.307 identificaciones de grabacion YODAS (unas 265 horas); el conjunto sintetico cubre 13 motores TTS. El umbral de decision `0.401921` corresponde al cuantil del 5% de una particion de calibracion de 629 grabaciones disjunta del test, con temperatura `1.4550` ajustada solo en calibracion.

## Capacidades

- Deteccion binaria de voz sintetica frente a voz real (anti-spoofing) sobre audio en arabe egipcio.
- Puntuacion continua `fake_prob` en `[0, 1]` por ventana de 4,04 segundos, util para umbralizar o para ranking.
- Funcionamiento en CPU puro mediante ONNX Runtime, sin GPU ni dependencias de deep learning pesadas en inferencia.
- Preprocesado autocontenido: la normalizacion por clip vive dentro del grafo, lo que reduce errores de integracion.
- Cubre artefactos de multiples familias TTS (VITS, Piper, Coqui, MMS, ElevenLabs, Kokoro, MeloTTS, VoiceRSS, entre otras), con EER por familia documentado.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio generativo: es exclusivamente un clasificador.

## Casos de uso

- Moderacion de plataformas de audio en arabe egipcio: puntuar automaticamente clips subidos y marcar los que superen el umbral `0.401921` para revision humana, con coste de CPU de milisegundos por clip.
- Verificacion de autenticidad en call centers: comprobar si una locucion grabada en un tramite telefonico procede de un motor TTS antes de aceptarla como prueba.
- Filtrado de datasets de entrenamiento ASR: descartar muestras sinteticas de corpus arabes recopilados de la web para evitar contaminacion del conjunto de entrenamiento.
- Deteccion de fraude por voz clonada en banca telefonica: capa de senalizacion previa a sistemas de verificacion de hablante, aprovechando la baja latencia para scoring en tiempo casi real.
- Monitorizacion de medios y redes: auditar podcasts o contenido de video en arabe egipcio en busca de narraciones generadas por TTS y etiquetar el contenido.
- Investigacion en deteccion de deepfakes de audio: servir como linea base ligera y reproducible (contrato de preprocesado fijo, umbral calibrado) para comparar nuevos detectores.
- Despliegue en dispositivos de borde: al ocupar menos de 1 MB y ejecutarse en ONNX Runtime CPU, cabe en entornos con memoria muy limitada donde un detector basado en transformers no es viable.

## Benchmarks y rendimiento

Resultados del arnes congelado del repositorio, mismo equipo, batch 1, un hilo de ONNX Runtime.

Cross-corpus ArA-DF 2026, shard dev-000000 (4.096 clips: 1.303 bona fide, 2.793 spoof; spoof como clase positiva):

| Modelo | AUC ArA-DF | EER ArA-DF | Recall de spoof en umbral | FPR en bona fide |
|---|---|---|---|---|
| Pyvo 1.4 | 0.9164 | 16,67% | 78,9% | 12,36% |
| Pyvo 1.5 (4.386 pasos) | 0.9739 | 7,37% | 90,3% | 6,29% |
| Residual CNN, mismo computo | 0.8450 | 23,26% | 66,4% | 14,43% |

Test sintetico interno (split disjunto por prompt, 13 motores):

| Modelo | AUC | EER | FPR en real | Recall | F1 |
|---|---|---|---|---|---|
| Pyvo 1.4 | 0.9909 | 4,33% | 5,97% | 96,6% | 0.9672 |
| Pyvo 1.5 (4.386 pasos) | 0.9696 | 7,86% | 5,97% | 89,3% | 0.9277 |

EER por familia para 1.5, de peor a mejor: VITS:MMS 19,97%, VITS:Piper 15,09%, nipponjo 6,92%, VITS:Coqui 7,08%, VoiceRSS 6,05%, ElevenLabs 1,42%, Kokoro 1,02%, Legacy Edge 4,86%, Legacy Omni 4,57%, MeloTTS 1,83%, Tiny-Voca 3,68%, vits-coqui-es-css10 5,68%, vits-coqui-lt-cv 2,98%.

Tamano, latencia y calibracion:

| Modelo | Parametros | Bytes ONNX | Latencia mediana | p95 | ECE | Brier | Umbral |
|---|---|---|---|---|---|---|---|
| Pyvo 1.4 | 135.985 | 548.297 | 3,13 ms | 3,29 ms | 0.1069 | 0.0725 | 0.033528 |
| Pyvo 1.5 | 209.089 | 840.674 | 7,77 ms | 9,50 ms | 0.0967 | 0.0794 | 0.401921 |

Latencia medida sobre 737 clips reales de test, batch 1, `intra_op_num_threads=1`, CPU, 20 ejecuciones de calentamiento y una medicion cronometrada por clip.

## Requisitos de hardware

- Inferencia exclusivamente en CPU: no requiere GPU; el modelo se ejecuta con ONNX Runtime (`CPUExecutionProvider`).
- VRAM estimada: 0 GB (no usa GPU). Memoria RAM necesaria en el orden de decenas de MB, incluyendo el runtime.
- GPU recomendadas: no aplica; cualquier GPU solo aportaria ventaja si se procesan lotes muy grandes, y no hay datos publicados de throughput en GPU.
- Cabe en cualquier equipo de consumo, incluidos dispositivos de borde y contenedores con limites de memoria muy bajos (fichero de 840.674 bytes).
- Opciones de despliegue: ONNX Runtime en Python (unico soportado de forma documentada); no hay pesos GGUF ni soporte declarado para vLLM, llama.cpp, Ollama o TGI, que ademas no aplican a un clasificador de este tipo.
- Latencia: mediana de 7,77 ms y p95 de 9,50 ms por ventana de 4,04 s con un hilo de CPU. El throughput no se publica, pero a partir de la latencia mediana se situa en torno a 128 ventanas por segundo por hilo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | AUC ArA-DF | EER ArA-DF | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Pyvo 1.5 | 209.089 | 64.600 muestras (~4,04 s) | 0.9739 | 7,37% | Apache 2.0 | ONNX en Hugging Face |
| Pyvo 1.4 | 135.985 | 64.600 muestras (~4,04 s) | 0.9164 | 16,67% | no disponible en la informacion | ONNX en Hugging Face |
| Residual CNN de mismo computo | no disponible | no disponible | 0.8450 | 23,26% | no disponible | no disponible |

No se dispone de datos de otros detectores de voz sintetica comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo arabe egipcio: no hay evidencia de generalizacion a otros idiomas o dialectos; los tags del modelo lo restringen explicitamente.
- Una puntuacion describe una unica ventana de 4,04 s (center-crop en clips largos); no resume una grabacion completa.
- El rendimiento cae en el test sintetico interno respecto a 1.4 (AUC 0.9696 frente a 0.9909; recall 89,3% frente a 96,6%), aunque mejora claramente en el test cross-corpus.
- Familias TTS debiles: VITS:MMS (EER 19,97%) y VITS:Piper (15,09%) son los puntos mas flojos; la deteccion de esos motores sera poco fiable.
- `fake_prob` es un sigmoide sin calibrar; para probabilidades calibradas hay que aplicar la temperatura `1.4550`. El ECE de 0.0967 indica calibracion moderada.
- El umbral `0.401921` deriva de una particion de calibracion concreta; en otro dominio de audio puede requerir recalibracion.
- Riesgo de alucinacion no aplica (no genera texto), pero si hay riesgo de falsos positivos sobre voz real con ruido o codecs agresivos, y de falsos negativos ante motores TTS no representados en el entrenamiento.
- El contrato de preprocesado es parte del modelo: alterar el resampleo, la ventana o la normalizacion invalida las puntuaciones y el umbral.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni documenta sesgos demograficos del corpus de entrenamiento.
- El modelo tiene 88 descargas y 0 likes en el momento de la consulta: validacion externa practicamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hamza-talal/pyvo-v1.5
- Predecesor Pyvo 1.4: https://huggingface.co/hamza-talal/pyvo
- Contrato de preprocesado (`PREPROCESSING.md`): referenciado en el repositorio del modelo, https://huggingface.co/hamza-talal/pyvo-v1.5/blob/main/PREPROCESSING.md (ruta indicada en la model card; no verificada)
- Dataset de evaluacion ArA-DF 2026: no disponible el enlace en la informacion proporcionada
- Paper, blog o demo: no disponibles en la informacion proporcionada
