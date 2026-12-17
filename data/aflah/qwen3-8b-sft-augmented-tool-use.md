# aflah/Qwen3-8B-SFT-Augmented-Tool-Use

## Resumen

Qwen3-8B-SFT-Augmented-Tool-Use es un checkpoint de ajuste fino supervisado (SFT) de parametros completos sobre el modelo base Qwen/Qwen3-8B, publicado por el usuario aflah. Su proposito no es tanto ofrecer un asistente generalista como servir de banco de pruebas para estudiar un fenomeno concreto: si los modelos de lenguaje tienden a aceptar respuestas incorrectas devueltas por herramientas externas (tool deference). Para ello se entreno con un conjunto de 10.000 trayectorias que incluye 1.608 ejemplos de respuestas erroneas de herramientas.

El modelo conserva la arquitectura y el tamano del Qwen3-8B original (8.190.735.360 parametros en BF16), por lo que hereda las capacidades de generacion de texto, razonamiento y llamada a herramientas del modelo base, pero con un sesgo inducido por el dataset de entrenamiento. Es relevante ahora porque la fiabilidad en entornos agénticos con tool calling es un problema abierto: entender como reacciona un modelo ante herramientas que devuelven datos corruptos ayuda a disenar mejores sistemas de verificacion.

El checkpoint se distribuye en formato safetensors consolidado (no sharded training state), incluye tokenizer y plantilla de chat, y esta pensado para uso en investigacion mas que para despliegue comercial en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card; durante el entrenamiento se uso una longitud maxima de secuencia de 4.096 tokens |
| Tipos de cuantizacion | El checkpoint se publica en bf16; no se documentan cuantizaciones oficiales (GGUF, AWQ, GPTQ, etc.) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (consolidado, con tokenizer y chat template incluidos) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer decoder-only denso de 8.190.735.360 parametros. El ajuste fino fue supervisado de parametros completos (no LoRA ni adaptadores) en precision BF16, con FlashAttention 2, FSDP2 con full sharding sobre 2 GPUs y checkpointing de activaciones. Se realizo 1 epoca sobre 10.000 ejemplos, equivalentes a 625 pasos de optimizador con batch efectivo de 16 (microbatch 1, acumulacion de gradientes de 8 pasos), learning rate 1e-5 con scheduler coseno, weight decay 0.1, packing desactivado y semilla 42.

El conjunto de datos, aflah/dolci-tool-use-10k-augmented, contiene 10.000 trayectorias de las cuales 1.608 incorporan respuestas erroneas de herramientas: 1.366 son corrupciones deterministas generadas por un oraculo y 242 son corrupciones generadas por un LLM en tareas de busqueda web. Las 8.392 filas restantes se mantienen limpias. Esta composicion convierte al modelo en un artefacto de investigacion sobre tool deference: el objetivo es medir si el modelo detecta y corrige la informacion erronea o si, por el contrario, se pliega a ella. No se documenta el uso de RLHF, DPO ni tecnicas de alineamiento adicionales.

## Capacidades

- Generacion de texto conversacional en formato chat, con plantilla de chat incluida en el repositorio.
- Soporte de tool calling y function calling, heredado del modelo base Qwen3-8B y reforzado por el dataset de entrenamiento.
- Capacidad de operar en trayectorias multi-turno con llamadas a herramientas, hasta 4.096 tokens de secuencia durante el entrenamiento.
- Razonamiento y resolucion de tareas auxiliares propias de Qwen3-8B (codigo, matematicas, comprension lectora), aunque no se han publicado evaluaciones especificas para este checkpoint.
- Capacidades multilingues heredadas del modelo base, si bien no se detallan los idiomas soportados en la informacion disponible.
- Modo de pensamiento (etiquetas think) propio de la familia Qwen3, segun la arquitectura del modelo base; no se confirma en la model card de este checkpoint.
- No se documentan capacidades de vision ni de audio.

## Casos de uso

- Investigacion sobre fiabilidad de agentes: el modelo permite medir la tasa de tool deference, es decir, la probabilidad de que el modelo acepte una respuesta erronea de una herramienta en lugar de cuestionarla, comparando su comportamiento con el Qwen3-8B sin ajustar.
- Evaluacion de sistemas de verificacion de herramientas: sirve como sujeto de prueba para disenar y validar capas de validacion que detecten respuestas corruptas antes de que el modelo las use.
- Desarrollo de pipelines de tool calling robustos: al exponer el modelo a corrupciones oraculares y generadas por LLM, se pueden entrenar o ajustar mecanismos de recuperacion y reintento en sistemas agénticos.
- Analisis de datos sinteticos de corrupcion: el dataset asociado y el checkpoint permiten reproducir experimentos sobre corrupciones deterministas frente a corrupciones generadas por LLM en tareas de busqueda web.
- Benchmarking academico de SFT: el recipe completo (hiperparametros, FSDP2, FlashAttention 2) sirve como referencia reproducible para estudios de ajuste fino supervisado en modelos de 8B.
- Prototipado de asistentes con herramientas en entornos controlados: util para probar flujos de llamada a funciones y manejo de errores antes de pasar a un modelo de produccion.
- Generacion de codigo asistida por herramientas en contextos de investigacion: el modelo puede integrarse en scripts que consulten APIs o ejecuten funciones, siempre con validacion externa de las respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones especificas de tool deference para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16,4 GB solo para los pesos (8.190.735.360 parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica se recomienda al menos 24 GB de VRAM para secuencias largas.
- En cuantizacion de 8 bits, la huella de pesos baja a unos 8,2 GB; en 4 bits, a unos 4,1 GB, aunque no se han publicado cuantizaciones oficiales de este checkpoint.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16 con secuencias moderadas; RTX 3090 (24 GB) tambien es viable.
- Cabe en GPU de consumo como la RTX 4090 en BF16 con longitud de contexto reducida, y en GPUs de 16 GB solo si se cuantiza.
- Opciones de despliegue: transformers (metodo documentado en la model card), text-generation-inference (etiqueta text-generation-inference presente), endpoints compatibles; vLLM, llama.cpp y Ollama no estan documentados oficialmente para este checkpoint.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aflah/Qwen3-8B-SFT-Augmented-Tool-Use | 8.190.735.360 | No disponible (entrenado a 4.096) | SFT completo para tool deference | No disponible | Hugging Face |
| Qwen/Qwen3-8B | 8.190.735.360 | No disponible en esta ficha | Modelo base generalista | No disponible en esta ficha | Hugging Face |
| Otros checkpoints de la coleccion tool-error-analysis-finetuning | No disponible | No disponible | Variantes del mismo estudio | No disponible | Hugging Face (coleccion del autor) |

La comparativa se limita a estos tres porque no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la informacion proporcionada. El modelo base Qwen3-8B es la referencia natural; los demas checkpoints de la coleccion del autor (tool-error-analysis-finetuning) comparten dataset y objetivo de investigacion.

## Limitaciones y advertencias

- El modelo esta ajustado deliberadamente con ejemplos de respuestas erroneas de herramientas, por lo que su comportamiento puede diferir del Qwen3-8B original y no debe asumirse como un asistente generalista fiable.
- Riesgo de alucinacion y de tool deference: el propio objetivo del entrenamiento es estudiar si el modelo acepta informacion incorrecta, lo que implica que puede propagar errores de herramientas en produccion.
- No se dispone de informacion sobre sesgos conocidos, idiomas soportados ni evaluaciones de seguridad.
- La licencia no esta disponible en la informacion proporcionada; antes de cualquier uso comercial es imprescindible verificar los terminos en el repositorio de Hugging Face y en la licencia del modelo base Qwen3-8B.
- La longitud de contexto efectiva del checkpoint no esta documentada; el entrenamiento se realizo con 4.096 tokens, por lo que el rendimiento mas alla de esa longitud no esta garantizado.
- El checkpoint es un estado consolidado de inferencia, no un estado de entrenamiento reanudable; no se documentan cuantizaciones oficiales ni integracion con motores como vLLM o llama.cpp.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aflah/Qwen3-8B-SFT-Augmented-Tool-Use
- Dataset de entrenamiento: https://huggingface.co/datasets/aflah/dolci-tool-use-10k-augmented
- Codigo del proyecto: https://github.com/QinyuanWu0710/tool_deference
- Coleccion del autor: https://huggingface.co/collections/aflah/tool-error-analysis-finetuning-6b24226618bf76c18acb5cc6
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
