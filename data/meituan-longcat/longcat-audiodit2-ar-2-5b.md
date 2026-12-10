# meituan-longcat/LongCat-AudioDiT2-AR-2.5B

## Resumen

LongCat-AudioDiT2-AR-2.5B es un modelo de síntesis de voz (text-to-speech) de tipo difusión con generación autorregresiva por bloques, desarrollado por Meituan LongCat. Forma parte de la familia LongCat-AudioDiT2, que unifica el post-entrenamiento de modelos TTS de difusión autorregresivos (AR) y no autorregresivos (NAR) bajo un mismo marco. Este checkpoint concreto corresponde a la variante AR de 2.5B parámetros, complementaria al modelo NAR de 3.5B.

El modelo aborda el problema del coste computacional de los modelos TTS de difusión, que tradicionalmente requieren muchos pasos de denoising por bloque. LongCat-AudioDiT2 introduce un marco de post-entrenamiento unificado que combina destilación de pocos pasos (DMD) con aprendizaje por refuerzo basado en recompensas de voz (NFT), logrando aceleraciones de inferencia de 7 a 20 veces sin supervisión de audio emparejado. El repositorio incluye dos subcarpetas con checkpoints completos: `nft/` (16 pasos de denoising por bloque con APG) y `dmdr/` (2 pasos de denoising por bloque, más rápido).

Es relevante porque demuestra que es posible reforzar el modelo profesor antes de destilar para obtener mayores ganancias que aplicar RL durante la destilación del estudiante, y porque publica pesos compatibles con Hugging Face, código de entrenamiento y una API de inferencia unificada bajo licencia MIT. Soporta chino e inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Difusión con generación autorregresiva por bloques (block-AR DiT) |
| Parámetros totales | 2.5B |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

LongCat-AudioDiT2-AR-2.5B es un modelo de difusión basado en transformer (DiT) con un esquema de generación autorregresiva por bloques: el audio se genera bloque a bloque, y dentro de cada bloque se aplican pasos de denoising. El modelo se apoya en APG (adaptive projected guidance) durante la inferencia. La familia incluye una variante NAR de 3.5B, y ambas comparten el mismo marco de post-entrenamiento.

El entrenamiento combina tres componentes: Negative-aware Fine-Tuning (NFT), que usa recompensas de voz para mejorar la generación; Distribution Matching Distillation (DMD), que destila un profesor en un generador de pocos pasos; y DMDR, que integra DMD y NFT en una sola ejecución de entrenamiento. El pipeline completo de post-entrenamiento no requiere supervisión de audio emparejado. Los experimentos de los autores muestran que reforzar el profesor antes de destilar produce mayores ganancias que añadir RL durante la destilación del estudiante, lo que sugiere que la calidad del profesor es el cuello de botella principal. La destilación de pocos pasos acelera la inferencia entre 7 y 20 veces. El repositorio incluye código de entrenamiento con instrucciones para LoRA PEFT.

## Capacidades

- Síntesis de voz a partir de texto (text-to-speech) en chino e inglés.
- Generación autorregresiva por bloques con difusión, con dos modos de inferencia: 16 pasos por bloque (NFT) y 2 pasos por bloque (DMDR).
- Clonación de voz y modelado de hablante, según indican las métricas de similitud (SIM) del benchmark Seed.
- Robustez ante entradas difíciles, medida en el subconjunto ZH-Hard.
- Post-entrenamiento con recompensas de voz sin necesidad de audio emparejado.
- Soporte de ajuste fino mediante LoRA PEFT con el código de entrenamiento publicado.
- No se menciona soporte de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Síntesis de voz para asistentes conversacionales en chino e inglés: el modelo genera habla natural a partir de texto y puede integrarse en pipelines de atención al cliente donde se requiera respuesta hablada de baja latencia gracias a la variante DMDR de 2 pasos.
- Audiolibros y narración automatizada: la variante NFT de 16 pasos prioriza calidad y similitud de hablante (SIM de 0.811 en ZH), adecuada para contenido pregrabado donde la latencia no es crítica.
- Clonación de voz para doblaje y localización: las métricas de similitud del hablante (SIM) en el benchmark Seed indican capacidad de preservar la identidad vocal, útil para doblar contenido entre chino e inglés.
- Generación de voces para videojuegos y contenido interactivo: el modo DMDR con 2 pasos por bloque permite generar diálogo en tiempo real con un RTFx de 11.46 en H800.
- Sistemas de accesibilidad (lectura de texto a voz): el modelo puede convertir documentos y textos en audio para usuarios con discapacidad visual, con soporte bilingüe zh/en.
- Ajuste fino para dominios específicos: el código de entrenamiento con LoRA PEFT permite adaptar el modelo a voces corporativas o estilos concretos sin reentrenar desde cero.
- Investigación en TTS y destilación: el marco DMDR y los checkpoints publicados sirven como base para estudiar la interacción entre RL y destilación en modelos de difusión.

## Benchmarks y rendimiento

Resultados en el benchmark Seed (extraídos de la model card):

| Modelo | ZH CER (%) ↓ | ZH SIM ↑ | EN WER (%) ↓ | EN SIM ↑ | ZH-Hard CER (%) ↓ | ZH-Hard SIM ↑ |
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
| **Pretrained** | | | | | | |
| LongCat-AudioDiT-NAR-3.5B-16step | 1.11 | 0.822 | 1.52 | 0.807 | 6.18 | 0.801 |
| LongCat-AudioDiT2-AR-2.5B-16step | 1.36 | 0.809 | 2.34 | 0.779 | 7.04 | 0.788 |
| **Reinforcement learning (NFT)** | | | | | | |
| LongCat-AudioDiT2-NAR-3.5B-NFT | 1.08 | 0.822 | 1.31 | 0.808 | 5.01 | 0.798 |
| LongCat-AudioDiT2-AR-2.5B-NFT | 1.23 | 0.811 | 1.76 | 0.786 | 6.41 | 0.786 |
| **Reinforcement learning + distillation (DMDR)** | | | | | | |
| LongCat-AudioDiT2-AR-2.5B-2step-dmdr | 1.13 | 0.756 | 1.58 | 0.701 | 7.02 | 0.727 |
| LongCat-AudioDiT2-NAR-3.5B-2step-dmdr | 1.29 | 0.793 | 1.31 | 0.735 | 4.72 | 0.761 |

Velocidad de inferencia (RTFx en Seed-ZH, una NVIDIA H800):

| Modelo | RTFx ↑ |
|---|---:|
| F5-TTS | 7.49 |
| ZipVoice | 8.36 |
| Qwen3-TTS | 0.89 |
| VoxCPM2 | 2.50 |
| LongCat-AudioDiT2-AR-2.5B-2step-dmdr | 11.46 |
| LongCat-AudioDiT2-NAR-3.5B-2step-dmdr | 33.62 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repo ocupa 21.9 GB e incluye dos checkpoints completos (nft y dmdr) de 2.5B parámetros; en precisión completa, cada checkpoint ronda los 5 GB en safetensors, pero no se publican requisitos oficiales de VRAM.
- GPU recomendadas: los benchmarks se midieron en una NVIDIA H800. No se especifican otras GPU.
- GPU de consumo: no se confirma compatibilidad con GPU de consumo; el tamaño de 2.5B sugiere que podría caber en tarjetas con 8-16 GB según cuantización, pero no hay datos oficiales.
- Opciones de despliegue: transformers (librería indicada en el repo), con API de inferencia unificada y selección de subcarpeta (`--subfolder nft` o `--subfolder dmdr`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTFx de 11.46 para la variante AR-2.5B-2step-dmdr en H800 sobre Seed-ZH. No se publica latencia absoluta ni throughput en otras GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ZH CER (%) | EN WER (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LongCat-AudioDiT2-AR-2.5B (NFT) | 2.5B | no disponible | 1.23 | 1.76 | MIT | Hugging Face |
| LongCat-AudioDiT2-NAR-3.5B (NFT) | 3.5B | no disponible | 1.08 | 1.31 | MIT | Hugging Face |
| Qwen3-TTS | no disponible | no disponible | 1.22 | 1.23 | no disponible | no disponible |
| CosyVoice3.5 | no disponible | no disponible | 0.87 | 1.57 | no disponible | no disponible |
| VoxCPM2 | no disponible | no disponible | 0.97 | 1.84 | no disponible | no disponible |
| F5R-TTS | no disponible | no disponible | 1.37 | no disponible | no disponible | no disponible |

La variante NAR-3.5B de la misma familia obtiene mejores métricas de precisión y un RTFx de 33.62 frente a 11.46 de la AR-2.5B, a costa de un mayor número de parámetros.

## Limitaciones y advertencias

- Solo soporta chino e inglés; no se declaran otros idiomas.
- El rendimiento en el subconjunto ZH-Hard es peor que en el conjunto general (CER de 6.41 frente a 1.23 en la variante NFT), lo que indica degradación ante entradas difíciles.
- La variante DMDR de 2 pasos sacrifica calidad: SIM en ZH baja de 0.811 a 0.756 y el WER en inglés empeora de 1.76 a 1.58 en el caso AR (aunque mejora ligeramente en WER, la similitud cae de forma notable).
- No se publican datos sobre sesgos, riesgo de alucinación en el sentido de contenido inventado, ni limitaciones de contexto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.
- No se especifican requisitos de hardware oficiales ni compatibilidad con GPU de consumo.
- Aunque la licencia es MIT, conviene verificar las condiciones de uso de las voces y datos de entrenamiento para aplicaciones comerciales de clonación de voz.
- No se menciona soporte de tool calling, agentes ni otras capacidades más allá de TTS.

## Enlaces

- Hugging Face: https://huggingface.co/meituan-longcat/LongCat-AudioDiT2-AR-2.5B
- Repositorio GitHub: https://github.com/meituan-longcat/LongCat-AudioDiT2
- Modelo NAR 3.5B: https://huggingface.co/meituan-longcat/LongCat-AudioDiT2-NAR-3.5B
- README en chino: https://huggingface.co/meituan-longcat/LongCat-AudioDiT2-AR-2.5B/blob/main/README_zh.md
- Licencia: https://huggingface.co/meituan-longcat/LongCat-AudioDiT2-AR-2.5B/blob/main/LICENSE
- Twitter/X: https://x.com/Meituan_LongCat
- Paper: no disponible (la model card indica que se añadirá el enlace del paper v2 cuando esté disponible)
