# LIANGXU123/DriftSE

## Resumen

DriftSE es un modelo generativo de mejora de voz (speech enhancement) desarrollado por Liang Xu, Diego Caviedes-Nozal, W. Bastiaan Kleijn, Longfei Felix Yan y Rasmus Kongsgaard Olsson, presentado como ponencia oral en Interspeech 2026. El modelo reformula la mejora de voz como un problema de equilibrio distribucional: en lugar de aplicar un proceso iterativo de eliminación de ruido (como los modelos de difusión o de consistencia), aprende un campo de deriva (Drifting Field) que desplaza directamente la distribución de la señal ruidosa hacia la distribución de la voz limpia en un único paso de inferencia (1 NFE).

La innovación central es la denominada "deriva latente semántica": el modelo opera sobre un espacio latente jerárquico auto-supervisado extraído de codificadores de voz como HuBERT, WavLM o DistilHuBERT, lo que proporciona señales de entrenamiento estables que capturan tanto estructura acústica como fonética. Además, DriftSE admite de forma nativa entrenamiento con datos no pareados (ruido/limpio), lo que facilita la generalización entre conjuntos de datos y entre géneros de hablante sin necesidad de supervisión emparejada.

El modelo es relevante porque demuestra que es posible alcanzar un rendimiento competitivo en métricas perceptuales (WV-MOS, SCOREQ) con un solo paso de inferencia, superando a líneas base de difusión multi-paso en el conjunto de test ciego del DNS Challenge 2020. El repositorio de Hugging Face contiene los checkpoints preentrenados (variantes con y sin pérdidas auxiliares) y las salidas de audio mejoradas del conjunto de test de VoiceBank-DEMAND.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Generativa basada en Drifting Models con backbone NCSN++V2 (sin embedding temporal) y espacio latente auto-supervisado (HuBERT, WavLM, DistilHuBERT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors y checkpoints PyTorch (.ckpt) |
| Pipeline | audio-to-audio |
| Tamano del repositorio | 45,6 GB |
| Pasos de inferencia (NFE) | 1 (un solo paso) |
| Datasets de entrenamiento | voicebank-demand |
| Libreria | pytorch |

## Arquitectura y entrenamiento

DriftSE emplea un backbone NCSN++V2 sin embedding temporal, adaptado para operar sobre representaciones latentes jerárquicas de codificadores auto-supervisados de voz (HuBERT, WavLM y DistilHuBERT, con tres capas en la configuracion de DistilHuBERT). En lugar de modelar un proceso de difusion con trayectoria temporal, el modelo aprende un campo de deriva que evoluciona la distribucion pushforward de una funcion de mapeo para que coincida directamente con la distribucion de voz limpia. Esto elimina la necesidad de muestreo iterativo y permite inferencia en un unico paso.

El entrenamiento se realizo sobre el conjunto VoiceBank-DEMAND y admite de forma nativa datos no pareados, lo que habilita generalizacion entre conjuntos de datos y entre generos de hablante. El repositorio incluye dos variantes: DriftSE (generador condicional) y DriftSE†, entrenada conjuntamente con perdidas auxiliares de PESQ, SI-SDR y CCMSE. No se especifica en la informacion disponible el numero exacto de tokens de audio, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a este dominio).

## Capacidades

- Mejora de voz (denoising) en un unico paso de inferencia (1 NFE), sin muestreo iterativo.
- Eliminacion de ruido de fondo en grabaciones de voz en ingles.
- Operacion sobre espacio latente semantico auto-supervisado (HuBERT, WavLM, DistilHuBERT).
- Entrenamiento y generalizacion con datos no pareados (ruido/limpio).
- Generalizacion entre conjuntos de datos y entre generos de hablante.
- Salida audio-to-audio: transforma audio ruidoso en audio mejorado.
- Variante con perdidas auxiliares (PESQ, SI-SDR, CCMSE) para mejorar metricas objetivas.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, tool calling ni agentes.

## Casos de uso

- Preprocesado de voz para asistentes y transcripcion: DriftSE puede limpiar la señal de entrada antes de pasarla a un sistema ASR, reduciendo el ruido de fondo en un solo paso y con baja latencia, lo que es adecuado para pipelines en tiempo real.
- Telefonia y videoconferencia: integrado como etapa de post-procesado o pre-procesado en el cliente, mejora la inteligibilidad de la voz captada por microfonos en entornos ruidosos sin introducir el coste computacional de un modelo de difusion multi-paso.
- Produccion de podcast y grabacion: permite limpiar tomas grabadas en condiciones no controladas (ruido de sala, ventiladores, trafico) con una sola pasada, agilizando el flujo de edicion.
- Datasets de entrenamiento para ASR: se puede usar para aumentar y limpiar corpus de voz ruidosa antes de entrenar o evaluar modelos de reconocimiento de habla, aprovechando su capacidad de generalizacion entre dominios.
- Audicion asistida y dispositivos auditivos: la inferencia en un solo paso (1 NFE) reduce la latencia y el consumo energetico, lo que lo hace candidato para procesado de voz en dispositivos con recursos limitados.
- Evaluacion de robustez de sistemas de voz: sirve como linea base generativa de un solo paso para comparar con modelos de difusion y de consistencia en tareas de mejora de voz.
- Investigacion en modelos generativos: la formulacion de equilibrio distribucional y el campo de deriva son un punto de partida para experimentar con nuevos paradigmas generativos en audio.

## Benchmarks y rendimiento

Resultados en VoiceBank-DEMAND (VB-DMD), evaluacion in-domain:

| Metodo | NFE | PESQ | SI-SDR | ESTOI | DNSMOS | SCOREQ |
|---|---|---|---|---|---|---|
| MetricGAN+ | 1 | 3,13 | 8,50 | 0,83 | 3,22 | 3,82 |
| UNIVERSE++ | 8 | 2,91 | 18,00 | 0,85 | 3,45 | 4,35 |
| SGMSE+ | 30 | 2,90 | 16,90 | 0,85 | 3,48 | 3,98 |
| ROSE-CD | 1 | 3,49 | 17,80 | 0,87 | 3,49 | 4,23 |
| SBCTM | 1 | 3,56 | 12,70 | 0,87 | 3,55 | 4,35 |
| MeanFlowSE | 1 | 2,81 | 19,97 | 0,88 | 3,58 | 4,25 |
| DriftSE (WavLM) | 1 | 3,03 | 14,00 | 0,85 | 3,54 | 4,17 |
| DriftSE (HuBERT) | 1 | 2,94 | 12,50 | 0,84 | 3,49 | 4,14 |
| DriftSE (DistilHuBERT) | 1 | 3,00 | 15,60 | 0,85 | 3,48 | 4,15 |
| DriftSE† (DistilHuBERT) | 1 | 3,45 | 20,60 | 0,87 | 3,49 | 4,11 |

Resultados en el conjunto de test ciego del DNS Challenge 2020 (generalizacion real):

| Metodo | NFE | WV-MOS | SCOREQ | SIG | BAK | OVRL |
|---|---|---|---|---|---|---|
| MetricGAN+ | 1 | 1,23 | 2,08 | 3,28 | 3,45 | 2,70 |
| UNIVERSE++ | 8 | 1,99 | 2,27 | 3,45 | 3,52 | 2,93 |
| SGMSE+ | 30 | 2,34 | 2,95 | 4,12 | 3,94 | 3,62 |
| ROSE-CD | 1 | 2,37 | 2,81 | 4,01 | 3,80 | 3,42 |
| SBCTM | 1 | 2,24 | 2,78 | 3,83 | 3,88 | 3,33 |
| MeanFlowSE | 1 | 2,20 | 2,79 | 3,88 | 3,51 | 3,21 |
| DriftSE (WavLM) | 1 | 2,62 | 2,67 | 3,85 | 3,94 | 3,42 |
| DriftSE (HuBERT) | 1 | 2,56 | 2,74 | 3,92 | 3,79 | 3,40 |
| DriftSE (DistilHuBERT)† | 1 | 2,65 | 2,97 | 3,78 | 3,84 | 3,31 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El tamano del repositorio (45,6 GB) incluye checkpoints y salidas de audio, no el peso de un unico modelo.
- GPU recomendadas: no disponible. El backbone NCSN++V2 y los codificadores HuBERT/WavLM/DistilHuBERT sugieren que se requiere una GPU con memoria suficiente, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: no disponible. La variante DistilHuBERT es la mas ligera de las tres, pero no se confirma que quepa en GPU consumer.
- Opciones de despliegue: el repositorio proporciona scripts de PyTorch (`test.sh`, `enhancement.py`, `calc_metrics.py`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este dominio de audio).
- Latencia y throughput: no disponible. La inferencia en un solo paso (1 NFE) reduce teoricamente la latencia frente a modelos de difusion de 8-30 pasos, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | NFE | PESQ (VB-DMD) | WV-MOS (DNS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DriftSE† (DistilHuBERT) | no disponible | 1 | 3,45 | 2,65 | MIT | Hugging Face |
| SGMSE+ | no disponible | 30 | 2,90 | 2,34 | no disponible | no disponible |
| ROSE-CD | no disponible | 1 | 3,49 | 2,37 | no disponible | no disponible |
| MeanFlowSE | no disponible | 1 | 2,81 | 2,20 | no disponible | no disponible |
| MetricGAN+ | no disponible | 1 | 3,13 | 1,23 | no disponible | no disponible |

DriftSE† destaca por combinar un solo paso de inferencia con un PESQ de 3,45 y un WV-MOS de 2,65, superando a lineas base de difusion multi-paso (SGMSE+, 30 NFE) en generalizacion al conjunto ciego del DNS Challenge 2020. Frente a ROSE-CD (1 NFE, PESQ 3,49), DriftSE† queda ligeramente por debajo en PESQ in-domain pero lo supera en WV-MOS fuera de dominio.

## Limitaciones y advertencias

- El modelo solo soporta ingles; no se documenta soporte multilingue.
- Entrenado principalmente sobre VoiceBank-DEMAND; el rendimiento en otros dominios o condiciones acusticas no esta garantizado mas alla de los resultados del DNS Challenge 2020.
- Riesgo de artefactos o sobre-suavizado en la voz mejorada, comun en modelos generativos de audio; no se documenta una evaluacion subjetiva (MOS humano) en la informacion disponible.
- No se especifican sesgos conocidos respecto a genero, acento o edad de los hablantes, aunque se menciona generalizacion entre generos.
- La licencia MIT permite uso comercial, pero el usuario debe verificar las licencias de los codificadores subyacentes (HuBERT, WavLM, DistilHuBERT) y del dataset VoiceBank-DEMAND.
- El tamano del repositorio (45,6 GB) incluye checkpoints y salidas de audio, lo que puede complicar el despliegue en entornos con almacenamiento limitado.
- No se documentan requisitos de hardware ni latencia, lo que dificulta planificar un despliegue en produccion.
- El modelo no es un modelo de lenguaje: no soporta generacion de texto, codigo, tool calling ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/LIANGXU123/DriftSE
- Paper arXiv: https://arxiv.org/abs/2604.24199
- Paper secundario arXiv: https://arxiv.org/abs/2609.12252
- Codigo GitHub: https://github.com/liangxu123/driftse
- Sitio del proyecto: https://liangxu123.github.io/
- Demo Hugging Face Space: https://huggingface.co/spaces/LIANGXU123/DriftSE
- Dataset VoiceBank-DEMAND: https://datashare.ed.ac.uk/handle/10283/2791
