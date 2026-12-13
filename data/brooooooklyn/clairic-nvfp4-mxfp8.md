# Brooooooklyn/Clairic-NVFP4-MXFP8

## Resumen

Clairic NVFP4-MXFP8 es un checkpoint cuantizado del modelo multimodal Cloudflare/clairic, publicado por el usuario Brooooooklyn. El modelo base es un transformer multimodal de 27 000 millones de parámetros orientado a tareas de extracción de información, salida estructurada y comprensión imagen-texto, desarrollado originalmente por Cloudflare. Esta versión concreta no es un modelo nuevo, sino una conversión de precisión reducida pensada para ejecutarse en GPUs NVIDIA con arquitectura Blackwell (familia RTX y DGX Spark) a través del runtime mlx-node, que emplea el framework MLX de Apple con soporte para hardware NVIDIA.

La relevancia de esta ficha radica en su receta de cuantización mixta: combina NVFP4 (formato de 4 bits con escala por grupo de 16 elementos) en las proyecciones FFN tempranas con MXFP8 (formato de 8 bits con escala por grupo de 32 elementos) en las capas finales, las atenciones y el lm_head, dejando en BF16 el codificador visual, los embeddings y determinadas proyecciones de la atención lineal. El resultado es un repositorio de 24,1 GB que busca reducir el coste de memoria frente al BF16 original manteniendo la calidad en las capas más sensibles.

El modelo hereda la licencia Apache 2.0 del modelo base y se distribuye en formato safetensors con metadatos MLX. No se dispone de información sobre idiomas soportados, datos de entrenamiento ni resultados de benchmarks en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con atención lineal y atención estándar; tag de arquitectura qwen3_5 |
| Parametros totales | 27 000 millones (según el título de la model card; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (E2M1, grupo 16, normas elevadas a potencia de 2), MXFP8 (E4M3, grupo 32), BF16 y FP32 según grupo de capas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, librería mlx) |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clairic es un transformer multimodal de 27 000 millones de parámetros que procesa entradas de imagen y texto y genera texto, con soporte declarado para salida estructurada y extracción de información. La model card del checkpoint cuantizado menciona explícitamente capas de atención lineal (`linear_attn`) junto a atención estándar (`self_attn`), lo que sugiere una arquitectura híbrida con mecanismos de atención lineal en parte de la red. El tag de arquitectura `qwen3_5` apunta a una variante de la familia Qwen 3.5, aunque no se detalla la correspondencia exacta. El modelo incorpora además un componente denominado `clair_head` en el checkpoint.

La receta de cuantización divide la red en cuatro grupos. Las proyecciones FFN de las capas 0 a 55 se almacenan en NVFP4 con grupo de 16 y normas elevadas a potencia de 2. Las ocho capas FFN finales (56 a 63), toda la atención estándar, las proyecciones `in_proj_qkv`, `in_proj_z` y `out_proj` de la atención lineal y el `lm_head` se guardan en MXFP8 con grupo de 32. Las proyecciones `in_proj_a` e `in_proj_b` de la atención lineal, los embeddings y el codificador visual permanecen en BF16, mientras que las layer norms y el fichero `clair_head.safetensors` conservan FP32 o su precisión original. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno en modalidad imagen-texto.
- Comprensión de imágenes combinada con instrucciones textuales (pipeline image-text-to-text).
- Extracción de información estructurada a partir de documentos o imágenes, capacidad destacada en los tags del modelo.
- Salida estructurada (structured output) para integración en pipelines que requieren JSON u otros formatos rígidos.
- Procesamiento multimodal con codificador visual mantenido en BF16 para preservar calidad.
- No se dispone de información sobre soporte de tool calling, function calling, razonamiento multi-paso, modo thinking, audio u otras capacidades especiales.

## Casos de uso

- Extracción de datos de documentos escaneados: el modelo recibe una imagen de factura, albarán o formulario y devuelve un JSON con los campos definidos, aprovechando su orientación a information extraction y salida estructurada.
- Digitalización de tablas y registros: a partir de capturas o fotografías de tablas, el modelo transcribe y normaliza los valores en un esquema predefinido, útil en procesos administrativos.
- Procesamiento de documentos en GPUs Blackwell: al estar cuantizado en NVFP4/MXFP8, puede desplegarse en estaciones RTX o DGX Spark mediante mlx-node sin necesidad de clústeres de datacenter.
- Asistentes conversacionales con entrada visual: atención al cliente que adjunta capturas de pantalla o fotos de productos y requiere respuestas textuales contextualizadas.
- Enriquecimiento de catálogos de producto: extracción automática de atributos (marca, talla, material) desde imágenes de producto y fichas, con salida estructurada para bases de datos.
- Prototipado e investigación en entornos MLX: servir como checkpoint de referencia para evaluar el impacto de la cuantización mixta NVFP4/MXFP8 frente al BF16 original en tareas multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 24,1 GB, lo que da una cota inferior de memoria necesaria para cargar los pesos; el pico real de inferencia será superior por activaciones, caché KV y buffers del runtime.
- Hardware objetivo declarado: GPUs NVIDIA con arquitectura Blackwell, es decir, familia RTX y DGX Spark.
- El runtime es mlx-node, que emplea MLX; no se indica compatibilidad con CUDA genérica, vLLM, llama.cpp, Ollama ni TGI.
- No se dispone de datos de latencia ni throughput.
- No se confirma que quepa en GPUs de consumo concretas; la referencia a RTX y DGX Spark sugiere que el autor lo contempla, pero sin cifras verificables de VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clairic NVFP4-MXFP8 (este) | 27 000 M (no verificado) | no disponible | NVFP4 / MXFP8 / BF16 mixta | Apache 2.0 | Hugging Face, runtime mlx-node |
| Cloudflare/clairic (BF16) | 27 000 M (no verificado) | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar con otros modelos multimodales de tamaño similar en términos de rendimiento o contexto.

## Limitaciones y advertencias

- La cuantización NVFP4 en las capas FFN tempranas puede degradar la precisión en tareas sensibles; no se han publicado evaluaciones que cuantifiquen esa pérdida frente al BF16 original.
- El modelo está empaquetado específicamente para mlx-node y GPUs Blackwell; su uso fuera de ese stack no está documentado.
- No hay información sobre sesgos, idiomas soportados ni tasas de alucinación.
- El recuento de parámetros de 27 000 millones procede del título de la model card y no está verificado; no debe usarse para inferir VRAM de forma fiable.
- El repositorio tiene cero descargas y cero likes, y fue creado y actualizado el mismo día; se trata de una conversión reciente sin validación comunitaria conocida.
- Aunque la licencia es Apache 2.0, conviene revisar la licencia y condiciones del modelo base Cloudflare/clairic antes de un uso comercial en producción.
- No se dispone de información sobre la longitud de contexto efectiva, lo que limita la planificación de cargas con documentos largos.

## Enlaces

- Checkpoint cuantizado: https://huggingface.co/Brooooooklyn/Clairic-NVFP4-MXFP8
- Modelo base: https://huggingface.co/Cloudflare/clairic
- Runtime mlx-node: https://github.com/mlx-node/mlx-node
