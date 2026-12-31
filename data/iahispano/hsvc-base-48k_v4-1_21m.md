# IAHispano/HSVC-Base-48k_v4.1_21M

## Resumen

HSVC-Base-48k v4.1 (21M) es un modelo preentrenado universal de conversión de voz (voice conversion) y conversión de voz cantada (singing voice conversion) a 48 kHz, desarrollado por IAHispano. Su objetivo es transformar la identidad vocal de un audio de entrada conservando el contenido lingüístico y prosódico, tanto en habla como en canto, sin necesidad de entrenar desde cero. Se distribuye como checkpoint compacto de 21,80 M de parámetros para los ecosistemas Applio y HSVC.

La relevancia del lanzamiento radica en la combinación de un generador 2D tiempo-frecuencia (`Spec2D`) sobre STFT/iSTFT con cuantización FP16/FP32, una ventana de adaptación nativa de 16 kHz a 48 kHz y un coste de inferencia bajo (81,7× tiempo real offline y 10,2 ms de cómputo por chunk de 80 ms sobre una RTX 3060 Ti). El modelo incorpora además un limitador `soft_headroom_limit` que sustituye al `tanh` global para preservar la linealidad por debajo de ±0,85 y mantener silencio digital de -240,0 dBFS.

La versión v4.1 se presenta como un refinamiento del checkpoint v4, con entrenamiento supervisado mediante un discriminador SAN de 12 cabezas (5,06 M de parámetros) y métricas de benchmark públicamente reportadas (69,9 ± 1,0 VC Score sobre 18.630 evaluaciones). Existe ya una versión posterior, V5, recomendada para nuevos proyectos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Generador `Spec2D` (sintesis 2D tiempo-frecuencia via STFT/iSTFT lineal), `48000_v4_spec` |
| Parametros totales | 21,80 M (generador); 5,06 M (discriminador `MultiDomainSANDiscriminator`, 12 cabezas) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo audio-a-audio, chunk de 80 ms; no aplica ventana de texto) |
| Tipos de cuantizacion | FP32 y FP16 (checkpoints `.pth`); no se documentan GGUF ni INT8 |
| Idiomas soportados | no disponible (modelo de conversion de voz independiente del idioma; el dataset usa `IAHispano/hsvc-48k-flac-756h`) |
| Licencia | MIT |
| Formato de pesos | `.pth` PyTorch (FP32 generador, FP16 generador, FP32 discriminador) |

## Arquitectura y entrenamiento

El generador `Spec2D` opera en el dominio tiempo-frecuencia mediante STFT/iSTFT lineal, con un `soft_headroom_limit` que reemplaza al `tanh` global: por debajo de ±0,85 el paso es lineal exacto, con distorsión de intermodulación sub-knee de -151,5 dB. El modelo soporta adaptación desde un único checkpoint a frecuencias de muestreo entre 16 kHz y 48 kHz. El checkpoint incluye 768 slots de hablante (`768 spk slots`). No se documenta explícitamente el backbone de extracción de características, aunque el entrenamiento emplea un anclaje fonético ContentVec con ponderación `12,0 / 0,88`.

El entrenamiento se realiza con un discriminador `MultiDomainSANDiscriminator` de 12 cabezas y 5,06 M de parámetros (un 54 % más pequeño que el LS-GAN de v3), y combina `HarmonicPeakValleyLoss`, `swap_contrast_loss` entre hablantes, `SubbandEnvelopeLoss`, filtrado paso-alto objetivo a 45 Hz y anclaje fonético ContentVec. Los datos provienen del dataset `IAHispano/hsvc-48k-flac-756h` (756 horas en FLAC a 48 kHz); no se detalla la composición exacta del dataset ni el número total de tokens ni etapas de RLHF/DPO, que no aplican a un modelo de conversión de voz.

## Capacidades

- Conversión de voz (voice conversion) audio-a-audio a 48 kHz con preservación de contenido lingüístico y prosódico.
- Conversión de voz cantada (singing voice conversion), incluida voz soprano y falsete en pruebas de fine-tuning.
- Adaptación universal desde un único checkpoint a frecuencias de 16 kHz a 48 kHz.
- Soporte multi-hablante con 768 slots de hablante en el generador.
- Streaming con chunk de 80 ms y 10,2 ms de cómputo por chunk.
- Fine-tuning rápido de hablante único (30 épocas, ~6m10s en RTX 3060 Ti sobre VCTK `p225`).
- Integración nativa con Applio y HSVC (`pip install hsvc`, comandos `download` y `train`).
- Inferencia offline a 81,7× tiempo real sobre RTX 3060 Ti.
- No se documentan capacidades de texto, razonamiento, tool calling, visión ni audio-texto.

## Casos de uso

- Producción musical y doblaje de voz cantada: conversión de pistas vocales a la identidad de un cantante objetivo o coro sintético a 48 kHz, aprovechando la extensión armónica de -19,9 dB en 8–20 kHz para conservar el brillo del registro superior.
- Creación de voces sintéticas personalizadas para un hablante concreto: fine-tuning de 30 épocas sobre un dataset propio (por ejemplo, VCTK `p225` en 6m10s en RTX 3060 Ti) para obtener un modelo adaptado con mejor puntuación VC y similitud WavLM-SV.
- Localización y doblaje multilingüe: conversión de audios de habla a la identidad de un actor de doblaje manteniendo el contenido fonético mediante el anclaje ContentVec, sin necesidad de reentrenar desde cero.
- Herramientas creativas en tiempo real: streaming con chunk de 80 ms y 10,2 ms de cómputo por chunk permite integrar el modelo en aplicaciones de voz en vivo sobre GPU de gama media (RTX 3060 Ti con 979 MB de VRAM en streaming).
- Investigación en conversión de voz: benchmark reproducible con 18.630 evaluaciones y 23 configuraciones publicado en `BENCHMARK.md`, útil como baseline para comparar nuevos vocoders o pérdidas.
- Prototipado en Applio: carga directa del checkpoint `.pth` en el ecosistema Applio para experimentar con cambio de identidad vocal en habla y canto sin desarrollar pipelines propios.
- Generación de datasets sintéticos: producción de audios a 48 kHz de distintas identidades vocales para entrenar otros sistemas (ASR, TTS, detección de deepfakes), con licencia MIT.

## Benchmarks y rendimiento

| Metrica | HSVC-Base-48k v4.1 | v4 (`LinearFIRVocoder`) | v3 (350k) |
|---|---|---|---|
| VC Score (18.630 evals, 23 configs) | 69,9 ± 1,0 (`15-1` Holm-Bonferroni) | 66,7–67,3 | 69,5 (`12-3`) |
| Extension armonica 8–20 kHz (offline) | -19,9 dB | no disponible | -25,0 dB |
| Extension armonica 8–20 kHz (stream) | -18,3 dB | no disponible | no disponible |
| Fine-tuning VCTK p225 (30 epocas vs 100 de v3) | +2,1 a +2,6 VC Score y +0,028 a +0,072 WavLM-SV Target similarity sobre v3 | no disponible | referencia 100 epocas |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible, dado que el modelo no es un LLM.

## Requisitos de hardware

- VRAM estimada: 1.631 MB en modo offline y 979 MB en modo streaming (medido sobre RTX 3060 Ti). El checkpoint FP16 ocupa 41,7 MiB en disco; el FP32, 83,2 MiB; el discriminador, 19,4 MiB (solo necesario para entrenamiento).
- GPU recomendadas: RTX 3060 Ti como referencia publicada; cualquier GPU consumer con ≥2 GB de VRAM libre es suficiente para inferencia offline y ≥1 GB para streaming.
- Cabe en GPU consumer: sí, en una RTX 3060 Ti o superior; por el tamaño (1,6 GB de VRAM offline) también cabe en GPUs consumer más modestas.
- Opciones de despliegue: CLI de HSVC (`pip install hsvc`, `hsvc download --model v4.1 v4.1-disc`, `hsvc train ...`) e integración en Applio. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo audio-a-audio).
- Rendimiento: 81,7× tiempo real offline y 10,2 ms de cómputo por chunk de 80 ms; fine-tuning de 30 épocas en VCTK `p225` en 6m10s sobre RTX 3060 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Freq. muestreo | Licencia | Notas |
|---|---|---|---|---|
| HSVC-Base-48k v4.1 (21M) | 21,80 M | 16–48 kHz | MIT | VC Score 69,9 ± 1,0 |
| HSVC-Base-48k v4 | no disponible | 16–48 kHz | MIT | VC Score 66,7–67,3 (`LinearFIRVocoder`) |
| HSVC-Base-48k v3 (350k) | no disponible | 48 kHz | MIT | VC Score 69,5 |
| HSVC-Base-48k V5 (21M) | 21,80 M | 48 kHz | MIT | Añade `SpIn v2`, streaming `CausalFreqGroupNorm`, `HSVCReferenceEncoder` one-shot, `HSTTS V5` |

No se dispone de comparativa con modelos externos (por ejemplo, RVC, So-VITS-SVC o Seed-VC) porque no aparecen en la información proporcionada; solo se dispone de la tabla interna de versiones HSVC.

## Limitaciones y advertencias

- Existe una versión posterior (V5) recomendada para nuevos proyectos; v4.1 queda como release de mantenimiento "15k peak".
- Modelo específico de conversión de voz, no un LLM: no ofrece razonamiento, generación de texto, tool calling ni otras capacidades propias de modelos de lenguaje.
- La cuantización documentada se limita a FP32 y FP16; no hay formatos ligeros (GGUF, INT8) publicados, lo que puede limitar despliegues en CPU.
- No se especifican los idiomas soportados ni la composición exacta del dataset de entrenamiento (`hsvc-48k-flac-756h`), lo que dificulta evaluar sesgos por acento, idioma o tipo de voz.
- Riesgo de artefactos en registros extremos: el benchmark de fine-tuning menciona mejoras en soprano y falsete, lo que sugiere que en v3 los registros agudos eran punto débil; v4.1 mejora pero no se garantiza ausencia de artefactos en todos los casos.
- Licencia MIT: permite uso comercial y modificación, pero el usuario debe asumir la responsabilidad sobre la identidad vocal de origen y destino en aplicaciones de clonación.
- Riesgo de uso indebido (deepfakes de voz, suplantación de cantantes): no se documentan salvaguardas técnicas en la model card, por lo que el cumplimiento normativo y de derechos de imagen recae en quien despliega el modelo.
- El checkpoint del discriminador solo es necesario para entrenamiento; para inferencia basta el generador, pero el repo incluye ambos y deben seleccionarse los pesos correctos según la tarea.
- No se publican datos de latencia para GPUs distintas a la RTX 3060 Ti, por lo que la extrapolación a otros hardware debe validarse.
- Modelo con 0 descargas y 1 like en el momento de la consulta; comunidad pequeña y soporte limitado fuera del repositorio oficial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IAHispano/HSVC-Base-48k_v4.1_21M
- Versión V5 recomendada: https://huggingface.co/IAHispano/HSVC-Base-48k_v5_21M
- Repositorio HSVC: https://github.com/IAHispano/HSVC
- Repositorio Applio: https://github.com/IAHispano/Applio
- Paper completo (HSVC_Paper.pdf): https://github.com/IAHispano/HSVC/blob/main/paper/HSVC_Paper.pdf
- Paper compacto (HSVC_Paper_Compact_5p.pdf): https://github.com/IAHispano/HSVC/blob/main/paper/HSVC_Paper_Compact_5p.pdf
- Benchmark (BENCHMARK.md): https://github.com/IAHispano/HSVC/blob/main/BENCHMARK.md
- Dataset: https://huggingface.co/datasets/IAHispano/hsvc-48k-flac-756h
