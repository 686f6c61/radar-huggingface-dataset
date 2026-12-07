# Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-ngram-BF16

## Resumen

Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-ngram-BF16 es una cuantización de solo pesos en INT4 (W4A16) del modelo multimodal Qwen/Qwen4-35B-A3B, desarrollada por el usuario Ar4ikov y publicada bajo licencia Apache 2.0. El modelo base es un transformer de mezcla de expertos (MoE) de Qwen con aproximadamente 56.800 millones de parámetros totales en el checkpoint cuantizado, de los cuales unos 20.000 millones corresponden a una tabla de búsqueda n-gram (PLE) que no se cuantiza y que vLLM mantiene en RAM del host.

La relevancia de esta ficha radica en que el autor aplica un esquema de cuantización poco habitual en releases comunitarios: AWQ asimétrico con zero-points, grupo de 128 y activaciones en BF16, guardado en formato `compressed-tensors` `pack-quantized` (soportado nativamente por vLLM). Solo se cuantizan los expertos enrutados (40 capas × 256 expertos × gate/up/down_proj), que representan en torno al 92% de los pesos del transformer, mientras que atención, DeltaNet, expertos compartidos, router, visión y cabecera MTP se mantienen en BF16.

El resultado es un checkpoint de 66,0 GB en disco frente a los 113,7 GB del BF16 original, con una parte residente en GPU de unos 25,0 GB. La variante concreta de este repositorio mantiene la tabla n-gram en BF16 (41,0 GB), lo que la hace legible por cualquier cargador, a diferencia de la variante FP8 que requiere un runtime que interprete la clave `ple_embedding_dtype`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal Gated DeltaNet, atención completa con indexador QSA, hiper-conexiones y torre de visión; cabecera MTP para decodificación especulativa |
| Parametros totales | 56.823.261.843 (checkpoint cuantizado; el modelo base se comercializa como 35B-A3B) |
| Parametros activos | 3B (según la denominación A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 asimétrico con zero-points, grupo 128, solo pesos (W4A16); resto en BF16 |
| Idiomas soportados | en, ru, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `compressed-tensors` `pack-quantized` (tensores `*.weight_packed` int32) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina atención lineal Gated DeltaNet con capas de atención completa provistas de un indexador QSA, e incorpora hiper-conexiones que mezclan cuatro flujos residuales con pesos sigmoideos dependientes de los datos. La parte MoE consta de 40 capas con 256 expertos enrutados por capa más un experto compartido, y el modelo incluye una torre de visión de 27 bloques con merger, así como una cabecera MTP de una capa pensada para decodificación especulativa. Una peculiaridad estructural es la tabla de embeddings n-gram (PLE) de unos 20.000 millones de parámetros, organizada en 128 shards de 160M × 128, que actúa como tabla de búsqueda y no como capa `Linear`.

El proceso de cuantización lo llevó a cabo el autor con llm-compressor (rama main, 0.15.1.dev), transformers 5.26.0 y compressed-tensors 0.20.2a, aplicando el esquema `W4A16_ASYM`. Se usó AWQ con `duo_scaling=True` y `n_grid=20` seguido de `QuantizationModifier`. Dado que las hiper-conexiones impiden plegar escalas en una arista `norm → experts`, AWQ se aplicó a la arista lineal interna de cada experto enrutado (`experts.{i}.up_proj → experts.{i}.down_proj`, 10.240 mapeos). La calibración empleó 256 muestras de `HuggingFaceH4/ultrachat_200k` (train_sft, semilla 42) renderizadas con la plantilla de chat del modelo, con un máximo de 1024 tokens por muestra (227.782 tokens en total). Los expertos se calibraron sobre los tokens realmente enrutados a cada uno (`moe_calibrate_all_experts=False`), y los que no recibieron tokens de calibración recurrieron a RTN simple. El hardware utilizado fue 2× RTX 3090 (24 GB) con 125 GB de RAM, con onloading capa a capa y offload a disco; la tabla n-gram se sirvió mediante mmap de los safetensors originales para no cargarla en RAM ni VRAM.

## Capacidades

- Generación de texto y razonamiento multi-turno, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y texto (`image-text-to-text`), gracias a la torre de visión de 27 bloques conservada en BF16.
- Generación de código y matemáticas, según las capacidades del modelo base (no se detallan métricas en la información disponible).
- Soporte de tool calling y function calling, presumiblemente a través de la plantilla de chat del modelo base (no verificado en esta ficha).
- Razonamiento agéntico multi-paso, apoyado por la cabecera MTP para decodificación especulativa.
- Capacidades multilingües limitadas a inglés, ruso y chino según la model card.
- Tabla n-gram (PLE) de ~20B parámetros que actúa como memoria de búsqueda, mantenida en RAM del host por vLLM.
- Modo de pensamiento (thinking) no confirmado explícitamente en la información disponible.

## Casos de uso

- Despliegue de un modelo multimodal de gran tamaño en una sola GPU de 24 GB: la parte residente en GPU es de unos 25,0 GB, por lo que con cuantización INT4 de los expertos y la tabla n-gram en RAM del host cabe en tarjetas como RTX 3090/4090 con margen ajustado, o en A100/H100 con holgura.
- Servicio de chat multimodal en producción con vLLM: el checkpoint usa el formato `pack-quantized` de compressed-tensors, soportado nativamente por vLLM, lo que permite servir la API OpenAI-compatible con throughput mejorado frente al BF16.
- Procesamiento de documentos con imagen y texto: la torre de visión en BF16 permite tareas de image-text-to-text (OCR, descripción, VQA) sin pérdida de calidad por cuantización en el encoder.
- Generación de código asistida con decodificación especulativa: la cabecera MTP conservada en BF16 permite acelerar la inferencia en pipelines de generación de código donde la latencia importa.
- Investigación sobre cuantización AWQ en arquitecturas MoE con hiper-conexiones: el `recipe.yaml` incluido reproduce el proceso, útil para estudiar el efecto de AWQ sobre aristas internas de expertos y la calibración por experto.
- Evaluación comparativa de variantes de precisión de la tabla PLE: al existir variantes FP8 y BF16 del mismo checkpoint, sirve para medir el impacto de la precisión de la tabla n-gram en tareas de recuperación y generación.
- Despliegue en entornos con RAM abundante pero VRAM limitada: la tabla n-gram de 41,0 GB en BF16 se mantiene en host RAM, lo que traslada el coste de memoria a la CPU y libera VRAM para los expertos cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card del modelo base Qwen/Qwen4-35B-A3B para benchmarks, uso previsto y limitaciones, pero no incluye cifras propias.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 25,0 GB para la parte residente en GPU (expertos INT4 + atención/DeltaNet/expertos compartidos/visión/MTP/embeddings en BF16), más overhead de KV cache y activaciones.
- RAM del host: aproximadamente 41 GB para la tabla n-gram en BF16 (variante de este repositorio); la variante FP8 requiere unos 20,5 GB.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs consumer de 24 GB (RTX 3090, RTX 4090) con configuración ajustada; el autor cuantizó el modelo con 2× RTX 3090.
- Cabe en GPU consumer: sí, en RTX 3090/4090 de 24 GB, siempre que la tabla n-gram resida en RAM del host y se disponga de al menos 41 GB de RAM para la variante BF16.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:qwen4` o vLLM `main`; la release 0.34 no mapea aún `Qwen4MoeForConditionalGeneration`). La variante BF16 de la tabla es legible por cualquier cargador, incluido transformers plano; la variante FP8 requiere un runtime que interprete `ple_embedding_dtype`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Ar4ikov, n-gram BF16) | 56,8B (checkpoint) | no disponible | INT4 W4A16 asimétrica + BF16 | Apache 2.0 | Hugging Face, 0 descargas |
| Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16 (main, n-gram FP8) | 56,8B (checkpoint) | no disponible | INT4 W4A16 + FP8 PLE | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | 35B-A3B (113,7 GB en disco) | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | 35B-A3B | no disponible | FP8 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La tabla n-gram en BF16 ocupa 41,0 GB de RAM del host; en entornos con menos RAM hay que usar la variante FP8 (20,5 GB) y un runtime compatible con `ple_embedding_dtype = "float8_e4m3fn"`.
- La variante FP8 de la tabla no es legible por transformers plano, que no aplica la escala FP8 a esa tabla; en ese caso debe usarse la variante BF16 de este repositorio.
- vLLM release 0.34 no mapea la arquitectura `Qwen4MoeForConditionalGeneration`; es necesario usar vLLM `main` o la imagen oficial `vllm/vllm-openai:qwen4`.
- Los expertos que no recibieron tokens de calibración se cuantizaron con RTN simple en lugar de AWQ, lo que puede degradar su calidad de forma desigual.
- La cuantización INT4 de solo pesos puede introducir degradación en tareas sensibles a la precisión numérica; no se han publicado evaluaciones comparativas frente al BF16.
- Idiomas soportados limitados a inglés, ruso y chino; el castellano no figura entre los idiomas declarados.
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones específicas en esta cuantización.
- Sesgos conocidos del modelo base no detallados en la información disponible; deben consultarse en la model card de Qwen/Qwen4-35B-A3B.
- Licencia Apache 2.0 permite uso comercial, pero las restricciones del modelo base y de los datos de calibración (`HuggingFaceH4/ultrachat_200k`) deben verificarse por separado.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM-ngram-BF16
- Variante principal (n-gram FP8): https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16
- Variante n-gram FP8: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ngram-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Receta oficial de vLLM para Qwen4: https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B
- llm-compressor: https://github.com/vllm-project/llm-compressor
- Dataset de calibración: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
