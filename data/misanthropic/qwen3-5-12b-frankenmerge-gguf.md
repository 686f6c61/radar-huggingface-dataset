# MisAnthropic/qwen3.5-12b-frankenmerge-gguf

## Resumen

Qwen3.5-12B Frankenmerge es una coleccion de modelos GGUF cuantizados en Q4_K_M generados por el usuario MisAnthropic a partir de dos merges de tipo frankenmerge (replicacion de capas mediante `passthrough` en mergekit) sobre la arquitectura Qwen3.5. Parte de dos modelos base de 9B (Qwythos-9B y Nurdich-9B) y los expande hasta 48 capas, dando como resultado dos permutaciones de aproximadamente 12,41 mil millones de parametros (12,87 mil millones en la version HF completa con vision). El repositorio incluye dos variantes GGUF, el proyector visual `mmproj-Qwen3.5-9B-BF16.gguf` y la plantilla de chat.

El interes del modelo reside en su enfoque de construccion: no hay entrenamiento posterior al merge, sino una replicacion directa de capas que duplica parcialmente el bloque del modelo base para aumentar la profundidad sin reentrenar. Esto produce dos variantes con ventanas de contexto muy distintas: una con 262.144 tokens (256K, rope por defecto) y otra con 1.048.576 tokens (1M, mediante YaRN con factor 4.0). Ambas conservan el codificador visual original de Qwen3.5-9B, por lo que admiten inferencia multimodal en llama.cpp y front-ends compatibles.

Es relevante ahora como ejemplo de merge experimental de bajo coste: permite obtener un modelo de 12B con contexto extendido y vision a partir de piezas de 9B, sin GPU de entrenamiento. No obstante, al no haberse aplicado fine-tuning posterior, su calidad real esta pendiente de evaluacion formal, y el autor lo presenta explicitamente como material de pruebas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Qwen3.5, con replicacion de capas (frankenmerge passthrough); 48 capas expandidas desde 32 |
| Parametros totales | 12.413.584.128 (12,41B, solo texto); 12,87B en la version HF completa con vision |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (256K) en `qwythos-nurdich-12b`; 1.048.576 tokens (1M, YaRN factor 4.0) en `nurdich-qwythos-12b` |
| Tipos de cuantizacion | Q4_K_M (unica incluida en este repo); los safetensors BF16 estan en los repos base |
| Idiomas soportados | Ingles y multilingue |
| Licencia | no disponible |
| Formato de pesos | GGUF (Q4_K_M); BF16 safetensors en los repositorios base |
| Vision | Proyector `mmproj-Qwen3.5-9B-BF16.gguf` (~880 MiB), compatible con ambas variantes |
| Plantilla de chat | `chat_template.jinja` (ChatML / Qwen3.5, con etiquetas think y soporte de tool-call) |
| Tamano del repo | 16,5 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso basado en Qwen3.5. El proceso de construccion es un frankenmerge de tipo `passthrough` con replicacion de capas: se toma el bloque de 32 capas de un modelo de 9B y se expande a 48 capas duplicando parcialmente segmentos. En concreto, la variante `qwythos-nurdich-12b` combina `Qwythos-9B [0,16]` con `Nurdich-9B [8,24] + [16,32]` (base Nurdich-9B), mientras que `nurdich-qwythos-12b` invierte los roles (base Qwythos-9B). El codificador visual (`model.visual.blocks`) se conserva intacto del Qwen3.5-9B original, lo que permite reutilizar el proyector visual original.

No se ha aplicado fine-tuning ni entrenamiento posterior al merge: son merges en crudo. No hay datos publicados sobre numero de tokens de entrenamiento, composicion del dataset, RLHF, DPO ni ninguna innovacion de decodificacion. La unica innovacion tecnica destacable es la extension de contexto mediante YaRN (factor 4.0) en la variante de 1M, y la replicacion de capas como mecanismo para aumentar profundidad sin coste de entrenamiento.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento y soporte de modo thinking mediante etiquetas think en la plantilla de chat.
- Tool calling / function calling segun la plantilla ChatML / Qwen3.5 incluida.
- Uso como agente: el autor indica que ambas variantes superaron su comprobacion de agente (agentic sanity check).
- Capacidades multimodales (vision + texto) al cargar el proyector `mmproj-Qwen3.5-9B-BF16.gguf` en llama.cpp o front-ends compatibles.
- Soporte multilingue (ingles y otros idiomas, segun la model card).
- Contexto largo: 256K en una variante y 1M en la otra.
- Inferencia verificada en `llama-cli` sin desajustes de tensores y con generacion coherente.

## Casos de uso

- Analisis de documentos extensos: la variante de 1M tokens permite procesar libros, expedientes o bases de codigo completas en una sola pasada sin fragmentar el contexto, util para resumen y extraccion de entidades.
- Asistente conversacional con memoria larga: la ventana de 256K de la variante `qwythos-nurdich-12b` permite mantener historiales de conversacion muy extensos en atencion al cliente sin perder el hilo.
- Procesamiento multimodal de imagenes: con el proyector `mmproj-Qwen3.5-9B-BF16.gguf`, el modelo puede describir imagenes, responder preguntas sobre capturas o extraer informacion de documentos escaneados en llama.cpp.
- Agente automatizado con tool calling: la plantilla ChatML con soporte de tool-call permite integrar el modelo en pipelines de agentes que invocan APIs o funciones externas en varios pasos.
- Prototipado e investigacion de merges: sirve como banco de pruebas para estudiar el efecto de la replicacion de capas y YaRN sobre la coherencia y el contexto, comparando las dos permutaciones.
- Despliegue en hardware de consumo: al ocupar ~7,27 GiB en Q4_K_M, cabe en GPUs de consumo y permite ejecutar un modelo de 12B con vision y contexto largo en estaciones de trabajo modestas.
- Generacion de codigo asistida en local: la variante cuantizada puede integrarse en editores o CLI mediante llama.cpp para autocompletado y explicacion de codigo sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que las evaluaciones formales, las pruebas needle-in-a-haystack de contexto largo y las pruebas multimodales estan pendientes.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,27 GiB para el modelo Q4_K_M, mas ~880 MiB del proyector visual si se usa multimodalidad (en torno a 8-9 GiB en total con overhead de contexto).
- GPU recomendadas: cualquier GPU con 10-12 GB o mas de VRAM para uso comodo; RTX 3090, RTX 4090, A100 o H100 para contextos muy largos (256K o 1M), donde la KV cache crece de forma significativa.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas (RTX 3060 12GB, RTX 4070, RTX 4080, RTX 4090). En 8 GB puede requerir offloading parcial a CPU.
- Opciones de despliegue: llama.cpp (`llama-cli` y `llama-mtmd-cli` para vision), LM Studio y front-ends compatibles con GGUF. No se menciona soporte verificado en vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.5-12B Frankenmerge (este) | 12,41B (texto) / 12,87B (HF) | 256K o 1M (YaRN) | Si (mmproj 9B) | no disponible | GGUF Q4_K_M, safetensors BF16 |
| Qwen3.5-9B (base de los merges) | ~9B | no disponible | Si (proyector original) | no disponible | safetensors, GGUF |
| MisAnthropic/qwythos-nurdich-12b | 12,87B | 256K | Si | no disponible | safetensors BF16 |
| MisAnthropic/nurdich-qwythos-12b | 12,87B | 1M (YaRN) | Si | no disponible | safetensors BF16 |

Los unicos comparables documentados en la informacion disponible son los propios modelos base y los repositorios safetensors de los que deriva esta cuantizacion. No hay datos de rendimiento que permitan una comparacion cuantitativa con otras familias.

## Limitaciones y advertencias

- Ausencia de fine-tuning posterior al merge: al ser merges en crudo con replicacion de capas, la coherencia y la calidad pueden degradarse respecto a los modelos base; no hay evaluacion formal que lo cuantifique.
- Riesgo de alucinacion: no disponible en la informacion, pero inherente a modelos sin evaluacion publicada.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Contexto: la ventana de 1M depende de YaRN (factor 4.0) y no se ha validado con pruebas needle-in-a-haystack; el rendimiento real en contextos muy largos es incierto.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene verificar la licencia de los modelos base (Qwen3.5-9B y los merges de MisAnthropic) antes de produccion.
- Idiomas: la model card solo declara ingles y multilingue de forma generica, sin lista cerrada ni evaluacion por idioma.
- Compatibilidad: el soporte multimodal se ha probado en llama.cpp y LM Studio; no hay verificacion en vLLM, TGI u Ollama.
- Repositorio con 0 descargas y 0 likes: ecosistema sin validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/MisAnthropic/qwen3.5-12b-frankenmerge-gguf
- Modelo base BF16 (256K): https://huggingface.co/MisAnthropic/qwythos-nurdich-12b
- Modelo base BF16 (1M): https://huggingface.co/MisAnthropic/nurdich-qwythos-12b
- mergekit (herramienta de merge): no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
