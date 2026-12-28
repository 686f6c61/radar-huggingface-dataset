# deshihito/Lunati-V1-30B

## Resumen

Lunati-V1-30B es un modelo multimodal de 29,6 mil millones de parámetros (incluyendo el codificador visual) desarrollado por el usuario de Hugging Face deshihito. Se trata de un fine-tuning mediante aprendizaje por refuerzo (RL) del modelo base Muse Glimmer 1.5 30B de meta-models, al que se le incorpora el runtime Mugen para extender la ventana de contexto hasta 10 millones de tokens. El modelo está orientado a flujos de trabajo agénticos empresariales, generación de código y uso de herramientas, con entrada de texto, imagen y vídeo y salida de texto.

La relevancia de este lanzamiento radica en su combinación de contexto extremo (10M de tokens con el runtime Mugen incluido; 1M en motores estándar como vLLM) y un entrenamiento con RL sobre recompensas verificables aplicado a tareas de API simuladas, problemas de código verificados por tests y preguntas factuales. Además, el repositorio incluye Engramer, una memoria factual sin retropropagación con 27.938 hechos de Wikidata que inyecta correcciones dispersas en los logits cuando una consulta coincide con un hecho almacenado.

El modelo se distribuye en precisión BF16 con 12 shards de safetensors (59,6 GB), licencia Apache 2.0, y soporta inglés y japonés. Existe una versión cuantizada en GGUF en un repositorio separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (52 capas de lenguaje + codificador visual); el modelo base es Muse Glimmer 1.5 30B |
| Parametros totales | 29,6B (incluye el codificador visual); 29.776.626.688 según metadatos del Hub |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 10.485.760 tokens (10M) con el runtime Mugen incluido; 1.048.576 tokens en motores estándar como vLLM |
| Tipos de cuantizacion | BF16 en el repositorio principal; versión GGUF disponible en Lunati-V1-30B-GGUF |
| Idiomas soportados | Inglés (en) y japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (12 shards, 59,6 GB); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de Muse Glimmer 1.5 30B y le añade el runtime Mugen para el manejo de contexto largo, lo que permite alcanzar 10M de tokens. Sobre esa base se aplicó un entrenamiento con aprendizaje por refuerzo y recompensas verificables sobre un adaptador LoRA de rango 32 en las capas de atención y MLP de las 52 capas de lenguaje; el adaptador se fusionó posteriormente en los pesos. El codificador visual no se modificó.

Las tareas de entrenamiento incluyeron flujos de trabajo empresariales generados en un entorno de API simulado, problemas de código verificados mediante ejecución de tests y preguntas factuales (con y sin herramienta de búsqueda), donde responder "no lo sé" se premia frente a una respuesta incorrecta. El muestreo asigna más intentos solo cuando los primeros discrepan, concentrando el cómputo en tareas que el modelo resuelve de forma intermitente. El entrenamiento se realizó en aproximadamente 15 actualizaciones en menos de dos horas sobre una NVIDIA B200; se continuó hasta 41 actualizaciones, pero los snapshots posteriores no mejoraron en las comprobaciones internas, por lo que se publicó el de 15 actualizaciones. No se usaron preguntas de benchmarks para el entrenamiento ni para seleccionar los pesos liberados.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables (`reasoning_effort`: low, medium, high, xhigh; por defecto xhigh).
- Entrada multimodal: texto, imagen y vídeo; salida de texto.
- Generación de código y resolución de problemas de programación.
- Uso de herramientas y function calling (soporte de `--enable-auto-tool-choice` con parser `muse_glimmer` en vLLM).
- Comportamiento agéntico y razonamiento multi-paso para flujos de trabajo empresariales.
- Capacidades multilingües limitadas a inglés y japonés.
- Memoria factual opcional mediante Engramer (27.938 hechos de Wikidata) que aplica correcciones dispersas en los logits del token de respuesta final cuando hay coincidencia con un hecho almacenado.
- Contexto largo de hasta 10M de tokens con el runtime Mugen y 1M en motores estándar.

## Casos de uso

- Flujos de trabajo empresariales agénticos: el modelo puede ejecutar secuencias multi-paso contra APIs simuladas o reales, con un 92,9% de tareas resueltas en las comprobaciones internas de flujos empresariales (21 tareas, 2 ejecuciones cada una), lo que lo hace adecuado para automatización de procesos con tool calling.
- Generación de código en producción: soporta tool calling y parser de razonamiento en vLLM, por lo que puede integrarse en pipelines de CI/CD para generar parches, escribir tests o resolver problemas de programación verificables.
- Análisis de documentos extensos: con 10M de tokens de contexto vía Mugen (1M en vLLM), puede procesar repositorios completos, expedientes o corpus documentales largos sin truncar.
- Atención al cliente automatizada: gestiona conversaciones multi-turno con contexto largo y puede consultar herramientas de búsqueda para responder preguntas factuales, con la opción de responder "no lo sé" cuando no hay certeza.
- Procesamiento de imágenes y vídeo: al aceptar entrada de imagen y vídeo, sirve para tareas de descripción, extracción de información visual o moderación de contenido multimodal.
- Preguntas factuales con memoria estructurada: cargando Engramer, el modelo puede responder consultas sobre hechos de Wikidata con correcciones en los logits, útil en asistentes de conocimiento con base factual controlada.
- Razonamiento matemático: en las comprobaciones internas obtuvo un 96,9% de acierto en 32 problemas de matemáticas, adecuado para tutoría o resolución asistida de problemas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks independientes en la información disponible; el autor indica que están pendientes y que no se reclama ninguna puntuación de benchmark para esta versión. Las únicas cifras disponibles son comprobaciones internas sobre tareas no usadas en entrenamiento:

| Comprobación | Métrica | Muse Glimmer 1.5 30B | Lunati-V1-30B |
|---|---|---:|---:|
| Flujos empresariales (21 tareas, 2 ejecuciones) | resueltas | 76,2% | 92,9% |
| Código (48 problemas) | resueltos | 68,8% | 66,7% |
| Matemáticas (32 problemas) | correctas | 90,6% | 96,9% |
| Preguntas factuales difíciles, sin búsqueda (60) | correctas | 10,0% | 8,3% |
| Preguntas factuales difíciles, sin búsqueda (60) | respuesta incorrecta dada | 13,3% | 3,3% |

El propio autor advierte que estas muestras son pequeñas, que la mayoría de diferencias están dentro del ruido y que el snapshot se eligió con ayuda de las comprobaciones de flujos empresariales y código, por lo que esas cifras son algo optimistas.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 60 GB de pesos, por lo que se requiere al menos una GPU de 80 GB (A100 80GB, H100, B200) para cargar el modelo completo en BF16.
- GPU recomendadas: NVIDIA B200 (usada en el entrenamiento), H100 o A100 80GB para inferencia en BF16. No cabe en GPUs de consumo en BF16.
- Versión cuantizada: existe Lunati-V1-30B-GGUF, que permite desplegar en GPUs de consumo con cuantizaciones de menor precisión, aunque no se detallan los niveles disponibles en la información proporcionada.
- Opciones de despliegue: vLLM (con `--dtype bfloat16`, `--max-model-len`, `--enable-auto-tool-choice`, `--tool-call-parser muse_glimmer` y `--reasoning-parser muse_glimmer`), Transformers con `AutoModelForImageTextToText`, y llama.cpp/Ollama mediante la versión GGUF.
- Contexto en despliegue: 1.048.576 tokens en motores estándar como vLLM; 10M solo con el runtime Mugen incluido.
- Latencia y throughput: no disponible.
- La memoria Engramer solo se activa cargando el modelo con el código de `engramer/` o mediante `engramer/serve.py`; cargar los pesos solos en vLLM no la utiliza.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Lunati-V1-30B | 29,6B | 10M (Mugen) / 1M (vLLM) | Apache 2.0 | Hugging Face, GGUF separado |
| Muse Glimmer 1.5 30B (base) | No disponible | No disponible | No disponible | Hugging Face (meta-models) |
| Mugen-Muse-Glimmer1.5 | No disponible | No disponible | No disponible | Hugging Face, GGUF |

La información disponible solo permite comparar con el modelo base y su variante con runtime Mugen, ambos de meta-models y deshihito respectivamente. No se dispone de datos de benchmarks independientes ni de especificaciones completas de los modelos comparables para establecer una comparativa con alternativas de otros autores.

## Limitaciones y advertencias

- Los benchmarks independientes están pendientes; las cifras internas provienen de muestras pequeñas y pueden estar sesgadas por la selección del snapshot.
- En preguntas factuales difíciles sin búsqueda, el modelo solo acierta en torno al 8-10% y puede dar respuestas incorrectas; el entrenamiento premia decir "no lo sé", pero el riesgo de alucinación persiste.
- El contexto de 10M tokens solo está disponible con el runtime Mugen; en vLLM y otros motores estándar el límite es de 1M tokens.
- La memoria Engramer no se activa con una carga normal de los pesos; hay que usar el código incluido o `engramer/serve.py`, y las puntuaciones medidas con ella deben reportarse como "Lunati-V1-30B + Engramer".
- Idiomas soportados limitados a inglés y japonés; no se declara soporte para español.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el runtime Mugen provienen de terceros y conviene verificar sus condiciones.
- El modelo está orientado a flujos agénticos y código; su rendimiento en código en las comprobaciones internas fue ligeramente inferior al del base (66,7% frente a 68,8%).
- No se dispone de información sobre sesgos conocidos ni sobre latencia y throughput en producción.

## Enlaces

- Hugging Face: https://huggingface.co/deshihito/Lunati-V1-30B
- Versión GGUF: https://huggingface.co/deshihito/Lunati-V1-30B-GGUF
- Modelo base Muse Glimmer 1.5 30B: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF de Mugen-Muse-Glimmer1.5: https://huggingface.co/deshihito/Mugen-Muse-glimmer1.5-GGUF
