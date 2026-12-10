# meituan-longcat/LongCat-AudioDiT2-NAR-3.5B

## Resumen

LongCat-AudioDiT2 es un modelo de síntesis de voz (text-to-speech) desarrollado por Meituan LongCat, la división de IA del gigante chino de servicios Meituan. Esta ficha cubre la variante no autorregresiva (NAR) de 3.500 millones de parámetros, que se distribuye junto a una variante autorregresiva (AR) de 2.500 millones. El modelo parte de LongCat-AudioDiT e introduce un marco unificado de post-entrenamiento que combina destilación de pocos pasos con aprendizaje por refuerzo, aplicable tanto a generadores autorregresivos como no autorregresivos de difusión.

El problema que resuelve es doble: por un lado, la calidad y robustez de la síntesis de voz en chino e inglés, incluyendo casos difíciles; por otro, el coste computacional de los modelos de difusión TTS, que tradicionalmente requieren decenas de pasos de denoising. La propuesta del autor es un pipeline de post-entrenamiento (Negative-aware Fine-Tuning, Distribution Matching Distillation y su combinación DMDR) que acelera la inferencia entre 7 y 20 veces sin supervisión de voz pareada.

Es relevante ahora porque publica pesos compatibles con Hugging Face y una API de inferencia unificada bajo licencia MIT, con dos checkpoints por subcarpeta según el esquema de inferencia: uno ajustado con recompensas (16 pasos con APG) y otro destilado (2 pasos). El repositorio ocupa 30,2 GB y la arquitectura es un transformer de difusión, no un LLM de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (DiT) no autorregresivo para TTS |
| Parametros totales | 3.500 millones (3.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors (compatible con transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer de difusión (DiT) no autorregresivo de 3.500 millones de parámetros que genera audio mediante un proceso de denoising. Se publican dos checkpoints completos en subcarpetas: `nft/`, el modelo ajustado con recompensas que usa 16 pasos de denoising con APG, y `dmdr/`, el modelo destilado que usa 2 pasos para inferencia rápida. El repositorio incluye además código de entrenamiento con instrucciones para ajuste PEFT LoRA.

El entrenamiento de post-entrenamiento combina tres técnicas. Negative-aware Fine-Tuning (NFT) utiliza recompensas de voz para mejorar la generación. Distribution Matching Distillation (DMD) destila un modelo profesor en un generador de pocos pasos. DMDR integra DMD y NFT en una sola ejecución de entrenamiento. Según los experimentos del autor, las recompensas de voz simples mejoran la robustez y la calidad, la destilación de pocos pasos acelera la inferencia entre 7 y 20 veces, y añadir aprendizaje por refuerzo durante la destilación reduce la pérdida de rendimiento. El pipeline completo de post-entrenamiento no requiere supervisión de voz pareada. Los ablations indican que reforzar al profesor antes de destilar produce ganancias mayores que añadir refuerzo durante la destilación del estudiante, lo que sugiere que la calidad del profesor es el principal cuello de botella.

## Capacidades

- Síntesis de voz a partir de texto en chino e inglés.
- Generación de audio mediante difusión con dos esquemas de inferencia: 16 pasos (calidad) y 2 pasos (velocidad).
- Ajuste fino con recompensas de voz (NFT) para mejorar robustez y calidad.
- Destilación de pocos pasos (DMD, DMDR) para reducir el coste de inferencia.
- Soporte de ajuste PEFT LoRA mediante el código de entrenamiento publicado.
- API de inferencia unificada compatible con Hugging Face y la librería transformers.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada; es un modelo exclusivamente text-to-speech.

## Casos de uso

- Narración y audiolibros: el modelo sintetiza texto largo en chino o inglés con calidad cercana a la referencia (SIM de 0,822 en chino), adecuado para generar capítulos completos de forma por lotes.
- Asistentes de voz en producción: con el checkpoint destilado de 2 pasos alcanza 33,62 RTFx en una H800, lo que permite servir respuestas de voz en tiempo real con baja latencia.
- Localización de contenidos: al cubrir chino e inglés, sirve para doblar o generar versiones de audio de materiales existentes en ambos idiomas.
- Accesibilidad: conversión de texto a voz para lectores de pantalla y aplicaciones de accesibilidad, con el checkpoint de 16 pasos cuando prima la calidad.
- Generación de voz para entornos con recursos limitados: el esquema de 2 pasos reduce el coste de denoising y facilita el despliegue en infraestructura modesta frente a modelos de difusión tradicionales.
- Personalización de voces: el código de entrenamiento con PEFT LoRA permite adaptar el modelo a un timbre o estilo concreto sin reentrenar los 3.500 millones de parámetros.
- Evaluación e investigación en TTS: los dos checkpoints y el pipeline DMDR permiten reproducir los ablations del autor sobre destilación y refuerzo.

## Benchmarks y rendimiento

Resultados en el Seed Benchmark (CER y WER en %, SIM como similitud de hablante):

| Modelo | ZH CER ↓ | ZH SIM ↑ | EN WER ↓ | EN SIM ↑ | ZH-Hard CER ↓ | ZH-Hard SIM ↑ |
|---|---:|---:|---:|---:|---:|---:|
| AuK | 1,02 | 0,814 | 1,02 | 0,788 | 5,91 | 0,782 |
| Qwen-Audio-3.0-Gen-Preview | 1,06 | 0,819 | 1,61 | 0,805 | 8,25 | 0,808 |
| Qwen-Audio-3.0-TTS | 0,84 | 0,792 | 1,54 | 0,762 | 7,00 | 0,768 |
| CosyVoice3.5 | 0,87 | 0,797 | 1,57 | 0,738 | 5,71 | 0,786 |
| LongCat-AudioDiT-NAR-3.5B-16step | 1,11 | 0,822 | 1,52 | 0,807 | 6,18 | 0,801 |
| LongCat-AudioDiT2-NAR-3.5B-NFT | 1,08 | 0,822 | 1,31 | 0,808 | 5,01 | 0,798 |
| LongCat-AudioDiT2-NAR-3.5B-2step-dmdr | 1,29 | 0,793 | 1,31 | 0,735 | 4,72 | 0,761 |

Velocidad de inferencia (RTFx en Seed-ZH, una NVIDIA H800):

| Modelo | RTFx ↑ |
|---|---:|
| F5-TTS | 7,49 |
| ZipVoice | 8,36 |
| Qwen3-TTS | 0,89 |
| VoxCPM2 | 2,50 |
| LongCat-AudioDiT2-AR-2.5B-2step-dmdr | 11,46 |
| LongCat-AudioDiT2-NAR-3.5B-2step-dmdr | 33,62 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 3.500 millones de parámetros en safetensors, el checkpoint completo en precisión de 16 bits ronda los 7 GB de pesos, a los que hay que sumar el codificador de texto y el decodificador de audio.
- GPU recomendadas: el autor mide RTFx en una NVIDIA H800; para inferencia de producción se recomienda H100, H800 o A100.
- GPU de consumo: no se documenta compatibilidad con GPU de consumo; el tamaño de pesos sugiere que una RTX 4090 (24 GB) podría alojar el modelo, pero no hay confirmación del autor.
- Despliegue: compatible con transformers y con la API de inferencia unificada del repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 33,62 RTFx con el checkpoint destilado de 2 pasos en una H800, es decir, más de 33 veces tiempo real; el checkpoint de 16 pasos es más lento y no se publica su RTFx en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | ZH CER ↓ | EN WER ↓ | RTFx ↑ | Licencia |
|---|---|---:|---:|---:|---:|---|
| LongCat-AudioDiT2-NAR-3.5B (2step-dmdr) | 3,5B | zh, en | 1,29 | 1,31 | 33,62 | MIT |
| Qwen3-TTS | No disponible | No disponible | 1,22 | 1,23 | 0,89 | No disponible |
| CosyVoice3.5 | No disponible | No disponible | 0,87 | 1,57 | No disponible | No disponible |
| F5-TTS (F5R-TTS) | No disponible | No disponible | 1,37 | No disponible | 7,49 | No disponible |
| ZipVoice | No disponible | No disponible | 1,40 | 1,64 | 8,36 | No disponible |

## Limitaciones y advertencias

- Solo cubre chino e inglés; no hay soporte documentado de otros idiomas.
- Es un modelo exclusivamente text-to-speech: no procesa audio de entrada ni realiza otras tareas.
- El checkpoint destilado de 2 pasos pierde calidad frente al de 16 pasos: el SIM en inglés baja de 0,808 a 0,735 y el CER en chino sube de 1,08 a 1,29.
- Los resultados de benchmarks proceden del propio autor y de su Seed Benchmark; no hay validación independiente en la información disponible.
- No se documentan sesgos, tasas de alucinación ni comportamiento ante texto fuera de dominio; conviene evaluar en el dominio de producción.
- La licencia MIT permite uso comercial, pero el modelo puede generar voces sintéticas; es responsabilidad del integrador cumplir la normativa de consentimiento y deepfakes.
- El repositorio ocupa 30,2 GB porque incluye dos checkpoints completos; hay que seleccionar la subcarpeta correcta (`nft` o `dmdr`) en la inferencia.
- No se publican requisitos de VRAM ni compatibilidad con herramientas de cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/meituan-longcat/LongCat-AudioDiT2-NAR-3.5B
- Variante autorregresiva AR 2.5B: https://huggingface.co/meituan-longcat/LongCat-AudioDiT2-AR-2.5B
- Repositorio GitHub con código de entrenamiento: https://github.com/meituan-longcat/LongCat-AudioDiT2
- Proyecto original LongCat-AudioDiT: https://github.com/meituan-longcat/LongCat-AudioDiT
- README en chino: https://huggingface.co/meituan-longcat/LongCat-AudioDiT2-NAR-3.5B/blob/main/README_zh.md
- Licencia: https://huggingface.co/meituan-longcat/LongCat-AudioDiT2-NAR-3.5B/blob/main/LICENSE
- Twitter/X del autor: https://x.com/Meituan_LongCat
