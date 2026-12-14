# MBark286/OCC-RAG-0.6B-6bit-mlx

## Resumen

OCC-RAG-0.6B-6bit-mlx es una cuantización a 6 bits del modelo occ-ai/OCC-RAG-0.6B, publicada por el usuario MBark286 para su uso con MLX en Apple silicon. El modelo base es un transformer Qwen3 de 28 capas, hidden size 1.024, 16 cabezas de atención y 8 cabezas key-value de tamaño 128, con un vocabulario de 151.936 entradas y una ventana de contexto de 32.768 tokens. Su tarea específica es responder preguntas a partir de un conjunto de fuentes documentales, generando una traza estructurada con análisis de la consulta, análisis de las fuentes, razonamiento con citas y un veredicto, y decidiendo después si responde o se abstiene.

La relevancia de esta versión radica en que reduce el peso de los safetensors de 1.192.135.096 bytes a 484.446.856 bytes mediante cuantización afín de 6 bits con grupos de 64 valores, manteniendo las 113 matrices de normalización en bfloat16 y la capa de salida atada a los embeddings cuantizados. El objetivo declarado es ejecutar respuestas aumentadas por recuperación (RAG) en dispositivo, sobre Apple silicon, con MLX. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card advierte de que la salida es sensible a pequeñas diferencias numéricas en el prefill.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 (28 capas, hidden size 1.024, 16 cabezas de atención, 8 cabezas KV de tamaño 128) |
| Parámetros totales | 0,6B (según el nombre del modelo; el recuento no está verificado en la información disponible) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantización | 6 bits afín, grupos de 64 valores, escalas y sesgos en bfloat16; normalizaciones en bfloat16 |
| Idiomas soportados | Inglés (en) e italiano (it) según la model card; el modelo original lista inglés y ruso, ruso no probado por el autor de la cuantización |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), 484.446.856 bytes |
| Librería | mlx-lm 0.31.3 (mlx 0.32.2, mlx-metal 0.32.2, Python 3.12.0) |
| Vocabulario | 151.936 entradas |
| Cache KV | 114.688 bytes por token en bfloat16 (2 × 28 capas × 8 cabezas × 128 × 2 bytes) |
| Modelo base | occ-ai/OCC-RAG-0.6B, revisión 67d37d1d46661a2a401065d30478154290dab354 |
| Fecha de creación | 2026-12-14 |

## Arquitectura y entrenamiento

La red no se modifica respecto al modelo base: es un transformer Qwen3 de 28 capas con hidden size de 1.024, 16 cabezas de atención y 8 cabezas key-value de tamaño 128, lo que da una cache KV de 114.688 bytes por token en bfloat16. La cuantización afecta a las 197 matrices de pesos de las capas lineales y a los embeddings de tokens, que pasan de bfloat16 a cuantización afín de 6 bits con grupos de 64 valores, con escalas y sesgos en bfloat16. Las 113 matrices de normalización se mantienen en bfloat16 y la capa de salida sigue atada a los embeddings de tokens, ahora cuantizados. La conversión se realizó con `mlx_lm.convert --q-bits 6 --q-group-size 64` el 12 de diciembre de 2026 y se repitió el 14 de diciembre con los mismos pasos, obteniendo los tres ficheros convertidos byte a byte idénticos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La innovación destacable de esta versión es operativa: se añadió `"rope_theta": 1000000` en el nivel superior de `config.json` porque mlx-lm 0.31.3 lo lee ahí para Qwen3, mientras que el original lo tiene solo dentro de `rope_parameters` con el mismo valor. Además, mlx-lm copia los ids de fin de generación de `generation_config.json` a `eos_token_id` de `config.json` (151643, 151645 y 151683). El tokenizador, la plantilla de chat y la configuración de generación son los ficheros originales, byte a byte.

## Capacidades

- Respuesta a preguntas con fuentes: genera una traza estructurada con análisis de la consulta, análisis de las fuentes, razonamiento con citas y veredicto.
- Abstención: el modelo puede decidir no responder cuando las fuentes no sustentan una respuesta, emitiendo un estado entre las etiquetas de estado.
- Citación de fuentes: el razonamiento referencia las fuentes mediante el identificador de fuente correspondiente.
- Generación de texto conversacional con plantilla de chat propia que incluye etiquetas específicas para consulta, fuentes, análisis, respuesta y estado.
- Soporte de modo thinking desactivable mediante `enable_thinking=False` en la plantilla de chat.
- Multilingüe limitado: inglés e italiano verificados por el autor de la cuantización; el modelo original declara inglés y ruso.
- No se dispone de información sobre soporte de tool calling, function calling, agentes o razonamiento multi-paso fuera del flujo RAG descrito.

## Casos de uso

- Atención al cliente basada en documentación: el modelo recibe la pregunta del usuario y un conjunto de fragmentos de la base de conocimiento, y devuelve una respuesta con citas o se abstiene si los fragmentos no contienen la información. La ventana de 32.768 tokens permite incluir varios documentos largos en una sola consulta.
- Asistentes de búsqueda interna en empresa: integrado en un pipeline donde un recuperador selecciona pasajes y el modelo redacta la respuesta citando cada fuente por su identificador, lo que facilita la auditoría de las respuestas.
- Verificación de afirmaciones contra fuentes: el análisis de fuentes y el veredicto estructurado permiten usar el modelo para comprobar si una afirmación está respaldada por los documentos proporcionados, con abstención explícita cuando no lo está.
- Procesamiento en dispositivo en Apple silicon: al estar cuantizado a 6 bits y usar MLX, puede ejecutarse en portátiles con chip de la serie M sin depender de la nube, útil para datos sensibles que no deben salir del equipo.
- Resumen con trazabilidad: dado un conjunto de documentos, el modelo produce un razonamiento que cita las fuentes antes de la respuesta, lo que sirve para generar resúmenes auditables en flujos de revisión documental.
- Evaluación de sistemas RAG: la salida estructurada (análisis de consulta, análisis de fuentes, razonamiento, respuesta y estado) permite medir la calidad de la recuperación y la fidelidad de las respuestas en experimentos comparativos.
- Soporte en italiano e inglés: adecuado para bases documentales bilingües en esos dos idiomas, con la advertencia de que el ruso no fue probado en esta cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de pesos ocupa 484.446.856 bytes (aproximadamente 0,45 GB); con la cache KV de 114.688 bytes por token, una ventana completa de 32.768 tokens añadiría unos 3,76 GB en bfloat16. No se dispone de mediciones de memoria total en ejecución.
- GPU recomendadas: el modelo está orientado a Apple silicon mediante MLX; no se proporcionan datos para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: sí, en equipos Apple silicon; el autor realizó la conversión en un MacBook Air (M1) con macOS 27.0. No hay datos sobre otras GPU de consumo.
- Opciones de despliegue: mlx-lm 0.31.3 (con mlx 0.32.2 y mlx-metal 0.32.2). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor indica que `generate` decodifica de forma greedy y se detiene en los ids de fin de generación 151643, 151645 y 151683; en el ejemplo de la model card se generan 179 tokens con un máximo de 600.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OCC-RAG-0.6B-6bit-mlx | 0,6B | 32.768 | MLX safetensors 6 bits | MIT | Hugging Face (0 descargas) |
| occ-ai/OCC-RAG-0.6B (original) | 0,6B | 32.768 | safetensors bfloat16 (1,19 GB) | MIT | Hugging Face |
| Otros modelos Qwen3 de 0,6B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes ni con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Sensibilidad numérica: el autor advierte de que la salida es sensible a pequeñas diferencias numéricas; con los mismos pesos y el mismo prompt, cambiar solo el tamaño de chunk de prefill (`prefill_step_size`, 2048 por defecto en mlx-lm) alteró los tokens generados y en algunos casos el resultado.
- Idiomas: solo se verificaron inglés e italiano; el ruso que lista el modelo original no se probó.
- Recuento de parámetros no verificado: la información de Hugging Face indica explícitamente que el alcance del recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; el mecanismo de abstención y las citas mitigan el riesgo, pero no hay datos cuantitativos.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: MIT, permite uso comercial con atribución; no se detallan restricciones adicionales en la información disponible.
- Dependencia de MLX: el formato de pesos es específico de MLX y no es directamente portable a otros runtimes sin reconversión.
- Adopción nula: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MBark286/OCC-RAG-0.6B-6bit-mlx
- Modelo base: https://huggingface.co/occ-ai/OCC-RAG-0.6B
- Repositorio MLX: https://github.com/ml-explore/mlx
- Paper referenciado en las etiquetas (arxiv:2606.00683): https://arxiv.org/abs/2606.00683
