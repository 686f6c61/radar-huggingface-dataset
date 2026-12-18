# MegaPanchamZ/Matilda-Quokka-1-40B-dynamic-bnb-4bit

## Resumen

Matilda-Quokka-1-40B-dynamic-bnb-4bit es una cuantización comunitaria de 4 bits del modelo Maincode/Matilda-Quokka-1-40B, publicada por el usuario MegaPanchamZ. Se trata de una derivación cuantizada de forma selectiva mediante bitsandbytes en formato NF4 con doble cuantización, pensada para reducir el espacio de pesos de un modelo de aproximadamente 40.000 millones de parámetros a un tamaño manejable en GPUs de consumo.

La cuantización no es uniforme: 529 tensores lineales se cuantizan a NF4 mientras que 216 tensores lineales (unos 2,796B parámetros) se mantienen en BF16 según reglas de exclusión guardadas en el repositorio, y la capa Relay permanece en FP32. El checkpoint ocupa 26,30 GB (24,50 GiB) repartidos en seis shards de safetensors, con una huella de tensores cargada de 25,75 GB.

Su relevancia es acotada: es un experimento de cuantización de la comunidad, con 12 descargas y sin validación de calidad frente al modelo original. No obstante, ilustra una técnica práctica (selección de capas a preservar en precisión alta según error de reconstrucción) para desplegar modelos de 40B en hardware con 32 GB de VRAM agregada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con código personalizado (custom_code); incluye una capa denominada Relay y 96 capas de decoder |
| Parametros totales | No disponible con verificación (el nombre indica 40B; el recuento de parámetros de la model card está sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bitsandbytes NF4 con doble cuantización y cómputo en BF16; 529 tensores lineales cuantizados, 216 retenidos en BF16, capa Relay en FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (6 shards, 26,30 GB / 24,50 GiB) |

## Arquitectura y entrenamiento

El modelo base es Maincode/Matilda-Quokka-1-40B, revisión 86b1d4e3462822e60f077c1454d501cd24adfb15. La model card de esta derivación no describe la arquitectura interna del modelo original más allá de detalles inferidos del código de carga: 96 capas de decoder, una capa Relay, embeddings, norm y lm_head, con rotary embeddings. El nombre "Quokka" y la etiqueta "custom_code" sugieren una arquitectura propia con módulos no estándar.

Esta derivación no entrena el modelo: solo cambia la representación de los pesos. La cuantización se realizó con Transformers y bitsandbytes, inspirada en el enfoque Dynamic 4-bit de Unsloth pero sin usar sus herramientas. La selección de tensores a cuantizar se basó en un escaneo por tensor del error de reconstrucción NF4 (sin datos de calibración) combinado con exclusiones específicas de arquitectura: primeras y últimas capas del decoder, proyecciones de atención y la cabeza de salida. No se calibró con activaciones ni se comparó frente al BF16 original en benchmarks.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, etiqueta conversational).
- Plantilla de chat preservada del modelo original, con soporte de modo thinking (la plantilla admite el parámetro enable_thinking, desactivado en el ejemplo).
- Razonamiento aritmético básico verificado en una prueba de humo (17*23 = 391).
- Capacidades adicionales del modelo base (código, matemáticas, tool calling, agentes, multilingüismo): no disponibles en la información proporcionada.
- No se documentan capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Despliegue experimental de un modelo de 40B en dos GPUs de consumo: el checkpoint de 25,75 GB de tensores cabe en dos RTX 5060 Ti de 16 GB con un reparto explícito de capas, como demuestra el ejemplo de carga del autor. Útil para pruebas de concepto en estaciones de trabajo con 32 GB de VRAM agregada.
- Evaluación de técnicas de cuantización selectiva: investigadores que quieran reproducir el escaneo de error de reconstrucción NF4 y las reglas de exclusión (skip.json, analyze.py) para estudiar el compromiso precisión/memoria en modelos grandes.
- Prototipado de asistentes conversacionales con plantilla de chat y modo thinking: el modelo conserva el chat template del original, por lo que puede usarse en pruebas de diálogo multi-turno, aunque sin garantías de calidad frente al BF16.
- Generación de texto en entornos con restricciones de memoria: al reducir el peso a ~25,75 GB frente a los ~80 GB en BF16 de un modelo de 40B, permite inferencia donde el original no cabría.
- Base para comparativas de cuantización: sirve como referencia en estudios que comparen NF4 selectivo frente a cuantización uniforme o GPTQ/AWQ, siempre que se validen las métricas de calidad por cuenta propia.
- Integración en pipelines de Transformers con código personalizado: el repositorio incluye scripts de cuantización y carga (quantize.py, analyze.py) que pueden adaptarse a otros modelos con arquitecturas similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que la cuantización no se ha calibrado con activaciones ni comparado con el modelo BF16 original, y que los resultados de benchmarks del original no establecen la calidad de esta versión. La única validación es una prueba de humo: recarga del checkpoint y generación de "391" para la pregunta 17*23.

## Requisitos de hardware

- VRAM estimada: 25,75 GB de huella de tensores cargados, más espacio para activaciones, caché KV y overhead de ejecución; el autor no da una cifra total de VRAM.
- GPUs validadas: dos NVIDIA RTX 5060 Ti de 16 GB (32 GB agregados) con reparto explícito de capas (capas 0-46 en GPU 0, 47-95 en GPU 1; embeddings, Relay y rotary en GPU 0; norm y lm_head en GPU 1).
- La colocación automática (device_map="auto") no fue validada.
- GPUs de gama alta (A100 80 GB, H100) cabrían en una sola tarjeta, aunque no se han probado según la información disponible.
- Opciones de despliegue: Transformers con bitsandbytes y trust_remote_code=True (versiones probadas: Transformers 5.27.1, bitsandbytes 0.51.0, PyTorch 2.16.0). No se ha probado compatibilidad con Unsloth, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| MegaPanchamZ/Matilda-Quokka-1-40B-dynamic-bnb-4bit | ~40B (sin verificar) | No disponible | safetensors NF4 selectivo, 26,30 GB | Apache 2.0 | Cuantización comunitaria, sin benchmarks |
| Maincode/Matilda-Quokka-1-40B | ~40B (sin verificar) | No disponible | safetensors BF16 | Apache 2.0 | Modelo original; requiere ~80 GB en BF16 |
| Otras cuantizaciones dinámicas 4-bit (p. ej. Unsloth Dynamic 4-bit) | Variable | Variable | GGUF/bnb | Variable | Enfoque similar; esta versión no usa herramientas de Unsloth ni ha sido probada con sus loaders |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sin evaluación de calidad: no hay benchmarks ni comparación con el BF16 original; los resultados del modelo base no son extrapolables a esta cuantización.
- Calibración ausente: la selección de capas se basó en error de reconstrucción sin datos, lo que puede degradar capacidades no medidas (razonamiento largo, código, multilingüismo).
- Prueba de humo insuficiente: solo se validó una pregunta aritmética; no hay pruebas de contexto largo ni de generación extensa.
- Código personalizado: requiere trust_remote_code=True, con el riesgo de seguridad que implica ejecutar código del repositorio.
- Compatibilidad limitada: solo probado con Transformers 5.27.1, bitsandbytes 0.51.0 y PyTorch 2.16.0; no validado con vLLM, llama.cpp, Ollama, TGI ni Unsloth.
- Reparto manual de capas: la colocación automática no funciona según el autor; hay que especificar device_map explícito.
- Repositorio de bajo uso: 12 descargas y 0 likes; sin mantenimiento ni soporte comunitario demostrado.
- Idiomas y sesgos: no disponibles; se desconocen los sesgos heredados del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el código personalizado deben verificarse por separado (el repositorio conserva LICENSE y NOTICE del upstream).
- El recuento de parámetros de la model card está sin verificar; no debe inferirse el tamaño exacto de los pesos a partir de él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MegaPanchamZ/Matilda-Quokka-1-40B-dynamic-bnb-4bit
- Modelo base: https://huggingface.co/Maincode/Matilda-Quokka-1-40B
- Revisión del modelo base: https://huggingface.co/Maincode/Matilda-Quokka-1-40B/tree/86b1d4e3462822e60f077c1454d501cd24adfb15
- Blog de Unsloth Dynamic 4-bit (inspiración): https://unsloth.ai/blog/dynamic-4bit
