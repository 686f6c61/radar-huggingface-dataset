# achu-mohith/sys-one-qwen3.5-4b-v2

## Resumen

System One Qwen3.5-4B v2 es un ajuste fino (fine-tune) del modelo multimodal Qwen/Qwen3.5-4B, publicado por el usuario achu-mohith en Hugging Face. El modelo hereda la arquitectura del Qwen3.5-4B original y está orientado a tareas de imagen-a-texto y conversación, según declara la pipeline `image-text-to-text` de su repositorio. El checkpoint se presenta como autocontenido y con el modo de razonamiento extendido desactivado por defecto.

La información pública disponible es muy escasa: la model card se limita a indicar el modelo base, la licencia y una nota sobre el brazo de estudio de procedimiento seleccionado ("definitions"). No se detallan datos de entrenamiento, composición del dataset, método de ajuste (SFT, RLHF, DPO) ni resultados de evaluación. El repositorio no registra descargas ni interacciones en el momento de redactar esta ficha.

Por su tamaño (aproximadamente 4.660 millones de parámetros) y su licencia Apache 2.0, el modelo resulta relevante para quienes buscan un checkpoint multimodal ligero, desplegable en hardware de consumo, con permisividad para uso comercial. No obstante, la ausencia de documentación técnica y de benchmarks obliga a validarlo empíricamente antes de considerarlo en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (heredada de Qwen3.5-4B); detalles internos no disponibles |
| Parámetros totales | 4.659.865.088 (≈4,66 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen3.5-4B, un transformer multimodal de la familia Qwen3.5 orientado a entradas de imagen y texto. La model card no aporta información sobre la arquitectura interna (número de capas, dimensión oculta, mecanismo de atención, codificador visual) más allá de la referencia al modelo base. Tampoco se especifica si el ajuste fino fue supervisado, por preferencias o mediante otro procedimiento.

La única indicación sobre el entrenamiento es la mención a un "brazo de estudio de procedimiento" con la etiqueta "definitions", lo que sugiere que el checkpoint forma parte de un experimento comparativo entre variantes de ajuste. No se publican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas como RLHF o DPO. Tampoco se documentan innovaciones técnicas propias del ajuste.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen3.5-4B.
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`), lo que permite tareas de descripción de imágenes y respuesta a preguntas visuales.
- Modo de razonamiento extendido disponible pero desactivado por defecto, según la model card.
- Soporte de tool calling / function calling: no disponible en la documentación.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentación.
- Capacidades multilingües: no disponible; el repositorio no declara idiomas.
- Capacidades especiales (visión, audio, thinking mode): visión confirmada por la pipeline; audio no disponible; etiquetas think mencionadas en la model card como desactivadas por defecto.

## Casos de uso

- Descripción automática de imágenes: el modelo puede recibir una imagen y generar una descripción textual, útil para accesibilidad, catalogación de imágenes o generación de metadatos en bibliotecas digitales.
- Respuesta a preguntas visuales (VQA): adecuado para asistentes que responden sobre el contenido de una imagen, como soporte técnico con capturas de pantalla o análisis de documentos escaneados.
- Asistente conversacional multimodal: al heredar la naturaleza conversacional de Qwen3.5-4B, puede gestionar diálogos multi-turno combinando texto e imagen, por ejemplo en atención al cliente con adjuntos gráficos.
- Prototipado e investigación: su tamaño contenido (≈4,66 mil millones de parámetros) y licencia Apache 2.0 lo hacen apto para experimentación académica y validación de pipelines multimodales sin coste de licencia.
- Despliegue en hardware de consumo: con cuantización adecuada, puede ejecutarse en GPU de gama alta para consumidores, lo que facilita demos locales y entornos de desarrollo sin infraestructura en la nube.
- Extracción de información de imágenes: útil para tareas de OCR asistido o interpretación de gráficos y tablas en imágenes, siempre que se valide su precisión empíricamente dada la falta de benchmarks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en bf16/fp16, aproximadamente 9,3 GB solo para los pesos (el repositorio ocupa 9,3 GB); con cuantización a 8 bits, en torno a 5 GB; a 4 bits, alrededor de 3 GB. Estas cifras son estimaciones por tamaño de parámetros, no datos publicados por el autor.
- GPU recomendadas: A100, H100 o L40S para inferencia en precisión completa con lotes grandes; RTX 4090 (24 GB) o RTX 3090 (24 GB) para bf16 con margen suficiente.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en cuantización de 8 bits, y en tarjetas con 8 GB en cuantización de 4 bits (estimación).
- Opciones de despliegue: transformers (soporte nativo declarado); vLLM, llama.cpp, Ollama y TGI no están confirmados en la documentación, por lo que su compatibilidad debe verificarse. Para cuantización GGUF sería necesario convertir los pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Multimodal | Disponibilidad |
|---|---|---|---|---|---|
| sys-one-qwen3.5-4b-v2 | ≈4,66 B | no disponible | Apache 2.0 | Sí (image-text-to-text) | Hugging Face |
| Qwen/Qwen3.5-4B (base) | ≈4 B (según denominación) | no disponible | Apache 2.0 (heredada) | Sí | Hugging Face |
| Alternativas de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre este ajuste y el modelo base ni con otras alternativas, por lo que la comparativa se limita a parámetros y licencia.

## Limitaciones y advertencias

- Ausencia total de documentación técnica: no se especifican datos de entrenamiento, hiperparámetros, composición del dataset ni metodología de ajuste, lo que impide evaluar su calidad de forma rigurosa.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en tareas estándar (MMLU, HumanEval, GSM8K, VQA), por lo que cualquier afirmación sobre su capacidad debe validarse empíricamente.
- Riesgo de alucinación: inherente a los modelos generativos; sin evaluación específica, no puede acotarse su magnitud.
- Sesgos conocidos: no documentados; al derivar de Qwen3.5-4B, podría heredar los sesgos del modelo base, pero no se han publicado análisis al respecto.
- Idiomas soportados no declarados: no puede garantizarse un rendimiento adecuado en castellano u otros idiomas sin pruebas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución, siempre que se conserve el aviso de licencia y se indiquen los cambios; no obstante, conviene revisar las condiciones del modelo base Qwen3.5-4B por si impusieran términos adicionales.
- Repositorio sin tracción: cero descargas y cero interacciones en el momento de la consulta, lo que reduce la probabilidad de que haya sido validado por la comunidad.
- Modo de razonamiento desactivado por defecto: si se requiere razonamiento extendido, habrá que activarlo explícitamente, y no se documenta cómo hacerlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/achu-mohith/sys-one-qwen3.5-4b-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
