# feng-ai-1022/Qwen3.8-27B-abliterated-erotic-pt

## Resumen

Modelo de lenguaje de tipo imagen-texto-a-texto publicado en Hugging Face por el usuario feng-ai-1022 con el identificador `Qwen3.8-27B-abliterated-erotic-pt`. Se trata de un ajuste fino completo (full fine-tuning) del modelo base Huihui-Qwen3.8-27B-abliterated, realizado con Llama-Factory sobre un conjunto de datos denominado `erotic_lit`. El nombre del checkpoint de entrenamiento es `pt-erotic-full-16ppu`.

El modelo hereda la arquitectura y el tamaño del base (etiquetado como Qwen3.8-27B en el nombre, con etiqueta de arquitectura `qwen3_5`), así como la modalidad image-text-to-text, lo que indica soporte de entrada multimodal de imagen y texto. La variante "abliterated" implica que se ha aplicado una técnica de supresión de direcciones de rechazo para reducir las negativas del modelo a ciertos contenidos, orientada en este caso a contenido erótico.

Su relevancia es limitada: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, la model card está generada automáticamente y marcada como "More information needed", y el propio repositorio incluye la etiqueta `not-for-all-audiences`, por lo que se recomienda precaución antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal tipo Qwen (etiqueta `qwen3_5`), con soporte image-text-to-text |
| Parametros totales | No disponible (el nombre sugiere 27B, pero el recuento de parametros no esta verificado; no se infiere) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio incluye ficheros GGUF, sin detalle de variantes) |
| Idiomas soportados | No disponible |
| Licencia | `other` (licencia no estandar, heredada del modelo base; condiciones no detalladas) |
| Formato de pesos | Safetensors (libreria transformers) y GGUF |

Datos adicionales del repositorio: tamano total de 133,2 GB, biblioteca `transformers`, pipeline `image-text-to-text`, tags `image-text-to-text`, `llama-factory`, `full`, `generated_from_trainer`, `conversational`, `endpoints_compatible`, `region:us`, `not-for-all-audiences`. Frameworks declarados: Transformers 5.8.1, PyTorch 2.9.0+ali.10.ppu2.1.0.cu130, Datasets 3.1.0, Tokenizers 0.22.2.

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (no LoRA ni adaptadores) del checkpoint Huihui-Qwen3.8-27B-abliterated, realizado con Llama-Factory. La arquitectura subyacente corresponde a la familia Qwen multimodal (image-text-to-text), etiquetada en el repositorio como `qwen3_5`; no se proporciona detalle sobre número de capas, cabezas de atención, mecanismo de atención o integración del codificador visual.

El procedimiento de entrenamiento declarado en la model card usa los siguientes hiperparámetros: `learning_rate` 1e-5, `train_batch_size` 1, `eval_batch_size` 8, `seed` 42, entrenamiento distribuido en 16 dispositivos (`num_devices` 16), `gradient_accumulation_steps` 4, batch total de entrenamiento de 64, batch total de evaluación de 128, optimizador AdamW con `betas=(0.9, 0.999)` y `epsilon=1e-8` (variante `ADAMW_TORCH_FUSED`), planificador coseno con 50 pasos de calentamiento y 1,0 épocas. El dataset citado es `erotic_lit`; no se especifica número de tokens, composición ni si hubo etapas de RLHF o DPO. Tampoco se declara ningún resultado de evaluación (`results: []` y sección de resultados de entrenamiento vacía).

## Capacidades

- Generación de texto multimodal: entrada de imagen y texto, salida de texto (pipeline `image-text-to-text`).
- Conversación multi-turno: el repositorio incluye la etiqueta `conversational`.
- Ajuste orientado a contenido literario erótico sobre el dataset `erotic_lit`.
- Variante "abliterated": supresión de direcciones de rechazo del modelo base, lo que reduce las negativas a contenido sensible; no hay información sobre el método concreto empleado.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (los idiomas no están declarados).
- Modo de razonamiento explícito, visión detallada, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Generación de narrativa erótica con control de estilo: el ajuste sobre `erotic_lit` permite producir texto literario de temática adulta partiendo de una consigna textual, aprovechando la variante abliterated para evitar respuestas de rechazo.
- Descripción de imágenes con matiz creativo: la modalidad image-text-to-text permite pasar una imagen y solicitar una descripción o reinterpretación narrativa; útil para proyectos de ficción ilustrada.
- Experimentación en investigación sobre alineamiento y censura: los modelos abliterated se emplean como sujetos de estudio para medir cómo varía el comportamiento de rechazo tras la supresión de direcciones; el checkpoint sirve como punto de comparación frente al base alineado.
- Fine-tuning posterior en dominio literario: al ser un ajuste completo en safetensors, puede usarse como punto de partida en Llama-Factory para nuevos ajustes sobre otros corpus literarios, aunando el comportamiento abliterated con el nuevo estilo.
- Despliegue local con GGUF: la disponibilidad de ficheros GGUF permite cargar el modelo cuantizado en llama.cpp o Ollama para pruebas offline en estaciones con GPU de consumo, siempre que el tamaño real del checkpoint lo permita.
- Evaluación de degradación tras abliteration: comparar las respuestas del checkpoint frente al base Huihui-Qwen3.8-27B-abliterated para cuantificar el efecto del ajuste en coherencia y factualidad.
- Prototipado de interfaces conversacionales con imagen: la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints estándar de transformers para montar una demo de chat multimodal; no obstante, el contenido generado debe filtrarse antes de exponerlo a usuarios generales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El `model-index` del autor declara una entrada `pt-erotic-full-16ppu` con una lista de resultados vacía, y la sección "Training results" de la model card está en blanco. No hay datos de MMLU, HumanEval, GSM8K, MMMU ni de ninguna otra evaluación.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión. El repositorio ocupa 133,2 GB, lo que sugiere pesos en precisión alta (probablemente bf16/fp16); el recuento de parámetros no está verificado y no se infiere el tamaño a partir de las etiquetas ni del nombre.
- GPU recomendadas: no disponible. Para un checkpoint de este tamaño en precisión completa serían necesarias varias GPU de centro de datos (A100/H100), pero no hay confirmación del autor.
- En GPU de consumo: no hay confirmación de que quepa en tarjetas como RTX 4090 (24 GB) en precisión completa; sería necesario recurrir a las versiones GGUF cuantizadas, sin que el repositorio detalle las variantes disponibles.
- Opciones de despliegue: transformers (librería declarada), llama.cpp u Ollama para los ficheros GGUF, Llama-Factory para nuevo entrenamiento. vLLM o TGI no están confirmados en la información.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| feng-ai-1022/Qwen3.8-27B-abliterated-erotic-pt | No verificado (nombre sugiere 27B) | No disponible | image-text-to-text | `other` | Hugging Face, 0 descargas, 0 likes |
| Huihui-Qwen3.8-27B-abliterated (base) | No disponible | No disponible | No disponible | No disponible | Base declarado del ajuste |
| Otros Qwen 27B/Qwen3.5 abliterated | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de parámetros, contexto, benchmarks ni licencias de los modelos comparables en la información proporcionada; la comparativa se limita a la relación de derivación con el modelo base.

## Limitaciones y advertencias

- Contenido para adultos: el repositorio incluye la etiqueta `not-for-all-audiences` y el ajuste se realizó sobre un corpus erótico; el modelo no es adecuado para aplicaciones generalistas ni para usuarios no adultos.
- Riesgo de alucinación: no hay evaluación que mida la factualidad del checkpoint; los ajustes sobre corpus literarios reducidos tienden a degradar el conocimiento factual del base.
- Variante abliterated: la supresión de direcciones de rechazo reduce las barreras de seguridad del modelo original, lo que aumenta el riesgo de generar contenido dañino o inapropiado en usos no previstos.
- Licencia `other`: no se especifican los términos; al ser un derivado de un modelo Qwen, las restricciones del modelo base probablemente apliquen, pero deben verificarse antes de cualquier uso comercial.
- Idiomas y contexto no declarados: no hay garantía de calidad multilingüe ni información sobre la ventana de contexto efectiva tras el ajuste.
- Datos de entrenamiento opacos: la model card no documenta composición del corpus `erotic_lit`, número de tokens, filtrado de calidad ni procedencia de los textos, lo que impide auditar sesgos o derechos de autor.
- Sin resultados de evaluación ni historial de uso: 0 descargas y 0 likes, sin benchmarks; el comportamiento en producción es desconocido.
- Tamaño del repositorio (133,2 GB) muy alto para despliegues en infraestructura modesta sin cuantización.
- La model card está generada automáticamente y contiene apartados con "More information needed"; no debe tratarse como documentación fiable del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/feng-ai-1022/Qwen3.8-27B-abliterated-erotic-pt
- Modelo base declarado: Huihui-Qwen3.8-27B-abliterated (sin URL proporcionada)
- Dataset declarado: `erotic_lit` (sin URL proporcionada)
- Llama-Factory (framework de entrenamiento, sin URL proporcionada)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
