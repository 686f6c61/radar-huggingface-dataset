# KKartikos/NEXORA-Next-80B

## Resumen

NEXORA Next 80B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) publicado por el usuario KKartikos (Kartik Kamboj, KK Company) en Hugging Face. Se presenta como un modelo de clase 80B orientado a conversacion, programacion, razonamiento y asistencia general, con una identidad conversacional personalizada. La model card describe una arquitectura basada en Qwen3Next con 512 expertos totales y 10 expertos activos por token, 48 bloques transformer, una longitud de embedding de 2048 y una ventana de contexto declarada de 262.144 tokens.

El dato verificable del repositorio es el recuento de parametros en safetensors: 79.674.391.296 parametros (aproximadamente 79,7B), coherente con la denominacion "80B". El repositorio ocupa 39,8 GB y el unico artefacto de pesos descrito en la model card es un fichero GGUF cuantizado en Q3_K_M, lo que resulta llamativo para un modelo de ese tamano y conviene tener en cuenta al planificar el despliegue.

El modelo se distribuye bajo licencia CC-BY-2.5 y esta etiquetado como compatible con endpoints. En el momento de la consulta el repositorio registra 0 descargas y 1 like, por lo que se trata de una publicacion muy reciente y sin validacion externa conocida. No se han publicado resultados de benchmarks ni detalles sobre el dataset de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3Next (Mixture-of-Experts, transformer) |
| Parametros totales | 79.674.391.296 (~79,7B) |
| Parametros activos | 10 expertos activos de 512 totales (numero de parametros activos no disponible) |
| Longitud de contexto | 262.144 tokens (segun model card) |
| Tipos de cuantizacion | Q3_K_M (unico formato publicado en la model card) |
| Idiomas soportados | no disponible (la model card menciona "Hinglish" y multilinguismo sin detallar) |
| Licencia | CC-BY-2.5 |
| Formato de pesos | GGUF (el repositorio declara safetensors con 79,7B de parametros; el artefacto descrito es GGUF) |

## Arquitectura y entrenamiento

La model card indica que NEXORA Next 80B emplea una arquitectura Qwen3Next de tipo Mixture-of-Experts, con 512 expertos en total y 10 expertos activos por token, 48 bloques transformer, longitud de embedding de 2048 y 16 cabezas de atencion con 2 cabezas key/value (atencion con grouped-query). La ventana de contexto declarada es de 262.144 tokens. No se especifica si la arquitectura incorpora mecanismos adicionales como atencion lineal, decodificacion especulativa o capas hibridas.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF, DPO u otras tecnicas de alineamiento, ni sobre innovaciones tecnicas concretas mas alla de la propia configuracion MoE. La model card se centra en la identidad conversacional del modelo y en sus capacidades declaradas, sin aportar detalles de preentrenamiento o ajuste fino verificables.

## Capacidades

- Generacion de texto y conversacion multi-turno con una personalidad definida (tono directo, humor y sarcasmo segun la model card).
- Programacion: generacion, depuracion y explicacion de codigo en Python, JavaScript, Kotlin y otros lenguajes segun el autor.
- Razonamiento y resolucion de problemas logicos, explicaciones educativas y analisis tecnico.
- Escritura creativa, storytelling, generacion de contenido e ideacion.
- Asistencia general y respuesta a preguntas de conocimiento.
- Interaccion multilingue, con mencion explicita a "Hinglish" en la model card.
- Soporte de tool calling / function calling: no disponible (no se menciona en la informacion proporcionada).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se detalla).
- Modo thinking: no disponible (la model card no menciona etiquetas think ni modo de razonamiento explicito).
- Vision o audio: no disponible.

## Casos de uso

- Asistencia a programadores en local: el modelo puede generar y explicar codigo en Python, JavaScript y Kotlin, y su formato GGUF permite ejecutarlo con llama.cpp en estaciones de trabajo sin depender de servicios en la nube.
- Depuracion y revision de codigo: dado su enfoque declarado en debugging y explicacion de codigo, puede integrarse en flujos de revision para senalar errores y proponer correcciones en fragmentos concretos.
- Atencion al cliente con contexto largo: la ventana declarada de 262.144 tokens permitiria mantener conversaciones multi-turno con historial extenso o documentacion adjunta, siempre que el motor de inferencia soporte dicha longitud.
- Generacion de contenido creativo y marketing: escritura de articulos, guiones y textos de comunicacion profesional aprovechando sus capacidades de escritura y su estilo conversacional.
- Asistencia educativa: explicaciones de conceptos tecnicos y resolucion guiada de problemas logicos o matematicos para entornos de aprendizaje.
- Prototipado de asistentes conversacionales con identidad propia: el repositorio incluye un fichero SYSTEM_PROMPT.md con la configuracion de personalidad, util para experimentar con agentes de marca o chatbots tematicos.
- Experimentacion e investigacion local: al ser un MoE de ~80B en GGUF Q3_K_M, sirve para estudiar el comportamiento de modelos MoE grandes en hardware de gama alta sin acceso a infraestructura de centro de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF Q3_K_M de un modelo de ~80B ocupa del orden de 35-40 GB (el repositorio completo mide 39,8 GB), por lo que se necesita al menos esa cantidad de memoria, mas overhead de contexto KV.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para ejecutar el modelo completo con contexto amplio. En GPUs de 24 GB (RTX 4090) no cabe el modelo completo; seria necesario offloading parcial a RAM o CPU.
- Cabe en consumer GPU: no de forma completa. Una RTX 4090 (24 GB) o una RTX 3090 (24 GB) solo podrian ejecutarlo con offloading a memoria del sistema, con latencia elevada.
- Opciones de despliegue: llama.cpp (ejemplo incluido en la model card con `llama-cli`), y por extension otros motores compatibles con GGUF. vLLM, TGI u Ollama no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de NEXORA Next 80B ni de modelos comparables verificados en la informacion proporcionada. Como referencia estructural, un MoE de ~80B con 512 expertos y 10 activos se situa en la categoria de modelos tipo Qwen3-Next o Mixtral de gran escala, pero sin benchmarks publicados no es posible establecer una comparacion cuantitativa fiable.

| Modelo | Parametros totales | Contexto | Licencia | Formato | Benchmarks |
|---|---|---|---|---|---|
| NEXORA Next 80B | ~79,7B (MoE, 512 expertos, 10 activos) | 262.144 | CC-BY-2.5 | GGUF Q3_K_M / safetensors | no disponible |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia verificable del rendimiento real del modelo en tareas estandar (MMLU, HumanEval, GSM8K, etc.).
- Repositorio sin traccion: 0 descargas y 1 like en el momento de la consulta, lo que impide contrastar experiencias de terceros.
- Inconsistencia entre formatos: el recuento de parametros en safetensors sugiere pesos completos, pero la model card solo describe un GGUF Q3_K_M; conviene verificar que artefactos estan realmente disponibles antes de integrarlo.
- La cuantizacion Q3_K_M es agresiva y puede degradar la calidad frente a los pesos originales en precision completa.
- La model card no detalla el dataset de entrenamiento ni el proceso de alineamiento, por lo que no es posible evaluar sesgos conocidos, riesgo de alucinacion especifico ni cobertura idiomatica real.
- La ventana de contexto de 262.144 tokens es una declaracion del autor; no se ha verificado su comportamiento efectivo ni el coste de memoria KV asociado.
- La personalidad "con sarcasmo y humor" puede no ser adecuada para entornos profesionales sin ajuste del system prompt.
- Licencia CC-BY-2.5: permite uso comercial con atribucion, pero conviene revisar las condiciones exactas y la ausencia de garantias.
- No se menciona soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.
- Proyecto de un autor individual sin publicacion asociada ni proceso de revision conocido; tratar como experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KKartikos/NEXORA-Next-80B
- Perfil del autor: https://huggingface.co/KKartikos
