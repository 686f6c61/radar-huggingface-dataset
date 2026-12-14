# local-inference-lab/DeepSeek-V4.1-Flash-1214-lossless-CSF

## Resumen

DeepSeek-V4.1-Flash-1214-lossless-CSF es un checkpoint cuantizado y comprimido sin pérdida del modelo multimodal deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por local-inference-lab. Se trata de una variante de almacenamiento, no de un modelo nuevo: mantiene intactos los pesos FP4 empaquetados de los expertos enrutados y las proyecciones densas FP8, pero codifica las matrices de escalas de bloque UE8M0 de los 40 decodificadores principales con la codificación sin pérdida `csf_32x2_v1`. El resultado reduce el tamaño de esas escalas de 16,99 GB a 2,84 GB (factor 5,98x) y el conjunto de tensores de 510,3 GB a 496,1 GB.

El modelo base es un transformer multimodal de tipo Mixture-of-Experts con ventana de contexto de 1M tokens, pipeline `image-text-to-text` y capacidades de generación de texto conversacional. La relevancia de esta variante es práctica: permite servir el mismo modelo con menos almacenamiento y ancho de banda de carga, siempre que el runtime sepa decodificar la codificación de escalas. No se ha publicado información sobre parámetros totales, parámetros activos ni composición del dataset de entrenamiento en la documentación disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts multimodal (deepseek_v41), con MTP/DSpark draft (3 módulos) y torre de visión |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | FP4 empaquetado (expertos enrutados), FP8 denso, escalas de bloque UE8M0 con codificación `csf_32x2_v1` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, `model-00001-of-00048.safetensors` a `model-00048-of-00048.safetensors`) con índice `model.safetensors.index.json` |

Datos adicionales de almacenamiento: 496.141.876.718 bytes de payload en 280.405 tensores indexados (496.174.151.590 bytes en los 48 ficheros), frente a 510.286.023.000 bytes y 96.085 tensores del checkpoint original. `config.json` conserva `quant_method: "fp8"`, `activation_scheme: "dynamic"`, `weight_block_size: [32, 32]`, `scale_fmt: "ue8m0"`, `expert_dtype: "fp4"` y añade `weight_scale_encoding: "csf_32x2_v1"`.

## Arquitectura y entrenamiento

La arquitectura es un transformer Mixture-of-Experts multimodal con 40 capas de decodificador principales y 384 expertos enrutados por capa (`layers.{0..39}.ffn.experts.{0..383}.{w1,w2,w3}`), más 3 módulos de borrador MTP/DSpark con 128 expertos enrutados cada uno (`mtp.{0..2}.ffn.experts.{0..127}.{w1,w2,w3}`). Los expertos enrutados almacenan pesos FP4 empaquetados en `I8`; las proyecciones densas, expertos compartidos, tablas de búsqueda Engram, torre de visión, embeddings, cabeza de salida y normas se conservan byte a byte desde el checkpoint fuente en FP8. El título de la cita del modelo base indica que la línea V4.1-Flash se centra en compresión de KV cache.

La única modificación de este checkpoint es la codificación de las 46.080 matrices de escalas de bloque UE8M0 de los expertos enrutados del decodificador principal, que pasan a ocupar 2.842.784.918 bytes frente a 16.986.931.200 bytes originales (14.144.146.282 bytes ahorrados). Cada tensor `<prefix>.scale` se sustituye por cinco componentes safetensors little-endian: `csf32_bases` (U8, base de paleta por fila lógica), `csf32_codes` (U8, offsets de un bit empaquetados en orden de bloque 32x2 agrupados en baldosas 128x4), `csf32_page_bases` (U32), `csf32_offsets` (U16) y `csf32_exceptions` (U16). Las escalas de los expertos de los módulos MTP/DSpark (1.152 tensores) se conservan sin comprimir. No se dispone de información sobre tokens de entrenamiento, composición del dataset ni etapas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en formato multimodal (pipeline `image-text-to-text`).
- Comprensión de imágenes y texto combinados, con torre de visión preservada del modelo base.
- Razonamiento de múltiples pasos y seguimiento de instrucciones en conversaciones multi-turno gracias a la ventana de 1M tokens.
- Decodificación especulativa mediante los 3 módulos de borrador MTP/DSpark incluidos en el checkpoint.
- Uso de plantilla de chat (`chat_template.jinja`) y receta de prompt de deepseek-recipe, sin cambios respecto al modelo base.
- Compatibilidad con endpoints (`endpoints_compatible`) y con la librería `transformers`.
- Capacidades específicas de tool calling, function calling o agentes: no disponible en la documentación proporcionada.
- Idiomas concretos soportados: no disponible.

## Casos de uso

- Servicio de chat multimodal en producción: el checkpoint se carga con el mismo prompt encoding que el modelo base y mantiene la ventana de 1M tokens, por lo que puede gestionar conversaciones largas con imágenes adjuntas sin truncar el historial.
- Despliegue con presupuesto de disco y ancho de banda reducido: al ocupar 496 GB en lugar de 510 GB y requerir menos I/O de escalas, es adecuado para nodos con almacenamiento local limitado o para arranques en frío más rápidos en clústeres con carga frecuente de checkpoints.
- Decodificación especulativa de alto rendimiento: los módulos MTP/DSpark permiten acelerar la generación en runtimes que implementen draft speculative decoding, útil en cargas interactivas con latencia sensible.
- Análisis de documentos extensos con imágenes: la combinación de contexto de 1M tokens y torre de visión permite procesar informes, manuales o expedientes con figuras en una sola pasada.
- Investigación sobre cuantización y compresión sin pérdida: el checkpoint sirve como referencia reproducible para validar codificaciones de escalas tipo `csf_32x2_v1` frente a los bytes UE8M0 originales, con verificación bit a bit documentada.
- Evaluación comparativa de runtimes: al conservar exactamente los pesos y la configuración del modelo base, permite medir el coste de decodificación de escalas en FlashInfer/b12x o Flare/Ignition sin confundir el efecto con cambios de pesos.
- Integración en pipelines de inferencia con `transformers`: el checkpoint mantiene el formato safetensors indexado estándar, por lo que se integra en flujos existentes siempre que el cargador soporte `weight_scale_encoding: "csf_32x2_v1"`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta verificaciones de integridad: decodificación bit a bit de las 46.080 matrices codificadas frente a las escalas UE8M0 fuente, relectura byte a byte de los 48 shards y validación CUDA con `b12x` en las capas 0 y 39 (incluidas particiones TP4 de `w3`/`w1` y `w2`) con cero diferencias de bytes. La propia model card indica que la validación de serving extremo a extremo y de benchmarks downstream queda fuera del alcance de esta verificación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repo (496,2 GB) no permite inferir el tamaño de los pesos ni la VRAM necesaria, y la model card advierte explícitamente de que el recuento de parámetros no está verificado.
- GPU recomendadas: no disponible. El checkpoint está pensado para runtimes CUDA con soporte de `csf_32x2_v1` (FlashInfer/b12x y Flare/Ignition), lo que implica GPUs de centro de datos; no se especifican modelos concretos.
- Cabe en GPU de consumo: no disponible; por el volumen de almacenamiento (496 GB) no es viable en GPUs de consumo sin mecanismos de offload no documentados.
- Opciones de despliegue: cargadores que soporten `weight_scale_encoding: "csf_32x2_v1"`, como FlashInfer/b12x y Flare/Ignition; el checkpoint usa la librería `transformers` y formato safetensors indexado. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-lossless-CSF | no disponible | 1M tokens | MIT | safetensors (496,1 GB, 48 shards) | Escalas de expertos codificadas con `csf_32x2_v1`; requiere cargador compatible |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | 1M tokens | MIT | safetensors (510,3 GB, 96.085 tensores) | Modelo base; mismas capacidades y configuración de cuantización |
| Otras alternativas multimodales de contexto largo | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados para comparar |

La única comparación con datos sólidos es frente al modelo base: mismo número de capas y expertos, mismos pesos FP4/FP8 byte a byte, misma ventana de contexto y misma licencia, con una reducción de 14,14 GB en escalas de bloque y un requisito adicional de soporte de decodificación en el cargador.

## Limitaciones y advertencias

- Requiere un cargador específico: sin soporte de `weight_scale_encoding: "csf_32x2_v1"` (FlashInfer/b12x, Flare/Ignition), el checkpoint no se puede cargar correctamente.
- La verificación cubre almacenamiento y reconstrucción de escalas; no hay validación publicada de serving extremo a extremo ni de benchmarks downstream.
- El recuento de parámetros no está verificado y el tamaño del repo no permite inferir VRAM ni requisitos de memoria.
- Riesgo de alucinación y sesgos: no disponible en la documentación proporcionada; al ser un modelo de lenguaje multimodal, cabe esperar los riesgos habituales de la familia, pero no hay datos específicos.
- Idiomas soportados no documentados, lo que dificulta planificar despliegues multilingües.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base y de los runtimes que decodifican la codificación de escalas.
- El checkpoint se publica con 0 descargas y 1 like en el momento de la consulta, por lo que su madurez en producción no está contrastada.
- La model card no documenta soporte de tool calling, agentes ni parámetros de muestreo distintos de `temperature: 1.0`, `top_p: 1.0`, `max_tokens >= 256K`.

## Enlaces

- Hugging Face: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1214-lossless-CSF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/8108c1f477ea07125394e8be834696f6f9b13cfe
- Repositorio deepseek-recipe: https://github.com/deepseek-ai/deepseek-recipe
- Ficheros del repo citados en la model card: `encoding/encoding.py`, `chat_template.jinja`, `LICENSE`, `model.safetensors.index.json`
