# FastFlowLM/MiniCPM-V-4.7-1B

## Resumen

FastFlowLM/MiniCPM-V-4.7-1B es una conversión de pesos del modelo multimodal openbmb/MiniCPM-V-4.7-1B (revisión `ad9bf379feb71204c888b22923d63322452407f9`) preparada específicamente para FastFlowLM, un runtime de inferencia orientado a NPU de AMD (plataforma aie_next). El modelo original es un MLLM de 1.000 millones de parámetros de la familia MiniCPM-V de OpenBMB, diseñado para comprensión de imagen única, múltiples imágenes y vídeo en dispositivos con recursos limitados.

La relevancia de esta variante es de despliegue: no es un modelo entrenado desde cero, sino una conversión del checkpoint BF16 original a tres precisiones (BF16, Q8_0 y MXINT8) en el formato propietario `.q4nx` de FastFlowLM. Los archivos **no son cargables por transformers**, pese a que el repositorio declare `library_name: transformers`; solo funcionan mediante `flm pull <tag>` en FastFlowLM.

El modelo base destaca por su eficiencia: compresión temprana de tokens visuales dentro del ViT (técnica intra-ViT de LLaVA-UHD v4) y compresión mixta de tokens visuales 4x/16x, lo que permite ajustar el coste de inferencia frente al detalle visual. La licencia es Apache-2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLLM (vision encoder ViT con compresion intra-ViT temprana + LLM decoder); detalles internos del LLM no disponibles |
| Parametros totales | 1B (segun denominacion del modelo) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, Q8_0 (bloques de 32, escala fp16), MXINT8 (bloques de 32, exponente compartido E8M0, con copias BF16 para el prefill de prompts de imagen); el modelo original ofrece ademas GGUF, BNB, AWQ, GPTQ y FP8 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.q4nx` (layout propietario de FastFlowLM); no cargable por transformers |
| Tamano del repo | 6,7 GB |
| Pipeline | image-text-to-text |
| Modelo base | openbmb/MiniCPM-V-4.7-1B |

## Arquitectura y entrenamiento

MiniCPM-V 4.7 es un modelo multimodal de tipo vision-language que combina un codificador visual ViT con un decoder de lenguaje. La innovación arquitectónica principal es la compresión temprana de tokens visuales dentro del propio ViT, heredada de LLaVA-UHD v4: los tokens visuales se reducen antes de atravesar las capas restantes del encoder, lo que disminuye el coste computacional de esas capas. Además, admite compresión mixta de tokens visuales 4x/16x, de modo que el desarrollador puede elegir entre mayor detalle visual o menor coste de inferencia según la tarea.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO; esa información no está en la documentación proporcionada. El modelo original documenta un método de ajuste fino llamado Self-Replay Fine-Tuning (SRFT), orientado a extender capacidades con bajo coste y reducir el olvido de capacidades previas, pero no se especifica si se usó en el entrenamiento de esta versión.

La variante de FastFlowLM no modifica la arquitectura: es una conversión de precisión del checkpoint BF16 a formatos optimizados para NPU de AMD, con tres carpetas (`bf16/`, `q8_0/`, `mxint8/`) correspondientes a los tags `minicpm-v-4.7:1b`, `minicpm-v-4.7-q8:1b` y `minicpm-v-4.7-mxint8:1b`.

## Capacidades

- Comprensión de imagen única, múltiples imágenes y vídeo (pipeline image-text-to-text).
- Generación de texto condicionada a entrada visual.
- Compresión configurable de tokens visuales (4x/16x) para equilibrar detalle y coste.
- Modo Instruct mencionado en la evaluación del modelo base.
- Despliegue en iOS, Android y HarmonyOS, y soporte day-0 para plataformas de chip de Rockchip, Houmo, Intel, AMD y Arm (según el modelo original).
- Compatibilidad del modelo original con frameworks de inferencia SGLang, vLLM, llama.cpp y Ollama, y de ajuste fino SWIFT y LLaMA-Factory; esta variante concreta solo es utilizable en FastFlowLM.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente visual en portátil con NPU AMD: desplegando la variante MXINT8 mediante `flm pull minicpm-v-4.7-mxint8:1b`, se puede ejecutar descripción de imágenes y preguntas y respuestas visuales sin GPU dedicada, aprovechando la NPU del equipo.
- Clasificación y extracción de información de documentos escaneados en local: el modelo procesa la imagen del documento y genera texto estructurado; la compresión 16x reduce el coste cuando el detalle fino no es crítico.
- Accesibilidad en dispositivos móviles: integración en apps iOS/Android/HarmonyOS para describir escenas o leer texto de imágenes en tiempo real, gracias al tamaño de 1B parámetros y al soporte de plataformas móviles del modelo base.
- Análisis de vídeo en edge computing: el soporte de vídeo del modelo permite resumir o etiquetar clips cortos en dispositivos con NPU, con la compresión de tokens visuales como palanca para ajustar la latencia.
- Prototipado de pipelines multimodales en FastFlowLM: los tres niveles de precisión (BF16, Q8_0, MXINT8) permiten comparar calidad frente a velocidad en el mismo runtime antes de fijar una configuración de producción.
- Evaluación comparativa de eficiencia: útil para investigadores que quieran medir la frontera rendimiento-eficiencia de MLLMs de 1B en hardware AMD, ya que el autor del modelo base publica gráficas de rendimiento frente a tiempo de inferencia.

## Benchmarks y rendimiento

La model card del modelo base incluye gráficas de rendimiento global y de la frontera rendimiento-eficiencia para la variante 1B en modo Instruct, y afirma que supera sustancialmente a Qwen3.5 0.8B tanto en puntuación global como en eficiencia de inferencia. Sin embargo, en la información proporcionada no aparecen cifras numéricas de benchmarks concretos (MMLU, OCRBench, etc.), por lo que no se pueden tabular resultados.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 6,7 GB en total (las tres precisiones juntas); una sola precisión de un modelo de 1B en BF16 ocupa aproximadamente 2 GB de pesos, y las variantes Q8_0 y MXINT8 reducen esa cifra. No se proporcionan cifras oficiales de memoria en inferencia.
- GPU/NPU recomendadas: el destino de esta conversión es la NPU de AMD (aie_next) mediante FastFlowLM. El modelo base declara soporte para chips de Rockchip, Houmo, Intel, AMD y Arm.
- GPU de consumo: al ser un modelo de 1B, es apto para hardware de consumo en términos de tamaño; no se especifican modelos concretos de GPU compatibles con esta variante `.q4nx`.
- Opciones de despliegue: FastFlowLM exclusivamente para esta variante (`flm pull`). El modelo original soporta SGLang, vLLM, llama.cpp y Ollama, pero esos runtimes no pueden cargar los archivos `.q4nx`.
- Latencia y throughput: no disponibles; la model card solo muestra comparativas gráficas de tiempo de inferencia frente a Qwen3.5 0.8B sin valores numéricos en el texto proporcionado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-V-4.7-1B (FastFlowLM) | 1B | No disponible | No disponible (solo gráficas) | Apache-2.0 | Solo FastFlowLM (`.q4nx`) |
| MiniCPM-V-4.7-1B (openbmb) | 1B | No disponible | Superior a Qwen3.5 0.8B según el autor | Apache-2.0 | Transformers, vLLM, llama.cpp, Ollama y otros |
| Qwen3.5 0.8B | 0,8B | No disponible | Referencia de comparación del autor; inferior en puntuación global y eficiencia según la model card | No disponible | No disponible |

La comparativa se limita a lo que declara la documentación: el autor sitúa a MiniCPM-V 4.7 1B por delante de Qwen3.5 0.8B en puntuación global y eficiencia de inferencia, sin cifras detalladas en la información disponible. No hay datos suficientes para comparar con otros MLLM de tamaño similar.

## Limitaciones y advertencias

- Los pesos de este repositorio están en formato `.q4nx` y **no son cargables con transformers** ni con vLLM, llama.cpp u Ollama, pese a la etiqueta `library_name: transformers` del repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una conversión reciente y poco validada por la comunidad.
- La conversión a Q8_0 y MXINT8 puede introducir degradación de calidad frente al BF16 original; no se publican evaluaciones de la pérdida de precisión de estas cuantizaciones.
- Riesgo de alucinación inherente a los modelos de lenguaje y visión-lenguaje de 1B parámetros; no se documentan tasas de alucinación.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento en castellano.
- Longitud de contexto: no disponible, lo que dificulta planificar tareas con entradas largas o vídeo extenso.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar el archivo `LICENSE` incluido, que corresponde al modelo original.
- Para producción, la dependencia de un único runtime (FastFlowLM) y de hardware AMD NPU limita la portabilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FastFlowLM/MiniCPM-V-4.7-1B
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B
- Variante DSpark: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B-DSpark
- FastFlowLM (GitHub): https://github.com/FastFlowLM/FastFlowLM
- MiniCPM-V (GitHub): https://github.com/openbmb/MiniCPM-V
- Documentación de pesos: https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/minicpm_v4dot7_en.md#model-weights
- Documentación de despliegue: https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/deployment_en.md
- Demo en vivo: https://huggingface.co/spaces/openbmb/MiniCPM-V-4.7-Demo
- API: https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/api.md
- Cookbook: https://github.com/OpenSQZ/MiniCPM-V-CookBook
- LLaVA-UHD v4: https://github.com/THUMAI-Lab/LLaVA-UHD-v4
- Suite MiniCPM-OCR: https://github.com/OpenBMB/MiniCPM-OCR
- Blog sobre Self-Replay Fine-Tuning: https://openbmb.cn/en/blog/self-replay-fine-tuning
