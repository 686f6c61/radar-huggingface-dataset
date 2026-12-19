# meituan-longcat/LongCat-AudioDiT2-NAR-3.5B

## Resumen

LongCat-AudioDiT2-NAR-3.5B es un modelo de síntesis de voz (text-to-speech) de 3.500 millones de parámetros desarrollado por Meituan LongCat, publicado en diciembre de 2026 bajo licencia MIT. Se trata de la variante no autorregresiva (NAR) de la familia LongCat-AudioDiT2, un marco unificado de post-entrenamiento que combina destilación de pocos pasos con aprendizaje por refuerzo para modelos TTS de difusión, tanto autorregresivos como no autorregresivos.

El modelo parte de LongCat-AudioDiT e incorpora un marco de post-entrenamiento con Negative-aware Fine-Tuning (NFT) basado en recompensas de voz y Distribution Matching Distillation (DMD), además de DMDR, que combina ambas técnicas en un único entrenamiento. El repositorio incluye dos checkpoints completos: `nft/` (ajustado con recompensas, 16 pasos de denoising con APG) y `dmdr/` (destilado, 2 pasos de denoising para inferencia rápida).

Su relevancia actual radica en que el checkpoint destilado alcanza un RTFx de 33,62 sobre el benchmark Seed-ZH con una sola GPU NVIDIA H800, lo que supone una aceleración de 7 a 20 veces frente a la inferencia de pocos pasos y lo sitúa por delante de alternativas como F5-TTS (7,49) o ZipVoice (8,36). El modelo soporta chino (zh) e inglés (en) y se distribuye en formato compatible con la librería `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión no autorregresiva (NAR) basada en DiT, con post-entrenamiento unificado (NFT, DMD, DMDR) |
| Parametros totales | 3.500 millones (3.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chino (zh), inglés (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors (compatible con `transformers`) |

## Arquitectura y entrenamiento

LongCat-AudioDiT2-NAR-3.5B es un modelo de difusión no autorregresivo para TTS. La familia LongCat-AudioDiT2 amplía LongCat-AudioDiT con una variante de bloques autorregresivos y un marco de post-entrenamiento unificado para modelos TTS de difusión AR y NAR. El marco combina destilación de pocos pasos con aprendizaje por refuerzo: Negative-aware Fine-Tuning (NFT) utiliza recompensas de voz para mejorar la generación, Distribution Matching Distillation (DMD) destila un modelo profesor en un generador de pocos pasos, y DMDR integra DMD y NFT en un único entrenamiento.

Los experimentos del autor indican que recompensas de voz simples mejoran la robustez y la calidad del habla, mientras que la destilación de pocos pasos acelera la inferencia entre 7 y 20 veces. Añadir aprendizaje por refuerzo durante la destilación reduce la pérdida de rendimiento, y el pipeline completo de post-entrenamiento no requiere supervisión de voz emparejada. Los ablations muestran que reforzar al profesor antes de la destilación produce mayores ganancias que añadir refuerzo durante la destilación del estudiante, lo que sugiere que la calidad del profesor es el principal cuello de botella en la destilación.

El repositorio ofrece dos checkpoints: `nft/` (16 pasos de denoising con APG) y `dmdr/` (2 pasos de denoising). También se proporciona código de entrenamiento con instrucciones para ajuste LoRA (PEFT) en el repositorio de GitHub.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en chino e inglés.
- Generación de audio de alta fidelidad mediante difusión no autorregresiva.
- Dos modos de inferencia: calidad (NFT, 16 pasos con APG) y velocidad (DMDR, 2 pasos).
- Post-entrenamiento con aprendizaje por refuerzo basado en recompensas de voz (NFT).
- Destilación de pocos pasos (DMD) y combinación de ambas (DMDR).
- Compatible con la librería `transformers` y con endpoints compatibles.
- Ajuste fino mediante LoRA (PEFT) con el código de entrenamiento publicado.
- No se menciona soporte de tool calling, agentes, visión ni audio de entrada en la información disponible.

## Casos de uso

- **Atención al cliente automatizada**: el modelo puede generar respuestas de voz en chino e inglés para sistemas de IVR y asistentes telefónicos, con la variante DMDR de 2 pasos para mantener baja latencia en conversaciones en tiempo real.
- **Audiolibros y narración**: la variante NFT de 16 pasos con APG ofrece mayor calidad de habla (SIM de 0,822 en ZH y 0,808 en EN en el benchmark Seed), adecuada para contenido narrado de larga duración.
- **Generación de voz para vídeo y publicidad**: el RTFx de 33,62 del checkpoint DMDR permite sintetizar grandes volúmenes de locuciones en una sola GPU H800, reduciendo el coste por minuto de audio.
- **Accesibilidad y lectores de pantalla**: síntesis de voz en chino e inglés para aplicaciones de lectura de texto, con la variante destilada para respuesta interactiva.
- **Prototipado de asistentes de voz**: al ser compatible con `transformers` y distribuirse con licencia MIT, se puede integrar en pipelines de investigación y desarrollo sin restricciones comerciales.
- **Ajuste fino con LoRA para dominios específicos**: el código de entrenamiento PEFT publicado permite adaptar el modelo a voces o estilos concretos sin reentrenar los 3.500 millones de parámetros.
- **Evaluación comparativa de TTS**: el modelo sirve como referencia en benchmarks de CER/WER y similitud de hablante para investigaciones sobre destilación y RL en modelos de difusión.

## Benchmarks y rendimiento

Resultados en el benchmark Seed (CER/WER en % menor es mejor; SIM mayor es mejor):

| Modelo | ZH CER (%) | ZH SIM | EN WER (%) | EN SIM | ZH-Hard CER (%) | ZH-Hard SIM |
|---|---:|---:|---:|---:|---:|---:|
| AuK | 1,02 | 0,814 | **1,02** | 0,788 | 5,91 | 0,782 |
| Qwen-Audio-3.0-Gen-Preview | 1,06 | 0,819 | 1,61 | 0,805 | 8,25 | **0,808** |
| Seed-DiT | 1,18 | 0,809 | 1,73 | 0,790 | - | - |
| F5R-TTS | 1,37 | 0,754 | - | - | 8,79 | 0,718 |
| ZipVoice | 1,40 | 0,751 | 1,64 | 0,668 | - | - |
| Qwen-Audio-3.0-TTS | **0,84** | 0,792 | 1,54 | 0,762 | 7,00 | 0,768 |
| CosyVoice3.5 | 0,87 | 0,797 | 1,57 | 0,738 | 5,71 | 0,786 |
| VoxCPM2 | 0,97 | 0,795 | 1,84 | 0,753 | 8,13 | 0,753 |
| Seed-ICL | 1,12 | 0,796 | 2,25 | 0,762 | 7,59 | 0,776 |
| Qwen3-TTS | 1,22 | 0,770 | 1,23 | 0,717 | 6,76 | 0,748 |
| **LongCat-AudioDiT-NAR-3.5B-16step (pretrained)** | 1,11 | **0,822** | 1,52 | 0,807 | 6,18 | 0,801 |
| **LongCat-AudioDiT2-AR-2.5B-16step (pretrained)** | 1,36 | 0,809 | 2,34 | 0,779 | 7,04 | 0,788 |
| **LongCat-AudioDiT2-NAR-3.5B-NFT** | 1,08 | **0,822** | 1,31 | **0,808** | 5,01 | 0,798 |
| **LongCat-AudioDiT2-AR-2.5B-NFT** | 1,23 | 0,811 | 1,76 | 0,786 | 6,41 | 0,786 |
| **LongCat-AudioDiT2-AR-2.5B-2step-dmdr** | 1,13 | 0,756 | 1,58 | 0,701 | 7,02 | 0,727 |
| **LongCat-AudioDiT2-NAR-3.5B-2step-dmdr** | 1,29 | 0,793 | 1,31 | 0,735 | **4,72** | 0,761 |

Velocidad de inferencia (RTFx, mayor es mejor; medida en Seed-ZH con una NVIDIA H800 y adaptadores LoRA adjuntos en la evaluación de los modelos post-entrenados):

| Modelo | RTFx |
|---|---:|
| F5-TTS | 7,49 |
| ZipVoice | 8,36 |
| Qwen3-TTS | 0,89 |
| VoxCPM2 | 2,50 |
| LongCat-AudioDiT2-AR-2.5B-2step-dmdr | 11,46 |
| LongCat-AudioDiT2-NAR-3.5B-2step-dmdr | **33,62** |

## Requisitos de hardware

- **VRAM estimada**: no disponible en la información proporcionada. El repositorio ocupa 30,2 GB en disco, lo que da una orientación del tamaño de los pesos en precisión completa para los dos checkpoints incluidos.
- **GPU recomendadas**: la evaluación de RTFx se realizó en una NVIDIA H800; no se especifican otras GPU en la información disponible.
- **GPU de consumo**: no disponible. Con 3.500 millones de parámetros, la viabilidad en GPU de consumo dependerá de la cuantización, dato no publicado.
- **Opciones de despliegue**: compatible con `transformers` y con endpoints compatibles; el repositorio menciona una API de inferencia unificada y ejemplos con CUDA. No se detallan integraciones con vLLM, llama.cpp, Ollama o TGI.
- **Latencia y throughput**: RTFx de 33,62 para el checkpoint DMDR de 2 pasos y 16 pasos para el checkpoint NFT; no se publican latencias absolutas ni throughput en tokens o segundos de audio por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ZH CER (%) | EN WER (%) | RTFx | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| LongCat-AudioDiT2-NAR-3.5B (NFT) | 3,5B | No disponible | 1,08 | 1,31 | No disponible | MIT | Hugging Face |
| LongCat-AudioDiT2-NAR-3.5B (DMDR) | 3,5B | No disponible | 1,29 | 1,31 | **33,62** | MIT | Hugging Face |
| LongCat-AudioDiT2-AR-2.5B (NFT) | 2,5B | No disponible | 1,23 | 1,76 | No disponible | MIT (según repo de la familia) | Hugging Face |
| F5-TTS / F5R-TTS | No disponible | No disponible | 1,37 | No disponible | 7,49 | No disponible | No disponible |
| ZipVoice | No disponible | No disponible | 1,40 | 1,64 | 8,36 | No disponible | No disponible |
| Qwen3-TTS | No disponible | No disponible | 1,22 | 1,23 | 0,89 | No disponible | No disponible |
| VoxCPM2 | No disponible | No disponible | 0,97 | 1,84 | 2,50 | No disponible | No disponible |

## Limitaciones y advertencias

- **Idiomas**: solo se declaran chino e inglés; no hay soporte documentado para otros idiomas.
- **Sesgos**: no se documentan sesgos conocidos en la información disponible.
- **Alucinación**: no se proporcionan datos específicos sobre errores de pronunciación o contenido inventado más allá de las métricas CER/WER del benchmark Seed.
- **Licencia**: MIT, lo que permite uso comercial sin restricciones adicionales conocidas; conviene verificar el archivo LICENSE del repositorio.
- **Calidad frente a velocidad**: el checkpoint DMDR de 2 pasos sacrifica similitud de hablante (SIM de 0,793 en ZH frente a 0,822 del NFT) a cambio de un RTFx mucho mayor; para producción con requisitos de fidelidad alta conviene el checkpoint NFT de 16 pasos.
- **Dependencia de GPU**: los datos de rendimiento se midieron en una H800; el comportamiento en GPU de menor capacidad no está documentado.
- **Contexto**: no se especifica longitud de contexto ni longitud máxima de texto de entrada.
- **Repositorio reciente**: el modelo se publicó en diciembre de 2026 con 0 descargas en el momento de la consulta; el ecosistema de herramientas y la validación comunitaria son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/meituan-longcat/LongCat-AudioDiT2-NAR-3.5B
- Checkpoint NFT: https://huggingface.co/meituan-longcat/LongCat-AudioDiT2-NAR-3.5B/tree/main/nft
- Checkpoint DMDR: https://huggingface.co/meituan-longcat/LongCat-AudioDiT2-NAR-3.5B/tree/main/dmdr
- README en chino: https://huggingface.co/meituan-longcat/LongCat-AudioDiT2-NAR-3.5B/blob/main/README_zh.md
- Licencia: https://huggingface.co/meituan-longcat/LongCat-AudioDiT2-NAR-3.5B/blob/main/LICENSE
- Paper (arXiv): https://arxiv.org/abs/2612.16022
- GitHub: https://github.com/meituan-longcat/LongCat-AudioDiT2
- LongCat-AudioDiT (modelo base): https://github.com/meituan-longcat/LongCat-AudioDiT
- Variante AR 2.5B: https://huggingface.co/meituan-longcat/LongCat-AudioDiT2-AR-2.5B
- Twitter/X: https://x.com/Meituan_LongCat
