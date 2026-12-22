# encoder-lab/civil-protection-it-e5-small-onnx-q8

## Resumen

`encoder-lab/civil-protection-it-e5-small-onnx-q8` es un modelo de extracción de características (embeddings) en formato ONNX cuantizado a INT8 dinámico, derivado de `intfloat/multilingual-e5-small` mediante fine-tuning de dominio para el caso de uso `civil-protection-it` (protección civil en italiano). Lo publica el proyecto EncoderLab y está empaquetado específicamente para inferencia en navegador con `@huggingface/transformers` (transformers.js).

El modelo produce vectores de 384 dimensiones pensados para tareas de recuperación semántica y búsqueda (retrieval), siguiendo la convención de prefijos de la familia E5 (`query: ` para consultas y `passage: ` para documentos). Su relevancia práctica radica en que ofrece un encoder multilingüe pequeño (~118M parámetros en el modelo base) con cuantización INT8, lo que permite ejecutar búsqueda semántica del lado del cliente sin servidor, con un artefacto ONNX de apenas 112,97 MB.

Al tratarse de un export cuantizado de un fine-tuning de dominio, no es un modelo generativo: no produce texto, sino representaciones vectoriales para similitud coseno y recuperación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, familia E5); modelo base `intfloat/multilingual-e5-small` |
| Parametros totales | no disponible (el modelo base E5-small tiene ~118M; no se indica explícitamente en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la ficha (el modelo base E5-small admite 512 tokens) |
| Tipos de cuantizacion | INT8 dinámico per-channel (`q8`, AVX2, vía `optimum.onnxruntime`) |
| Idiomas soportados | no disponibles (el modelo base es multilingüe; la ficha no detalla la lista) |
| Licencia | MIT |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`, 112,97 MB) |
| Dimension de embedding | 384 |
| Tarea (pipeline) | `feature-extraction` |
| Libreria | transformers.js |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo parte de `intfloat/multilingual-e5-small`, un encoder BERT multilingüe de la familia E5 (Embeddings from multilingual E5), entrenado originalmente con objetivos contrastivos para recuperación de texto. Sobre ese checkpoint se ha realizado un fine-tuning de dominio para el caso de estudio `civil-protection-it` en italiano, orientado a mejorar la representación semántica de consultas y pasajes del ámbito de protección civil.

El artefacto distribuido es un export a ONNX con cuantización dinámica INT8 per-channel generada mediante `optimum.onnxruntime`, optimizada para CPU con instrucciones AVX2. No se detallan en la ficha el número de tokens de entrenamiento, la composición del dataset de fine-tuning, ni si se aplicaron técnicas como destilación o ajuste contrastivo adicional. Tampoco se documenta el proceso de calibración de la cuantización.

## Capacidades

- Generación de embeddings de 384 dimensiones para texto, con pooling por media y normalización L2 (según el ejemplo de uso de la ficha).
- Recuperación semántica y búsqueda vectorial (retrieval) mediante similitud coseno.
- Convención de prefijos E5: `query: ` para consultas y `passage: ` para documentos, necesaria para obtener representaciones correctas.
- Ejecución en navegador del lado del cliente mediante `@huggingface/transformers` (transformers.js) con `dtype: 'q8'`.
- Capacidad multilingüe heredada del modelo base (aunque la lista concreta de idiomas no está disponible en la ficha).
- No soporta generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento: es exclusivamente un encoder de embeddings.

## Casos de uso

- Búsqueda semántica en el navegador para portales de protección civil: el modelo indexa y consulta documentos (protocolos, avisos, guías) sin enviar datos a un servidor, gracias a su export ONNX INT8 de 112,97 MB ejecutable con transformers.js.
- Asistentes de FAQ en aplicaciones web estáticas: se calculan embeddings de las preguntas frecuentes en build time y se recuperan las respuestas más similares en cliente con similitud coseno.
- Clasificación y agrupamiento de incidencias en italiano: los embeddings de 384 dimensiones sirven para clustering de tickets o avisos y para alimentar clasificadores ligeros posteriores.
- RAG ligero en aplicaciones offline o de bajo recurso: al no requerir GPU ni backend, encaja en escenarios de campo (dispositivos móviles, tablets) donde la conectividad es limitada.
- Deduplicación y detección de contenido duplicado en corpus de documentos administrativos o de emergencias, comparando embeddings normalizados.
- Filtrado previo en pipelines de recuperación híbrida: el encoder actúa como primera etapa de re-ranking semántico antes de un modelo generativo o de un cross-encoder más pesado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica GPU; el artefacto ONNX INT8 ocupa 112,97 MB y está pensado para ejecución en CPU (AVX2) o en navegador.
- GPU recomendadas: no se especifican; el modelo está optimizado para CPU con AVX2 y para inferencia en navegador vía WebAssembly/transformers.js.
- Cabe en cualquier equipo consumer: el tamaño del artefacto (~113 MB) permite ejecutarlo en portátiles, móviles y navegadores sin GPU dedicada.
- Opciones de despliegue: `@huggingface/transformers` (transformers.js) en navegador o Node.js; ONNX Runtime con el backend correspondiente; no se documentan despliegues con vLLM, TGI ni llama.cpp (no aplicables a un encoder ONNX de este tipo).
- Latencia y throughput estimados: no disponibles en la ficha.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension embedding | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| `encoder-lab/civil-protection-it-e5-small-onnx-q8` | no disponible (~118M base) | no disponible (base: 512) | 384 | MIT | ONNX INT8 | Fine-tuning de dominio `civil-protection-it`, orientado a navegador |
| `intfloat/multilingual-e5-small` | ~118M | 512 | 384 | MIT | safetensors / PyTorch | Modelo base multilingüe, sin fine-tuning de dominio |
| `intfloat/multilingual-e5-base` | ~278M | 512 | 768 | MIT | safetensors / PyTorch | Mayor tamaño y dimensión; más coste de inferencia |
| `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` | ~118M | 128 | 384 | Apache 2.0 | safetensors / PyTorch | Alternativa multilingüe popular para similitud semántica |

La comparativa se basa en las características conocidas de los modelos base y alternativas de la misma categoría; la ficha del modelo no incluye métricas comparativas propias.

## Limitaciones y advertencias

- Es un encoder de embeddings, no un modelo generativo: no puede responder preguntas ni generar texto.
- El fine-tuning de dominio está orientado a italiano (`civil-protection-it`); el rendimiento en otros idiomas o dominios puede degradarse respecto al modelo base, aunque la ficha no cuantifica este efecto.
- La cuantización INT8 dinámica introduce una pérdida de precisión numérica frente al modelo en punto flotante; no se documenta la degradación medida en tareas de recuperación.
- Requiere respetar la convención de prefijos E5 (`query: ` / `passage: `); omitirlos produce embeddings subóptimos.
- La longitud máxima de contexto no se indica en la ficha (el modelo base admite 512 tokens); entradas más largas deben truncarse.
- Riesgo de sesgos heredados del corpus de entrenamiento del modelo base y del dataset de fine-tuning, no documentados.
- Licencia MIT: permite uso comercial con atribución; los términos del modelo base `intfloat/multilingual-e5-small` también son MIT según la ficha.
- El modelo tiene muy poca tracción (25 descargas, 0 likes) y no se han publicado evaluaciones independientes; conviene validarlo con un conjunto propio antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/encoder-lab/civil-protection-it-e5-small-onnx-q8
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- EncoderLab (playground): https://encoderlab.dev/playground
- EncoderLab: https://encoderlab.dev/
- Librería transformers.js: https://www.npmjs.com/package/@huggingface/transformers
