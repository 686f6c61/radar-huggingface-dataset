# ciaran-conway/clef-flash-fp8-dynamic

## Resumen

clef-flash-fp8-dynamic es una compilación cuantizada en FP8 del modelo Cloudflare/clef-flash, un modelo multimodal de tipo image-text-to-text con arquitectura Qwen3_5ForConditionalGeneration y 9.410 millones de parámetros. La cuantización ha sido producida por el usuario ciaran-conway mediante llm-compressor 0.15.0 con el esquema FP8_DYNAMIC, sin datos de calibración, y publicada como derivado no oficial bajo licencia Apache 2.0. No está publicada, respaldada ni soportada por Cloudflare.

El interés de esta build reside en su reducción de huella: los pesos en float8_e4m3fn con cuantización per-channel para pesos y per-token dinámica para activaciones ocupan aproximadamente 11,09 GiB en shards, más 0,23 GiB del cabezal conjunto, lo que facilita el despliegue en vLLM sobre GPUs con memoria limitada. Se conservan en BF16 el lm_head, los embeddings de entrada, la torre visual completa, las proyecciones de la atención lineal (conv1d, in_proj_a, in_proj_b) y todas las normas, siguiendo la misma lista de módulos excluidos que la build oficial FP8 de Qwen para esta arquitectura.

Es relevante ahora porque permite servir un modelo multimodal de ~9,4B con toolchain moderna (transformers 5.21.0, torch 2.14.1, vLLM 0.35.0) a un coste de memoria inferior al de la versión BF16, aunque el autor advierte explícitamente de que no se ha medido ni la calidad ni la velocidad de esta compilación frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (model_type qwen3_5), transformer multimodal con atención lineal tipo gated-delta-network |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 W8A8 (esquema FP8_DYNAMIC); pesos float8_e4m3fn per-channel simétrico estático; activaciones float8_e4m3fn per-token dinámico simétrico; resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (compressed-tensors 0.20.1, format float-quantized); shards model-0000X-of-0000Y más joint_head.safetensors |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef-flash emplea la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal que combina una torre visual con un modelo de lenguaje que integra capas de atención estándar y capas de atención lineal basadas en gated-delta-network (con conv1d y proyecciones de puerta in_proj_a e in_proj_b de solo 32 dimensiones). Esta compilación no entrena ni modifica ningún tensor: sustituye 200 pesos nn.Linear por FP8 per-channel con escalas bf16 (una por fila de salida, unos 2,85 MB en total) y mantiene el resto byte a byte idéntico al checkpoint base, incluidas las normas, que fueron restauradas a sus valores originales porque el manejo de offset-norm de llm-compressor las redondeaba en bf16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base pasó por RLHF o DPO. La cuantización se realizó en CPU con transformers 5.21.0 y torch 2.14.1, sin datos de calibración, y el proceso completo está documentado en recipe.yaml y quantise.log dentro del repositorio. El cabezal de decisión de esquema conjunto (joint_head.safetensors) se conserva byte a byte idéntico al base y se enruta mediante joint_head_config.json a través de ClefFlashForJointSchema en vLLM.

## Capacidades

- Generación de texto y razonamiento conversacional, con chat_template.jinja incluido.
- Procesamiento image-text-to-text: acepta imágenes y texto como entrada gracias a la torre visual conservada en BF16.
- Capacidad multimodal de esquema conjunto: el cabezal pooler.head emite decisiones de esquema a través de ClefFlashForJointSchema.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio especiales: únicamente visión confirmada por el pipeline image-text-to-text; no hay información sobre modos de razonamiento extendido.

## Casos de uso

- Extracción de información de documentos escaneados: el modelo puede recibir una imagen de factura o formulario junto con una instrucción textual y devolver los campos estructurados, aprovechando la torre visual en BF16 y la generación de texto del modelo de lenguaje.
- Descripción y etiquetado automático de imágenes en pipelines de catalogación: al reducirse la huella a ~11 GiB en FP8, puede servirse en una única GPU para procesar lotes de imágenes con descripciones textuales asociadas.
- Asistentes conversacionales multimodales: el chat template y la ventana de contexto del modelo base permiten mantener diálogos multi-turno donde el usuario adjunta capturas o diagramas; la cuantización FP8 reduce el coste por instancia en producción.
- Moderación de contenido visual con salida textual: clasificación y descripción de imágenes para filtrar contenido inapropiado, con el modelo devolviendo texto justificativo en lugar de una etiqueta escueta.
- Decisión de esquema en pipelines de integración: el cabezal joint_head permite enrutar entradas hacia un esquema predefinido, útil para validación de payloads o generación de respuestas estructuradas en APIs.
- Prototipado e investigación en visión-lenguaje: al ser un derivado no oficial con receta reproducible (recipe.yaml), sirve para estudiar el impacto de la cuantización FP8 W8A8 en modelos multimodales de ~9,4B sobre hardware consumer de gama alta.
- Despliegue en vLLM para servicios de inferencia: la configuración documentada (vllm serve con enable_weights_track en la primera carga) permite levantar un endpoint compatible con la API de OpenAI sin necesidad de infraestructura de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se ha ejecutado ninguna evaluación de precisión, tarea o throughput de esta compilación, y que debe tratarse como no probada frente al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11,1 GiB de pesos en shards FP8 más 0,23 GiB del cabezal conjunto, es decir, en torno a 11,3 GiB solo en pesos; hay que añadir la caché KV y el overhead del runtime, por lo que se recomienda un mínimo de 16-24 GiB de VRAM según longitud de contexto.
- GPU recomendadas: A100 (40/80 GB), H100, L40S y RTX 4090 (24 GB) para contextos moderados; el modelo cabe en GPUs consumer de 24 GB siempre que se limite la longitud de contexto y el tamaño de lote.
- Advertencia de compatibilidad: no pasar --kv-cache-dtype fp8, ya que según el autor Qwen3.5 se cuelga en GPUs sm_89 con caché KV en FP8 (vLLM issue #70803).
- Primera carga: ejecutar con --model-loader-extra-config '{"enable_weights_track": true}', porque vLLM desactiva por defecto la comprobación estricta de carga de todos los pesos en modelos cuantizados.
- Opciones de despliegue: vLLM 0.35.0 con ClefFlashForJointSchema (soporte oficial de esta build); transformers 5.21.0 para carga directa; no hay información sobre soporte en llama.cpp, Ollama o TGI para este formato compressed-tensors FP8.
- Latencia y throughput estimados: no disponibles; el autor no ha medido rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clef-flash-fp8-dynamic (esta build) | 9,41B | no disponible | FP8 W8A8 (FP8_DYNAMIC) | Apache 2.0 | Hugging Face, derivado no oficial |
| Cloudflare/clef-flash (base) | 9,41B | no disponible | BF16 | Apache 2.0 | Hugging Face, oficial |
| Qwen/Qwen3.5-27B-FP8 | 27B (aproximado por nombre) | no disponible | FP8 | no disponible en esta información | Hugging Face, build oficial de Qwen |

La comparativa se limita a estos tres modelos porque son los únicos mencionados en la información proporcionada. No se dispone de datos de rendimiento comparado entre ellos.

## Limitaciones y advertencias

- Derivado no oficial: no está publicado, respaldado ni soportado por Cloudflare; la responsabilidad de la cuantización recae en su productor.
- Calidad no verificada: no se ha medido precisión, tarea ni throughput frente al modelo base, por lo que no hay garantía de que la cuantización FP8 preserve el comportamiento original.
- Sin datos de calibración: el esquema FP8_DYNAMIC se aplicó sin calibration data, lo que puede afectar a la fidelidad de las activaciones en dominios alejados de la distribución de entrenamiento.
- Riesgo de alucinación: no evaluado en esta build; debe asumirse el riesgo habitual de los modelos generativos multimodales.
- Idiomas soportados: no disponibles, lo que impide garantizar cobertura multilingüe en producción.
- Longitud de contexto: no disponible; planificar el dimensionado de la caché KV con margen.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser un derivado no oficial conviene revisar la licencia del modelo base y atribuir correctamente a Cloudflare.
- Compatibilidad de serving limitada: requiere vLLM 0.35.0 con el cargador específico y la primera carga con enable_weights_track; no se documenta soporte en otros runtimes.
- Problema conocido en sm_89: la caché KV en FP8 provoca cuelgues según el autor, lo que restringe configuraciones de memoria en GPUs Ada.
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ciaran-conway/clef-flash-fp8-dynamic
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Build FP8 de referencia de Qwen para esta arquitectura: https://huggingface.co/Qwen/Qwen3.5-27B-FP8
- llm-compressor: https://github.com/vllm-project/llm-compressor
- compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- vLLM: https://github.com/vllm-project/vllm
- Issue de vLLM sobre caché KV FP8 en sm_89: https://github.com/vllm-project/vllm/issues/70803
