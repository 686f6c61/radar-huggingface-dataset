# HDCharles/Qwen4-35B-A3B-MXFP4-Experts-FP8Dynamic

## Resumen

Qwen4-35B-A3B-MXFP4-Experts-FP8Dynamic es un checkpoint cuantizado del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario HDCharles en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una conversión de pesos orientada a reducir el coste de memoria y acelerar la inferencia manteniendo la estructura MoE del original. El modelo base es un transformer de mezcla de expertos (MoE) de la familia Qwen4, con 40.717.134.483 parámetros totales almacenados en safetensors y una ventana de contexto que no se detalla en la información disponible.

La aportación concreta de este checkpoint es una receta de cuantización híbrida: las proyecciones de los expertos enrutados (gate, up y down de cada experto del bloque MoE) se cuantizan a MXFP4, mientras que el resto de capas lineales elegibles —incluidas las proyecciones del experto compartido— se cuantizan a FP8_DYNAMIC. Las normas, embeddings, el gate del experto compartido, las hyper-connections, los módulos visuales, el MTP y el lm_head permanecen en BF16. La cuantización se realizó con LL Compressor mediante GPTQ con observadores imatrix_mse.

Es relevante para desarrolladores que quieran desplegar un MoE de ~40.000 millones de parámetros en hardware con memoria limitada: el uso de MXFP4 en los expertos reduce drásticamente el peso de la parte dominante del modelo, y FP8_DYNAMIC en el resto mantiene la precisión de las capas densas. El repo ocupa 64,9 GB y la licencia es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4MoeForConditionalGeneration) |
| Parametros totales | 40.717.134.483 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (expertos enrutados) + FP8_DYNAMIC (resto de lineales); BF16 en normas, embeddings, gate del experto compartido, hyper-connections, visual, MTP y lm_head |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con atención estándar y bloques MoE que incluyen expertos enrutados y un experto compartido. El checkpoint cuantizado conserva la topología original; la receta de LL Compressor aplica GPTQ con block_size 128, dampening_frac 0.01 y actorder estático, calibrando sobre 256 muestras del dataset `perfectblend` con max_seq_length 512 y `moe_calibrate_all_experts=True` para cubrir todos los expertos enrutados. Los observadores de pesos usan imatrix_mse con parámetros específicos por esquema (grid exponencial de 200 puntos para MXFP4, grid lineal de 100 puntos para FP8).

Una innovación destacable del proceso es el tratamiento diferenciado del MTP (multi-token prediction): tras guardar los pesos cuantizados, se ejecuta un script de stitching que deja los tensores MTP sin cuantizar y los refresca desde una revisión upstream concreta. Además, la receta excluye explícitamente del proceso de cuantización el lm_head, los módulos visuales, las hyper-connections, el gate del experto compartido y los embeddings ngram, que permanecen en BF16. No se aplica cuantización de KV-cache. No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset original ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento: hereda las capacidades del modelo base Qwen4-35B-A3B, aunque la cuantización puede introducir pequeñas degradaciones de precisión no cuantificadas en la información disponible.
- Generación de código y matemáticas: esperable por la familia Qwen4, pero sin datos de benchmarks publicados en este checkpoint.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible; depende de las capacidades del modelo base.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: no disponibles; el modelo base Qwen4 suele ser multilingüe, pero no se detalla en esta ficha.
- Capacidad visual: el checkpoint conserva los módulos visuales en BF16, lo que sugiere que el modelo base podría ser multimodal, aunque no se confirma.
- Modo thinking: no disponible en la información proporcionada.
- MTP (multi-token prediction): los tensores MTP se mantienen en BF16 y se refrescan desde upstream, lo que preserva esta capacidad si el modelo base la soporta.

## Casos de uso

- Despliegue de un MoE de ~40.000 millones de parámetros en GPUs con memoria limitada: la combinación de MXFP4 en expertos y FP8_DYNAMIC en el resto reduce el peso del modelo respecto a BF16, permitiendo servir el modelo en configuraciones de una o dos GPUs de 80 GB según el grado de paralelismo.
- Servicio de generación de texto en producción con vLLM o TGI: al usar safetensors con compressed-tensors, el checkpoint es compatible con motores de inferencia que soportan cuantización MXFP4/FP8, lo que facilita su integración en pipelines existentes.
- Investigación sobre cuantización de MoE: el repositorio incluye el script completo de cuantización (`quantization_recipe.py`) y el stitcher de MTP, lo que lo convierte en una referencia reproducible para estudiar el impacto de MXFP4 en expertos frente a FP8 en capas densas.
- Evaluación comparativa de precisión: útil para medir la degradación de calidad de un MoE cuantizado frente al modelo base BF16 en tareas de razonamiento, código y matemáticas, aunque no se publican resultados en esta ficha.
- Prototipado de asistentes conversacionales de contexto largo: si el modelo base soporta una ventana amplia, el checkpoint permite desplegar conversaciones multi-turno con menor huella de memoria, aunque la longitud de contexto no está confirmada.
- Fine-tuning con QLoRA o adaptadores sobre la base cuantizada: la estructura compressed-tensors y la licencia Apache 2.0 permiten experimentar con adaptación eficiente en parámetros sobre un MoE de gran tamaño.
- Experimentación con MTP en decodificación especulativa: al mantener los tensores MTP en BF16, el checkpoint permite probar técnicas de predicción multi-token en un modelo cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 64,9 GB, por lo que se necesita al menos esa cantidad de memoria para cargar los pesos completos; con overhead de activaciones y KV-cache, se recomienda un mínimo de 80 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU con RTX 4090 (24 GB) mediante paralelismo de tensor o offloading.
- Cabe en consumer GPU: no en una sola RTX 4090; sí en configuraciones de 2-4 RTX 4090 con paralelismo, o en una RTX 6000 Ada / L40S de 48 GB con cuantización adicional u offloading.
- Opciones de despliegue: vLLM, TGI y motores compatibles con compressed-tensors y cuantización MXFP4/FP8. llama.cpp y Ollama no se confirman para este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MXFP4-Experts-FP8Dynamic | 40.717.134.483 | no disponible | MXFP4 + FP8_DYNAMIC | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | ~40.700 millones | no disponible | BF16 | Apache 2.0 (presumible) | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros checkpoints cuantizados comparables del mismo modelo base ni de modelos de tamaño similar con los que contrastar rendimiento.

## Limitaciones y advertencias

- La cuantización MXFP4 en expertos y FP8_DYNAMIC en capas densas puede degradar la precisión respecto al modelo base BF16; no se publican evaluaciones que cuantifiquen esa pérdida.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria de su calidad.
- No se detalla la longitud de contexto soportada ni los idiomas; no se debe asumir el comportamiento del modelo base sin verificación.
- El proceso de cuantización depende de una revisión concreta del modelo base y de un commit específico de LL Compressor (PR #3554), lo que puede afectar a la reproducibilidad.
- Los tensores MTP se refrescan desde una revisión upstream distinta a la del modelo base, lo que introduce una dependencia adicional que conviene auditar.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen4-35B-A3B antes de uso comercial.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas para este checkpoint.
- No se aplica cuantización de KV-cache, por lo que el ahorro de memoria se limita a los pesos y no a las activaciones en contexto largo.
- El uso de `trust_remote_code=True` en el procesador implica ejecutar código del repositorio; conviene revisarlo antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/HDCharles/Qwen4-35B-A3B-MXFP4-Experts-FP8Dynamic
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio LL Compressor: https://github.com/vllm-project/llm-compressor
- PR de LL Compressor #3554: https://github.com/vllm-project/llm-compressor/pull/3554
- Script de cuantización: https://huggingface.co/HDCharles/Qwen4-35B-A3B-MXFP4-Experts-FP8Dynamic/blob/main/quantization_recipe.py
- Script de stitching MTP: https://huggingface.co/HDCharles/Qwen4-35B-A3B-MXFP4-Experts-FP8Dynamic/blob/main/stitch_latest_mtp.py
