# DeepFense/ASV19_Wav2Vec2_AASIST_RawBoost5_Seed240

## Resumen

DeepFense/ASV19_Wav2Vec2_AASIST_RawBoost5_Seed240 es un detector de deepfakes de audio (deteccion de voz sintetica o manipulada) entrenado sobre el subconjunto Logical Access de ASVspoof 2019. Lo desarrolla el proyecto DeepFense y combina un frontend XLS-R-300M (wav2vec2 de 300 millones de parametros) completamente descongelado con un backend AASIST, una arquitectura especializada en clasificacion de audio disenada para detectar artefactos de sintesis. El modelo se presenta como una ejecucion independiente (seed 240) de una serie de tres semillas (2, 42 y 240) y no como un ensemble.

El checkpoint corresponde al experimento de control con aumentado RawBoost (algoritmo 5) aplicado a la forma de onda completa antes de un recorte o relleno de 64.600 muestras a 16 kHz. Se selecciono en la epoca 52 (paso 94.224) por perdida minima en el conjunto de desarrollo aumentado con RawBoost5. Es relevante como referencia reproducible y auditable para investigacion en deteccion de voz falsa: publica configuraciones exactas, hashes, predicciones por grabacion y metricas completas sobre dos objetivos de evaluacion (ITW y ASV5).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Frontend XLS-R-300M (wav2vec2) descongelado + backend AASIST |
| Parametros totales | no disponible (frontend de 300M mas backend AASIST) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de audio a 16 kHz, recorte/relleno de 64.600 muestras en entrenamiento |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en precision de entrenamiento) |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | no disponible (el codigo DeepFense es Apache-2.0; no se infiere licencia de pesos) |
| Formato de pesos | PyTorch (`best_model.pth`, checkpoint DeepFense completo) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de dos etapas: un frontend XLS-R-300M (wav2vec2 preentrenado multilingue) que extrae representaciones del audio y un backend AASIST que clasifica la grabacion como genuina (bonafide) o falsa (spoof). A diferencia de configuraciones con frontend congelado, aqui tanto el frontend como el backend se entrenan de forma conjunta. El aumentado RawBoost algoritmo 5 se aplica a la forma de onda completa antes de recortar o rellenar a 64.600 muestras a 16 kHz.

El entrenamiento uso 25.380 grabaciones de entrenamiento y 24.844 de desarrollo de ASVspoof 2019 Logical Access, con batch size 14, optimizador Adam (learning rate 1e-6, weight decay 1e-4), pesos de entropia cruzada [0,1; 0,9] y etiquetas 0=spoof, 1=bonafide. Se completaron 100 epocas en una NVIDIA H100 de 80 GB con PyTorch 2.4.1+cu121 y CUDA 12.1. El checkpoint se selecciono por perdida minima en desarrollo aumentado con RawBoost5 (0,0010958458). El autor indica explicitamente que no reclama reproduccion exacta del checkpoint ni del EER publicado en el articulo original.

## Capacidades

- Clasificacion binaria de audio como bonafide o spoof (deteccion de deepfake de voz).
- Puntuacion continua mediante logits (`logit_bonafide`, `logit_spoof`) y score LLR (`logit_bonafide - logit_spoof`).
- Evaluacion sobre grabaciones completas sin recorte ni relleno (batch size 1, sin aumentado en inferencia).
- Robustez frente a perturbaciones de canal mediante el aumentado RawBoost5 aplicado en entrenamiento.
- No dispone de capacidades de generacion de texto, codigo, vision, tool calling ni agentes; es un clasificador de audio.
- Soporte multilingue no documentado; el frontend XLS-R es multilingue, pero el entrenamiento se realizo solo con ASVspoof 2019 Logical Access.

## Casos de uso

- Deteccion de voz sintetica en investigacion academica: el modelo sirve como linea base reproducible para comparar tecnicas de deteccion de deepfakes de audio, con configuraciones y predicciones publicadas.
- Auditoria de sistemas de verificacion de locutor (ASV): permite evaluar el riesgo de ataques de suplantacion sobre un sistema ASV, usando el score LLR como entrada para umbrales de rechazo.
- Analisis forense de audio en entornos controlados: clasificacion de grabaciones completas sin recorte para identificar posibles manipulaciones en material de investigacion.
- Evaluacion de robustez frente a perturbaciones: el aumentado RawBoost5 permite estudiar el comportamiento del detector ante cambios de canal y ruido, comparando metricas con y sin perturbacion.
- Filtrado de datos en pipelines de corpus de voz: descartar grabaciones potencialmente sinteticas antes de usar un corpus para entrenamiento de modelos de reconocimiento de voz.
- Control de calidad en plataformas de contenido: analisis offline de lotes de audio para marcar grabaciones sospechosas y enviarlas a revision humana, siempre con supervision y umbrales calibrados.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre grabaciones completas (16 kHz, sin recorte, sin relleno, batch size 1, sin aumentado en evaluacion). EER (equal error rate) mas bajo es mejor; el score LLR es `logit_bonafide - logit_spoof`.

| Objetivo | Grabaciones | EER LLR (%) | EER project score (%) |
|---|---:|---:|---:|
| ITW | 31.779 | 7,4389 | 7,9550 |
| ASV5 | 680.774 | 16,3511 | 17,3454 |

Media ± desviacion estandar de muestra de tres semillas (2, 42 y 240), separada de esta semilla:

| Objetivo | EER LLR (%) | EER project score (%) |
|---|---:|---:|
| ITW | 8,4154 ± 1,0530 | 8,5507 ± 0,9039 |
| ASV5 | 18,2871 ± 2,2643 | 19,7369 ± 4,1765 |

Los valores por semilla estan en `summary.full.json`; las puntuaciones no se agregan (pooling).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 3,9 GB y el frontend es XLS-R-300M, por lo que se espera un consumo de varios GB en precision completa, mayor con grabaciones largas sin recorte.
- Entrenamiento: una NVIDIA H100 de 80 GB por ejecucion (segun el autor).
- GPU recomendadas para inferencia: no especificadas; por tamano del frontend, GPU de datacenter (A100, H100) o consumer de gama alta (RTX 4090) son opciones razonables, aunque el autor no publica mediciones.
- Cabe en consumer GPU: no confirmado; depende de la precision y de la longitud de las grabaciones completas.
- Opciones de despliegue: framework DeepFense (commit `3f2fe1146c48ea4bacc480dd96d806b6c72c09cf`) con dependencias fairseq XLS-R; el autor no documenta vLLM, llama.cpp, Ollama ni TGI (no aplican a este clasificador).
- Latencia y throughput estimados: no disponibles; la evaluacion se realizo con batch size 1 sobre grabaciones completas.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada. El autor menciona que este es un experimento de control con RawBoost y que no reclama reproducir el checkpoint ni el EER del articulo original. Como alternativas de la misma categoria (deteccion de deepfake de voz con frontends wav2vec2/XLS-R y backends tipo AASIST) podrian considerarse otras ejecuciones del propio proyecto DeepFense, pero no se aportan metricas comparables.

## Limitaciones y advertencias

- Es una ejecucion individual (seed 240), no un ensemble; la variabilidad entre semillas es notable (por ejemplo, EER LLR en ASV5 de 16,35 % en esta semilla frente a 18,29 ± 2,26 % de media).
- El EER en ASV5 es alto (16,35 % en LLR), lo que limita su uso directo en produccion sin calibracion y umbrales especificos.
- Entrenado solo con ASVspoof 2019 Logical Access; el rendimiento fuera de esa distribucion (otros idiomas, codecs, dominios) no esta documentado.
- La evaluacion usa grabaciones completas sin recorte, distinta de la ventana fija de entrenamiento (64.600 muestras); el comportamiento con audio muy largo no esta cuantificado.
- Riesgo de falsos positivos y negativos; no se publican tasas de error por subconjunto ni analisis de sesgos.
- Licencia de pesos no disponible: el codigo DeepFense es Apache-2.0, pero el autor no infiere licencia de pesos a partir de la del codigo. Uso previsto: investigacion en deteccion de deepfake de voz.
- Requiere el inicializador original XLS-R-300M y configuraciones YAML editadas (rutas de checkpoint y de datos) antes de la inferencia; el comando nativo `test.py` no fue reejecutado para la publicacion.
- Los datos de ASVspoof e In-the-Wild mantienen sus propios terminos y atribuciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeepFense/ASV19_Wav2Vec2_AASIST_RawBoost5_Seed240
- Framework DeepFense: https://github.com/Yaselley/deepfense-framework
- Dataset ASVspoof 2019 Logical Access (referenciado): https://huggingface.co/datasets/DeepFense/ASVSpoof19
