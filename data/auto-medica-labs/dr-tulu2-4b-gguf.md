# auto-medica-labs/DR-Tulu2-4B-GGUF

## Resumen

DR-Tulu2-4B-GGUF es una conversión a formato GGUF del modelo allenai/DR-Tulu2-4B, realizada por auto-medica-labs para su uso con llama.cpp. El modelo original es un ajuste fino de tipo texto y visión (VLM) orientado a deep research y búsqueda agéntica, construido sobre la arquitectura Qwen3.5-4B (`Qwen3_5ForConditionalGeneration`). Cuenta con 32 capas y una combinación de atención lineal y atención completa (híbrida).

El repositorio proporciona dos ficheros: el modelo de lenguaje cuantizado en Q4_K_M (2,6 GB, 5,19 BPW) y un proyector de visión en F16 (672 MB, mmproj) que habilita la entrada de imágenes. Con 4.205.751.296 parámetros totales y licencia Apache 2.0, el modelo está pensado para tareas de investigación profunda, razonamiento multi-paso y uso agéntico con soporte de imágenes, en un tamaño que cabe en GPU de consumo.

Su relevancia radica en que permite ejecutar un modelo de deep research con capacidades de visión en entornos locales mediante llama.cpp, sin depender de infraestructura en la nube, y con una licencia permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5-4B (`Qwen3_5ForConditionalGeneration`), transformer híbrido con atención lineal y atención completa, 32 capas |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (5,19 BPW) para el modelo de lenguaje; F16 para el proyector de visión (mmproj) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3.5-4B, un transformer de 32 capas que combina atención lineal con atención completa (híbrida). Según la model card de la conversión, DR-Tulu2-4B es un ajuste fino de texto y visión (VLM) del modelo base allenai/DR-Tulu2-4B, especializado en deep research y búsqueda agéntica. El pipeline del Hub lo clasifica como `image-text-to-text`, lo que confirma el soporte multimodal de entrada de imagen.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La conversión a GGUF se realizó con `convert_hf_to_gguf.py` de llama.cpp (build 13520, commit `37ef73b56`), cuantizando con `llama-quantize` en Q4_K_M. Como el repositorio original omite `preprocessor_config.json`, se tomó el de Qwen/Qwen3.5-4B (normalización estándar Qwen3-VL, `image_mean`/`image_std` = `[0.5, 0.5, 0.5]`) para permitir la conversión del `--mmproj`. La plantilla de chat se incrusta desde el `chat_template.jinja` original.

## Capacidades

- Generación de texto y razonamiento multi-paso orientado a investigación profunda (deep research).
- Procesamiento de entrada de imagen mediante el proyector de visión (mmproj), con pipeline image-text-to-text.
- Búsqueda agéntica y razonamiento agéntico (según los tags `deep-research` y el ajuste fino declarado).
- Soporte de conversación multi-turno (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingües limitadas al inglés.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni modo de razonamiento con etiquetas think.

## Casos de uso

- Investigación automatizada de fuentes: el modelo está ajustado para deep research y búsqueda agéntica, por lo que puede encadenar consultas y síntesis de información en flujos de trabajo de investigación.
- Análisis de documentos con imágenes: gracias al proyector de visión, puede extraer información de capturas, diagramas o figuras junto con texto en tareas de revisión documental.
- Asistentes de búsqueda local en escritorio: al ejecutarse con llama.cpp en GPU de consumo, permite desplegar un asistente de investigación privado sin conexión a servicios externos.
- Prototipado de agentes de razonamiento multi-paso: su naturaleza agéntica y su tamaño de 4B lo hacen adecuado para experimentar con pipelines de razonamiento encadenado en entornos de desarrollo.
- Procesamiento de imágenes en entornos con recursos limitados: el modelo cuantizado en Q4_K_M (2,6 GB) más el mmproj (672 MB) cabe en GPUs de consumo, útil para aplicaciones de visión en local.
- Evaluación comparativa de modelos de deep research: al estar disponible en GGUF con licencia Apache 2.0, sirve como referencia ejecutable para comparar estrategias de búsqueda agéntica en investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,3 GB en total para el modelo Q4_K_M (2,6 GB) más el proyector de visión F16 (672 MB), sin contar el overhead de contexto y del runtime.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090, además de A100 y H100 para despliegues de mayor escala.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 4 GB de VRAM para el modo solo texto y algo más para el modo con visión.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli` para imágenes, `llama-server` con `--mmproj` para texto y visión); el tag `endpoints_compatible` sugiere compatibilidad con endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| DR-Tulu2-4B-GGUF (este) | 4.205.751.296 | no disponible | Sí (mmproj) | Apache 2.0 | GGUF |
| allenai/DR-Tulu2-4B | 4.205.751.296 (según base) | no disponible | Sí | Apache 2.0 (según este repo) | safetensors (formato original) |
| Qwen/Qwen3.5-4B | 4B (aproximado) | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a los modelos referenciados en la información disponible; no se dispone de datos de rendimiento ni de contexto para establecer comparaciones cuantitativas con alternativas de la misma categoría.

## Limitaciones y advertencias

- Solo soporta inglés; no se documenta soporte multilingüe.
- La longitud de contexto no está especificada en la información disponible, lo que dificulta planificar tareas de contexto largo.
- Riesgo de alucinación inherente a modelos de 4B en tareas de investigación; conviene validar las fuentes generadas.
- La cuantización Q4_K_M introduce pérdida de precisión respecto al modelo original en safetensors; para tareas sensibles puede ser preferible usar el modelo base sin cuantizar.
- El repositorio original omite `preprocessor_config.json`, por lo que la normalización de imagen se tomó de Qwen/Qwen3.5-4B; esto puede afectar ligeramente el rendimiento en visión respecto al modelo original.
- Licencia Apache 2.0 permisiva para uso comercial, pero deben revisarse las condiciones del modelo base allenai/DR-Tulu2-4B y de Qwen/Qwen3.5-4B.
- No se documenta soporte explícito de tool calling ni de modo de razonamiento con etiquetas think, lo que limita su uso directo en pipelines que dependan de esas capacidades.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de validación o mantenimiento.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/auto-medica-labs/DR-Tulu2-4B-GGUF
- Modelo base: https://huggingface.co/allenai/DR-Tulu2-4B
- Modelo base upstream: https://huggingface.co/Qwen/Qwen3.5-4B
- llama.cpp: https://github.com/ggml-org/llama.cpp
