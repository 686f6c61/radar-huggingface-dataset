# dgAI202/Apex-1.2

## Resumen

Apex 1.2: Lion es un modelo de lenguaje causal de proposito general desarrollado por dgAI, presentado como la version 1.2 de su serie Apex. Con aproximadamente 9.400 millones de parametros, esta disenado para conversacion, seguimiento de instrucciones, tareas orientadas a razonamiento y generacion de contenido, con enfasis en el soporte de contexto extendido mediante escalado YaRN de RoPE.

El modelo se construye sobre el checkpoint base `empero-ai/Qwythos-9B-Claude-Mythos-5-1M` y se ha afinado mediante un pipeline de entrenamiento supervisado propio. Su configuracion declara una longitud de contexto de hasta 1.048.576 tokens, aunque el propio autor advierte que la longitud de secuencia usada en el fine-tuning fue de 2.048 tokens, por lo que la ventana extendida es una configuracion de inferencia y no una garantia de calidad en todo el rango.

La relevancia de esta ficha es limitada pero informativa: se trata de un modelo con muy poca traccion publica (0 descargas, 1 like en el momento de la consulta), sin benchmarks publicados y con una licencia generica "other" que exige revision manual antes de cualquier uso comercial. Resulta util como referencia de un caso de fine-tuning sobre un modelo base de terceros y de configuracion de contexto largo con YaRN.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (causal language model) |
| Parametros totales | 9.409.813.744 (aproximadamente 9,4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 1.048.576 tokens configurados; longitud de entrenamiento del fine-tuning: 2.048 tokens |
| Tipos de cuantizacion | No disponible (el checkpoint publicado es merged 16-bit) |
| Idiomas soportados | Ingles (en) |
| Licencia | other (sin terminos detallados en la informacion disponible) |
| Formato de pesos | safetensors (merged 16-bit); tamano del repo: 18,8 GB |

## Arquitectura y entrenamiento

Apex 1.2 emplea una arquitectura de transformer causal decoder-only, coherente con la etiqueta `qwen3_5` del Hub y con su base `empero-ai/Qwythos-9B-Claude-Mythos-5-1M`. El mecanismo destacable es el escalado YaRN de RoPE, que permite extender la ventana de atencion hasta 1.048.576 tokens en configuracion. El autor subraya explicitamente que esta configuracion no equivale a la longitud de secuencia de entrenamiento: el fine-tuning se realizo con secuencias de 2.048 tokens, por lo que la calidad en contextos muy largos no esta respaldada por datos de evaluacion.

El entrenamiento consistio en un pipeline supervisado (SFT) de 3 epocas y 57 batches totales, con una perdida inicial de 1,7614 y una perdida final de 0,3842 (reduccion aproximada del 78,2%). No se documenta el volumen de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. El propio autor advierte que la perdida final es una metrica de entrenamiento y no una medida independiente de calidad. No se mencionan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional y multi-turno, orientada a chat.
- Seguimiento de instrucciones estructuradas.
- Tareas orientadas a razonamiento y problemas de varios pasos.
- Redaccion y generacion de contenido: explicaciones, resumenes y texto creativo.
- Asistencia en programacion: preguntas y explicaciones sobre codigo.
- Procesamiento de contexto extendido mediante configuracion YaRN (hasta 1.048.576 tokens configurados).
- Capacidad multimodal declarada en metadatos del Hub: pipeline `image-text-to-text` y tag `image-text-to-text`, aunque la model card no detalla el soporte de vision.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso autonomo: no disponible (solo se mencionan capacidades de razonamiento general).
- Capacidades multilingues: limitadas al ingles segun los metadatos.

## Casos de uso

- **Asistente conversacional en ingles**: el modelo esta orientado a dialogo natural y seguimiento de instrucciones, por lo que encaja en bots de atencion en ingles con prompts estructurados y respuestas revisadas por humanos.
- **Generacion de documentacion tecnica**: puede producir explicaciones y resumenes de documentacion existente; su ventana configurada de hasta 1M tokens permite, en teoria, ingerir documentos extensos, aunque la calidad mas alla de 2.048 tokens no esta verificada.
- **Prototipado de pipelines de chat con Transformers**: al cargarse con `AutoModelForCausalLM` y `trust_remote_code=True`, sirve para experimentar rapidamente con un checkpoint de ~9,4B en entornos de investigacion.
- **Asistencia basica en programacion**: responde preguntas y explica fragmentos de codigo, adecuado para herramientas internas de soporte a desarrolladores, no para generacion de codigo en produccion sin revision.
- **Investigacion sobre escalado de contexto con YaRN**: su configuracion de RoPE con YaRN lo convierte en un caso de estudio para medir degradacion de calidad frente a longitud de contexto en modelos afinados con secuencias cortas.
- **Base para nuevos fine-tunings**: al estar publicado en safetensors 16-bit y con licencia abierta de tipo "other", puede servir como punto de partida para ajustes especificos tras revisar los terminos de licencia.
- **Evaluacion comparativa de checkpoints derivados**: util en estudios que analicen el efecto de fine-tunings ligeros (57 batches, 3 epocas) sobre modelos base de terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de entrenamiento (perdida inicial 1,7614, perdida final 0,3842, 3 epocas, 57 batches) y advierte explicitamente que estas no constituyen una medida independiente de calidad ni una afirmacion de superioridad frente a otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en 16-bit: aproximadamente 18,8 GB solo para pesos, mas memoria para KV cache y activaciones; en la practica se recomienda al menos 24 GB para contextos moderados.
- Cuantizacion: el checkpoint publicado es 16-bit; no se distribuyen variantes GGUF ni cuantizadas oficiales, aunque pueden generarse con herramientas externas.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para 16-bit con contexto corto; para contextos largos se necesita memoria muy superior por el coste del KV cache.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) o RTX 3090 (24 GB) con contexto limitado; en GPUs de 16 GB requeriria cuantizacion a 8-bit o inferior generada por el usuario.
- Opciones de despliegue: Transformers con `trust_remote_code=True` es la via documentada; vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible (la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints gestionados del Hub).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Apex 1.2: Lion (dgAI) | ~9,4B | 1.048.576 configurados (entrenado a 2.048) | Sin benchmarks | other | Hugging Face, 0 descargas |
| Base: empero-ai/Qwythos-9B-Claude-Mythos-5-1M | ~9B | No disponible | No disponible | No disponible | Hugging Face |
| Qwen3-8B (referencia de la familia qwen3_5) | ~8B | 32.768 nativos, extensible | Publicados por el autor | Apache 2.0 en variantes abiertas | Amplia |
| Llama 3.1 8B Instruct | ~8B | 128.000 | Publicados por Meta | Llama Community License | Amplia |

La comparativa con Qwen3-8B y Llama 3.1 8B se ofrece como referencia de categoria (modelos decoder-only de ~8-9B); los datos de Apex 1.2 no permiten afirmar superioridad ni equivalencia en ninguna tarea.

## Limitaciones y advertencias

- **Sin evaluacion independiente**: no hay benchmarks publicados; la unica metrica es la perdida de entrenamiento, insuficiente para estimar calidad real.
- **Contexto largo no verificado**: la ventana de 1.048.576 tokens es una configuracion YaRN, pero el fine-tuning se hizo con 2.048 tokens; la recuperacion de informacion en contextos largos puede degradarse y depende del motor de inferencia y de la memoria disponible.
- **Riesgo de alucinacion**: el autor reconoce que el modelo puede generar informacion inexacta o desactualizada, malinterpretar instrucciones ambiguas y producir razonamiento o sugerencias de codigo incorrectas.
- **Solo ingles**: los metadatos limitan el soporte a `en`; no hay evidencia de capacidades multilingues.
- **Licencia "other"**: no se detallan los terminos; es obligatorio revisar el texto completo de la licencia antes de cualquier uso comercial o redistribucion.
- **Traccion minima**: 0 descargas y 1 like en el momento de la consulta; no hay comunidad, issues ni soporte documentado.
- **Dependencia de `trust_remote_code`**: la carga requiere ejecutar codigo remoto, lo que implica un riesgo de seguridad que debe evaluarse.
- **Tamano del repo**: 18,8 GB en 16-bit; el despliegue en produccion exige planificacion de memoria y, previsiblemente, cuantizacion propia.
- **Capacidad multimodal incierta**: el Hub etiqueta el modelo como `image-text-to-text`, pero la model card no describe el soporte de vision ni su arquitectura asociada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dgAI202/Apex-1.2
- Modelo base: https://huggingface.co/empero-ai/Qwythos-9B-Claude-Mythos-5-1M
- Enlace alternativo citado en la model card: https://huggingface.co/dgAI202/apex-1.2-lion

No se han encontrado en la informacion disponible papers, blogs, repositorios de codigo ni demos adicionales.
