# ALNIG/gemma3-1b-it-int4.task

## Resumen

ALNIG/gemma3-1b-it-int4.task es una distribucion del modelo Gemma 3 1B instruct de Google, publicada por el usuario ALNIG en formato TFLite (archivo con extension .task) y cuantizada a int4. El repositorio contiene unicamente los pesos convertidos, sin model card descriptiva, sin pipeline declarado y sin informacion sobre el proceso de conversion o las herramientas empleadas. Se trata, por tanto, de un artefacto de despliegue orientado a entornos LiteRT/TFLite mas que de un modelo con desarrollo propio.

El modelo base, Gemma 3 1B, es un transformer decoder-only de aproximadamente 1.000 millones de parametros desarrollado por Google DeepMind, disenado para ejecucion en dispositivos con recursos limitados. La variante "it" indica ajuste por instrucciones. La cuantizacion int4 reduce el peso del repositorio a 1,1 GB, lo que lo hace viable en moviles, SBC y GPUs de gama baja.

La relevancia de esta ficha es acotada: el repositorio tiene 3 descargas y 0 likes, no incluye documentacion tecnica y su licencia declarada es Apache 2.0, lo que difiere de los terminos habituales de la familia Gemma publicados por Google. Cualquier uso en produccion deberia verificar de forma independiente la procedencia de los pesos y los terminos aplicables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Gemma 3 1B; detalles de la conversion no disponibles) |
| Parametros totales | ~1.000 millones (heredado del modelo base; no confirmado en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en el repositorio (el modelo base Gemma 3 1B soporta 32K tokens; no verificado en esta conversion) |
| Tipos de cuantizacion | int4 (unica variante publicada) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (declarada por el autor del repo) |
| Formato de pesos | TFLite (.task) |

## Arquitectura y entrenamiento

El repositorio no documenta ni la arquitectura exacta de la conversion ni el proceso de entrenamiento. Por herencia del modelo base, se trata de un transformer decoder-only con atencion multi-cabeza, normalizacion RMSNorm y capas feed-forward con activacion GeGLU, entrenado por Google DeepMind sobre datos web multilingues y posteriormente ajustado por instrucciones. No hay informacion en el repositorio sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica relevante aqui es la conversion a TFLite con cuantizacion int4, que permite ejecutar el modelo en runtime LiteRT (antes TensorFlow Lite) sobre CPU, GPU movil o NPU. El autor no especifica el esquema de cuantizacion (por canal, por grupo, GPTQ, AWQ u otro), ni si se preservaron las cabezas de atencion en mayor precision, ni el impacto en perplejidad respecto al modelo original. Tampoco se documenta si la conversion incluye el tokenizador SentencePiece embebido en el archivo .task, algo habitual en este formato pero no verificable desde la informacion disponible.

## Capacidades

- Generacion de texto y respuesta a instrucciones, heredadas del modelo Gemma 3 1B instruct.
- Razonamiento basico y tareas de conocimiento general de alcance limitado por el tamano del modelo.
- Generacion de codigo sencillo y explicaciones tecnicas breves.
- Soporte multilingue heredado del modelo base (decenas de idiomas); no verificado en esta conversion.
- No se documenta soporte de tool calling ni function calling en el repositorio.
- No se documenta modo thinking, vision ni audio; Gemma 3 1B es un modelo exclusivamente de texto.
- No se documenta soporte de agentes ni razonamiento multi-paso.

## Casos de uso

- Inferencia en dispositivos moviles Android: el formato .task es el contenedor nativo de LiteRT, por lo que el modelo puede integrarse en aplicaciones moviles mediante la API de LiteRT sin conversion adicional. Adecuado para asistentes offline con presupuesto de memoria de 1-2 GB.
- Prototipado en Raspberry Pi y SBC: con 1,1 GB de pesos int4, el modelo cabe en placas con 4 GB de RAM y puede ejecutarse en CPU con latencia de decenas de tokens por segundo, suficiente para tareas de clasificacion o resumen corto.
- Clasificacion y etiquetado de texto en el borde: el modelo puede usarse para categorizar tickets, correos o resenas localmente, evitando enviar datos a la nube.
- Generacion de respuestas en asistentes de voz embebidos: combinado con un motor de reconocimiento de voz local, sirve para dialogos de un turno o pocos turnos en entornos sin conectividad.
- Filtrado previo en pipelines de moderacion: como clasificador ligero de primera etapa que descarte contenido obvio antes de llamar a un modelo mayor en servidor.
- Educacion y demos: util para mostrar el funcionamiento de Gemma 3 en entornos con hardware limitado, aunque la falta de documentacion del autor limita su uso como referencia.
- Evaluacion de tecnicas de cuantizacion: el artefacto permite medir la degradacion de calidad de int4 frente al modelo original en tareas concretas, siempre que se disponga del checkpoint de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de perplejidad, MMLU, HumanEval ni comparaciones con el modelo base sin cuantizar.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1,1-1,5 GB para los pesos int4; el runtime LiteRT anade overhead de activaciones y buffers, por lo que conviene reservar 2 GB.
- GPU recomendadas: no aplica en el sentido habitual; el formato .task esta pensado para GPU moviles (Adreno, Mali) y NPU de smartphones. En escritorio puede ejecutarse con el delegado GPU de LiteRT sobre GPUs integradas o dedicadas, pero sin garantias de aceleracion.
- Cabe en GPU de consumo: si, en cualquier GPU con 2 GB o mas de VRAM, aunque el soporte de LiteRT en escritorio es mas limitado que en movil.
- Opciones de despliegue: LiteRT (antes TensorFlow Lite) con el interprete Python, C++ o Java/Kotlin; MediaPipe LLM Inference API; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, que esperan formatos GGUF, safetensors o binarios propios.
- Latencia y throughput estimados: no disponibles; dependeran del dispositivo y del delegado usado (CPU, GPU o NPU). En moviles de gama media es razonable esperar decenas de tokens por segundo, pero no hay datos publicados en el repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ALNIG/gemma3-1b-it-int4.task | ~1B | no disponible | TFLite int4 | apache-2.0 (declarada) | Hugging Face, 3 descargas |
| google/gemma-3-1b-it | 1B | 32K | safetensors | Gemma Terms of Use | Hugging Face, ampliamente usado |
| Qwen2.5-1.5B-Instruct | 1,5B | 32K | safetensors, GGUF | Apache 2.0 | Hugging Face, muy extendido |
| Llama 3.2 1B Instruct | 1,2B | 128K | safetensors, GGUF | Llama 3.2 Community License | Hugging Face, muy extendido |

La comparativa se limita a caracteristicas declaradas; no hay datos de rendimiento de esta conversion que permitan contrastar calidad frente a las alternativas.

## Limitaciones y advertencias

- Ausencia total de model card: no se documenta el proceso de conversion, la herramienta usada, el esquema de cuantizacion ni las metricas de calidad.
- Licencia dudosa: el repositorio declara apache-2.0, pero el modelo base Gemma 3 se distribuye bajo los Gemma Terms of Use, que imponen restricciones de uso comercial y de redistribucion. La declaracion del autor no sustituye a la licencia original y conviene verificarla antes de cualquier uso en produccion.
- Riesgo de alucinacion elevado: con 1B parametros y cuantizacion int4, la degradacion en tareas de razonamiento y hechos es probable; no hay evaluacion publicada.
- Contexto no verificado: aunque el modelo base soporta 32K tokens, la conversion a TFLite puede haber reducido la ventana efectiva o no incluir el manejo de cache KV necesario.
- Idiomas no declarados: el rendimiento multilingue no esta garantizado en esta conversion.
- Procedencia no auditada: el autor no es el desarrollador original; los pesos podrian haber sido modificados sin trazabilidad.
- Sin soporte de tool calling ni agentes documentado.
- Popularidad practicamente nula (3 descargas, 0 likes): sin comunidad que haya validado el artefacto.
- Fecha de creacion futura en los metadatos (2026-12-02), lo que sugiere posible error de publicacion o manipulacion del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ALNIG/gemma3-1b-it-int4.task
- Modelo base Gemma 3 1B instruct (Google): https://huggingface.co/google/gemma-3-1b-it
- Documentacion de LiteRT: https://ai.google.dev/edge/litert
- Documentacion de MediaPipe LLM Inference: https://ai.google.dev/edge/mediapipe/solutions/genai/llm_inference
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
