# 0xmiracle/Qwen3-Reranker-4B-ONNX

## Resumen

Qwen3-Reranker-4B-ONNX es una conversión a formato ONNX del modelo de reranking Qwen/Qwen3-Reranker-4B, publicada por el usuario 0xmiracle. El modelo original, desarrollado por el equipo Qwen de Alibaba, es un reranker de 4.000 millones de parámetros basado en la arquitectura Qwen3, diseñado para ordenar documentos por relevancia respecto a una consulta en pipelines de recuperación de información (RAG, motores de búsqueda, etc.).

Esta versión ONNX mantiene los pesos del modelo base sin cambios salvo el formato y la cuantización weight-only a 8 y 4 bits mediante `MatMulNBits` de ONNX Runtime. El objetivo es reducir el consumo de memoria en CPU: el modelo en fp32 requiere unos 17,6 GB de RAM en ONNX Runtime (que convierte los pesos fp16 a fp32), mientras que la versión de 8 bits necesita unos 6,8 GB y la de 4 bits alrededor de 3,3 GB, con diferencias mínimas en las puntuaciones de relevancia.

Es relevante para desarrolladores que necesitan desplegar un reranker de calidad en entornos sin GPU o con memoria limitada, ya que permite ejecutar un modelo de 4B en CPU con ONNX Runtime manteniendo un ordenamiento prácticamente idéntico al del modelo en precisión completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), exportado a ONNX con `text-generation-with-past` |
| Parametros totales | 4B (según el modelo base Qwen3-Reranker-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Weight-only 8-bit y 4-bit (`com.microsoft.MatMulNBits`, block_size=32, simétrico); activaciones en fp32 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model_q8.onnx` + `.data`, `model_q4.onnx` + `.data`) |

## Arquitectura y entrenamiento

El modelo es una conversión del Qwen3-Reranker-4B oficial (revisión `22e683669bc0f0bd69640a1354a6d0aebcfeede5`), que emplea una arquitectura transformer decoder-only de la familia Qwen3. La conversión se realizó con `optimum-cli export onnx --task text-generation-with-past --opset 18` en fp32 (optimum-onnx 0.1.0, transformers 4.57.6), seguida de cuantización con `MatMulNBitsQuantizer` (onnxruntime 1.32) a 8 y 4 bits con block_size=32.

El modelo puntúa pares consulta-documento: se formatea la entrada con el prompt del Qwen3-Reranker, se ejecuta el modelo y se toman los logits de los tokens `yes` y `no` en la última posición, calculando `score = sigmoid(logit_yes - logit_no)`. Los detalles de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Reranking de documentos: ordena una lista de documentos por relevancia respecto a una consulta.
- Puntuación continua de relevancia mediante `sigmoid(logit_yes - logit_no)`.
- Integración en pipelines RAG y motores de búsqueda como etapa de reordenamiento tras la recuperación inicial.
- Ejecución en CPU con ONNX Runtime gracias a la cuantización weight-only.
- Inferencia con `past_key_values` vacíos (no se aprovecha caché KV en la exportación actual).
- Soporte de tool calling, agentes, visión, audio o modo thinking: no disponible en la información proporcionada (el modelo está orientado exclusivamente a text-ranking).

## Casos de uso

- Reranking en pipelines RAG: tras recuperar los 50-100 candidatos con un retriever vectorial, el modelo reordena los documentos por relevancia antes de pasarlos al LLM generador, mejorando la precisión de las respuestas.
- Búsqueda empresarial en CPU: desplegar el modelo en servidores sin GPU usando la versión de 8 bits (6,8 GB de RAM) o 4 bits (3,3 GB) para reordenar resultados de búsqueda interna.
- Atención al cliente con base de conocimiento: reordenar artículos de ayuda relevantes a la consulta del usuario antes de generar la respuesta, con latencia controlada en infraestructura CPU.
- Filtrado de resultados en motores de búsqueda documental: puntuar y ordenar fragmentos de documentos legales o técnicos según su relevancia a una consulta concreta.
- Evaluación de calidad de recuperación: usar las puntuaciones del modelo para medir y comparar el rendimiento de distintos retrievers en experimentos offline.
- Sistemas de recomendación de contenido textual: ordenar noticias, artículos o publicaciones según su afinidad con el perfil o consulta del usuario.
- Prototipado en entornos con recursos limitados: validar un pipeline de reranking en portátiles o contenedores con poca memoria antes de escalar a GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card reporta métricas de fidelidad de la cuantización: en un conjunto de prueba pequeño, las puntuaciones de la versión de 8 bits difieren de la exportación fp32 en 0,003 de media (0,018 como máximo) con rankings idénticos; la versión de 4 bits difiere en 0,036 de media (0,44 como máximo).

## Requisitos de hardware

- VRAM/RAM para inferencia en CPU (ONNX Runtime): fp32 ~17,6 GB; 8 bits ~6,8 GB; 4 bits ~3,3 GB.
- GPU recomendadas: no disponible en la información proporcionada; el modelo está orientado a ejecución en CPU con ONNX Runtime.
- Cabe en GPU consumer: no disponible (la conversión está pensada para CPU; no se documenta despliegue en GPU).
- Opciones de despliegue: ONNX Runtime (librería `onnxruntime`), con los ficheros `model_q8.onnx` o `model_q4.onnx` y sus ficheros `.data` asociados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 0xmiracle/Qwen3-Reranker-4B-ONNX | 4B | No disponible | ONNX (8/4 bits) | Apache-2.0 | Hugging Face (30 descargas) |
| Qwen/Qwen3-Reranker-4B | 4B | No disponible | Safetensors (fp16/fp32) | Apache-2.0 | Hugging Face (modelo base oficial) |
| Alternativas de reranking de otros proveedores | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada es con el modelo base oficial Qwen/Qwen3-Reranker-4B, del que esta versión es una conversión ONNX cuantizada con rankings idénticos en 8 bits.

## Limitaciones y advertencias

- La cuantización a 4 bits introduce desviaciones de hasta 0,44 en las puntuaciones individuales, lo que puede alterar el orden en casos límite.
- El modelo está orientado exclusivamente a reranking; no es un modelo generativo general.
- La exportación actual no aprovecha la caché KV (`past_key_values` vacíos), lo que puede afectar la latencia en documentos largos.
- No se documentan idiomas soportados ni longitud de contexto máxima en la información disponible.
- Licencia Apache-2.0: permite uso comercial con atribución y cumplimiento de los términos.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; al ser un reranker, el riesgo se manifiesta como ordenamientos sesgados o puntuaciones poco calibradas.
- El repositorio tiene solo 30 descargas y 0 likes, por lo que la validación comunitaria es limitada; se recomienda verificar la conversión frente al modelo base antes de usarla en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/0xmiracle/Qwen3-Reranker-4B-ONNX
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3-Reranker-4B
- Documentación de ONNX Runtime: https://onnxruntime.ai/
- Herramienta optimum-onnx: https://huggingface.co/docs/optimum/exporters/onnx/overview
