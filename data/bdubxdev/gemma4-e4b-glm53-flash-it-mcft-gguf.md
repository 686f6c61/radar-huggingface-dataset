# bdubxdev/Gemma4-E4B-GLM53-Flash-it-MCFT-GGUF

## Resumen

DeepGLM Gemma4 E4B GLM53-Flash it MCFT es un ajuste fino (fine-tune) del modelo multimodal google/gemma-4-E4B-it, publicado por el usuario bdubxdev bajo la colección "motorclaw-finetunes". El modelo se ha entrenado mediante LoRA (r=32, alpha=64, posteriomente fusionado) sobre el conjunto de destilación GLM-5.3-Flash-Distill-MCFT-Dataset, en el que GLM-5.3-Flash actúa como profesor. El objetivo es transferir capacidades de razonamiento y conversación del modelo profesor a una variante de 4B efectivos, más ligera y rápida.

El resultado se distribuye exclusivamente en formato GGUF, con una escalera de cuantizaciones que va desde 2 bits (4,41 GB) hasta 16 bits (15,05 GB), más un proyector multimodal separado (mmproj, 992 MB) que habilita la capacidad de visión. El modelo base conserva su naturaleza multimodal, de modo que sin cargar el mmproj el modelo funciona únicamente como texto.

La relevancia de esta ficha es doble: por un lado, documenta un ajuste fino de destilación sobre una arquitectura Gemma 4 de nueva generación; por otro, advierte de que se trata de una publicación con cero descargas y cero likes, sin benchmarks publicados, con licencia "other" y con información técnica muy limitada más allá de la model card. Es un artefacto experimental, no un modelo validado para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base google/gemma-4-E4B-it); ajuste fino LoRA fusionado |
| Parametros totales | 7.518.069.290 (7,52 B) |
| Parametros activos | no disponible (la nomenclatura E4B sugiere 4B efectivos, sin confirmación oficial) |
| Longitud de contexto | 4096 tokens durante el entrenamiento; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K (GGUF) |
| Idiomas soportados | no disponible (no se declaran idiomas en la model card) |
| Licencia | other (heredada del modelo base; condiciones concretas no especificadas) |
| Formato de pesos | GGUF (safetensors solo como referencia del modelo base) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un transformer multimodal con capacidad de visión. Sobre él se aplicó un ajuste fino supervisado con LoRA de rango 32 y alpha 64, que posteriormente se fusionó en los pesos base. El entrenamiento usó el dataset GLM-5.3-Flash-Distill-MCFT-Dataset (4324 filas), con 2 épocas, tasa de aprendizaje 2e-4 con decaimiento coseno, contexto de 4096 tokens y un holdout de evaluación de 50 filas. El profesor de destilación fue GLM-5.3-Flash.

La pérdida de evaluación reportada en el holdout de 50 filas es de 1,156, y el autor indica que el modelo superó un "reasoning gate" en el pod de entrenamiento. No se documentan detalles sobre la composición del dataset más allá del número de filas, ni sobre si hubo RLHF o DPO adicionales. Tampoco se especifica la innovación arquitectónica propia de la familia Gemma 4 (más allá de la etiqueta E4B), por lo que cualquier dato al respecto debe consultarse en la model card del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base instruct.
- Razonamiento y destilación de trazas del profesor GLM-5.3-Flash (etiquetas think, según la naturaleza del dataset de destilación).
- Capacidad multimodal de visión si se carga el proyector gemma-4-E4B-it.BF16-mmproj.gguf junto con cualquier cuantización; sin él, el modelo es solo texto.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente, aunque el ajuste de destilación apunta a razonamiento.
- Capacidades multilingües: no disponibles; no se declaran idiomas.
- Compatible con endpoints (tag endpoints_compatible) y con el ecosistema transformers/llama.cpp.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: la cuantización Q4_K_M (5,33 GB) permite ejecutar el modelo en GPUs de 16-24 GB de VRAM con contexto corto, útil para prototipos de asistentes conversacionales.
- Experimentación con destilación: sirve como referencia para estudiar cómo se transfieren trazas de razonamiento de un profesor grande (GLM-5.3-Flash) a un modelo de 4B efectivos, comparando la pérdida de holdout (1,156) con otras variantes de la colección.
- Asistente de texto en local con llama.cpp u Ollama: al ser GGUF, se integra en pipelines de inferencia CPU/GPU sin dependencias de la nube, adecuado para entornos con requisitos de privacidad.
- Tareas multimodales ligeras (descripción de imágenes, VQA básico) cargando el mmproj de 992 MB junto con una cuantización de 4-5 bits, siempre que la VRAM lo permita.
- Evaluación comparativa de cuantizaciones: la escalera de 2 a 16 bits permite medir la degradación de calidad en tareas de razonamiento a medida que baja la precisión, un caso de uso metodológico concreto.
- Base para nuevos ajustes finos: al estar publicado como GGUF y con licencia "other", puede servir de punto de partida para experimentos de la comunidad, aunque la licencia debe revisarse antes de cualquier uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es la pérdida de evaluación de 1,156 sobre un holdout de 50 filas del dataset de destilación, que no es comparable con métricas estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada según la model card: 2 bits ~16 GB (contexto corto), 3 bits ~16 GB, 4 bits ~16-24 GB, 5 bits ~24 GB, 6 bits ~32 GB, 8 bits ~48 GB, F16 como referencia de precisión completa.
- Visión: añadir ~1 GB adicional por el mmproj (992 MB).
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones de 4-5 bits; A100/H100 (40-80 GB) para 8 bits y F16.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) con Q4_K_M o Q5_K_M; en GPUs de 16 GB con Q2_K/Q3_K_M y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio (según la model card); compatibilidad con vLLM o TGI no confirmada para GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| DeepGLM Gemma4 E4B GLM53-Flash it MCFT | 7,52 B totales (4B efectivos) | 4096 en entrenamiento | GGUF | other | Ajuste de destilación, sin benchmarks |
| google/gemma-4-E4B-it (base) | 7,52 B totales (4B efectivos) | no disponible | safetensors | Gemma (other) | Modelo original multimodal, sin destilación |
| DeepGLM-R1-5.3-FlashDistill-Qwen3-8B-MCFT | 8 B (aprox.) | no disponible | GGUF | no disponible | Publicación hermana del mismo autor sobre Qwen3-8B |

No se dispone de datos de rendimiento comparativo entre estas variantes; la comparación se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- Modelo con cero descargas y cero likes: no hay validación comunitaria ni evidencia de uso en producción.
- Sin benchmarks publicados: no se puede afirmar su calidad relativa frente al modelo base ni frente a alternativas.
- Licencia "other" heredada del modelo base Gemma: es imprescindible revisar los términos de Gemma antes de cualquier uso comercial; la model card no aclara restricciones adicionales.
- Riesgo de alucinación y de sobreajuste al estilo del profesor GLM-5.3-Flash, dado el tamaño reducido del dataset (4324 filas, 2 épocas).
- Contexto de entrenamiento limitado a 4096 tokens: el rendimiento en ventanas más largas no está garantizado.
- Idiomas no declarados: no hay garantía de calidad multilingüe más allá de lo que herede el modelo base.
- La capacidad de visión requiere cargar el mmproj por separado; sin él, el modelo es solo texto y puede confundir a quien espere multimodalidad por defecto.
- El repositorio ocupa 49,6 GB, lo que implica una descarga considerable si se quieren todas las cuantizaciones.
- Fecha de creación y actualización (diciembre de 2026) y nomenclatura de modelos (Gemma 4, GLM-5.3) no verificables de forma independiente en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bdubxdev/Gemma4-E4B-GLM53-Flash-it-MCFT-GGUF
- Dataset de destilación: https://huggingface.co/datasets/bdubxdev/GLM-5.3-Flash-Distill-MCFT-Dataset
- Colección motorclaw-finetunes: https://huggingface.co/collections/bdubxdev/motorclaw-finetunes-6a6ecf03beba8a409455bdb3
- Publicación hermana (Qwen3-8B): https://huggingface.co/bdubxdev/DeepGLM-R1-5.3-FlashDistill-Qwen3-8B-MCFT-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
