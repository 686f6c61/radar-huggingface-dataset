# ahsankhizar/verivox-aasist-x

## Resumen

VeriVox AASIST-X es un modelo de detección de deepfakes de audio y anti-spoofing de voz desarrollado por ahsankhizar (equipo de investigación de UET Taxila) en el marco del proyecto VeriVox. Se trata de una evolución del baseline `clovaai/aasist` de NAVER, con 759.114 parámetros entrenables (frente a los 297K del original) y entrenado sobre la partición Logical Access (LA) de ASVspoof 2019. Su propósito es distinguir audio genuino ("bonafide") de audio sintético o convertido generado por sistemas TTS y VC.

El modelo opera directamente sobre formas de onda crudas a 16 kHz mediante un front-end SincNet que aprende filtros paso-banda, seguido de bloques residuales convolucionales 2D con Max-Feature-Map, pooling de estadísticas atentivo y atención de grafo heterogénea. Alcanza un EER del 0,497% y un min t-DCF de 0,0164 en la evaluación ASVspoof 2019 LA, mejorando el 0,830% del baseline. Es relevante como referencia ligera y reproducible para pipelines de verificación de voz y seguridad biométrica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SincNet + bloques residuales convolucionales 2D con MFM + Attentive Statistics Pooling + atención de grafo heterogénea + cabeza de clasificación MFM de 5 capas |
| Parametros totales | 759.114 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada fija de 64.600 muestras (~4,04 s a 16 kHz) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch `best.pth` en fp32) |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | PyTorch `state_dict` (`best.pth`, 3,13 MB) |

## Arquitectura y entrenamiento

La arquitectura parte del baseline AASIST de NAVER e introduce tres cambios: bloques residuales convolucionales 2D con Max-Feature-Map (supresión competitiva de canales `2C -> C`) en las seis etapas; Attentive Statistics Pooling con media y desviación estándar ponderadas a nivel de frame en las ramas espectral (`asp_S`) y temporal (`asp_T`) antes de la atención de grafo; y una cabeza de clasificación de cinco capas lineales apiladas con activaciones MFM y dropout de 0,3. El front-end SincNet aprende filtros paso-banda directamente sobre la forma de onda, sin extractor de mel-espectrograma previo.

El entrenamiento se realizó desde cero durante 100 épocas, con batch size 24, Adam con `lr=1e-4` y cosine annealing hasta `5e-6`, pérdida CCE y Stochastic Weight Averaging, sobre ventanas de 64.600 muestras (~4,04 s) de la partición de entrenamiento de ASVspoof 2019 LA. El umbral de decisión calibrado indicado en la model card es 2,238991 sobre el `cm_score`.

## Capacidades

- Clasificación binaria de audio: audio genuino ("bonafide") frente a audio sintético o convertido ("spoof").
- Detección de ataques TTS y VC sobre 13 sistemas de ataque no vistos (A07 a A19) en ASVspoof 2019 LA.
- Procesamiento de audio crudo mono a 16 kHz con ventana fija de 64.600 muestras.
- Salida de logits y `cm_score` con umbral calibrado para decisión.
- No dispone de tool calling, generación de texto, capacidades multimodales ni soporte de agentes.
- No es un modelo multilingüe en sentido textual; opera sobre señal de audio.

## Casos de uso

- Verificación de voz en banca telefónica: el modelo puede puntuar llamadas entrantes para detectar audio sintético antes de autorizar operaciones, con un EER del 0,497% en ataques LA conocidos.
- Auditoría de grabaciones de estudio: reproduce el benchmark del paper sobre WAV limpios a 16 kHz usando el checkpoint `best.pth` y el umbral calibrado.
- Filtrado en pipelines de datasets de voz: descarta muestras sintéticas o convertidas antes de entrenar modelos ASR o TTS, aprovechando el bajo coste computacional de 759K parámetros.
- Investigación reproducible en anti-spoofing: los scripts de entrenamiento y evaluación están publicados, lo que permite replicar resultados y comparar variantes arquitectónicas.
- Componente de sistemas de autenticación biométrica: se integra como etapa previa al reconocedor de hablante para bloquear ataques de replay o conversión de voz en escenarios controlados.
- Evaluación comparativa de detectores: sirve como referencia ligera frente a modelos basados en Wav2Vec2 en estudios de compromiso entre latencia y precisión.

## Benchmarks y rendimiento

| Protocolo de evaluación | Modelo | Parámetros | EER (%) | min t-DCF |
|---|---|---:|---:|---:|
| ASVspoof 2019 LA Eval (A07–A19) | Vanilla `clovaai/aasist` | 297K | 0,830% | 0,0275 |
| ASVspoof 2019 LA Eval (A07–A19) | VeriVox AASIST-X | 759K | 0,497% | 0,0164 |
| ASVspoof 2021 LA Eval (zero-shot codec) | VeriVox AASIST-X | 759K | 15,350% | 0,3570 |
| ASVspoof 2019 PA Eval (zero-shot replay) | VeriVox AASIST-X | 759K | 15,942% | 0,3850 |

Desglose por ataque en ASVspoof 2019 LA (EER):

| Ataque | Sistema | EER (%) |
|---|---|---:|
| A07 | Neural vocoder TTS | 1,671% |
| A08 | Neural waveform TTS | 0,058% |
| A09 | Vocoder TTS | 0,017% |
| A10 | End-to-end neural TTS | 2,241% |
| A11 | Griffin-Lim neural TTS | 0,261% |
| A12 | WaveNet neural TTS | 0,879% |
| A13 | Neural VC + waveform filtering | 0,058% |
| A14 | Statistical VC + neural vocoder | 0,326% |
| A15 | WaveNet voice conversion | 2,078% |
| A16 | Concatenative waveform TTS | 0,180% |
| A17 | Waveform-filtering VC | 0,635% |
| A18 | Non-parallel i-vector VC | 2,241% |
| A19 | Spectral-filtering VC | 0,424% |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32; el checkpoint pesa 3,13 MB y el modelo tiene 759K parámetros.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; también funciona en CPU para inferencia puntual.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en GPUs de datacenter (A100, H100) sin aprovechar su capacidad.
- Opciones de despliegue: PyTorch nativo (código de ejemplo en la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada; la model card menciona mayor latencia en CPU bajo inferencia multi-ventana como motivo para ofrecer un motor alternativo en producción.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | EER ASVspoof 2019 LA | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| `clovaai/aasist` (baseline) | 297K | ventana fija de audio | 0,830% | no disponible en la información | Hugging Face / GitHub |
| VeriVox AASIST-X | 759K | 64.600 muestras (~4,04 s) | 0,497% | MIT | Hugging Face |
| `MelodyMachine/Deepfake-audio-detection-V2` (Wav2Vec2) | no disponible | audio 16 kHz | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Generalización limitada fuera de dominio: 15,35% de EER en ASVspoof 2021 LA (codec zero-shot) y 15,94% en ASVspoof 2019 PA (replay zero-shot), muy por encima del 0,497% en LA.
- Entrenado exclusivamente con audio limpio de estudio de ASVspoof 2019 LA; el rendimiento cae en canales telefónicos comprimidos y grabaciones con reverberación.
- Requiere audio mono a 16 kHz; si no se remuestrea, los cortes de filtro de SincNet se desplazan y la puntuación deja de ser fiable.
- Ventana de entrada fija de 64.600 muestras: los clips más cortos se repiten (tile) y los más largos se truncan, lo que puede introducir artefactos en la decisión.
- El umbral calibrado (2,238991) está ajustado a ASVspoof 2019 LA; en otros dominios debe recalibrarse.
- Riesgo de falsos positivos y negativos en ataques no representados en el conjunto de entrenamiento; no se documentan sesgos por idioma, género o acento.
- Licencia MIT permite uso comercial, pero el modelo se distribuye como checkpoint de investigación sin garantías de producción.
- La model card indica que la plataforma en vivo usa un motor Wav2Vec2 distinto (v2.2) para tiempo real; este checkpoint corresponde al modo de benchmark de paper (v1.0).

## Enlaces

- Hugging Face: https://huggingface.co/ahsankhizar/verivox-aasist-x
- Repositorio de investigación (scripts de entrenamiento y evaluación): https://github.com/ahsankhizar5/verivox-ai/tree/main/verivox-research
- Plataforma VeriVox: https://verivox.studio
- Baseline AASIST de NAVER: `clovaai/aasist`
- Checkpoint Wav2Vec2 usado en el modo v2.2: `MelodyMachine/Deepfake-audio-detection-V2`
