# jx888jx888/VELD-Qwen3VL-8B-GeoEvidence6K-step175

## Resumen

VELD-Qwen3VL-8B-GeoEvidence6K-step175 es un checkpoint de ajuste fino (fine-tuning) del modelo multimodal Qwen/Qwen3-VL-8B-Instruct, publicado por el usuario jx888jx888 bajo el proyecto VELD y orientado a teledetección (remote sensing) y evidencia geoespacial. Se trata de un modelo de visión-lenguaje de aproximadamente 8.767 millones de parámetros (8,77 B) que hereda la arquitectura qwen3_vl del modelo base de Qwen.

El checkpoint corresponde al paso 175 de un entrenamiento distribuido de 210 pasos totales ejecutado sobre 16 GPU H20 (world_size=16, configuración 2x8), con los pesos fusionados en BF16 en un único fichero `model.safetensors` de 750 tensores. El dataset de ajuste se denomina GeoEvidence-6K, lo que sugiere un conjunto de aproximadamente 6.000 muestras centradas en evidencia geográfica o geoespacial.

Su relevancia es limitada pero específica: se trata de un modelo de nicho para tareas de interpretación de imágenes de satélite o aéreas con razonamiento textual asociado, publicado bajo licencia Apache 2.0 y con muy poca tracción en el Hub (10 descargas, 0 likes en el momento de la consulta). Es útil como referencia de un experimento de fine-tuning reproducible (se citan commits, runs de SwanLab y métricas de evaluación), no como un modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen3_vl (transformer multimodal visión-lenguaje, heredada de Qwen3-VL-8B-Instruct) |
| Parámetros totales | 8.767.123.696 (≈8,77 B) |
| Parámetros activos | no disponible (no es MoE según los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en BF16; no se listan GGUF ni cuantizaciones alternativas) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16 fusionado, 750 tensores, fichero `model.safetensors`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-VL-8B-Instruct, un modelo multimodal de la familia Qwen3-VL que procesa entradas de imagen y texto. El checkpoint publicado es el resultado de un ajuste fino supervisado sobre el dataset GeoEvidence-6K dentro de la ejecución `veld_exp1`, con `total_training_steps=210`, `save_freq=1` y un `world_size=16` sobre 16 GPU H20 (2x8). El paso publicado es el 175.

Los pesos se han fusionado (merged FSDP) en un único `model.safetensors` en BF16 con 750 tensores y 8.767.123.696 parámetros, verificados como finitos frente al modelo base fijado. La model card no detalla la composición del dataset, el número de tokens de entrenamiento, ni si se aplicaron técnicas de RLHF, DPO u otras optimizaciones posteriores al SFT. Tampoco se documentan innovaciones técnicas propias más allá del propio proceso de fine-tuning.

## Capacidades

- Procesamiento multimodal de imagen y texto, heredado de Qwen3-VL-8B-Instruct.
- Razonamiento visual orientado a teledetección y evidencia geoespacial, según el nombre del dataset (GeoEvidence-6K) y las etiquetas `remote-sensing`, `veld` y `geoevidence-6k`.
- Generación de texto y respuestas descriptivas sobre contenido visual.
- Capacidades de tool calling y function calling: no disponible en la información proporcionada (se asumen las del modelo base, pero no se documentan).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (los idiomas no están declarados en los metadatos).
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.
- Otras modalidades (audio, vídeo): no disponible.

## Casos de uso

- Análisis de imágenes de satélite para detección y descripción de elementos del terreno: el modelo puede recibir una imagen y generar una descripción textual o una respuesta a una pregunta sobre ella, aprovechando el ajuste específico sobre datos de teledetección.
- Generación de informes geoespaciales asistidos: a partir de una imagen aérea y una consulta, producir un texto explicativo que cite evidencias visuales, alineado con el nombre GeoEvidence-6K.
- Preguntas y respuestas visuales (VQA) en dominios de observación de la Tierra: evaluación de cambios, cobertura del suelo o presencia de infraestructuras mediante consultas en lenguaje natural.
- Prototipado de pipelines de teledetección con modelos abiertos: al estar bajo Apache 2.0 y en safetensors, se puede integrar en entornos de investigación sin restricciones de licencia comercial.
- Reproducción de experimentos de fine-tuning multimodal: el checkpoint sirve como referencia reproducible (commit, runs de SwanLab, métricas de evaluación) para comparar recetas de ajuste sobre Qwen3-VL.
- Evaluación comparativa de modelos de visión-lenguaje en tareas geoespaciales: útil como baseline ajustado frente al Qwen3-VL-8B-Instruct original.
- Despliegue en entornos con recursos moderados: con 8,77 B de parámetros en BF16, es viable en GPU de 24 GB o superiores con cuantización, aunque no se documentan recetas de cuantización específicas.

## Benchmarks y rendimiento

La model card incluye una línea de evaluación directa (`scores.csv`) con el paso 175 y cinco valores numéricos: `175, 51.18, 61.65, 29.13, 47.32`, junto con un enlace al run de SwanLab. No se especifica a qué métrica o benchmark corresponde cada valor, por lo que no es posible presentarlos en una tabla comparativa fiable.

| Paso | Valor 1 | Valor 2 | Valor 3 | Valor 4 | Fuente |
|---|---|---|---|---|---|
| 175 | 51.18 | 61.65 | 29.13 | 47.32 | `scores.csv` (métricas sin identificar) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 17,5 GB solo de pesos (el repositorio ocupa 17,5 GB), más overhead de activaciones y caché KV; se recomienda al menos 24 GB de VRAM para inferencia cómoda en BF16.
- GPU recomendadas: H20 (usadas en el entrenamiento), A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para inferencia en BF16 con margen ajustado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en BF16 con cuidado en la longitud de contexto; en GPUs de 16 GB requeriría cuantización, no documentada por el autor.
- Opciones de despliegue: no se documentan recetas específicas; al ser safetensors de arquitectura qwen3_vl, es compatible con frameworks que soporten Qwen3-VL (por ejemplo vLLM o Transformers), aunque no se confirma en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| VELD-Qwen3VL-8B-GeoEvidence6K-step175 | 8,77 B | no disponible | Apache 2.0 | Hugging Face (10 descargas) | Fine-tuning de Qwen3-VL-8B-Instruct sobre GeoEvidence-6K |
| Qwen/Qwen3-VL-8B-Instruct | ≈8 B (no confirmado en la información) | no disponible | no disponible en la información | Hugging Face | Modelo base; propósito general multimodal |
| Otros modelos de teledetección multimodal de ~8 B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

La comparativa se limita al modelo base, ya que no se han proporcionado datos de alternativas específicas de teledetección.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al heredar el modelo base Qwen3-VL, arrastra los sesgos de sus datos de preentrenamiento, no evaluados en esta ficha.
- Riesgo de alucinación: presente como en cualquier modelo de visión-lenguaje; el ajuste sobre un dataset pequeño (≈6.000 muestras) puede aumentar la especialización a costa de generalización.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están declarados en los metadatos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-VL-8B-Instruct, cuya licencia no se detalla en la información proporcionada.
- Caveats para producción: el modelo tiene 10 descargas y 0 likes, sin pipeline declarado ni documentación de despliegue; es un checkpoint experimental (paso 175 de 210) y no se han publicado benchmarks estándar que avalen su rendimiento.
- Las métricas de evaluación incluidas no están etiquetadas, por lo que no son interpretables sin consultar el run de SwanLab.
- El proceso de fusión FSDP y la verificación de finitud se indican en la model card, pero no se aportan pruebas externas.

## Enlaces

- Hugging Face: https://huggingface.co/jx888jx888/VELD-Qwen3VL-8B-GeoEvidence6K-step175
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Evaluación (SwanLab): https://swanlab.cn/@Veydon/VELD/runs/gge9go7d
- Entrenamiento (SwanLab): https://swanlab.cn/@Veydon/VELD/runs/f48bb9e9f53e747f
- Repositorio de código citado: `veydon/rs-opsd-code`, rama `momo`, commit `09ed9eb30e5fc85d3ab7505f04203f83006bd41b` (no se proporciona URL directa)
