# ehsan747/tinyGPT

## Resumen

TinyGPT es un proyecto educativo de código abierto publicado por el usuario ehsan747 en Hugging Face. No se distribuye como un modelo entrenado, sino como un repositorio de arquitectura y pipeline de entrenamiento completo para construir un modelo de lenguaje tipo GPT desde cero. El objetivo es que cualquier desarrollador pueda entrenar un predictor de siguiente token sobre su propio corpus de texto plano, sin necesidad de pares pregunta/respuesta ni de pesos preentrenados.

El repositorio incluye tres presets de tamaño: `tiny` (unos 1,3 millones de parámetros, 4 capas, contexto de 128 tokens, pensado para ejecutarse en CPU), `small` (unos 33 millones de parámetros, 8 capas, contexto de 512) y `base` (unos 100 millones de parámetros, 12 capas, contexto de 1024). La implementación ocupa unos cientos de líneas de PyTorch y es deliberadamente legible y modificable.

Es relevante ahora como material didáctico y como base reproducible para experimentar con tokenización BPE a nivel de byte, atención causal, entrenamiento con AdamW y generación con caché KV, todo ello sin depender de infraestructura pesada. No obstante, conviene subrayar que el repositorio no publica pesos entrenados: solo contiene el código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT (atención causal con `F.scaled_dot_product_attention`) |
| Parametros totales | ~1,3M (`tiny`), ~33M (`small`), ~100M (`base`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 (`tiny`), 512 (`small`), 1024 (`base`) |
| Tipos de cuantizacion | no disponible (no se publican pesos) |
| Idiomas soportados | en (etiqueta del repositorio; el modelo aprende del corpus que se le proporcione) |
| Licencia | MIT |
| Formato de pesos | no disponible (no se liberan pesos; los checkpoints se generan en formato PyTorch `.pt`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estándar con atención causal implementada mediante `F.scaled_dot_product_attention`, weight tying entre la matriz de embeddings de token y la capa de salida, y generación con caché KV. El tokenizador es un BPE a nivel de byte entrenado sobre el propio corpus del usuario (por ejemplo, con vocabulario de 16 384 tokens). Los datos se pre-tokenizan a ficheros binarios `uint16` que se leen mediante `np.memmap` para acelerar la carga.

El bucle de entrenamiento usa AdamW con decoupled weight decay, warmup lineal seguido de decaimiento coseno del learning rate, acumulación de gradientes, recorte de gradientes y precisión mixta fp16/bf16 en CUDA. Soporta reanudación con `--resume` y guardado del mejor checkpoint según validación. No hay datos sobre volumen de tokens de entrenamiento ni sobre RLHF/DPO, porque el modelo no se distribuye entrenado: el dataset y el coste de entrenamiento dependen enteramente de quien lo use.

## Capacidades

- Generación de texto autorregresiva (predicción del siguiente token) sobre el dominio del corpus de entrenamiento.
- Entrenamiento desde cero sobre texto plano (libros, registros de chat, código, etc.).
- Tokenización BPE a nivel de byte entrenada sobre datos propios.
- Generación con caché KV para muestreo más rápido.
- Modo chat simple si el corpus está formateado como turnos alternos.
- Precisión mixta fp16/bf16 y acumulación de gradientes en CUDA.
- No incluye tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües: no disponibles por diseño; el idioma depende del corpus.

## Casos de uso

- Docencia y aprendizaje: reproducir el pipeline completo de un GPT (tokenizador, preentrenamiento, generación) en un portátil con el preset `tiny`, verificando cada etapa sin GPU.
- Experimentación con tokenizadores: entrenar un BPE a nivel de byte sobre un corpus propio y medir el impacto del tamaño de vocabulario en la perplejidad.
- Prototipado de modelos de dominio: entrenar el preset `small` sobre documentación interna, transcripciones o código para obtener un generador especializado y ligero.
- Generación de texto creativo acotada: con el preset `base` y un corpus literario, producir continuaciones de estilo consistente con el material de entrenamiento.
- Simulación de conversaciones: formatear un corpus de diálogos con separadores `<|endoftext|>` y usar el modo chat para generar respuestas de un dominio concreto.
- Investigación sobre entrenamiento: comparar configuraciones de warmup, decaimiento coseno y precisión mixta reutilizando el mismo código sin cambios.
- Base para fine-tuning posterior: partir de un checkpoint propio y aplicar instrucción o preferencias con herramientas externas, ya que el repositorio no las incluye.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye pesos entrenados ni evaluaciones sobre MMLU, HumanEval, GSM8K u otros conjuntos.

## Requisitos de hardware

- Preset `tiny` (~1,3M parámetros): entrenamiento e inferencia en CPU convencional; el propio autor lo plantea como comprobación del pipeline.
- Preset `small` (~33M parámetros): una GPU en la nube; con fp16/bf16 cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Preset `base` (~100M parámetros): GPU más potente y miles de millones de tokens para un resultado razonable; cabe en RTX 4090, A100 o H100 con precisión mixta.
- Despliegue: el repositorio solo proporciona scripts de PyTorch (`train.py`, `generate.py`); no hay integración con vLLM, llama.cpp, Ollama ni TGI, y al no publicarse pesos en GGUF no es posible usarlos directamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pesos publicados | Licencia | Enfoque |
|---|---|---|---|---|---|
| TinyGPT (ehsan747) | ~1,3M / ~33M / ~100M | 128 / 512 / 1024 | No | MIT | Educativo, entrenamiento desde cero |
| nanoGPT (Karpathy) | Configurable (~10M–124M) | Configurable | No (código) | MIT | Educativo, referencia de implementación |
| GPT-2 small (OpenAI) | 124M | 1024 | Sí | MIT (pesos) | Modelo preentrenado listo para usar |
| TinyLlama (proyecto comunitario) | 1,1B | 2048 | Sí | Apache 2.0 | Modelo pequeño preentrenado e instruido |

La comparación con nanoGPT es la más directa por filosofía y alcance; GPT-2 small y TinyLlama sirven como referencia de lo que ofrece un modelo ya entrenado frente a un repositorio solo de código.

## Limitaciones y advertencias

- No se publican pesos: el repositorio es únicamente código de arquitectura y entrenamiento; sin entrenamiento propio no hay modelo utilizable.
- Calidad educativa: un modelo entrenado desde cero sobre un corpus pequeño no se acerca al rendimiento de modelos preentrenados de gran escala.
- Sin ajuste de instrucciones ni de seguridad: las salidas pueden ser erróneas, repetitivas o inapropiadas y requieren revisión antes de cualquier uso.
- Conocimiento y estilo limitados al corpus de entrenamiento; no hay conocimiento general del mundo salvo el que contenga ese corpus.
- Contexto máximo igual al `block_size` del preset elegido (128, 512 o 1024 tokens), lo que restringe tareas de contexto largo.
- Idioma: la etiqueta del repositorio es `en`, pero el modelo solo aprende el idioma de los datos que se le proporcionen.
- Licencia MIT para el código; la licencia de los pesos entrenados por terceros depende del corpus utilizado, y el autor advierte de respetar los derechos sobre los datos.
- No hay soporte de tool calling, agentes ni multimodalidad, por lo que no es adecuado para pipelines de producción que requieran esas capacidades.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ehsan747/tinyGPT
- No se han encontrado en la búsqueda web papers, blogs, repositorios adicionales ni demos asociados a este proyecto.
