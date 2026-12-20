# DeepFense/ASV19_Wav2Vec2_AASIST_RawBoost5_Seed42

## Resumen

ASV19_Wav2Vec2_AASIST_RawBoost5_Seed42 es un detector de audio deepfake (deteccion de voz sintetica o manipulada) desarrollado por DeepFense. Combina el frontend auto-supervisado XLS-R-300M (wav2vec 2.0 multilingue de 300 millones de parametros) con el backend AASIST, un clasificador especificamente disenado para anti-spoofing de voz, y se entrena sobre el corpus ASVspoof 2019 Logical Access.

El modelo resuelve la tarea de clasificacion binaria entre audio bonafide (voz real) y spoof (voz generada o convertida). Su particularidad tecnica es que el frontend completo XLS-R-300M se descongela y entrena junto al backend, en lugar de mantenerse congelado como es habitual en este tipo de pipelines. Se aplica aumentado RawBoost en su algoritmo 5 sobre la forma de onda completa antes del recorte a 64.600 muestras a 16 kHz.

Este checkpoint es una ejecucion independiente de una semilla (seed 42) dentro de un estudio de tres semillas (2, 42 y 240); no es un ensemble. El modelo esta orientado a investigacion en deteccion de deepfakes de voz y se distribuye con pesos, configuraciones de inferencia y predicciones completas para reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLS-R-300M (wav2vec 2.0, frontend descongelado) + AASIST (backend) |
| Parametros totales | 300M en frontend XLS-R; parametros del backend no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64.600 muestras a 16 kHz (aprox. 4,04 segundos) en entrenamiento; inferencia sobre grabacion completa sin recorte |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (frontend XLS-R es multilingue por diseno, pero no se especifica) |
| Licencia | no disponible para los pesos; el codigo DeepFense es Apache-2.0 |
| Formato de pesos | PyTorch (`best_model.pth`, checkpoint completo DeepFense) |

## Arquitectura y entrenamiento

El modelo encadena un frontend XLS-R-300M (arquitectura wav2vec 2.0 auto-supervisada multilingue) con un backend AASIST para clasificacion de audio. A diferencia de configuraciones tipicas donde el frontend se mantiene congelado, aqui todos los pesos del frontend y del backend se entrenan conjuntamente. La entrada se procesa a 16 kHz; se aplica RawBoost algoritmo 5 sobre la forma de onda completa y despues se recorta un prefijo de 64.600 muestras o se rellena por repeticion.

El entrenamiento usa 25.380 grabaciones de entrenamiento y 24.844 de desarrollo de ASVspoof 2019 Logical Access. Hiperparametros: batch size 14 (descartando el ultimo batch incompleto), Adam con learning rate 1e-6 y weight decay 1e-4, entropia cruzada con pesos [0,1, 0,9] (etiquetas 0=spoof, 1=bonafide). Se completaron 100 epocas y el checkpoint se selecciono en la epoca 72 (paso 130.464) por minima perdida de desarrollo con aumentado RawBoost5 fijo (0,0010587493). El entrenamiento se ejecuto en una NVIDIA H100 80 GB con PyTorch 2.4.1+cu121 y CUDA 12.1. No se emplearon los targets de test para seleccionar checkpoint ni ajustar hiperparametros.

## Capacidades

- Clasificacion binaria de audio: distingue voz bonafide de voz spoof (sintetica o convertida).
- Deteccion de deepfakes de voz en grabaciones completas sin recorte ni padding en inferencia.
- Procesamiento de audio a 16 kHz con ventana de entrenamiento de 64.600 muestras.
- Inferencia sobre grabaciones de duracion arbitraria (evaluado sobre ITW con 31.779 grabaciones y ASV5 con 680.774).
- Salida de dos logits (spoof y bonafide) y dos puntuaciones derivadas: LLR (`logit_bonafide - logit_spoof`) y project score (logit bonafide sin modificar).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (es un clasificador de audio, no un LLM).
- Capacidades multilingues: no disponibles de forma explicita.

## Casos de uso

- Verificacion anti-spoofing en sistemas de autenticacion por voz: el modelo puede actuar como modulo de deteccion previo a un sistema de reconocimiento de hablante, rechazando audios sinteticos antes de validar la identidad.
- Moderacion de contenido en plataformas de audio: clasificar grabaciones subidas por usuarios para detectar voz generada por IA, usando inferencia sobre la grabacion completa sin recorte.
- Investigacion en deteccion de deepfakes: punto de partida reproducible (con predicciones completas y hashes de integridad) para comparar arquitecturas frontend/backend y estrategias de aumentado.
- Evaluacion de robustez frente a ataques de sintesis: el checkpoint permite medir EER en corpus como ITW o ASV5 y analizar el efecto de descongelar el frontend.
- Filtrado en pipelines de datos de voz: descartar muestras sinteticas en la construccion de datasets de habla antes de entrenar modelos de ASR o TTS.
- Analisis forense de audio: generar puntuaciones LLR y project score por grabacion para priorizar revision humana de casos sospechosos.
- Benchmark de referencia en estudios de anti-spoofing: al ser una ejecucion de semilla individual con configuracion auditable, sirve como control RawBoost-only frente a variantes del estudio.

## Benchmarks y rendimiento

Resultados de evaluacion sobre grabaciones completas (remuestreadas a 16 kHz, sin recorte, sin padding, batch size 1, sin aumentado de evaluacion):

| Target | Grabaciones | EER LLR (%) | EER project score (%) |
|---|---:|---:|---:|
| ITW | 31.779 | 9,5310 | 9,5907 |
| ASV5 | 680.774 | 20,7769 | 24,5594 |

Media y desviacion estandar de tres semillas (2, 42 y 240), separada de esta semilla:

| Target | EER LLR (%) | EER project score (%) |
|---|---:|---:|
| ITW | 8,4154 ± 1,0530 | 8,5507 ± 0,9039 |
| ASV5 | 18,2871 ± 2,2643 | 19,7369 ± 4,1765 |

EER significa equal error rate (menor es mejor). LLR es `logit_bonafide - logit_spoof`; project score es el logit bonafide sin modificar. Puntuaciones mas altas indican mayor probabilidad de bonafide. El autor indica que este experimento no pretende reproducir exactamente el checkpoint ni el EER publicados en el paper.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint completo ocupa 3,9 GB en el repositorio y el frontend XLS-R-300M ronda los 1,2 GB en precision FP32 (aprox. 300M parametros). Con backend y activaciones, se estima un rango de 2-4 GB en FP32, aunque no se ha publicado una cifra oficial.
- GPU recomendadas: el entrenamiento se realizo en NVIDIA H100 80 GB; para inferencia con batch size 1 no se especifican requisitos minimos.
- Compatibilidad con GPU consumer: probable en GPUs con 4-8 GB de VRAM (por ejemplo RTX 3060, RTX 4060), aunque no confirmado por el autor.
- Opciones de despliegue: framework DeepFense (basado en commit 3f2fe1146c48ea4bacc480dd96d806b6c72c09cf) con dependencias fairseq XLS-R; comando `python test.py --config ... --checkpoint ...`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles. La evaluacion se hizo con batch size 1 sobre ITW (31.779 grabaciones) y ASV5 (680.774 grabaciones), pero no se publican tiempos.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia del mismo dominio, el estudio menciona el checkpoint publicado en el paper original de AASIST sobre ASVspoof 2019, pero no se incluyen sus cifras en la informacion disponible para comparar.

## Limitaciones y advertencias

- Es una ejecucion de una sola semilla (seed 42); el rendimiento puede variar entre semillas (la desviacion estandar en ASV5 llega a 4,18 puntos en project score).
- No es un ensemble: el autor lo indica explicitamente.
- El EER en ASV5 (20,78 % en LLR) es notablemente alto, lo que sugiere limitaciones de generalizacion a dominios fuera de ASVspoof 2019 Logical Access.
- El entrenamiento usa ventana fija de 64.600 muestras, mientras que la inferencia se hace sobre grabacion completa; esta discrepancia puede afectar al rendimiento.
- Licencia de los pesos no disponible: el codigo DeepFense es Apache-2.0, pero el autor aclara que no se infiere una licencia de pesos a partir de la del codigo. Uso comercial no garantizado.
- Uso previsto: investigacion en deteccion de deepfakes de voz.
- Requiere el inicializador original XLS-R-300M (`ckpt_path`) para construir el modelo antes de restaurar los pesos del detector, y dependencias fairseq.
- Los scripts de evaluacion de referencia requieren el layout de cluster original y Slurm, por lo que no son directamente portables.
- Riesgo de sesgo hacia el dominio ASVspoof 2019 Logical Access y hacia el aumentado RawBoost5.
- Riesgo de falsos positivos/negativos en condiciones acusticas distintas a las de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/DeepFense/ASV19_Wav2Vec2_AASIST_RawBoost5_Seed42
- Framework DeepFense: https://github.com/Yaselley/deepfense-framework
- Dataset ASVspoof 2019 Logical Access (referenciado en tags): DeepFense/ASVSpoof19
- Paper AASIST: no disponible en la informacion proporcionada
- Paper XLS-R: no disponible en la informacion proporcionada
