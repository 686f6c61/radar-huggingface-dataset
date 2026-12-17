# inference-optimization/Ergo-9B-A7B-small-NVFP4-FP8

## Resumen

Ergo-9B-A7B-small-NVFP4-FP8 es un checkpoint cuantizado en precisión mixta (NVFP4 y FP8) de Ergo-9B-A7B-small, un modelo MoE de tipo "toy" con arquitectura ErgoForCausalLM desarrollado en el ecosistema Amazon Ergo y publicado por el usuario inference-optimization. El modelo base es una versión reducida (4 capas, 16 expertos) pensada para probar la carga de checkpoints en vLLM, y esta variante aplica exactamente la misma receta de cuantización que RedHatAI/Ergo-NVFP4, escalada al modelo de juguete.

El checkpoint ocupa aproximadamente 16 GB frente a los 22,4 GB del original en BF16, con los expertos enrutados en NVFP4 (W4A4) y la atención y el experto compartido en FP8 (W8A8). Es relevante ahora porque sirve como banco de pruebas para validar el pipeline de cuantización con LLM Compressor y compressed-tensors, así como la ruta de carga de expertos MoE apilados en NVFP4 en vLLM.

Advertencia importante: se trata de un modelo de juguete sin capacidades útiles más allá de reproducir sus datos de entrenamiento de juguete. Su propósito es exclusivamente probar la corrección de carga e inferencia de checkpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ErgoForCausalLM (MoE, transformer) |
| Parametros totales | 7.450.100.784 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens (según el ejemplo de despliegue con `--max-model-len 1048576`) |
| Tipos de cuantizacion | NVFP4 (W4A4, FP4 E2M1 en grupos de 16 con escalas FP8 E4M3) en expertos enrutados; FP8 (W8A8, bloques 128x128 con activaciones dinámicas en grupos de 128) en atención y experto compartido; capas densas, routers, normas, embeddings y LM head sin cuantizar |
| Idiomas soportados | en |
| Licencia | amazon-ergo-open-weight-license (other) |
| Formato de pesos | safetensors, compressed-tensors (precisión mixta) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ErgoForCausalLM, un transformer con mezcla de expertos (MoE) de 4 capas y 16 expertos por capa, en su variante pequeña de pruebas. Los expertos enrutados (`up_proj` y `down_proj` en las capas 1 a 3) se almacenan como tensores 3D apilados por capa y proyección, por ejemplo `layers.1.feed_forward.up_proj.weight_packed` con forma `[16, 4096, 4096]`. La capa 0 es un MLP denso y queda sin cuantizar, igual que los routers, las normas, los embeddings y el LM head.

La cuantización se realizó con LLM Compressor sobre una única NVIDIA B200, replicando la receta de RedHatAI/Ergo-NVFP4: GPTQ con el observador `nvfp4_expanded_imatrix` para los expertos enrutados y FP8 por bloques con round-to-nearest para las proyecciones de atención (`wqkv`, `wo`) y el experto compartido (`shared_up_proj`, `shared_down_proj`). La calibración usó 2.048 muestras del dataset PerfectBlend (hasta 2.048 tokens cada una), enrutando cada token de calibración por todos los expertos para que los 16 expertos de cada capa recibieran estadísticas. Tras cuantizar, el modelo se reempaquetó de capas lineales por experto a la disposición apilada 3D antes de guardarse. No se dispone de información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto en inglés (pipeline `text-generation`, etiqueta `conversational`).
- Arquitectura MoE con 16 expertos por capa en las capas 1 a 3 y un experto compartido.
- No se documentan capacidades de razonamiento, código, matemáticas, visión, audio, tool calling ni agentes.
- No se documenta modo de pensamiento ni etiquetas think.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Como modelo de juguete, sus capacidades reales se reducen a reproducir sus datos de entrenamiento de juguete; no está destinado a uso productivo.

## Casos de uso

- Validación de carga de checkpoints en vLLM: el modelo permite comprobar que el loader de vLLM con los cambios para Ergo interpreta correctamente los expertos MoE apilados en NVFP4 y los tensores FP8 por bloques, sirviendo como prueba de humo en una sola GPU.
- Pruebas de integración del pipeline de cuantización: permite verificar de extremo a extremo que LLM Compressor y compressed-tensors producen checkpoints de precisión mixta con la receta GPTQ `nvfp4_expanded_imatrix` más FP8 por bloques y que el reempaquetado a tensores 3D es correcto.
- Benchmarking de kernels MoE en FP4: al ejecutarse con `--moe-backend triton`, sirve para comparar el comportamiento de kernels como `trtllm_fp4_block_scale_moe` de FlashInfer frente a alternativas en un modelo de tamaño manejable.
- Desarrollo de cambios en el loader de transformers: permite reproducir el problema de que el loader de compressed-tensors no descompone tensores NVFP4 fusionados en 3D (los expertos enrutados quedan sin inicializar con `from_pretrained`) y validar correcciones.
- Pruebas de regresión de inferencia: al ser determinista y pequeño, es adecuado para comparar salidas antes y después de cambios en el motor de inferencia o en el formato de pesos.
- Documentación y formación interna: sirve como ejemplo reproducible de una receta de cuantización NVFP4/FP8 aplicada a un MoE, con configuración de grupos, objetivos e ignore list idénticos a los del modelo grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa aproximadamente 16 GB, por lo que se necesita algo más de 16 GB de VRAM para cargarlo completo; el ejemplo de despliegue indica que una sola GPU es suficiente para este modelo de juguete.
- GPU recomendadas: el modelo base se cuantizó en una NVIDIA B200; la ruta objetivo de vLLM es el kernel NVFP4 de MoE fusionado (por ejemplo `trtllm_fp4_block_scale_moe` de FlashInfer). En H100 hay que forzar `--moe-backend triton` porque la selección automática de vLLM elige `FlashInferCuteDSLSm90Experts`, que Ergo no soporta.
- GPU de consumo: no disponible; no se documenta compatibilidad con GPUs consumer.
- Opciones de despliegue: vLLM nightly con los cambios de loader para Ergo (no hay soporte en una release de vLLM todavía). El loader de compressed-tensors de transformers no descompone los expertos NVFP4 fusionados, por lo que `from_pretrained` deja los expertos enrutados sin inicializar. No se documenta soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ergo-9B-A7B-small-NVFP4-FP8 | 7.450.100.784 | hasta 1.048.576 tokens | NVFP4 + FP8 mixta (~16 GB) | amazon-ergo-open-weight-license | Hugging Face, requiere vLLM nightly |
| inference-optimization/Ergo-9B-A7B-small | no disponible | no disponible | BF16 (~22,4 GB) | amazon-ergo-open-weight-license | Hugging Face |
| RedHatAI/Ergo-NVFP4 | no disponible (modelo completo) | no disponible | NVFP4 + FP8 mixta | no disponible | Hugging Face |

El checkpoint comparte receta de cuantización y payloads empaquetados con RedHatAI/Ergo-NVFP4, pero difiere en la nomenclatura de los tensores de expertos (`feed_forward.up_proj`/`down_proj` frente a `mlp.experts.up_proj`/`down_proj`). No se dispone de datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- Modelo de juguete: no tiene capacidades útiles más allá de reproducir sus datos de entrenamiento de juguete; no debe usarse en producción.
- Riesgo de alucinación: no evaluado; al no estar entrenado para tareas reales, las salidas no son fiables.
- Idioma: solo inglés según los metadatos.
- Licencia: Amazon Ergo Open-Weights License, gratuita y permite ejecutar, ajustar, modificar, redistribuir e integrar en productos comerciales cumpliendo la política de uso aceptable. Bajo el Reglamento de IA de la UE, Amazon Media EU S.à r.l. es el proveedor que comercializa el modelo en la UE.
- Compatibilidad: transformers `from_pretrained` deja los expertos enrutados sin inicializar por el formato NVFP4 fusionado en 3D; es necesario vLLM nightly con los cambios de loader de Ergo.
- En H100 hay que usar `--moe-backend triton` para evitar la selección automática de un backend MoE no soportado.
- Número de parámetros activos no disponible en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/inference-optimization/Ergo-9B-A7B-small-NVFP4-FP8
- Modelo base: https://huggingface.co/inference-optimization/Ergo-9B-A7B-small
- Checkpoint de referencia: https://huggingface.co/RedHatAI/Ergo-NVFP4
- Receta de cuantización: https://huggingface.co/RedHatAI/Ergo-NVFP4/blob/main/recipe.yaml
- Sección de despliegue de referencia: https://huggingface.co/RedHatAI/Ergo-NVFP4#deployment
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Licencia: https://huggingface.co/Amazon-FMR/Ergo-bf16/blob/main/LICENSE.md
- Resumen público de contenido de entrenamiento de Amazon Ergo: https://huggingface.co/Amazon-FMR/Ergo/blob/main/Amazon_Ergo_Public_Summary_of_Training_Content.pdf
