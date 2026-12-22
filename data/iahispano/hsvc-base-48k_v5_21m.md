# IAHispano/HSVC-Base-48k_v5_21M

## Resumen

HSVC-Base-48k_v5_21M es el modelo base de la version v5 de Harmonic-Source Spectral Voice Conversion (HSVC), una arquitectura de conversion de voz y voz cantada desarrollada por IAHispano. Se trata de un modelo generador de 21,8 millones de parametros entrenado desde cero sobre un corpus multilingue de 756 horas y 597 hablantes a 48 kHz, que combina voz hablada y cantada. Su proposito es transformar una grabacion de voz de entrada en la voz de un hablante objetivo preservando el contenido linguistico y la prosodia.

El modelo destaca por su diseno estrictamente causal, con un horizonte de sintesis de 50 ms que permite streaming causal nativo de 80 ms con 10,4 ms de latencia p50 y solo 185,7 MB de VRAM en una RTX 3060 Ti. Ademas, incorpora un codificador de referencia independiente (HSVCReferenceEncoder, 2,64 M de parametros) que habilita conversion de voz zero-shot a partir de un clip de 3 a 10 segundos, asi como transferencia de color vocal dentro de un mismo cantante. La version v5 es la release candidate oficial de la familia HSVC y se distribuye con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Harmonic-Source Spectral Voice Conversion (HSVC) con bottleneck linguistico `spin-v2` (SpIn-v2) y `CausalFreqGroupNorm` |
| Parametros totales | 21,8 M (generador base); 2,64 M adicionales en el HSVCReferenceEncoder |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo audio-to-audio; ventana de sintesis causal de 50 ms y streaming de 80 ms) |
| Tipos de cuantizacion | No disponible; se ofrecen pesos en FP32 y FP16 |
| Idiomas soportados | Multilingue (el corpus de entrenamiento incluye voz hablada y cantada; el autor no detalla la lista de idiomas) |
| Licencia | MIT |
| Formato de pesos | `.pth` (PyTorch): generador FP32 (83,24 MiB), generador FP16 (41,66 MiB), discriminador MultiDomainSANDiscriminator (19,42 MiB), reference encoder FP32 (10,10 MiB) y FP16 (5,06 MiB) |

## Arquitectura y entrenamiento

HSVC v5 es un modelo de conversion de voz audio-a-audio entrenado integramente desde cero sobre un corpus de 756 horas, 597 hablantes y frecuencia de muestreo de 48 kHz, que mezcla voz hablada y cantada en varios idiomas. La arquitectura introduce un bottleneck linguistico nativo denominado `spin-v2` (SpIn-v2), que actua como ancla de contenido entre hablantes y se desacopla mediante un ContentVec durante la fase de "uncaging" de la etapa 3. La normalizacion por grupos frecuenciales `CausalFreqGroupNorm` garantiza causalidad exacta: el autor reporta 0,00e+00 de fuga futura mas alla del horizonte de sintesis de 50 ms, lo que permite streaming causal de 80 ms.

El modelo incluye un limitador suave lineal exacto (`soft_headroom_limit`) y una puerta de silencio dura que alcanza un suelo digital de -240,0 dBFS, ademas de una prominencia de peine a 200 Hz de -1,79 dB (sin zumbido de peine). Tambien soporta invarianza a rejillas de referencia multi-SR y deteccion automatica del ancho de banda efectivo de la voz entre 16 y 48 kHz. El HSVCReferenceEncoder V5 (2,64 M de parametros, 5,06 MiB en FP16) permite conversion de voz zero-shot y transferencia de color vocal intra-cantante a partir de un clip de 3 a 10 segundos, y sirve tambien como base para el modo One-Shot TTS junto con HSTTS-Base-48k_v5_31M.

## Capacidades

- Conversion de voz (voice conversion) audio-a-audio a 48 kHz con preservacion de contenido linguistico.
- Conversion de voz cantada (singing voice conversion) con preservacion de melodia (0,995 de preservacion de melodia reportada en cambio de color vocal intra-cantante).
- Conversion zero-shot mediante el HSVCReferenceEncoder a partir de un clip de referencia de 3 a 10 segundos.
- Transferencia de color vocal dentro de un mismo cantante.
- Streaming causal nativo de 80 ms con latencia p50 de 10,4 ms.
- Deteccion automatica del ancho de banda efectivo de la voz (16-48 kHz) e invarianza a rejillas de referencia multi-SR.
- Soporte multilingue (entrenado sobre corpus multilingue; no se detalla la lista de idiomas).
- Integracion con la app Applio y con el pipeline `HSVCPipeline` de Python.
- No se mencionan capacidades de tool calling, agentes, vision ni audio-a-texto.

## Casos de uso

- Conversion de voz en tiempo real para aplicaciones de comunicacion: el modelo soporta streaming causal de 80 ms con 10,4 ms de latencia p50 y 185,7 MB de VRAM, lo que permite integrarlo en pipelines de voz en vivo sobre GPUs de consumo como la RTX 3060 Ti.
- Produccion musical y covers: la preservacion de pitch F1 de 0,944 en voz cantada y la preservacion de melodia de 0,995 permiten transformar la voz de un cantante al timbre de otro manteniendo la afinacion y la melodia original.
- Clonacion de voz zero-shot para doblaje o locucion: el HSVCReferenceEncoder permite generar una voz objetivo a partir de un clip de 3 a 10 segundos sin reentrenamiento, util para prototipado rapido de doblaje multilingue.
- Fine-tuning con voz propia: el repositorio incluye el generador FP32 y el discriminador MultiDomainSANDiscriminator (12 cabezas) para adaptar el modelo a un hablante concreto; el autor reporta 10,02 % WER en ingles y 14,99 % WER en espanol tras fine-tuning completo sobre 804 utterances de `p225`.
- Anonimizacion de voz: la conversion de voz permite sustituir el timbre de un hablante por otro preservando el contenido, util en entornos donde se requiere proteger la identidad del locutor.
- Integracion en Applio: el modelo esta disenado para funcionar dentro de la aplicacion Applio, lo que facilita su uso en flujos de trabajo de conversion de voz ya existentes en la comunidad.
- Investigacion en conversion de voz: el benchmark reproducible (IAHispano/vc-benchmark) y los checksums SHA-256 publicados facilitan la replicabilidad de resultados frente a 14 modelos SOTA externos.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor, medidos en una RTX 3060 Ti sobre el conjunto `p225` de 804 utterances y una suite externa de 14 modelos SOTA.

| Metrica | HSVC-Base-48k_v5_21M | Referencia externa |
|---|---|---|
| Velocidad generador | 133,0x RT | no disponible |
| Velocidad end-to-end | 41,2x RT | no disponible |
| Velocidad One-Shot | 73,9x RT | no disponible |
| Latencia p50 streaming 80 ms | 10,4 ms | no disponible |
| VRAM en streaming | 185,7 MB | no disponible |
| Suelo de silencio | -240,0 dBFS | -28,4 a -98,4 dBFS (14 baselines) |
| Peine a 200 Hz | -1,79 dB | 2,48 a 8,68 dB |
| Extension 8-20 kHz | -19,3 dB | no disponible |
| WER ingles (fine-tune 100e) | 10,02 % | no disponible |
| WER espanol (fine-tune 100e) | 14,99 % (ir=0.0) | 17,85 % v4.1; 21,22 % RVC v2 |
| RMS espanol | 0,973 | no disponible |
| Pitch F1 voz cantada | 0,944 | no disponible |
| One-Shot WER ingles | 7,56 % | no disponible |
| One-Shot WER espanol | 13,58 % | no disponible |
| One-Shot Pitch F1 cantada | 0,958 | no disponible |
| Preservacion de melodia intra-cantante | 0,995 | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en streaming causal: 185,7 MB (medido en RTX 3060 Ti).
- Pesos del generador: 83,24 MiB en FP32 y 41,66 MiB en FP16; el reference encoder ocupa 10,10 MiB en FP32 y 5,06 MiB en FP16.
- GPU recomendadas: el autor reporta mediciones en RTX 3060 Ti; por el tamano del modelo cabe en cualquier GPU de consumo moderna con al menos 1 GB de VRAM libre.
- Cabe en GPU de consumo: si, incluida la RTX 3060 Ti y previsiblemente cualquier GPU con soporte CUDA.
- Opciones de despliegue: pipeline `HSVCPipeline` de Python (`hsvc`), con soporte para `device="cuda"`; integracion con Applio. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo audio-a-audio).
- Latencia y throughput: 10,4 ms p50 en streaming causal de 80 ms; 133,0x RT en generador, 41,2x RT end-to-end y 73,9x RT en modo One-Shot.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / SR | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HSVC-Base-48k_v5_21M | 21,8 M (+2,64 M ref encoder) | 48 kHz, streaming 80 ms | 14,99 % WER ES, 0,944 Pitch F1 | MIT | Hugging Face, GitHub |
| RVC v2 | no disponible | no disponible | 21,22 % WER ES (segun el autor) | no disponible | comunidad |
| HSVC v4.1 | no disponible | no disponible | 17,85 % WER ES (segun el autor) | MIT (misma familia) | GitHub IAHispano |
| 14 baselines SOTA externos | no disponible | no disponible | suelo de silencio -28,4 a -98,4 dBFS | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta orientado a conversion de voz y voz cantada; no es un modelo de lenguaje ni soporta texto, tool calling ni agentes.
- La lista concreta de idiomas soportados no esta detallada en la informacion disponible; el entrenamiento es multilingue pero no se especifica cobertura por idioma.
- Los benchmarks reportados son del autor y se han medido en una unica GPU (RTX 3060 Ti) y sobre un conjunto concreto (`p225`, 804 utterances); no hay validacion independiente publicada.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, lo que indica que es un lanzamiento muy reciente sin adopcion verificada.
- La licencia MIT permite uso comercial, pero el modelo puede reproducir timbres de hablantes reales a partir de clips de referencia, lo que plantea riesgos de suplantacion de identidad y requiere consentimiento explicito de las voces utilizadas.
- El modo zero-shot depende de la calidad del clip de referencia (3-10 s); clips ruidosos o con poca cobertura fonetica pueden degradar la fidelidad.
- El horizonte causal de 50 ms y el streaming de 80 ms implican una ventana de contexto corta que puede limitar la coherencia prosodica en frases muy largas.
- No se dispone de informacion sobre sesgos demograficos, de genero o de acento en el corpus de entrenamiento.
- El repositorio ocupa 0,2 GB e incluye el discriminador y los encoders; es necesario descargar los ficheros correctos segun el caso de uso (inferencia FP16 frente a fine-tuning FP32).

## Enlaces

- Hugging Face: https://huggingface.co/IAHispano/HSVC-Base-48k_v5_21M
- Codigo y paper: https://github.com/IAHispano/HSVC
- Suite de benchmarks reproducible: https://github.com/IAHispano/vc-benchmark
- Integracion en Applio: https://github.com/IAHispano/Applio
