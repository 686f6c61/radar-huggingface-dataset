# hfmaster/Qwen3.5-4B-MTP-Heretic-INT8-ConvRot

## Resumen

Qwen3.5-4B-MTP-Heretic-INT8-ConvRot es una conversión cuantizada en un único archivo del checkpoint RBergBauer/Qwen3.5-4B-MTP-Heretic, a su vez derivado de Qwen/Qwen3.5-4B. El modelo es un transformer de 4B parámetros con torre de visión (vision-language), Multi-Token Prediction (MTP) con 15 tensores dedicados y soporte de etiquetas think, orientado a tareas de generación de texto y mejora de prompts condicionada por imagen.

La aportación de esta variante es puramente de empaquetado y cuantización: fusiona los tres shards originales, aplica rotación Hadamard de grupo 256 y cuantización INT8 por fila a 200 proyecciones de lenguaje, y conserva intactos el resto de tensores. El resultado es un safetensors de 5.759.249.712 bytes (unos 5,8 GB) con metadatos de cuantización específicos de ComfyUI, pensado para cargarse como text encoder en ComfyUI 0.49.3 o superior.

Es relevante porque reduce el peso de un modelo multimodal de 4B a un formato int8 compatible con flujos de difusión en ComfyUI, manteniendo la licencia Apache 2.0 del modelo original y el comportamiento del checkpoint Heretic. No se han publicado datos de benchmarks ni de idiomas soportados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con torre de visión y Multi-Token Prediction (MTP), derivado de Qwen3.5-4B |
| Parametros totales | 4B (nominales, según nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 por fila con rotación Hadamard de grupo 256 (ConvRot) en 200 proyecciones de lenguaje |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en un único archivo (5,8 GB) con metadatos de cuantización de ComfyUI |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3.5-4B: backbone transformer con torre de visión, cabe mencionar que la model card etiqueta el modelo como vision-language. Además incluye Multi-Token Prediction (MTP), con 15 tensores MTP conservados sin modificar respecto al checkpoint de origen. Esta conversión no entrena ni afina el modelo: únicamente fusiona los tres shards de RBergBauer/Qwen3.5-4B-MTP-Heretic y aplica rotación Hadamard de grupo 256 y cuantización INT8 por fila a 200 proyecciones de lenguaje. El resto de tensores, incluidos la torre de visión, los embeddings de tokens y los tensores MTP, se copian sin cambios.

No se dispone de información sobre el dataset de entrenamiento, número de tokens, composición del corpus ni si hubo etapas de RLHF, DPO u otras técnicas de alineamiento, ni del checkpoint Heretic intermedio. La rotación Hadamard ConvRot pretende preservar la fidelidad numérica bajo cuantización INT8 sin ajuste posterior.

## Capacidades

- Generación de texto en el rol de text encoder para modelos de difusión en ComfyUI.
- Mejora de prompts condicionada por imagen, según indica la model card del checkpoint de origen (vision-language).
- Flujo multimodal limitado a la entrada de imagen junto con texto (prompt enhancement).
- Soporte de Multi-Token Prediction (MTP) heredado del checkpoint base, siempre que el motor de ComfyUI utilizado lo implemente.
- Compatibilidad con el sistema de cuantización INT8 ConvRot de ComfyUI.
- Uso con el tokenizador provisto por ComfyUI.
- No se dispone de información sobre tool calling, agentes, matemáticas, código ni otras capacidades específicas del modelo.

## Casos de uso

- Mejora de prompts en ComfyUI: el archivo se coloca en ComfyUI/models/text_encoders/qwen/ y se selecciona en un loader nativo compatible o mediante TS SuperPrompt, aprovechando la cuantización INT8 para reducir el coste de memoria en el nodo de texto.
- Flujos texto-a-imagen con prompt reescrito: el modelo funciona como text encoder que reescribe y enriquece prompts antes de pasarlos al modelo de difusión, manteniendo la coherencia semántica del prompt original.
- Flujos imagen-a-imagen con prompt condicionado por imagen: la torre de visión permite que el prompt se construya a partir de la imagen de referencia, adecuado para tareas de edición guiada.
- Despliegue en entornos ComfyUI de producción con VRAM limitada: el tamaño de 5,8 GB permite cargar el checkpoint en GPUs de consumo con suficiente memoria, siempre que se use la versión de ComfyUI que soporta Qwen3.5 INT8 ConvRot y MTP.
- Validación reproducible de un checkpoint cuantizado: el SHA-256 publicado (e5a933ca…) permite integrar el archivo en pipelines de artefactos con verificación de integridad antes de la carga.
- Evaluación comparativa de cuantizaciones ConvRot frente al checkpoint RBergBauer/Qwen3.5-4B-MTP-Heretic sin cuantizar, dentro de una infraestructura de benchmark interna.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 6-8 GB en el formato cuantizado INT8 proporcionado, según el contexto y el overhead del backend.
- GPU recomendadas: no hay recomendaciones explícitas en la información disponible; la cuantización INT8 apunta a GPUs de consumo con al menos 8 GB, como RTX 3060 Ti/3070 o superiores, siempre que ComfyUI y el backend lo soporten.
- Cabida en GPU de consumo: probablemente sí en GPUs de 8 GB o más, sujeto al overhead de ComfyUI y del modelo de difusión que comparta la VRAM.
- Opciones de despliegue: ComfyUI 0.49.3 o superior con soporte de Qwen3.5 INT8 ConvRot y MTP, con el archivo en ComfyUI/models/text_encoders/qwen/; también con TS SuperPrompt. No se menciona vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hfmaster/Qwen3.5-4B-MTP-Heretic-INT8-ConvRot | 4B (INT8 ConvRot) | No disponible | No disponibles | Apache 2.0 | Hugging Face, uso en ComfyUI |
| RBergBauer/Qwen3.5-4B-MTP-Heretic | 4B | No disponible | No disponibles | Apache 2.0 (heredada) | Hugging Face |
| Qwen/Qwen3.5-4B | 4B | No disponible | No disponibles | Apache 2.0 (heredada) | Hugging Face |

Los dos modelos comparables son, respectivamente, el checkpoint inmediatamente anterior en la cadena de derivación y el modelo original Qwen3.5-4B. La única diferencia verificable es el empaquetado en un archivo único y la cuantización ConvRot INT8 del primero; no hay datos de rendimiento para establecer una comparación numérica.

## Limitaciones y advertencias

- Solo se ha probado con ComfyUI 0.49.3; versiones sin soporte de Qwen3.5 INT8 ConvRot o MTP no podrán cargar el archivo correctamente.
- Se trata de un text encoder para ComfyUI, no de un modelo pensado para inferencia general en vLLM, llama.cpp o servidores OpenAI-compatibles; no se describe ese uso.
- La cuantización INT8 por fila con rotación Hadamard puede introducir degradaciones numéricas frente al checkpoint sin cuantizar; no hay benchmarks que las cuantifiquen.
- El checkout Heretic altera el comportamiento respecto a Qwen3.5-4B, y la model card remite a los cambios y limitaciones del checkpoint de origen, no detallados aquí.
- No hay información sobre idiomas, sesgos ni riesgo de alucinación.
- El uso comercial es posible bajo Apache 2.0, siempre que se respete el archivo LICENSE y las atribuciones al modelo original.
- La carga exige el tokenizador provisto por ComfyUI; no se incluye uno propio en el repositorio.
- El archivo no incluye documentación sobre context length, por lo que no se puede garantizar el comportamiento en contextos largos sin verificar el modelo base.
- SHA-256 del archivo: e5a933ca059851f640d5d6e5135e006a23df36f497c707ef07337d1ee950ba4a.

## Enlaces

- [Hugging Face: hfmaster/Qwen3.5-4B-MTP-Heretic-INT8-ConvRot](https://huggingface.co/hfmaster/Qwen3.5-4B-MTP-Heretic-INT8-ConvRot)
- [Modelo base: RBergBauer/Qwen3.5-4B-MTP-Heretic](https://huggingface.co/RBergBauer/Qwen3.5-4B-MTP-Heretic)
- [Revisión base citada](https://huggingface.co/RBergBauer/Qwen3.5-4B-MTP-Heretic/tree/33784c774745d7149a7c3db999b1f4623b12a10a)
- [Modelo upstream: Qwen/Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B)
