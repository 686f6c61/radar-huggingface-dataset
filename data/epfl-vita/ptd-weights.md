# epfl-vita/PTD-weights

## Resumen

PTD-weights es una colección de checkpoints de adaptadores LoRA publicada por el EPFL VITA Lab que implementa *Parametric Trajectory Distillation* (PTD) para generación de vídeo en pocos pasos. El paquete incluye estudiantes de 4 y 6 pasos del modelo MiniMax-H3 (generación de vídeo con audio) y estudiantes de 4 pasos de los modelos Wan2.1 T2V de 1.3B y 14B parámetros (solo vídeo). No es un modelo base, sino un conjunto de adaptadores que se aplican sobre los pesos originales para reducir drásticamente el número de pasos de muestreo necesarios.

La contribución técnica central es la introducción de transiciones de salto con re-ruido (recetas `_sde`): el estado que se propaga entre pasos de muestreo es el endpoint limpio del paso, re-ruidificado con ruido nuevo al siguiente nivel, en lugar del endpoint Euler clásico. Según la model card, esta receta mejora la calidad dinámica en +0,10 (intervalo de confianza por encima de cero) respecto a la receta del paper en el estudiante de 4 pasos a igual longitud de entrenamiento, sin empeorar ninguna otra categoría.

El repositorio ocupa 127,3 GB e incluye seis checkpoints con tamaños que van de 2,8 GB (Wan2.1 1.3B) a 39,3 GB (Wan2.1 14B). Los pesos se distribuyen como `torch.distributed.checkpoint` con adaptadores LoRA por salto y cabezas exclusivas de entrenamiento (ignoradas en inferencia). La relevancia actual reside en que permite desplegar generación de vídeo de alta calidad en 4-6 pasos en lugar de las decenas habituales, con evaluación pareada publicada mediante jueces GPT-6 Astra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre modelos de difusión transformer para vídeo (MiniMax-H3 y Wan2.1 T2V) |
| Parametros totales | No disponible (depende del modelo base; los adaptadores son LoRA por salto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos distribuidos como state dict sin cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | minimax-h3-community-license-agreement (otros) |
| Formato de pesos | `torch.distributed.checkpoint` (state dict con LoRA por salto y cabezas de entrenamiento) |

## Arquitectura y entrenamiento

Los checkpoints son adaptadores LoRA por salto sobre tres modelos base: MiniMax-H3 (vídeo con audio) y Wan2.1 T2V en variantes de 1.3B y 14B (480 × 832, 81 frames, sin audio). La receta PTD destila la trayectoria de muestreo del profesor en un estudiante de pocos pasos, y la innovación de estas versiones `_sde` consiste en re-ruidificar el endpoint limpio de cada paso con ruido nuevo para el siguiente nivel de ruido, tanto en entrenamiento como en muestreo (el último paso no se modifica). Cada checkpoint debe muestrearse con la receta con la que fue entrenado.

Los seis checkpoints y sus ajustes de entrenamiento son: `ptd_h3_4step_sde` (100 pasos de optimizador, batch 512, 11,5 GB), `ptd_h3_6step_sde` (100 pasos, batch 512, 17,2 GB), `ptd_h3_4step_sde_fastgen` (100 pasos, batch 512, FastGen, 11,2 GB), `ptd_h3_6step_sde_fastgen` (150 pasos, batch 512, FastGen, 16,8 GB), `ptd_wan21_1p3b_4step_sde` (96 pasos, batch 256, rank 128, FastGen, 2,8 GB) y `ptd_wan21_14b_4step_sde` (96 pasos, batch 256, rank 512, FastGen, 39,3 GB). Los cuatro marcados FastGen se entrenaron con el método PTD de NVlabs FastGen y se exportaron desde sus checkpoints al formato de solo adaptadores de este repositorio. Los checkpoints previos del paper (`ptd_h3_4step` y `ptd_h3_6step` con transiciones Euler) se retiraron del repositorio en la revisión `8a70e31c82`.

## Capacidades

- Generación de vídeo a partir de texto en 4 o 6 pasos de muestreo, según el checkpoint.
- Generación conjunta de vídeo y audio con los estudiantes de MiniMax-H3.
- Generación de vídeo sin audio con los estudiantes de Wan2.1 (480 × 832, 81 frames).
- Destilación de trayectoria con transiciones de salto re-ruidificadas para calidad dinámica mejorada.
- Compatibilidad con el código de inferencia PTD standalone y con ComfyUI (esta última vía solo para MiniMax-H3).
- Adaptadores LoRA por salto que se combinan con los pesos del modelo base; las cabezas de entrenamiento se ignoran en inferencia.
- No se documentan capacidades de tool calling, agentes, razonamiento multilingüe ni otras tareas de texto.

## Casos de uso

- Generación rápida de clips de vídeo con audio: usar `ptd_h3_4step_sde` sobre MiniMax-H3 para producir vídeo con audio en 4 pasos, adecuado para prototipado de anuncios o storyboards donde la latencia importa.
- Iteración de guiones visuales: el estudiante de 6 pasos de MiniMax-H3 ofrece un equilibrio calidad-coste para generar variantes de una misma escena con varias semillas (la evaluación usa 100 prompts × 3 semillas).
- Vídeo sin audio en pipelines ligeros: `ptd_wan21_1p3b_4step_sde` (2,8 GB) permite generar clips de 81 frames a 480 × 832 en entornos con recursos limitados.
- Producción de vídeo de mayor fidelidad: `ptd_wan21_14b_4step_sde` (39,3 GB) aplica la receta PTD al Wan2.1 14B para clips sin audio con calidad dinámica y estática a la par del estudiante fine-tuned del paper.
- Integración en ComfyUI: los checkpoints de MiniMax-H3 pueden cargarse desde la rama `release/comfyui-inference` para flujos de trabajo visuales de creadores.
- Investigación en destilación de difusión: los adaptadores y `ptd_info.json` con grids de saltos y procedencia permiten reproducir y comparar recetas de destilación de pocos pasos.
- Evaluación comparativa de jueces automáticos: el paquete incluye resultados pareados con GPT-6 Astra que sirven de referencia para validar configuraciones propias.

## Benchmarks y rendimiento

Evaluación con juicios pareados de GPT-6 Astra en cuatro categorías (calidad dinámica, calidad estática, naturalidad, diversidad), con intervalos de confianza bootstrap del 95 % de la diferencia pareada.

| Estudiante | Referencia | Dinámica | Estática | Naturalidad | Diversidad |
|---|---|---|---|---|---|
| `ptd_h3_4step_sde_fastgen` | `ptd_h3_4step_sde` | +0,03 [−0,06, +0,12] | +0,07 [−0,03, +0,15] | +0,02 [−0,01, +0,06] | +0,07 [−0,04, +0,17] |
| `ptd_h3_6step_sde_fastgen` | paso 150 de `ptd_h3_6step_sde` | +0,03 [−0,07, +0,14] | +0,04 [−0,04, +0,13] | +0,01 [−0,02, +0,06] | +0,01 [−0,10, +0,13] |
| `ptd_wan21_14b_4step_sde` | estudiante Wan2.1 14B del paper (full fine-tuning, 64 pasos) | +0,02 [−0,13, +0,17] | −0,04 [−0,17, +0,10] | +0,32 [+0,13, +0,50] | −0,61 [−0,80, −0,43] |
| `ptd_wan21_1p3b_4step_sde` | estudiante Wan2.1 1.3B fine-tuned del paper (64 pasos) | −0,03 [−0,14, +0,09] | −0,18 [−0,30, −0,07] | +0,06 [−0,12, +0,24] | +0,03 [−0,12, +0,18] |

Resultados adicionales de la model card: en el estudiante de 4 pasos, a igual longitud de entrenamiento (50 pasos), la receta re-ruidificada obtiene +0,10 en calidad dinámica sobre la receta del paper con intervalo por encima de cero y sin empeorar otras categorías; el checkpoint del paso 100 iguala al del paper (149 pasos) en las cuatro categorías con dos tercios del cómputo. En el de 6 pasos, a 50, 100 y 150 pasos la receta re-ruidificada empata con la del paper en dinámica, estática y naturalidad. Los dos estudiantes de MiniMax-H3 igualan a sus referencias en todas las categorías; el de Wan2.1 14B es más natural y menos diverso que el fine-tuned del paper; el de 1.3B iguala en dinámica, naturalidad y diversidad y queda por debajo en estática.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Los tamaños de checkpoint (2,8 GB a 39,3 GB) son solo los adaptadores; el modelo base debe cargarse además.
- GPU recomendadas: no disponible. Por tamaño, Wan2.1 1.3B es el candidato más ligero; Wan2.1 14B y MiniMax-H3 requerirán GPUs de centro de datos (A100, H100) o configuraciones multi-GPU, aunque no se confirma en la información.
- ¿Cabe en GPU de consumo? No confirmado. El checkpoint de 2,8 GB sugiere que el estudiante de Wan2.1 1.3B podría caber en GPUs de consumo, pero falta el peso del modelo base y los requisitos de memoria de inferencia.
- Opciones de despliegue: inferencia PTD standalone (pasar el directorio como `--ckpt` y la receta como `--recipe`) y ComfyUI (solo MiniMax-H3, rama `release/comfyui-inference`). Las recetas `_sde` de MiniMax-H3 están en PTD inference desde la versión 0.2.0 y las de Wan2.1 desde la 0.3.0.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Pasos de muestreo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PTD-weights (estudiantes MiniMax-H3) | Adaptadores LoRA sobre MiniMax-H3 | 4 o 6 | No disponible | minimax-h3-community-license-agreement | Hugging Face (epfl-vita/PTD-weights) |
| PTD-weights (estudiantes Wan2.1) | Adaptadores LoRA sobre Wan2.1 T2V 1.3B/14B | 4 | No disponible | minimax-h3-community-license-agreement | Hugging Face (epfl-vita/PTD-weights) |
| Estudiantes del paper PTD (MiniMax-H3) | Adaptadores (recetas Euler) | 4 o 6 | No disponible | No disponible | Retirados del repositorio en la revisión `8a70e31c82` |
| Estudiantes fully fine-tuned del paper (Wan2.1) | Fine-tuning completo sobre Wan2.1 | 64 | No disponible | No disponible | Solo referencia en la evaluación |

No se dispone de datos de benchmarks absolutos (MMLU, HumanEval, GSM8K u otros) porque el modelo no es de texto; la comparación se limita a los juicios pareados de GPT-6 Astra incluidos en la model card.

## Limitaciones y advertencias

- Los checkpoints son adaptadores, no modelos autónomos: requieren cargar el modelo base correspondiente (MiniMax-H3 o Wan2.1 T2V) con su propio coste de memoria y licencia.
- Cada checkpoint debe muestrearse con la receta exacta con la que se entrenó; usar una receta distinta produce resultados incorrectos.
- El código de inferencia antiguo con transiciones Euler carga los checkpoints de MiniMax-H3, pero sus salidas no son las esperadas según la model card.
- El estudiante Wan2.1 14B es menos diverso que el fine-tuned del paper (diferencia de −0,61 con intervalo [−0,80, −0,43]) y el de 1.3B queda por debajo en calidad estática (−0,18 [−0,30, −0,07]).
- El checkpoint de 6 pasos de MiniMax-H3 no se ha comparado con el checkpoint de 6 pasos del paper (199 pasos).
- Los checkpoints previos del paper se retiraron del repositorio; quien dependa de ellos debe fijar la revisión `8a70e31c82`.
- La licencia `minimax-h3-community-license-agreement` es "other": deben revisarse sus términos antes de uso comercial, especialmente para los estudiantes de Wan2.1 incluidos en el mismo repositorio.
- No se documentan sesgos, idiomas soportados ni tasas de alucinación; al ser generación de vídeo, el riesgo principal es la fidelidad visual y de audio respecto al prompt.
- La evaluación se basa en jueces automáticos (GPT-6 Astra) con 100 prompts × 3 semillas o 50 prompts × 3 semillas; no sustituye una validación humana.

## Enlaces

- Hugging Face: https://huggingface.co/epfl-vita/PTD-weights
- Licencia: https://huggingface.co/epfl-vita/PTD-weights/blob/main/LICENSE-MiniMax-H3.txt
- Inferencia PTD (standalone y ComfyUI): https://github.com/vita-epfl/PTD-inference
- FastGen (NVlabs): https://github.com/NVlabs/fastgen
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Modelo base Wan2.1 T2V 14B: https://huggingface.co/Wan-AI/Wan2.1-T2V-14B-Diffusers
- Modelo base Wan2.1 T2V 1.3B: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers
- Paper (arXiv:2610.11498): https://arxiv.org/abs/2610.11498
