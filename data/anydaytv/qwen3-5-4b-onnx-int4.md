# anydaytv/qwen3.5-4b-onnx-int4

## Resumen

`anydaytv/qwen3.5-4b-onnx-int4` es una copia cuantizada en INT4 y en formato ONNX del componente de texto del modelo base `Qwen/Qwen3.5-4B`, publicado por el usuario anydaytv. No es un modelo nuevo: es una conversión a ONNX Runtime GenAI pensada para ejecutar el modelo base en el runtime "Beethoven", con los grafos y pesos ajustados para CPU y para tarjeta gráfica. Todo el crédito del modelo subyacente corresponde al equipo Qwen.

La conversión elimina el codificador visual y la capa de draft-token del modelo original, de modo que solo queda la parte de texto. Los pesos están cuantizados a INT4 en bloques de 32, con las escalas de cada bloque optimizadas mediante búsqueda en lugar de usar el redondeo por defecto del exportador. El repositorio ocupa 2,4 GB y se distribuye bajo licencia Apache-2.0.

Es relevante ahora porque demuestra un flujo de exportación a ONNX Runtime GenAI con precisión mixta (INT4 para pesos, FP32 en el grafo de CPU y FP16 con logits en FP32 en el grafo de GPU) y porque el modelo base incluye capa de draft-token, lo que apunta a decodificación especulativa en el original, aunque esa capa no se conserva en esta copia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (parte de texto del modelo base; el codificador visual y la capa de draft-token se excluyen) |
| Parametros totales | 4B en el modelo base; el repo ONNX INT4 ocupa 2,4 GB |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 en bloques de 32 con escalas optimizadas por búsqueda; tablas rotatorias sin cuantizar; grafo de CPU en FP32; grafo de GPU en FP16 con logits en FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (fichero LICENSE del repositorio base, copiado byte a byte) |
| Formato de pesos | ONNX Runtime GenAI (`genai/model.onnx`, `genai/model_card.onnx`, `genai/model.onnx.data`) + `tokenizer.json` y `tokenizer_config.json` |

## Arquitectura y entrenamiento

El modelo subyacente es `Qwen/Qwen3.5-4B` (revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`). Esta copia conserva únicamente la parte de texto: se descartan el codificador visual y la capa de draft-token. Los pesos se exportan con `onnxruntime-genai` 0.15.2 en INT4 con `block_size=32`, `prune_lm_head=true`, `shared_embeddings=true` y `accuracy_level=4`, excluyendo de la cuantización los nodos `Gather` de las cachés de seno y coseno de `rotary_emb`.

La innovación técnica de esta conversión está en tres pasos de posprocesado: una búsqueda de escalas por bloque en lugar del redondeo del exportador, un grafo de tarjeta (`model_card.onnx`) que opera en 16 bits con logits en 32 bits y una búsqueda de tokens reescrita con operadores estándar porque el operador de tarjeta para tablas INT4 lee mal esta tabla. Ambos grafos comparten el mismo fichero de pesos (`model.onnx.data`, 2,43 GB). No se dispone de datos de entrenamiento, composición del dataset ni de si el modelo base usó RLHF o DPO.

## Capacidades

- No se detallan capacidades específicas en la información disponible; al ser una exportación de la parte de texto de `Qwen/Qwen3.5-4B`, heredaría las del modelo base.
- Generación de texto (inferida por tratarse de la parte de texto del modelo base).
- Capacidades de visión: no disponibles en esta copia, ya que el codificador visual fue eliminado.
- Decodificación especulativa: no disponible en esta copia, ya que la capa de draft-token fue eliminada.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia local en CPU con ONNX Runtime GenAI: el grafo `genai/model.onnx` está pensado para procesador y ejecuta en 32 bits con pesos INT4, lo que permite desplegar un modelo de 4B en equipos sin GPU.
- Inferencia en GPU con precisión reducida: el grafo `genai/model_card.onnx` opera en 16 bits con logits en 32 bits, adecuado para tarjetas gráficas con poca memoria.
- Integración en la aplicación Beethoven: es el propósito explícito del autor, que publica esta copia fijada por revisión para ese runtime; garantiza reproducibilidad al tener hashes SHA-256 de todos los ficheros.
- Despliegue embebido con ONNX Runtime 1.27: al ser un único fichero de pesos compartido por dos grafos, simplifica el empaquetado en entornos con ONNX Runtime como única dependencia.
- Evaluación de cuantización INT4 con escalas optimizadas: útil como referencia para comparar la búsqueda de escalas por bloque frente al redondeo por defecto del exportador en modelos de 4B.
- Reproducción del pipeline de exportación: la model card incluye los comandos completos con `run_genai_builder.py` y los scripts `onboard_round_weights.py`, `onboard_card_graph.py`, `onboard_logits32.py`, `onboard_plain_table.py` y `onboard_one_weights.py`, replicables para otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero de pesos `genai/model.onnx.data` ocupa 2,43 GB; con pesos INT4 de 4B parámetros y escalas por bloque de 32, el peso efectivo ronda los 2,5-3 GB en memoria, más la caché KV (longitud de contexto no disponible).
- GPU recomendadas: no se indican modelos concretos; el grafo de tarjeta (`model_card.onnx`) está indicado para GPU en FP16 con logits FP32.
- Encaje en GPU de consumo: previsiblemente sí en tarjetas con 8 GB o más, aunque no hay confirmación en la información proporcionada.
- Opciones de despliegue: ONNX Runtime GenAI 1.27 (requerido para ejecutarlo según la model card), con grafos separados para CPU y GPU; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `anydaytv/qwen3.5-4b-onnx-int4` | 4B (base) | No disponible | Apache-2.0 | ONNX INT4 | Copia solo texto, sin codificador visual ni draft-token |
| `Qwen/Qwen3.5-4B` | 4B | No disponible | Apache-2.0 | Pesos originales | Original completo, con codificador visual y draft-token |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No se dispone de datos de alternativas en la información |

## Limitaciones y advertencias

- Es una copia de terceros y no la versión oficial; el autor recomienda usar el repositorio de Qwen para cualquier uso distinto de ejecutarlo en Beethoven.
- Elimina el codificador visual, por lo que no admite entrada de imágenes.
- Elimina la capa de draft-token, por lo que pierde la decodificación especulativa del modelo base.
- Los idiomas soportados y la longitud de contexto no están documentados en esta copia; hay que consultarlos en el repositorio base.
- La licencia Apache-2.0 se hereda del repositorio base y permite uso comercial, pero conviene verificar el fichero LICENSE adjunto.
- El modelo base incluye etiquetas think según el contexto de modelos Qwen3; no se documenta su comportamiento en esta cuantización.
- Riesgo de degradación por cuantización INT4: no hay benchmarks publicados que cuantifiquen la pérdida frente al modelo en precisión original.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria del artefacto.
- Requiere ONNX Runtime 1.27 y `onnxruntime-genai`; versiones anteriores pueden no cargar los grafos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anydaytv/qwen3.5-4b-onnx-int4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio Beethoven (scripts de exportación): no disponible (la model card menciona la carpeta `scripts/` del repositorio, sin enlace).
