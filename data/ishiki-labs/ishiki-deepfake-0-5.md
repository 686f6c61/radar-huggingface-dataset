# ishiki-labs/ishiki-deepfake-0.5

## Resumen

Ishiki-Deepfake-0.5 es un detector de audio deepfake y anti-spoofing de voz desarrollado por Ishiki Labs. Se inicializa a partir del checkpoint Wav2Vec2-XLS-R-300M combinado con la cabeza AASIST (SSL_Anti-spoofing), y se distribuye en dos variantes: un checkpoint compacto de 86,8 millones de parámetros (354 MB) y un checkpoint completo de 318 millones de parámetros (1,27 GB). El modelo resuelve la clasificación binaria entre audio genuino y audio sintético o manipulado, una tarea crítica para la verificación biométrica de voz y la lucha contra el fraude.

La relevancia del modelo reside en su estrategia de calibración y destilación: entrena sobre un conjunto de pases forward extraído de corpus públicos (ASVspoof 2019/2021/5, In-The-Wild, DECRO, DFADD, TIMIT-TTS) sin exponerse a los conjuntos de evaluación, y aun así alcanza tasas de error competitivas frente a referencias del estado del arte con muchos más parámetros. El checkpoint compacto de 86,8M logra un EER del 0,16 % en ASVspoof 2019 LA y del 0,01 % en TIMIT-TTS, lo que lo hace atractivo para despliegue en producción con requisitos de latencia y memoria moderados.

La arquitectura subyacente es un transformer convolucional (Wav2Vec2-XLS-R) con una cabeza de clasificación AASIST, licencia MIT y soporte declarado para inglés, chino, alemán, francés y español. El repositorio incluye además el dataset de calibración `distilled_dataset/` con manifiestos de pases forward y bundles de características.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Wav2Vec2-XLS-R-300M + cabeza AASIST (SSL_Anti-spoofing) |
| Parámetros totales | 88.375.496 (checkpoint compacto); 318M (checkpoint completo) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio; ventana dependiente de la longitud de la señal de entrada) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | en, zh, de, fr, es |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Wav2Vec2-XLS-R-300M, un extractor de representaciones de voz auto-supervisado multilingüe, y le acopla la cabeza AASIST propuesta en SSL_Anti-spoofing (TakHemlata). La versión completa mantiene los 318M parámetros del checkpoint base; la versión compacta reduce a 86,8M mediante destilación, conservando la estructura de clasificación binaria genuino/spoof. La entrada es waveform de audio y la salida es una puntuación de autenticidad.

El entrenamiento se apoya en el `distilled_dataset/`, que contiene 12.400 filas de ajuste principal, 3.200 filas de calibración, 2.400 filas multi-códec y sondas acústicas emparejadas. Los datos provienen de ASVspoof 2019 LA (3.000 train + 600 dev), ASVspoof 5 (5.000 train + 3.440 dev únicos) y DFADD (704 train + 350 dev aliases), complementados con sondas PSTN y de códec emparejadas. No se usaron clips de los conjuntos de evaluación de ASVspoof 2021 LA/DF, In-The-Wild, DECRO ni TIMIT-TTS, lo que convierte la evaluación en una prueba de generalización fuera de dominio.

## Capacidades

- Detección de audio deepfake: clasificación binaria entre voz genuina y voz sintética o manipulada.
- Anti-spoofing para sistemas de verificación de hablante (ASV): pensado para integrarse como módulo de defensa en pipelines de autenticación biométrica.
- Robustez multi-códec: incluye sondas de códec y PSTN para evaluar degradación por compresión telefónica.
- Multilingüe: cubre inglés, chino, alemán, francés y español según la model card.
- Clasificación de audio vía pipeline `audio-classification`.
- Dos variantes de tamaño para equilibrar precisión y coste de despliegue.
- No soporta tool calling, agentes ni razonamiento multi-paso; es un clasificador de audio, no un modelo generativo.

## Casos de uso

- Verificación biométrica de voz en banca telefónica: el modelo actúa como filtro anti-spoofing antes de la autenticación del hablante, rechazando audio sintético generado por TTS o voice conversion con un EER del 0,16 % en ASVspoof 2019 LA.
- Moderación de contenido en plataformas de audio: detección de clips manipulados subidos a podcasts o redes sociales, usando la variante compacta para inferencia de bajo coste en streaming.
- Protección de centros de contacto: integración en pasarelas de telefonía (incluye sondas PSTN) para bloquear intentos de fraude con voz clonada en llamadas entrantes.
- Forense digital: análisis de evidencias de audio en investigaciones, con la variante de 318M cuando se prioriza precisión sobre latencia.
- Filtrado previo en datasets de entrenamiento de TTS: descartar muestras sintéticas o contaminadas antes de entrenar modelos generativos de voz.
- Investigación en anti-spoofing: el `distilled_dataset/` y los dos checkpoints permiten reproducir la calibración y comparar contra referencias SOTA.
- Despliegue en dispositivos edge: el checkpoint de 86,8M (354 MB) cabe en entornos con memoria limitada para verificación local de audio.

## Benchmarks y rendimiento

| Dataset (partición) | Base W2V2-AASIST (318M) EER / AUC | Ours 318M EER / AUC | Ours 86.8M EER / AUC |
|---|---|---|---|
| ASVspoof 2019 LA (eval, 71,2K) | 0,22 % / 0,9997 | 0,12 % / 0,99999 | 0,16 % / 0,99996 |
| ASVspoof 2021 LA (eval, 148,2K) | 8,11 % / 0,9779 | 1,42 % / 0,9964 | 1,51 % / 0,9959 |
| ASVspoof 2021 DF (eval, 533,9K) | 6,63 % / 8,32 % | 1,98 % / 0,9983 | 2,19 % / 0,9980 |
| In-The-Wild (full, 31,8K) | 11,22 % / 0,9572 | 2,51 % / 0,9958 | 2,72 % / 0,9951 |
| DECRO EN+ZH (eval, 37,3K) | 9,57 % / 0,9583 | 1,30 % / 0,9986 | 1,41 % / 0,9980 |
| ASVspoof 5 Track 1 (eval, 680,8K) | 16,25 % / 0,9003 | 5,73 % / 0,9856 | 5,80 % / 0,9857 |
| DFADD (test, 3,8K) | 11,88 % / 0,9436 | 0,27 % / 0,99995 | 0,53 % / 0,99991 |
| TIMIT-TTS Clean (full, 20,2K) | 2,09 % / 0,9954 | 0,01 % / 0,999998 | 0,03 % / 0,999997 |

Referencias SOTA publicadas citadas en la model card: LaST-Net (317M) 0,09 % en ASV19 LA; XLS-R Conformer 0,69 % en ASV21 LA; VeriSpoof-Base (2,85B) 0,97 % en ASV21 DF y 0,00 % en DFADD; UTCN-XLSR2B (433M) 0,37 % en In-The-Wild; Spectra-AASIST (316M) 0,17 % en DECRO; Modulate VELMA-2 (316M) 0,38 % en ASV5.

## Requisitos de hardware

- VRAM estimada: el checkpoint compacto (354 MB en fp32) requiere menos de 1 GB en fp32 y aproximadamente 0,5 GB en fp16; el completo (1,27 GB) requiere unos 2,5 GB en fp32 y 1,3 GB en fp16, más memoria para buffers de audio.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente para ambos checkpoints; A100/H100 solo necesarias para procesamiento por lotes a gran escala.
- Cabe en GPU consumer: sí, ambos checkpoints caben en GPUs con 4 GB o más de VRAM.
- Opciones de despliegue: PyTorch nativo, Hugging Face Transformers (pipeline `audio-classification`), vLLM no aplica (no es generativo), TGI no aplica; para CPU puede usarse ONNX Runtime o TorchScript.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | EER ASV19 LA | EER ASV21 DF | EER In-The-Wild | Licencia |
|---|---|---|---|---|---|
| Ishiki-Deepfake-0.5 (compacto) | 86,8M | 0,16 % | 2,19 % | 2,72 % | MIT |
| Ishiki-Deepfake-0.5 (completo) | 318M | 0,12 % | 1,98 % | 2,51 % | MIT |
| W2V2-AASIST (base) | 318M | 0,22 % | 6,63 % | 11,22 % | No disponible |
| XLSR-Mamba | 319M | No disponible | 1,88 % | 6,71 % | No disponible |
| VeriSpoof-Base | 2,85B | No disponible | 0,97 % | No disponible | No disponible |
| UTCN-XLSR2B | 433M | No disponible | No disponible | 0,37 % | No disponible |

## Limitaciones y advertencias

- Riesgo de alucinación no aplica (clasificador), pero sí de falsos positivos y falsos negativos; el EER en ASVspoof 5 (5,73 %) y en ASVspoof 2021 DF (1,98 %) indica margen de error en condiciones de códec y dominio difíciles.
- El rendimiento cae en dominios no vistos: ASVspoof 5 Track 1 es el benchmark con peor EER, lo que sugiere sensibilidad a condiciones acústicas y ataques no representados en el conjunto de ajuste.
- Sesgos conocidos: no se documentan análisis de sesgo por género, edad o acento en la información disponible.
- Cobertura idiomática limitada a en, zh, de, fr, es; otros idiomas no están garantizados.
- El entrenamiento usa datos de ASVspoof 2019/5 y DFADD; aunque no se usaron clips de evaluación, existe riesgo de solapamiento de hablantes o condiciones entre train y eval que no se detalla.
- Licencia MIT permite uso comercial, pero el modelo base Wav2Vec2-XLS-R-300M y la cabeza AASIST tienen sus propias licencias que conviene verificar antes de producción.
- No es un modelo generativo: no admite tool calling, agentes ni razonamiento multi-paso.
- La fecha de creación del repositorio (2026-11-18) es posterior a la de los papers citados; verificar la vigencia de los enlaces y resultados antes de citarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ishiki-labs/ishiki-deepfake-0.5
- Sitio de Ishiki Labs: https://ishikilabs.ai
- Modelo base Wav2Vec2-XLS-R-300M: https://huggingface.co/facebook/wav2vec2-xls-r-300m
- Repositorio SSL_Anti-spoofing (AASIST): https://github.com/TakHemlata/SSL_Anti-spoofing
- Paper W2V2-AASIST: https://arxiv.org/pdf/2202.12233
- Paper ASVspoof 2019: https://arxiv.org/abs/1911.01601
- Paper ASVspoof 2021: https://arxiv.org/abs/2109.00537
- Paper TIMIT-TTS: https://arxiv.org/pdf/2209.08000v1
- Paper In-The-Wild: https://www.isca-archive.org/interspeech_2022/muller22_interspeech.pdf
- Dataset ASVspoof 2019 LA: https://datashare.ed.ac.uk/items/31074a11-b6f6-4e92-a4ad-07093f8c0c45
- Dataset ASVspoof 2021: https://zenodo.org/records/4837263
- Dataset In-The-Wild: https://deepfake-total.com/in_the_wild
- Dataset DECRO: https://zenodo.org/records/7603208
- Dataset ASVspoof 5: https://huggingface.co/datasets/jungjee/asvspoof5
- Dataset DFADD: https://huggingface.co/datasets/isjwdu/DFADD
- Dataset TIMIT-TTS: https://zenodo.org/records/6560159
- Paper Nes2NetX: https://arxiv.org/pdf/2504.05657
- Paper XLSR-Mamba: https://ieeexplore.ieee.org/document/10909468
- Paper VeriSpoof: https://arxiv.org/html/2611.04634v1
- Paper XLS-R Conformer: https://www.isca-archive.org/interspeech_2025/kim25j_interspeech.pdf
- Paper ASVspoof 5: https://www.isca-archive.org/asvspoof_2024/wang24_asvspoof.pdf
- Paper DFADD: https://arxiv.org/html/2409.08731
- Speech DF Arena: https://speech-arena-2025-speech-df-arena.hf.space/
