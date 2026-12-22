# jan1k/Qwen4-35B-A3B-Hermes-BF16

## Resumen

Qwen4-35B-A3B-Hermes-BF16 es un ajuste fino (merge de LoRA en BF16) del modelo base unsloth/Qwen4-35B-A3B, publicado por el usuario jan1k en Hugging Face. Se trata de un modelo de arquitectura MoE (Mixture of Experts) de tipo transformer con atención lineal, especializado en function calling y tool use mediante el entrenamiento sobre el dataset NousResearch/hermes-function-calling-v1.

El ajuste se aplica exclusivamente a los tensores FFN de los 80 expertos enrutados (capas 0 a 39), dejando intactos el resto de componentes: atención, atención lineal, shared_expert, embeddings, codificador de visión y MTP. El resultado es un modelo multimodal (image-text-to-text) que conserva las capacidades del base y añade un comportamiento afinado para invocación de funciones.

Es relevante porque demuestra una técnica de ajuste quirúrgico (FFN-only LoRA merge) sobre modelos MoE grandes, manteniendo el layout exacto de 33 shards en safetensors BF16 para transferencia binaria limpia, y porque el pipeline image-text-to-text indica soporte de entrada de imagen además de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal (qwen4_moe) |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible (max_seq_length de entrenamiento: 4096) |
| Tipos de cuantizacion | BF16 (safetensors); existe variante GGUF Q8_0 del adaptador referenciada |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (33 shards, BF16) |

## Arquitectura y entrenamiento

El modelo parte de unsloth/Qwen4-35B-A3B, un MoE de 35B parámetros totales con 3B activos, que combina atención estándar con atención lineal y un codificador de visión (pipeline image-text-to-text) más un módulo MTP. El ajuste se realizó mediante un adaptador LoRA de rango 32 (lora_alpha 32, scaling 1.0, dropout 0) aplicado únicamente a los tensores FFN de los 80 expertos enrutados: gate_up_proj y down_proj en las capas 0 a 39. El layout fusionado de expertos se verificó con lora_A en formato grouped_by_expert [256, 32, in_dim] y lora_B en rank_major [out_dim, 32, 256] permutado.

El entrenamiento se hizo durante 3 épocas sobre NousResearch/hermes-function-calling-v1, con scheduler coseno, learning rate 2e-4, warmup de 10 pasos, batch efectivo 16, optimizador adamw_8bit, weight_decay 0.01 y max_seq_length 4096. La acumulación del merge se realizó en float32 antes de convertir a bfloat16. Todos los tensores no FFN (atención, atención lineal, shared_expert, embeddings, visión y MTP) son bit a bit idénticos al modelo base.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Function calling y tool use, reforzado mediante el ajuste sobre el dataset Hermes function-calling.
- Capacidad multimodal de entrada imagen-texto (pipeline image-text-to-text), heredada del modelo base.
- Soporte de agentes y razonamiento multi-paso mediante invocación de herramientas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de pensamiento (thinking): no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada con invocación de herramientas: el modelo puede gestionar conversaciones multi-turno y llamar a APIs de consulta de pedidos o tickets gracias al ajuste específico en function calling.
- Agentes de automatización de tareas: integración en pipelines donde el modelo decide qué herramienta invocar y con qué parámetros, aprovechando el entrenamiento sobre Hermes function-calling.
- Asistentes con entrada de imagen: al conservar el codificador de visión del base, puede procesar capturas o documentos escaneados y responder con llamadas a funciones.
- Generación de código asistida por herramientas: el soporte de function calling permite conectar el modelo a linters, compiladores o ejecutores de tests en flujos de CI/CD.
- Extracción estructurada de información: uso de tool calling para convertir texto libre o imágenes en llamadas a funciones con esquemas JSON predefinidos.
- Prototipado de agentes multi-paso: el modelo puede encadenar varias llamadas a herramientas en una misma conversación con contexto de hasta 4096 tokens de entrenamiento.
- Evaluación de técnicas de merge FFN-only: como referencia reproducible para investigadores que quieran comparar ajustes quirúrgicos sobre MoE sin alterar el resto de la arquitectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 70 GB para pesos de 35B parámetros (2 bytes por parámetro), más overhead de activaciones y contexto.
- GPU recomendadas: A100 80GB, H100 80GB o configuraciones multi-GPU para BF16 completo.
- En consumer GPU: no cabe en BF16 en una RTX 4090 (24 GB); requeriría cuantización adicional no incluida en este repo.
- Opciones de despliegue: transformers (librería declarada), con compatibilidad de endpoints; el adaptador original tiene variante GGUF Q8_0, pero este repo es safetensors BF16.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| jan1k/Qwen4-35B-A3B-Hermes-BF16 | 35B totales / 3B activos | no disponible (entrenamiento 4096) | no disponible | Hugging Face |
| unsloth/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | Hugging Face |
| jan1k/qwen4-35b-a3b-hermes-q8_0-gguf (adaptador) | 35B totales / 3B activos | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al heredar el base y añadir un dataset de function calling, puede presentar sesgo hacia respuestas en formato de llamada a función.
- Riesgo de alucinación: no evaluado; el ajuste sobre un dataset específico de tool use puede incrementar la tendencia a invocar funciones aunque no sean necesarias.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados; el contexto de entrenamiento fue de 4096 tokens, por lo que el rendimiento más allá de esa longitud no está garantizado.
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede confirmar el uso comercial sin consultar el modelo base y el repositorio original.
- Caveat de producción: el modelo tiene 0 descargas y 0 likes en el momento de la ficha; no hay validación comunitaria ni benchmarks publicados. El merge solo modifica los FFN de los expertos enrutados, por lo que cualquier mejora se limita a ese componente.
- El tamaño del repo (49,1 GB) implica requisitos de almacenamiento y transferencia considerables.

## Enlaces

- Hugging Face: https://huggingface.co/jan1k/Qwen4-35B-A3B-Hermes-BF16
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B
- Adaptador LoRA original: https://huggingface.co/jan1k/qwen4-35b-a3b-hermes-q8_0-gguf/tree/main/checkpoints/final_lora
- Dataset de entrenamiento: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
