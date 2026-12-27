# DeepNarra/Paham-Experimental

## Resumen
DeepNarra/Paham-Experimental es un modelo de lenguaje causal experimental en fase Stage-4 (`paham_stage4_open`) desarrollado por DeepNarra. Se trata de una arquitectura híbrida de tipo MoE (mixture of experts) con 1.008.730.574 parámetros únicos en FP32, de los cuales solo 74,4 millones están activos por token, lo que lo sitúa en la categoría de modelos eficientes con activación dispersa. Su ventana de contexto es de 2.048 tokens y está orientado a generación de texto conversacional en inglés.

El modelo destaca por su diseño MoE poco convencional: 23 macro-motores con 4 micro-expertos cada uno (92 sub-expertos) más un experto fundacional compartido persistente, activando un único experto por token. Combina capas base con atención multi-cabeza estándar y bloques abiertos con SDPA causal, RoPE y QK-Norm. El checkpoint publicado corresponde al `global_step=268048` (tag `v0.4.0-stage4-s268k`), con una capa overlay de entrenamiento periódico en `main` que aún no se ha fusionado en los pesos principales.

Es relevante ahora porque ejemplifica una línea de investigación abierta sobre MoE de activación ultra-dispersa con licencia Apache 2.0, aunque su naturaleza experimental y sus métricas publicadas (cross-entropy en `ultrachat_200k` de 2,77) indican que no está pensado para producción directa, sino como artefacto de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PahamStage4OpenModel (`model_type: paham_stage4_open`), híbrida: capas base con `nn.MultiheadAttention` + bloques abiertos con SDPA causal, RoPE y QK-Norm |
| Parametros totales | 1.008.730.574 (FP32, 402 tensores, 4.034.973.184 bytes en `model.safetensors`) |
| Parametros activos | 74.444.364 (74,4M) por token en texto |
| Longitud de contexto | 2.048 tokens (`max_position_embeddings = 2048`; `frozen_pos_len = 512`, `ext_pos_len = 1536`) |
| Tipos de cuantizacion | No disponible (los GGUF `TQ1_0` existentes son obsoletos y no corresponden a Stage-4) |
| Idiomas soportados | Inglés (tag `en`); la metadata de Hugging Face incluye también `multilingual` sin detalle |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), más `stage4_open_overlay.safetensors` no cargado automáticamente |

## Arquitectura y entrenamiento
El modelo tiene 6 capas totales (4 capas base más 2 bloques abiertos), con tamaño oculto de 768, tamaño intermedio de 1.536, 8 cabezas de atención y 8 cabezas KV. Los embeddings de palabras están atados (`tok_embeddings.weight == lm_head.weight`, `max_abs = 0.0`). La estructura MoE consta de 23 macro-motores × 4 micro-expertos = 92 sub-expertos, más un experto fundacional compartido persistente, con un único experto activo por token. El vocabulario es de 40.960 tokens BPE (`bos_token_id=1`, `eos_token_id=2`, `pad_token_id=3`, `model_max_length=2048`). No contiene pesos GLA ni Mamba-2.

El entrenamiento se realizó sobre el dataset `HuggingFaceH4/ultrachat_200k`, con formato de transcripción `User: {prompt}\nAssistant: `. El checkpoint publicado corresponde a `global_step=268048` (commit `32f83f9b79c4f8e85bd38a9fc7a675d32a4e1574`). Existe una capa overlay de entrenamiento periódico en `main` en el paso 415.177 que no está fusionada en `model.safetensors`; la model card advierte explícitamente que `modeling_paham_stage4.py` solo carga `model.safetensors`. Los estados del optimizador se han eliminado de los pesos publicados. No se detallan en la información disponible datos sobre RLHF, DPO ni composición ampliada del dataset.

## Capacidades
- Generación de texto causal en inglés con formato conversacional `User:/Assistant:`.
- Razonamiento y respuestas conversacionales básicas, evaluadas sobre trazas con etiquetas think en el conjunto interno del entrenador.
- Soporte de KV-Cache verificado hasta 2.048 tokens.
- Tokenizer con roundtrip exacto verificado en el formato de prompt conversacional.
- Capacidad multilingüe: la metadata incluye el tag `multilingual`, pero no hay evidencia detallada en la model card.
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio.
- No se documenta modo thinking explícito más allá de las trazas de evaluación con etiquetas think.

## Casos de uso
- Investigación sobre arquitecturas MoE de activación dispersa: el modelo permite estudiar el comportamiento de 92 sub-expertos con activación 1-de-N y comparar curvas de cross-entropy entre checkpoints (268k frente a 415k) en un entorno reproducible con licencia Apache 2.0.
- Experimentos académicos de eficiencia computacional: con 74,4M parámetros activos por token frente a 1.008M totales, sirve como banco de pruebas para medir el impacto de la dispersión en latencia y calidad en GPUs de gama media.
- Evaluación de técnicas de atención híbrida: al combinar capas con `nn.MultiheadAttention` clásica y bloques con SDPA causal, RoPE y QK-Norm, es útil para comparar estabilidad de entrenamiento y calidad de atención entre ambos tipos de bloque.
- Estudio de formatos conversacionales y tokenización: el roundtrip exacto verificado en `User:/Assistant:` y el vocabulario BPE de 40.960 tokens lo hacen adecuado para analizar cómo afecta el formato de prompt a la cross-entropy en `ultrachat_200k`.
- Reproducción de pipelines de evaluación: la model card publica métricas de CE en `test_sft` (`32×256`) y en trazas internas, lo que permite reproducir y auditar metodologías de evaluación de modelos conversacionales pequeños.
- Base para experimentos de fusión de overlays: la distinción entre `model.safetensors` (268k) y `stage4_open_overlay.safetensors` (415k) ofrece un caso práctico para investigar cómo fusionar checkpoints intermedios y medir regresiones (se documenta una regresión de +0,05201 en CE sobre las trazas internas).

## Benchmarks y rendimiento

| Evaluación | Checkpoint 268.048 | Checkpoint 415.177 (overlay) | Notas |
|---|---|---|---|
| `ultrachat_200k` `test_sft` (32×256), release anterior | 2,77237 CE | no disponible | Medición temprana |
| `ultrachat_200k` `test_sft` (32×256), comparación FP32 | 3,40654 CE | 3,40490 CE | Diferencia -0,00164 (empate) |
| `_HELD_OUT_VAL_TRACES` (12 trazas con etiquetas think, max 256) | 3,19237 CE | 3,24438 CE | Regresión +0,05201 en 415k |
| `stage4_training_state.json` `val_ce` | no disponible | 3,25928 (last), 3,16334 (best) | Sobre trazas internas del entrenador, no sobre `ultrachat_200k` |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en FP32: alrededor de 4 GB para los pesos (4.034.973.184 bytes en `model.safetensors`) más overhead de activaciones y KV-Cache para 2.048 tokens.
- El modelo cabe en GPUs de consumo con al menos 6-8 GB de VRAM en FP32 (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090); en GPUs de 4 GB sería ajustado.
- GPUs de datacenter (A100, H100) no son necesarias para inferencia dado el tamaño, pero pueden usarse para experimentos de entrenamiento o evaluación por lotes.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la vía documentada. No hay GGUF válido para Stage-4 (los `TQ1_0` existentes son obsoletos y no deben usarse). No se documenta soporte para vLLM, TGI, Ollama ni llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos/token | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| DeepNarra/Paham-Experimental | 1.008M | 74,4M | 2.048 | Apache 2.0 | Experimental, MoE 92 sub-expertos |
| No disponible | - | - | - | - | No se han proporcionado modelos comparables en la información |

No se dispone de datos de modelos alternativos en la información proporcionada para establecer una comparativa rigurosa.

## Limitaciones y advertencias
- Modelo experimental en fase Stage-4: no está validado para uso en producción.
- Contexto muy limitado (2.048 tokens), insuficiente para tareas de razonamiento de contexto largo o documentos extensos.
- Evaluación publicada limitada a cross-entropy en `ultrachat_200k` y trazas internas; no hay benchmarks estándar que permitan estimar capacidades reales.
- Los GGUF `TQ1_0` presentes en Hugging Face son obsoletos (solo 84 de 402 tensores coinciden con Stage-4) y no deben usarse ni enlazarse como pesos Stage-4.
- `modeling_paham_stage4.py` no carga automáticamente `stage4_open_overlay.safetensors`; es necesario gestionar manualmente la fusión si se quiere usar el checkpoint 415k.
- El checkpoint overlay 415k muestra una regresión de +0,05201 en CE sobre las trazas internas respecto a 268k, aunque empata en `ultrachat_200k`.
- Riesgo de alucinación no cuantificado; el modelo es pequeño y con entrenamiento limitado a un único dataset conversacional.
- Sesgos conocidos: no documentados en la información disponible.
- Soporte multilingüe declarado en metadata pero sin evidencia detallada; el entrenamiento se realizó sobre un dataset en inglés.
- Licencia Apache 2.0 permite uso comercial, pero la naturaleza experimental y la falta de benchmarks desaconsejan su uso en producción sin validación propia.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor del modelo.

## Enlaces
- Hugging Face: https://huggingface.co/DeepNarra/Paham-Experimental
- Tag del checkpoint: https://huggingface.co/DeepNarra/Paham-Experimental/tree/v0.4.0-stage4-s268k
- Organización DeepNarra: https://huggingface.co/DeepNarra
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
