# geodesic-research/vea_study_30b_unfiltered_base_unfiltered_sft

## Resumen

vea_study_30b_unfiltered_base_unfiltered_sft es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Geodesic Research dentro de su colección Control Pretraining, un estudio sobre el efecto del filtrado de datos en el preentrenamiento. El modelo parte de la arquitectura NVIDIA Nemotron-3 Nano 30B-A3B, pero se entrena desde inicialización aleatoria (from scratch) sin reutilizar pesos de NVIDIA, y constituye la etapa de SFT (supervised fine-tuning) de una de las ramas del estudio.

Concretamente, este repositorio es una copia byte a byte del modelo control-pretraining-30b-baseline-xl50b-v4-think, que a su vez es la versión v3 del baseline reentrenada cambiando únicamente el learning rate máximo (de 5e-6 a 5e-5). El objetivo es aislar el efecto de ese hiperparámetro sobre el mismo corpus, el mismo orden de datos, la misma configuración y las mismas 5.976 iteraciones, de modo que las diferencias entre v3 y v4 sean atribuibles solo a la tasa de aprendizaje.

El modelo tiene 31.577.937.344 parámetros totales (aproximadamente 31,6B), es de tipo MoE con arquitectura Nemotron-H, está entrenado únicamente en inglés y se distribuye bajo la NVIDIA Open Model License. Es relevante para investigadores interesados en metodología de preentrenamiento, estudios controlados de filtrado de datos y reproducibilidad de experimentos a escala de decenas de miles de millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (transformer MoE, tag `nemotron_h`) |
| Parametros totales | 31.577.937.344 (~31,6B) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, dato no confirmado en la informacion) |
| Longitud de contexto | no disponible (secuencia de entrenamiento: 8.192 en pretraining, 32.768 en midtraining) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | NVIDIA Open Model License (nvidia-open-model-license) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

La arquitectura es Nemotron-H, un transformer con capas de mezcla de expertos (MoE) según la nomenclatura del modelo base NVIDIA-Nemotron-3-Nano-30B-A3B-BF16. El entrenamiento se organiza en tres etapas: pretraining (29.881 iteraciones, 501,3B tokens, secuencia 8.192, batch global 2.048 secuencias, learning rate 1e-3 constante, warmup del 1%), midtraining (3.126 iteraciones, 52,4B tokens, secuencia 32.768, batch global 512 secuencias, learning rate 7,5e-4 con decaimiento WSD cosine hasta 1e-5) y SFT (5.976 iteraciones, 50,1B tokens, batch global 256, learning rate máximo 5e-5 con cosine a cero tras un warmup del 10%).

El corpus de pretraining combina subsets como climbmix_full (69,8%), zyda_full (19,7%), stack_edu (5,0%), climbmix_ai_docs (4,0%), zyda_ai_docs (1,0%) y ai_safety_and_adjacent (0,5%). El midtraining mezcla climbmix_long (33,4%), nemotron_stem_sft (19,1%), arxiv_papers (15,3%), nemotron_wiki_rewrite (13,3%) y zyda_long (9,4%), entre otros. El SFT usa el corpus xl-50b con filtrado de calidad aplicado solo en 7 de sus 33 subsets (21,8% de los tokens de la mezcla), mientras que los otros 26 subsets no fueron auditados y conservan defectos. El tokenizador es geodesic-research/nemotron-base-tokenizer. No se menciona uso de RLHF o DPO; el entrenamiento es SFT supervisado. La innovación metodológica principal es el control estricto del experimento: mismo corpus, mismo orden y misma configuración, variando solo el learning rate.

## Capacidades

- Generación de texto y razonamiento en inglés, con modo de razonamiento (etiquetas think) heredado del modelo v3.
- Razonamiento matemático y científico, dado el peso de subsets STEM en el midtraining (nemotron_stem_sft, arxiv_papers).
- Generación de código, gracias al subset stack_edu en el pretraining.
- Capacidad de instrucciones mediante SFT sobre el corpus xl-50b.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente en la información.
- Capacidades multilingües: limitadas al inglés (language: en).
- Capacidades especiales: modo de razonamiento (think); visión y audio no disponibles.

## Casos de uso

- Investigación en metodología de preentrenamiento: sirve como brazo de control para medir el efecto aislado del learning rate (5e-6 frente a 5e-5) sobre un mismo corpus y currículo, comparando checkpoint a checkpoint con v3.
- Estudios de filtrado de datos: al ser el baseline no filtrado (o parcialmente filtrado) de la colección Control Pretraining, permite cuantificar el impacto de eliminar datos defectuosos frente a brazos con filtrado más agresivo.
- Evaluación de reproducibilidad a escala 30B: útil para validar protocolos de entrenamiento from scratch con arquitectura Nemotron-H y tokenizador propio.
- Generación de texto técnico y científico en inglés: el midtraining con arxiv_papers y nemotron_stem_sft lo hace adecuado para resúmenes y explicaciones de contenido STEM.
- Asistencia de código en inglés: el subset stack_edu del pretraining aporta exposición a código, útil para tareas de generación y explicación de fragmentos.
- Razonamiento guiado con modo think: apropiado para experimentos que requieran trazas de razonamiento explícitas en inglés, comparando la calidad de estas entre v3 y v4.
- Base para fine-tuning posterior: al ser un modelo SFT sobre una base from scratch, puede servir como punto de partida para adaptaciones específicas en inglés bajo la licencia NVIDIA Open Model License.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta curvas de pérdida de entrenamiento comparables iteración a iteración entre v3 y v4, y remite a los runs de W&B (`control_pretrain_30b_baseline_sft_xl50b_gbs256_v4`) para el detalle, sin cifras de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 63 GB solo para pesos (31,6B parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica se recomienda al menos 80 GB.
- VRAM estimada en cuantización de 8 bits: ~32 GB; en 4 bits: ~16-18 GB (estimaciones teóricas; no se confirman formatos de cuantización publicados).
- GPU recomendadas: A100 80GB, H100 80GB, H200 para BF16; para cuantización 4/8 bits podrían caber en RTX 4090 (24 GB) o RTX 6000 Ada, sujeto a soporte de la arquitectura Nemotron-H por el runtime.
- Cabe en GPU de consumo: probablemente en 4 bits en RTX 4090 (24 GB), aunque el soporte de la arquitectura MoE Nemotron-H en llama.cpp/Ollama no está confirmado en la información.
- Opciones de despliegue: vLLM y TGI si soportan Nemotron-H; llama.cpp/Ollama sujeto a conversión GGUF (no publicada). No se confirman opciones en la información.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| vea_study_30b_unfiltered_base_unfiltered_sft (este) | ~31,6B (MoE) | no disponible | NVIDIA Open Model License | Hugging Face, 14 descargas |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | ~30B (MoE, A3B) | no disponible | NVIDIA Open Model License | Hugging Face (modelo base de referencia) |
| control-pretraining-30b-baseline-xl50b-v3-think | ~31,6B (MoE) | no disponible | NVIDIA Open Model License | Hugging Face (mismo autor, LR 5e-6) |
| control-pretraining-30b-baseline-xl50b-v4-think | ~31,6B (MoE) | no disponible | NVIDIA Open Model License | Hugging Face (mismo autor, copia idéntica de este) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada; la comparación relevante es metodológica (learning rate y filtrado de datos), no de benchmarks.

## Limitaciones y advertencias

- Entrenado únicamente en inglés; no se garantiza calidad en otros idiomas.
- Riesgo de alucinación inherente a modelos de lenguaje; no se reportan evaluaciones de fidelidad factual.
- El corpus SFT solo está filtrado por calidad en 7 de 33 subsets (21,8% de los tokens); los 26 restantes conservan defectos detectados en muestras de auditoría, lo que puede afectar a la calidad de las respuestas.
- El learning rate máximo de 5e-5 supera el techo de 1e-5 fijado por la campaña para SFT completo (aprobado para este run), lo que introduce un caveat sobre la estabilidad del entrenamiento.
- Es un modelo de investigación (pretraining-research), sin benchmarks publicados; no se recomienda para producción sin evaluación propia.
- Licencia NVIDIA Open Model License: revisar condiciones de uso comercial y obligaciones de atribución antes de desplegar.
- No se confirman soporte de tool calling, agentes ni cuantizaciones publicadas; verificar antes de integrar en pipelines.
- El repositorio ocupa 315,8 GB y contiene múltiples ramas con archivos idénticos; la descarga completa puede ser costosa.
- Es una copia de otro repositorio (v4-think); conviene consultar la model card original para el contexto completo del experimento.

## Enlaces

- Hugging Face: https://huggingface.co/geodesic-research/vea_study_30b_unfiltered_base_unfiltered_sft
- Modelo v3 de referencia: https://huggingface.co/geodesic-research/control-pretraining-30b-baseline-xl50b-v3-think
- Dataset SFT filtrado: https://huggingface.co/datasets/geodesic-research/pa-warm-start-sft-xl-50b-mix-quality-filtered
- Modelo base de arquitectura: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Tokenizador: https://huggingface.co/geodesic-research/nemotron-base-tokenizer
- Run de W&B SFT: `control_pretrain_30b_baseline_sft_xl50b_gbs256_v4` (referenciado en la model card; no se proporciona URL directa)
