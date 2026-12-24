# Hooshaai/llava-qwen-0.5b-compressed-attention-scienceqa

## Resumen

llava-qwen-0.5b-compressed-attention-scienceqa es un checkpoint multimodal vision-language derivado de llava-hf/llava-interleave-qwen-0.5b-hf, publicado por el usuario Hooshaai dentro del ecosistema NeuralOps (repositorio de atención quirúrgica y compresión de modelos). El modelo aplica una técnica de compresión de atención basada en descomposición en valores singulares truncada (SVD) sobre 18 de las 24 capas del decodificador Qwen2, manteniendo congelados el vision tower SigLIP, el proyector MLP de dos capas y seis capas de atención sin comprimir.

La relevancia de este checkpoint es metodológica: demuestra que es posible reducir el tamaño del artefacto de pesos de 1,66 GB (base FP16) a 93,66 MB, una reducción del 94,5 % (18,17 veces más pequeño), mediante cirugía de atención y destilación de conocimiento offline, con una caída de precisión de 19,37 puntos porcentuales respecto al modelo base (de 63,75 % a 44,38 %) en el subconjunto de ScienceQA con imágenes. Está pensado como banco de pruebas para investigar técnicas de compresión de atención en modelos multimodales pequeños, no como modelo de producción.

El modelo tiene aproximadamente 0,5 mil millones de parámetros en su base, procesa texto e imágenes y está especializado en razonamiento visual de tipo STEM a partir del dataset ScienceQA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved: vision tower SigLIP congelado (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64) con atención comprimida por SVD en 18/24 capas |
| Parámetros totales | Aproximadamente 0,5 mil millones (modelo base); el artefacto delta serializado ocupa 93,66 MB en FP16 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en FP16 safetensors) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (attention_weights.safetensors) más ficheros de configuración y tokenizer |

## Arquitectura y entrenamiento

El modelo parte de llava-hf/llava-interleave-qwen-0.5b-hf, una arquitectura LLaVA interleaved que combina un vision tower SigLIP congelado de 27 capas, un proyector MLP de dos capas y un decodificador Qwen2 de 24 capas con dimensión oculta 1024, 16 cabezas de atención y head_dim de 64. La cirugía de compresión se aplica en 18 de las 24 capas del decodificador mediante CompressedAttentionLayer, un operador que comprime la atención multi-cabeza con SVD truncada. Las seis capas restantes (índices 3, 7, 11, 15, 19 y 23) actúan como anclas cuadráticas sin comprimir, siguiendo un patrón híbrido 3:1. Se congelan explícitamente el vision tower, el proyector multimodal, los MLP del decodificador y los embeddings.

El entrenamiento se realizó mediante destilación de conocimiento offline con la arquitectura de caché de representaciones de NeuralOps, sobre una NVIDIA GeForce RTX 3090 de 24 GB, con 141 pasos de optimización (47 en la primera etapa y 94 en la segunda) y una duración de 120,2 segundos, alcanzando un pico de 16.900 MB de VRAM. El dataset de evaluación y ajuste es derek-thomas/ScienceQA, en concreto el subconjunto con imágenes de tipo STEM en la partición de validación. No se especifica el número de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto e imagen a texto (pipeline image-text-to-text).
- Razonamiento visual de preguntas de ciencias y matemáticas sobre imágenes STEM (ScienceQA).
- Respuestas conversacionales de un turno o varios con plantilla de chat incluida (chat_template.json).
- Procesamiento de imágenes mediante preprocesador SigLIP incluido en el repositorio.
- Soporte multilingüe limitado al inglés.
- No se documentan capacidades de tool calling, function calling, razonamiento agéntico, modo de pensamiento explícito, audio ni visión de vídeo.

## Casos de uso

- Evaluación comparativa de técnicas de compresión de atención: el checkpoint sirve como punto de referencia reproducible para medir el impacto de SVD truncada en un VLM de 0,5B frente al modelo base completo (63,75 % de precisión) y frente a la variante sin destilar (33,75 %).
- Investigación sobre destilación offline con caché de representaciones: permite reproducir el flujo de destilación de NeuralOps en una sola RTX 3090 y comparar la curva de recuperación de precisión tras 47 y 94 pasos de optimización.
- Prototipado de asistentes educativos de ciencias en inglés: el modelo responde preguntas STEM sobre figuras de ScienceQA y puede integrarse en demos de aula o cuadernos interactivos, siempre como prototipo, dado su rendimiento de 44,38 % de precisión.
- Experimentos de reducción de huella en disco: el artefacto de 93,66 MB (frente a 1,66 GB) permite estudiar despliegues en dispositivos con almacenamiento y memoria muy limitados, por ejemplo en entornos de borde o contenedores mínimos.
- Integración en pipelines de investigación con el SDK neuralops: el cargador load_surgeried_model permite cargar el checkpoint y combinarlo con el manifiesto quirúrgico (surgical_manifest.json) para auditar exactamente qué capas se modificaron.
- Estudio de sesgo y degradación multimodal: al conocerse la brecha de 19,37 puntos frente al modelo base, se puede analizar qué tipos de preguntas visuales pierden más rendimiento tras la compresión.
- Comprobación de reproducibilidad de artefactos: los ficheros training_metrics.json, config.json y surgical_manifest.json permiten validar byte a byte el proceso de cirugía y la serialización determinista de pesos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en ScienceQA, subconjunto con imágenes STEM, partición de validación:

| Métrica | Teacher base | Zero-shot sin KD | Final tras KD | Delta |
|---|---:|---:|---:|---:|
| Precisión (%) | 63,75 | 33,75 | 44,38 | +10,63 (frente a zero-shot) |
| Perplejidad | 2,45 | 4,22 | 3,14 | -1,08 (frente a zero-shot) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia del modelo base de 0,5B en FP16: aproximadamente 1,5 a 2 GB, más el vision tower SigLIP y el activador de imágenes; el checkpoint delta requiere cargar el modelo base completo, ya que solo contiene los pesos modificados de 93,66 MB.
- GPU recomendadas para entrenamiento o destilación: NVIDIA RTX 3090 de 24 GB, con la que se realizó el ajuste (pico de 16.900 MB de VRAM).
- Compatibilidad con GPU de consumo: sí, cualquier GPU con 4 GB o más de VRAM puede ejecutar el modelo en FP16; las tarjetas de 8 GB (RTX 3060, RTX 4060) son suficientes con margen amplio.
- Opciones de despliegue: el SDK neuralops (load_surgeried_model) es la vía oficial documentada; al estar basado en arquitectura LLaVA interleaved compatible con transformers, es razonable esperar soporte en transformers y en servidores de inferencia estándar, aunque no se documenta explícitamente en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión ScienceQA (subconjunto imagen) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llava-qwen-0.5b-compressed-attention-scienceqa (este) | ~0,5B | No disponible | 44,38 % (validación, declarado por el autor) | MIT | Hugging Face, 49 descargas |
| llava-hf/llava-interleave-qwen-0.5b-hf (base/teacher) | ~0,5B | No disponible | 63,75 % (validación, declarado por el autor) | No disponible en la información | Hugging Face |
| Variante sin KD del mismo checkpoint | ~0,5B | No disponible | 33,75 % (validación, declarado por el autor) | MIT | Mismo repositorio |

No hay datos suficientes en la información proporcionada para comparar con otros modelos de la categoría (por ejemplo, otros VLM pequeños como SmolVLM o PaliGemma).

## Limitaciones y advertencias

- La precisión cae 19,37 puntos porcentuales respecto al modelo base (63,75 % a 44,38 %) en el único benchmark publicado, por lo que el modelo no es apto para uso en producción sin reevaluación.
- Los resultados de benchmarks están marcados como no verificados (verified: false) en el model-index; son datos declarados por el autor.
- Riesgo de alucinación elevado en tareas visuales STEM fuera del dominio ScienceQA; no hay evaluación en otros dominios ni en preguntas abiertas.
- Solo se soporta inglés; no hay datos sobre comportamiento en castellano u otros idiomas.
- No se documenta la longitud de contexto máxima; el tokenizer y la configuración pueden no reflejar un contexto largo utilizable tras la compresión.
- El repositorio contiene un delta de pesos de 93,66 MB, no un modelo completo: requiere cargar por separado llava-hf/llava-interleave-qwen-0.5b-hf para obtener el modelo funcional.
- La librería neuralops no es estándar en el ecosistema (no es transformers ni vLLM); dependencias específicas del proyecto pueden dificultar la portabilidad.
- Licencia MIT: permite uso comercial y modificación, pero conviene revisar la licencia y condiciones del dataset ScienceQA (uso académico/educativo) y del modelo base antes de publicar productos derivados.
- No se documentan sesgos demográficos ni culturales; al estar evaluado solo en ScienceQA, el comportamiento en imágenes del mundo real no está caracterizado.
- Las métricas de entrenamiento (141 pasos, 120,2 segundos) indican un ajuste muy breve, por lo que la recuperación tras la compresión es parcial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-compressed-attention-scienceqa
- Modelo base LLaVA Interleave Qwen 0.5B: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de CompressedAttentionLayer: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/compressed_attention.py
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA (derek-thomas/ScienceQA): https://huggingface.co/datasets/derek-thomas/ScienceQA
