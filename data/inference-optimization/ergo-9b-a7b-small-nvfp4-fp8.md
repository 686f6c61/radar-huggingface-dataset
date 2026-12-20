# inference-optimization/Ergo-9B-A7B-small-NVFP4-FP8

## Resumen

Ergo-9B-A7B-small-NVFP4-FP8 es un checkpoint cuantizado en precisión mixta NVFP4/FP8 del modelo Ergo-9B-A7B-small, publicado por el usuario `inference-optimization`. Se trata de una versión reducida ("toy model") de la familia Ergo de Amazon, con arquitectura MoE de tipo `ErgoForCausalLM` (4 capas, 16 expertos por capa) y 7.450.100.784 parámetros en sus pesos completos según los metadatos del Hub. Su propósito declarado es exclusivamente probar la carga de checkpoints y la corrección de la inferencia en vLLM, no ofrecer capacidades útiles más allá de reproducir sus datos de entrenamiento de juguete.

La relevancia de esta ficha es técnica: documenta una receta de cuantización mixta concreta (expertos enrutados en NVFP4 W4A4 con GPTQ, atención y experto compartido en FP8 por bloques) aplicada con LLM Compressor y almacenada en formato `compressed-tensors`, pensada para ejecutarse sobre el kernel fusionado de MoE NVFP4 de FlashInfer en GPUs SM100. El checkpoint ocupa unos 16 GB frente a los ~22,4 GB del modelo BF16 de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ErgoForCausalLM, transformer MoE (4 capas, 16 expertos) |
| Parametros totales | 7.450.100.784 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `--max-model-len 1048576`) |
| Tipos de cuantizacion | NVFP4 (W4A4, FP4 E2M1 en grupos de 16 con escalas FP8 E4M3) en expertos enrutados; FP8 por bloques 128x128 (W8A8) en atención y experto compartido; capas sin cuantizar |
| Idiomas soportados | en |
| Licencia | amazon-ergo-open-weight-license ("other" en el Hub) |
| Formato de pesos | compressed-tensors (precisión mixta), safetensors; expertos enrutados como tensores 3D apilados por capa y proyección |

## Arquitectura y entrenamiento

El modelo es un MoE de 4 capas con 16 expertos por capa, con un experto compartido adicional por capa. La capa 0 tiene un MLP denso, mientras que las capas 1 a 3 contienen los expertos enrutados. Los expertos enrutados (`up_proj`, `down_proj`) se almacenan como tensores 3D apilados por capa y proyección, por ejemplo con forma `[16, 4096, 4096]`. Los routers, las normalizaciones, los embeddings, la LM head y el MLP denso de la capa 0 permanecen sin cuantizar.

La cuantización se realizó con LLM Compressor sobre una única NVIDIA B200, replicando la receta de RedHatAI/Ergo-NVFP4: GPTQ con el observador de pesos `nvfp4_expanded_imatrix` para los expertos enrutados, y FP8 por bloques con round-to-nearest para las proyecciones de atención (`wqkv`, `wo`) y el experto compartido. La calibración usó 2.048 muestras del dataset PerfectBlend (hasta 2.048 tokens cada una), enrutando cada token de calibración por todos los expertos para que los 16 expertos de cada capa recibieran estadísticas. Tras cuantizar, el modelo se reempaquetó de capas lineales por experto a la disposición 3D apilada antes de guardarse. No se dispone de información sobre datos de entrenamiento del modelo base, número de tokens, RLHF o DPO.

## Capacidades

- Generación de texto en inglés, con pipeline `text-generation`.
- Conversacional (tag `conversational` en el Hub).
- Soporte de arquitectura MoE con expertos enrutados y experto compartido.
- Capacidad declarada por el autor: ninguna utilidad real más allá de reproducir sus datos de entrenamiento de juguete; está pensado para validar carga de checkpoints e inferencia.
- Tool calling, agentes, razonamiento multi-paso, visión, audio, modo de pensamiento y capacidades multilingües: no disponible.

## Casos de uso

- Validación de la ruta de carga de checkpoints NVFP4/FP8 en vLLM: el modelo sirve como caso de prueba reducido para verificar que el loader de Ergo y la ruta fusionada de MoE NVFP4 cargan los tensores 3D apilados con las escalas correctas antes de pasar al modelo de tamaño completo.
- Pruebas de regresión de kernels FlashInfer: al ejecutarse sobre el kernel `trtllm_fp4_block_scale_moe` en GPUs SM100, permite comprobar que las salidas del kernel coinciden con las esperadas en un modelo pequeño y de ejecución rápida.
- Integración continua de pipelines de cuantización: el checkpoint, generado con LLM Compressor y `recipe.yaml`, sirve para validar que cambios en la receta (grupos de cuantización, listas de ignorados, nombres de tensores) producen checkpoints cargables.
- Pruebas de compatibilidad de nombres de tensores: el autor documenta dos revisiones con nombres planos y nombres con layout de serving (`layers.N.attention.wqkv`, `layers.N.feed_forward.gate_kernel`, `tok_embeddings`, `output`), por lo que el modelo permite verificar el mapeo entre ambas convenciones.
- Banco de pruebas de despliegue en una sola B200: el ejemplo de `vllm serve` con `--max-model-len 1048576` y `max_new_tokens` 4096 permite medir tiempos de arranque y consumo de memoria de la ruta NVFP4/FP8 en un entorno controlado.
- Referencia para desarrolladores que adaptan el loader de vLLM: el PR vllm-project/vllm#74510 (borrador) y este checkpoint permiten reproducir el problema y la solución de carga de expertos NVFP4 fusionados en 3D, que el loader de compressed-tensors de transformers no dequantiza.
- Evaluación de la pérdida de precisión de la receta mixta: comparando las salidas de este checkpoint con las del modelo BF16 de origen (Ergo-9B-A7B-small) se puede estimar el impacto de NVFP4 en expertos y FP8 en atención sobre un modelo de 4 capas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que es un modelo de juguete sin capacidades útiles más allá de reproducir sus datos de entrenamiento.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa unos 16 GB en disco (frente a ~22,4 GB del BF16 de origen); el autor indica que una única B200 es suficiente para el modelo de juguete.
- GPU recomendadas: NVIDIA B200 (SM100), necesaria para el kernel fusionado de MoE NVFP4 de FlashInfer (`trtllm_fp4_block_scale_moe`). La cuantización se realizó en una B200.
- GPU consumer: no disponible; la ruta de ejecución documentada depende de SM100, por lo que no se garantiza funcionamiento en RTX 4090 u otras consumer.
- Opciones de despliegue: vLLM nightly con los cambios del loader de Ergo (PR vllm-project/vllm#74510, borrador). El loader de compressed-tensors de transformers no dequantiza los tensores NVFP4 de expertos fusionados en 3D, por lo que el autor recomienda usar vLLM. No se documenta soporte con llama.cpp, Ollama ni TGI.
- Invocación mínima: `vllm serve inference-optimization/Ergo-9B-A7B-small-NVFP4-FP8 --max-model-len 1048576 --override-generation-config '{"max_new_tokens": 4096}'`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ergo-9B-A7B-small-NVFP4-FP8 (este) | 7.450.100.784 (metadatos Hub) | no disponible | NVFP4 + FP8 mixta | amazon-ergo-open-weight-license | Hugging Face, vLLM nightly + loader Ergo |
| inference-optimization/Ergo-9B-A7B-small | no disponible | no disponible | BF16 | amazon-ergo-open-weight-license | Hugging Face (modelo base) |
| RedHatAI/Ergo-NVFP4 | no disponible | no disponible | NVFP4 + FP8 (receta de referencia) | no disponible en la informacion | Hugging Face (modelo de tamaño completo) |

Los tres modelos comparten la familia Ergo y la misma receta de cuantización; este checkpoint es la versión reducida de 4 capas y 16 expertos. No se dispone de datos de parámetros ni de contexto de las alternativas en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de juguete: el propio autor advierte que no tiene capacidades útiles más allá de reproducir sus datos de entrenamiento; no debe usarse en producción ni para tareas reales.
- Solo inglés: el campo `language` del Hub y de la model card declara únicamente `en`.
- Riesgo de alucinación: no evaluado ni documentado; al ser un modelo de prueba con entrenamiento de juguete, las salidas no son fiables.
- Restricciones de licencia: los pesos se distribuyen bajo Amazon Ergo Open-Weights License, gratuita, que permite ejecutar, ajustar, modificar y redistribuir, y construir productos comerciales, siempre que se cumpla la política de uso aceptable. Bajo la EU AI Act, Amazon Media EU S.à r.l. es el proveedor que comercializa el modelo en la UE.
- Dependencia de software no estable: el soporte de Ergo no está en ninguna release de vLLM; requiere vLLM nightly y los cambios del PR vllm-project/vllm#74510, que está en estado de borrador.
- Incompatibilidad de carga: el loader de compressed-tensors de transformers no dequantiza los tensores NVFP4 de expertos fusionados en 3D; usar vLLM es obligatorio según el autor.
- Dependencia de hardware: la ruta documentada apunta al kernel NVFP4 de FlashInfer en GPUs SM100; el comportamiento en otras arquitecturas no está documentado.
- Nombres de tensores: existen dos revisiones con convenciones de nombres distintas (nombres planos frente a layout de serving) y payloads idénticos; los scripts de carga deben tenerlo en cuenta.
- Sesgos conocidos: no disponible.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/inference-optimization/Ergo-9B-A7B-small-NVFP4-FP8
- Modelo base: https://huggingface.co/inference-optimization/Ergo-9B-A7B-small
- Receta de referencia (modelo de tamaño completo): https://huggingface.co/RedHatAI/Ergo-NVFP4
- `recipe.yaml` de referencia: https://huggingface.co/RedHatAI/Ergo-NVFP4/blob/main/recipe.yaml
- Despliegue de referencia: https://huggingface.co/RedHatAI/Ergo-NVFP4#deployment
- Licencia: https://huggingface.co/Amazon-FMR/Ergo-bf16/blob/main/LICENSE.md
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- compressed-tensors: https://github.com/vllm-project/compressed-tensors
- PR del loader de Ergo en vLLM (borrador): https://github.com/vllm-project/vllm/pull/74510
