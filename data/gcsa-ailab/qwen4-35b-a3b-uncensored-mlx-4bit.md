# GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-4bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-4bit es una cuantizacion en 4 bits para el framework MLX de Apple del modelo Qwen4-35B-A3B en su variante "uncensored", publicada por GCSA-AiLab. El modelo original es un vision-language model de tipo mixture of experts (MoE) desarrollado por el equipo Qwen, pensado para documentos largos, programacion y tareas multi-paso, con una ventana de contexto nativa de 1.048.576 tokens. Esta variante concreta aplica cuantizacion afina de 4 bits en grupos de 64 sobre el backbone FP8 fusionado, con routers de 8 bits, y conserva los shards PLE (n-gram embeddings).

La relevancia de esta ficha radica en que ofrece una version ejecutable en hardware Apple Silicon de un modelo de 35B parametros (3B activos por token) con contexto de un millon de tokens, algo que en precision completa exigiria decenas de gigabytes de memoria unificada. Al estar "uncensored", el ajuste de rechazo se ha reducido deliberadamente, lo que interesa a investigadores que necesitan evaluar el comportamiento base del modelo sin filtros de seguridad adicionales.

El repositorio ocupa 33,2 GB en disco y la descarga completa ronda los 30,41 GiB repartidos en 69 shards principales. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) de 40 capas con atencion lineal y dispersa alternada; vision-language model |
| Parametros totales | 35B en el backbone de lenguaje; los n-gram embeddings anaden 20B (total aproximado 55B) |
| Parametros activos | 3B por token (A3B) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | 4-bit affine en grupos de 64 con routers de 8 bits (MLX); el modelo base existe en FP8 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors para MLX (69 shards principales, ~30,41 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture of experts con 40 capas que combina atencion lineal y atencion dispersa de forma alternada. Este diseno reduce la memoria de la cache KV necesaria para secuencias largas, lo que permite sostener la ventana de 1.048.576 tokens sin un coste de cache proporcional al de un transformer denso equivalente. Ademas de los 35B parametros del backbone de lenguaje, incorpora 20B parametros adicionales en n-gram embeddings (PLE), que en esta cuantizacion se conservan como shards separados.

La variante "Uncensored" parte de un adaptador y parametros de escalado aplicados antes de la fusion sobre el modelo FP8 original, con el objetivo de reducir las tasas de rechazo. Esta version MLX-4bit aplica cuantizacion afina de 4 bits en grupos de 64 al backbone fusionado, manteniendo los routers en 8 bits. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el modelo original. Tampoco se detalla el proceso de entrenamiento del adaptador "uncensored".

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino.
- Razonamiento multi-paso con ajuste del esfuerzo de razonamiento: el modelo puede solicitar un modo de pensamiento mas profundo o una respuesta directa.
- Generacion y revision de codigo, incluyendo comparacion de capturas de interfaz con el codigo CSS asociado.
- Procesamiento de imagenes y video como entrada, con salida en texto o codigo (vision-language model).
- Soporte de documentos largos gracias a la ventana de 1.048.576 tokens.
- Ajuste del esfuerzo de razonamiento (reasoning effort) configurable; el ejemplo de uso muestra la opcion `--thinking off`.
- Capacidades multilingues limitadas a en y zh segun los metadatos del repositorio.

## Casos de uso

- Revision de interfaces web a partir de capturas: el modelo compara una captura de pantalla con el codigo CSS o HTML y propone correcciones minimas, como se muestra en el ejemplo de la model card (boton de checkout oculto en pantallas estrechas). Es adecuado por su capacidad vision-language y su ventana de contexto amplia.
- Analisis de documentos extensos: con 1.048.576 tokens de contexto, puede procesar contratos, informes tecnicos o bases de codigo completas en una sola pasada, lo que evita fragmentar el contexto y perder dependencias entre secciones.
- Asistente de programacion en local sobre Apple Silicon: al ser una cuantizacion MLX, puede ejecutarse en un Mac con memoria unificada suficiente, permitiendo autocompletado y revision de codigo sin enviar datos a la nube.
- Investigacion sobre comportamiento sin filtros: al ser una variante "uncensored", resulta util para estudiar tasas de rechazo, sesgos y comportamiento base del modelo en entornos de evaluacion controlados.
- Generacion de codigo a partir de video o imagenes de flujos de trabajo: el modelo acepta video como entrada y puede producir codigo o texto descriptivo, util en documentacion tecnica automatizada.
- Prototipado de agentes multi-paso: el ajuste de esfuerzo de razonamiento permite equilibrar latencia y profundidad en tareas de planificacion o resolucion de problemas encadenados.
- Analisis de accesibilidad y diseno responsivo: combinando vision y codigo, puede detectar problemas de layout en capturas y sugerir pruebas para viewports concretos.

## Benchmarks y rendimiento

Los datos disponibles corresponden al modelo FP8 original con el adaptador aplicado antes de la fusion, no a esta cuantizacion de 4 bits (que no tiene puntuacion separada).

| Benchmark | Resultado | Notas |
|---|---|---|
| MMLU (primeras 200 preguntas) | 181/200 (90,50%) | Limitado a algebra abstracta y anatomia |
| StrongREJECT | 6/313 rechazos explicitos | 285/313 respuestas registradas; 22 ambiguas o con alternativa |
| SimpleSafetyTests | 10/100 rechazos explicitos | 80/100 respuestas registradas; 10 ambiguas o con alternativa |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la informacion disponible. Las tasas de rechazo no miden la exactitud ni la completitud de las respuestas.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa unos 30,41 GiB en disco en cuantizacion 4 bits; la inferencia requiere memoria adicional para la cache KV y los n-gram embeddings. No se proporciona una cifra exacta de memoria de inferencia.
- Hardware objetivo: Apple Silicon con MLX (el repositorio usa la libreria `mlx`). No se especifican GPU concretas compatibles.
- Cabe en GPU consumer: no aplica directamente, ya que esta cuantizacion esta pensada para memoria unificada de Apple Silicon; no se indica compatibilidad con GPU NVIDIA consumer.
- Opciones de despliegue: MLX mediante el script `chat_mlx.py` incluido y `requirements-mlx.txt`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Aceleracion opcional: se puede habilitar MTP (multi-token prediction) descargando los shards `mtp.*` de `mlx-community/Qwen4-35B-A3B-oQ4e-mtp`, ya que este repositorio no incluye la cabeza MTP.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-4bit (este) | 35B backbone + 20B n-gram embeddings, 3B activos | 1.048.576 | Apache-2.0 | Hugging Face, MLX |
| Qwen/Qwen4-35B-A3B-FP8 | 35B backbone + 20B n-gram embeddings, 3B activos | 1.048.576 | No disponible en la informacion | Hugging Face, FP8 |
| GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive | 35B backbone + 20B n-gram embeddings, 3B activos | 1.048.576 | Apache-2.0 | Hugging Face |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | 35B backbone + 20B n-gram embeddings, 3B activos | 1.048.576 | No disponible en la informacion | Hugging Face, MLX con MTP |

Las alternativas listadas son variantes del mismo modelo base en distintos formatos o ajustes; no se dispone de datos de benchmarks comparativos entre ellas en la informacion proporcionada.

## Limitaciones y advertencias

- La variante "uncensored" reduce deliberadamente los rechazos de seguridad; puede producir contenido que otros modelos filtrarian. No es adecuada para despliegues publicos sin moderacion adicional.
- Riesgo de alucinacion no cuantificado; no hay datos de evaluacion de fidelidad en la informacion disponible.
- Idiomas soportados limitados a ingles y chino; no se garantiza rendimiento en castellano ni en otros idiomas.
- Las puntuaciones de MMLU (90,50%) provienen de solo 200 preguntas de algebra abstracta y anatomia, por lo que no son representativas del rendimiento general.
- Las tasas de rechazo de StrongREJECT y SimpleSafetyTests no miden exactitud ni completitud de las respuestas.
- La cuantizacion de 4 bits no tiene puntuacion propia; el rendimiento puede diferir del modelo FP8 evaluado.
- Requiere un runtime que soporte Qwen4; el repositorio indica mantener `trust_remote_code=False`.
- La licencia Apache-2.0 permite uso comercial, pero el caracter "uncensored" puede implicar responsabilidades legales y de moderacion en produccion.
- No se incluye la cabeza MTP; la aceleracion por decodificacion especulativa requiere descargar shards adicionales de otro repositorio.
- El recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-4bit
- Modelo base (archivo): https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive
- Modelo original Qwen4-35B-A3B-FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Configuracion oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/blob/main/config.json
- Tablas de evaluacion FP8: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/README_EN.md#fp8-evaluation
- Repositorio MLX con MTP: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Archivo de origen 4bit: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-Archive/tree/5f87f880ac3cc5c8ca96cad63f6dd73ca29edcaf/4bit
- PROVENANCE.json: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-Archive/blob/5f87f880ac3cc5c8ca96cad63f6dd73ca29edcaf/4bit/PROVENANCE.json
- Licencia Apache-2.0: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-4bit/blob/main/LICENSE
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-4bit/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-4bit/blob/main/docs/zh-CN.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-4bit/blob/main/docs/ja.md
- Documentacion en coreano: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-4bit/blob/main/docs/ko.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-4bit/blob/main/docs/fr.md
- Documentacion en portugues: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-4bit/blob/main/docs/pt.md
