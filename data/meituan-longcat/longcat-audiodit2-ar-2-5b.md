# meituan-longcat/LongCat-AudioDiT2-AR-2.5B

## Resumen

LongCat-AudioDiT2-AR-2.5B es un modelo de síntesis de voz (text-to-speech) de tipo diffusion transformer con generación autorregresiva por bloques, desarrollado por Meituan LongCat. Forma parte de la familia LongCat-AudioDiT2, que unifica el post-entrenamiento de modelos TTS autorregresivos (AR) y no autorregresivos (NAR) mediante una combinación de destilación de pocos pasos y aprendizaje por refuerzo. El modelo resuelve el problema de generar habla de alta fidelidad con una latencia reducida, ofreciendo dos checkpoints con distintos compromisos entre calidad y velocidad.

Con 2.5B parámetros, el modelo está orientado a la síntesis de voz en chino e inglés y se distribuye bajo licencia MIT, lo que facilita su uso comercial. Su relevancia radica en el marco de post-entrenamiento propuesto: Negative-aware Fine-Tuning (NFT) con recompensas de habla y Distribution Matching Distillation (DMD), que permiten acelerar la inferencia entre 7 y 20 veces sin supervisión de habla emparejada. El checkpoint `nft/` emplea 16 pasos de denoising por bloque con APG, mientras que `dmdr/` reduce a 2 pasos por bloque para inferencia rápida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer con generación autorregresiva por bloques (block-AR) |
| Parametros totales | 2.5B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (compatible con transformers) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de diffusion transformer con generación autorregresiva por bloques: el audio se genera bloque a bloque, y dentro de cada bloque se aplica un proceso de denoising difusivo. El repositorio incluye dos checkpoints completos con distintos esquemas de inferencia: `nft/`, ajustado con recompensas de habla mediante Negative-aware Fine-Tuning y que usa 16 pasos de denoising por bloque con APG, y `dmdr/`, destilado mediante Distribution Matching Distillation combinada con NFT en un único entrenamiento, que reduce a 2 pasos de denoising por bloque.

El marco de post-entrenamiento unificado combina destilación de pocos pasos con aprendizaje por refuerzo. Según los experimentos reportados, las recompensas simples de habla mejoran la robustez y la calidad, la destilación acelera la inferencia entre 7 y 20 veces, y añadir RL durante la destilación reduce la pérdida de rendimiento. Los ablations indican que reforzar al teacher antes de destilar produce mayores ganancias que añadir RL durante la destilación del student. El pipeline completo de post-entrenamiento no requiere supervisión de habla emparejada. Se proporciona código de entrenamiento con instrucciones para PEFT LoRA en el repositorio de GitHub.

## Capacidades

- Síntesis de voz (text-to-speech) en chino e inglés.
- Generación de audio mediante difusión con control del número de pasos de denoising (16 pasos en `nft/`, 2 pasos en `dmdr/`).
- Inferencia acelerada mediante destilación (DMDR), con RTFx de 11.46 en el checkpoint de 2 pasos.
- Ajuste fino con PEFT LoRA para adaptación a dominios o voces específicas.
- API de inferencia unificada compatible con Hugging Face y la librería transformers.
- No se dispone de información sobre soporte de tool calling, agentes, visión, audio de entrada o modo de razonamiento.

## Casos de uso

- Atención al cliente automatizada: el modelo puede generar respuestas de voz naturales en chino e inglés para sistemas de IVR y asistentes telefónicos, con la variante `dmdr/` de 2 pasos para mantener baja latencia en conversaciones en tiempo real.
- Audiolibros y narración de contenidos: la variante `nft/` con 16 pasos de denoising prioriza la calidad de la señal de voz, adecuada para narración de larga duración donde la fidelidad importa más que la velocidad.
- Generación de voz para vídeos y publicidad: síntesis de locuciones en chino e inglés integrada en pipelines de producción de contenido, con la posibilidad de ajustar la voz mediante LoRA.
- Sistemas de accesibilidad: conversión de texto a voz para lectores de pantalla y aplicaciones de asistencia a personas con discapacidad visual, aprovechando el soporte multilingüe zh/en.
- Prototipado de asistentes de voz: la licencia MIT y la compatibilidad con transformers permiten integrar el modelo en prototipos y productos comerciales sin restricciones de licencia.
- Investigación en TTS difusivo: el código de entrenamiento y el marco de post-entrenamiento (NFT, DMD, DMDR) sirven como base para experimentos de destilación y RL aplicados a síntesis de voz.

## Benchmarks y rendimiento

Resultados en el benchmark Seed (métricas CER/WER más bajas son mejores; SIM más alto es mejor):

| Modelo | ZH CER (%) | ZH SIM | EN WER (%) | EN SIM | ZH-Hard CER (%) | ZH-Hard SIM |
|---|---:|---:|---:|---:|---:|---:|
| AuK | 1.02 | 0.814 | 1.02 | 0.788 | 5.91 | 0.782 |
| Qwen-Audio-3.0-Gen-Preview | 1.06 | 0.819 | 1.61 | 0.805 | 8.25 | 0.808 |
| Seed-DiT | 1.18 | 0.809 | 1.73 | 0.790 | - | - |
| F5R-TTS | 1.37 | 0.754 | - | - | 8.79 | 0.718 |
| ZipVoice | 1.40 | 0.751 | 1.64 | 0.668 | - | - |
| Qwen-Audio-3.0-TTS | 0.84 | 0.792 | 1.54 | 0.762 | 7.00 | 0.768 |
| CosyVoice3.5 | 0.87 | 0.797 | 1.57 | 0.738 | 5.71 | 0.786 |
| VoxCPM2 | 0.97 | 0.795 | 1.84 | 0.753 | 8.13 | 0.753 |
| Seed-ICL | 1.12 | 0.796 | 2.25 | 0.762 | 7.59 | 0.776 |
| Qwen3-TTS | 1.22 | 0.770 | 1.23 | 0.717 | 6.76 | 0.748 |
| LongCat-AudioDiT-NAR-3.5B-16step | 1.11 | 0.822 | 1.52 | 0.807 | 6.18 | 0.801 |
| LongCat-AudioDiT2-AR-2.5B-16step | 1.36 | 0.809 | 2.34 | 0.779 | 7.04 | 0.788 |
| LongCat-AudioDiT2-NAR-3.5B-NFT | 1.08 | 0.822 | 1.31 | 0.808 | 5.01 | 0.798 |
| LongCat-AudioDiT2-AR-2.5B-NFT | 1.23 | 0.811 | 1.76 | 0.786 | 6.41 | 0.786 |
| LongCat-AudioDiT2-AR-2.5B-2step-dmdr | 1.13 | 0.756 | 1.58 | 0.701 | 7.02 | 0.727 |
| LongCat-AudioDiT2-NAR-3.5B-2step-dmdr | 1.29 | 0.793 | 1.31 | 0.735 | 4.72 | 0.761 |

Velocidad de inferencia (RTFx medido en Seed-ZH con una NVIDIA H800):

| Modelo | RTFx |
|---|---:|
| F5-TTS | 7.49 |
| ZipVoice | 8.36 |
| Qwen3-TTS | 0.89 |
| VoxCPM2 | 2.50 |
| LongCat-AudioDiT2-AR-2.5B-2step-dmdr | 11.46 |
| LongCat-AudioDiT2-NAR-3.5B-2step-dmdr | 33.62 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2.5B parámetros en precisión completa se estiman aproximadamente 5-6 GB de pesos, más memoria para activaciones y buffers de difusión.
- GPU recomendadas: los benchmarks se midieron en una NVIDIA H800; no se especifican requisitos mínimos en la model card.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; el tamaño de 2.5B sugiere que podría caber en GPUs de consumo de gama alta con cuantización, pero no hay datos oficiales.
- Opciones de despliegue: compatible con la librería transformers y con la API de inferencia unificada proporcionada por el repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTFx de 11.46 para el checkpoint `dmdr/` de 2 pasos en una H800 (Seed-ZH).
- Tamaño del repositorio: 21.9 GB (incluye ambos checkpoints completos).

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | ZH CER (%) | EN WER (%) | RTFx | Licencia |
|---|---|---|---|---|---|---|
| LongCat-AudioDiT2-AR-2.5B (NFT) | 2.5B | zh, en | 1.23 | 1.76 | no disponible | MIT |
| LongCat-AudioDiT2-AR-2.5B (2step-dmdr) | 2.5B | zh, en | 1.13 | 1.58 | 11.46 | MIT |
| LongCat-AudioDiT2-NAR-3.5B (2step-dmdr) | 3.5B | zh, en | 1.29 | 1.31 | 33.62 | MIT |
| Qwen3-TTS | no disponible | no disponible | 1.22 | 1.23 | 0.89 | no disponible |
| CosyVoice3.5 | no disponible | no disponible | 0.87 | 1.57 | no disponible | no disponible |
| VoxCPM2 | no disponible | no disponible | 0.97 | 1.84 | 2.50 | no disponible |

## Limitaciones y advertencias

- Solo soporta chino e inglés; no se indica cobertura de otros idiomas.
- No se dispone de información sobre sesgos conocidos ni sobre tasas de alucinación en la información proporcionada.
- Los benchmarks de calidad muestran que la variante `dmdr/` de 2 pasos sacrifica similitud de voz (SIM de 0.756 en ZH frente a 0.811 en `nft/`) a cambio de velocidad.
- El checkpoint `nft/` requiere 16 pasos de denoising por bloque, lo que implica mayor latencia que la variante destilada.
- El tamaño del repositorio (21.9 GB) incluye dos checkpoints completos; es necesario seleccionar el subfolder adecuado (`nft` o `dmdr`) en la inferencia.
- La licencia MIT permite uso comercial sin restricciones, pero no se especifican condiciones adicionales sobre el uso de las voces generadas.
- Requiere Python 3.10 o superior y, según los ejemplos de la model card, CUDA para la inferencia.
- No se dispone de información sobre límites de longitud de audio generado ni sobre el comportamiento en textos muy largos.

## Enlaces

- Hugging Face: https://huggingface.co/meituan-longcat/LongCat-AudioDiT2-AR-2.5B
- Repositorio GitHub: https://github.com/meituan-longcat/LongCat-AudioDiT2
- Paper (arXiv): https://arxiv.org/abs/2612.16022
- Modelo NAR 3.5B: https://huggingface.co/meituan-longcat/LongCat-AudioDiT2-NAR-3.5B
- Proyecto LongCat-AudioDiT: https://github.com/meituan-longcat/LongCat-AudioDiT
- README en chino: https://huggingface.co/meituan-longcat/LongCat-AudioDiT2-AR-2.5B/blob/main/README_zh.md
- Licencia: https://huggingface.co/meituan-longcat/LongCat-AudioDiT2-AR-2.5B/blob/main/LICENSE
- Twitter/X: https://x.com/Meituan_LongCat
