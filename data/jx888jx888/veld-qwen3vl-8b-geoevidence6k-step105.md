# jx888jx888/VELD-Qwen3VL-8B-GeoEvidence6K-step105

## Resumen
VELD-Qwen3VL-8B-GeoEvidence6K-step105 es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3-VL-8B-Instruct, publicado por el usuario jx888jx888 en Hugging Face. El modelo está especializado en teledetección (remote sensing) y fue entrenado sobre el conjunto de datos GeoEvidence-6K dentro de la ejecución experimental denominada `veld_exp1`. Se trata de un checkpoint intermedio: el paso global 105 de un entrenamiento planificado de 210 pasos.

El modelo conserva la arquitectura Qwen3-VL (modelo multimodal de visión y lenguaje) con 8.767.123.696 parámetros en precisión BF16, empaquetados en un único archivo `model.safetensors` de 750 tensores. El repositorio ocupa 17,5 GB. La licencia es Apache 2.0, heredada del modelo base.

Su relevancia radica en que ofrece una variante especializada en análisis de imágenes de satélite y evidencia geoespacial, un nicho donde los modelos generalistas suelen rendir peor. Al estar disponible en safetensors y bajo licencia permisiva, puede integrarse en pipelines de inferencia con frameworks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (multimodal vision-language, transformer) |
| Parametros totales | 8.767.123.696 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16, 750 tensores, archivo unico `model.safetensors`) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3-VL-8B-Instruct, un transformer multimodal de visión y lenguaje. El ajuste fino se realizó en la ejecución `veld_exp1` sobre 16 GPU H20 (configuración `2x8`, `world_size=16`), con `save_freq=1` y un total de 210 pasos de entrenamiento planificados. El checkpoint publicado corresponde al paso global 105.

El entrenamiento utilizó el conjunto GeoEvidence-6K, orientado a tareas de teledetección y evidencia geoespacial. Los pesos se fusionaron en formato BF16 (`merged-fsdp`) y se verificó que todos los valores fueran finitos frente al modelo base fijado. El código de entrenamiento proviene del repositorio `veydon/rs-opsd-code`, rama `momo`, commit `09ed9eb30e5fc85d3ab7505f04203f83006bd41b`. No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades
- Generación de texto y razonamiento multimodal a partir de imágenes, heredadas del modelo base Qwen3-VL-8B-Instruct.
- Comprensión de imágenes de teledetección y evidencia geoespacial, objetivo específico del ajuste fino.
- Capacidades de visión y lenguaje propias de la familia Qwen3-VL (análisis de imagen, preguntas y respuestas visuales).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso
- Análisis de imágenes de satélite para detección de cambios: el modelo puede recibir pares de imágenes y generar descripciones o respuestas sobre diferencias, aprovechando su ajuste sobre GeoEvidence-6K.
- Generación de informes geoespaciales: a partir de una imagen de teledetección, producir texto descriptivo o resúmenes de evidencia visual para documentación técnica.
- Preguntas y respuestas visuales sobre mapas y ortofotos: el modelo responde consultas en lenguaje natural sobre el contenido de imágenes georreferenciadas.
- Asistencia en tareas de anotación: preetiquetado de imágenes de satélite para acelerar la revisión humana en proyectos de cartografía.
- Integración en pipelines de visión por computador: al estar en safetensors BF16 y bajo Apache 2.0, puede cargarse en frameworks de inferencia estándar para procesar lotes de imágenes.
- Evaluación comparativa de modelos de teledetección: sirve como referencia especializada frente al modelo base Qwen3-VL-8B-Instruct en tareas de evidencia geoespacial.

## Benchmarks y rendimiento
La model card incluye una línea de evaluación directa (`scores.csv`) con los valores `105,50.40,61.16,29.07,46.88` y un enlace a SwanLab. No se especifica a qué métricas o tareas corresponden esos números, por lo que no se presentan como tabla comparativa.

| Paso | Valor 1 | Valor 2 | Valor 3 | Valor 4 |
|---|---|---|---|---|
| 105 | 50.40 | 61.16 | 29.07 | 46.88 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: aproximadamente 17,5 GB solo para pesos, más memoria para activaciones y KV cache; se recomienda al menos 24 GB.
- GPU recomendadas: H20 (usadas en entrenamiento), A100, H100 para inferencia en BF16; en consumer GPU, RTX 4090 (24 GB) puede alojar los pesos en BF16 con margen limitado.
- Cuantización: no se han publicado variantes cuantizadas; sería necesario generar GGUF o AWQ a partir de los safetensors.
- Opciones de despliegue: vLLM, TGI o transformers con soporte de Qwen3-VL; llama.cpp/Ollama requerirían conversión previa a GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| VELD-Qwen3VL-8B-GeoEvidence6K-step105 | 8,77 B | no disponible | Apache 2.0 | Ajuste fino especializado en teledetección |
| Qwen/Qwen3-VL-8B-Instruct | ~8 B | no disponible | Apache 2.0 | Modelo base generalista multimodal |
| Otros modelos de teledetección de ~8 B | no disponible | no disponible | no disponible | No se dispone de datos comparables |

## Limitaciones y advertencias
- Es un checkpoint intermedio (paso 105 de 210): su rendimiento puede ser inferior al de un modelo completamente entrenado.
- Al estar ajustado sobre un dataset específico (GeoEvidence-6K), puede degradar su rendimiento en tareas generales fuera de teledetección.
- Riesgo de alucinación en descripciones de imágenes, especialmente en escenas fuera de la distribución de entrenamiento.
- No se dispone de información sobre sesgos, idiomas soportados ni longitud de contexto.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-VL-8B-Instruct.
- No se han publicado variantes cuantizadas ni resultados de benchmarks estándar, lo que dificulta la evaluación previa a producción.

## Enlaces
- Hugging Face: https://huggingface.co/jx888jx888/VELD-Qwen3VL-8B-GeoEvidence6K-step105
- Evaluación SwanLab: https://swanlab.cn/@Veydon/VELD/runs/l16ti2m6
- Entrenamiento SwanLab: https://swanlab.cn/@Veydon/VELD/runs/f48bb9e9f53e747f
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Repositorio de código: `veydon/rs-opsd-code`, rama `momo`, commit `09ed9eb30e5fc85d3ab7505f04203f83006bd41b` (no se proporciona URL directa)
