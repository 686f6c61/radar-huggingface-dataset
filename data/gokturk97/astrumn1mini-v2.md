# Gokturk97/AstrumN1Mini-v2

## Resumen

AstrumN1Mini-v2 es un modelo de lenguaje de tipo chat, especializado en turco, desarrollado por Göktürk Bağbaşı dentro de la familia Astrum. Se trata de un ajuste fino (fine-tune) del modelo base Gokturk97/AstrumN1Mini, que a su vez parte de la arquitectura Qwen2. Con aproximadamente 494 millones de parametros, es un modelo deliberadamente pequeno, orientado a conversacion en turco y a despliegues con requisitos de hardware muy modestos.

El modelo resuelve el problema de disponer de un asistente conversacional en turco que pueda ejecutarse en entornos con recursos limitados, como GPUs de consumo, CPUs o dispositivos de borde. Su tamano reducido permite inferencia rapida y bajo coste, a cambio de una capacidad de conocimiento factual y de razonamiento claramente inferior a la de modelos de mayor escala.

Es relevante ahora por su licencia Apache 2.0, que permite uso comercial sin restricciones adicionales, y por su integracion con el ecosistema transformers y text-generation-inference. No obstante, se trata de un modelo con muy poca traccion en la comunidad (9 descargas y 1 like en el momento de la consulta) y con advertencias explicitas del autor sobre errores factuales e inconsistencia en generacion abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 (~0,5 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor sugiere carga en float16) |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only heredada de Qwen2, con aproximadamente 494 millones de parametros. Es un ajuste fino del modelo Gokturk97/AstrumN1Mini, por lo que conserva la estructura y el tokenizador de la familia Qwen2. El formato de conversacion es ChatML, con tokens especiales `im_start` e `im_end`, y el autor recomienda incluir un system prompt explicito en cada interaccion.

El ajuste fino se realizo sobre dos conjuntos de datos en turco: MarulAI/Marul-SFT-TR y Uunan/turkish-knowledge-sft. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion. Tampoco se documentan innovaciones tecnicas destacables como decodificacion especulativa o atencion lineal; se trata de un fine-tune convencional de instrucciones y conversacion.

## Capacidades

- Generacion de texto conversacional en turco, con formato ChatML y soporte de system prompt.
- Dialogo multi-turno orientado a chat informal, segun el ejemplo de la model card.
- Respuesta a preguntas de conocimiento general en turco, con fiabilidad limitada.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al turco; no se declaran otros idiomas.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito (thinking mode).

## Casos de uso

- Prototipado rapido de asistentes conversacionales en turco: el modelo puede cargarse con transformers en float16 y ejecutarse en una GPU de consumo, lo que permite validar flujos de chat y prompts de sistema antes de migrar a modelos mayores.
- Chatbot de soporte basico en turco para entornos con recursos limitados: su tamano de ~0,5 mil millones de parametros permite desplegarlo en CPU o en GPUs de gama baja, gestionando conversaciones sencillas de preguntas frecuentes.
- Generacion de texto asistida en turco para borradores y respuestas cortas: util en herramientas internas donde la coherencia estilistica importa mas que la precision factual, siempre con revision humana.
- Despliegue en dispositivos de borde o entornos embebidos: al caber en poca memoria, puede integrarse en aplicaciones locales que requieran generacion de texto sin conexion.
- Experimentacion academica y educativa: sirve como caso de estudio de fine-tuning sobre Qwen2 para investigadores que quieran reproducir el pipeline con los datasets publicos citados.
- Filtrado y clasificacion ligera de texto turco mediante generacion condicionada: puede usarse para tareas de reformulacion o normalizacion de texto en pipelines de preprocesamiento, con validacion posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: aproximadamente 1 GB para los pesos (494 millones de parametros a 2 bytes), mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: en torno a 0,5-0,6 GB; en 4 bits, alrededor de 0,3-0,4 GB (estimaciones teoricas, no verificadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para float16; tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores son mas que suficientes. Tambien puede ejecutarse en CPU.
- Cabe holgadamente en GPU de consumo e incluso en placas integradas con memoria compartida suficiente.
- Opciones de despliegue: transformers (metodo documentado por el autor), text-generation-inference (etiqueta tgi en el repo) y, previsiblemente, llama.cpp u Ollama si se generan pesos GGUF, aunque no se publican en el repositorio.
- Latencia y throughput: no disponibles; por el tamano del modelo, se espera una latencia baja en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| AstrumN1Mini-v2 | ~494 M | no disponible | turco | Apache 2.0 | Fine-tune de Qwen2 para chat en turco |
| Qwen2-0.5B | ~494 M | 32.768 tokens (segun documentacion publica de Qwen2) | multilingue | Apache 2.0 | Modelo base de la familia; contexto y capacidades superiores documentadas |
| Qwen2.5-0.5B-Instruct | ~494 M | 32.768 tokens (segun documentacion publica de Qwen2.5) | multilingue | Apache 2.0 | Alternativa instruct multilingue con mejor soporte de la comunidad |

La comparativa se limita a la familia Qwen2 por ser el origen declarado del modelo. No se dispone de datos de rendimiento de AstrumN1Mini-v2 que permitan una comparacion cuantitativa; las cifras de contexto de los modelos Qwen2 y Qwen2.5 provienen de su documentacion publica y no de la informacion proporcionada sobre este modelo.

## Limitaciones y advertencias

- El propio autor advierte que es un modelo muy pequeno y que puede cometer errores de conocimiento factual (cita explicitamente la geografia) e incurrir en inconsistencias en generacion abierta.
- Riesgo elevado de alucinacion: no debe usarse como fuente de informacion sin verificacion externa.
- Soporte limitado al turco; no se declaran capacidades en castellano ni en otros idiomas.
- Longitud de contexto no documentada; no se recomienda para tareas que requieran ventanas largas.
- El autor recomienda temperature entre 0,1 y 0,2 y un repetition_penalty no superior a 1,05; valores fuera de ese rango pueden degradar la calidad.
- Requiere el formato ChatML con system prompt para un comportamiento de chat adecuado; su uso sin ese formato puede producir salidas inconsistentes.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero se recomienda revisar las obligaciones de atribucion y las condiciones de los datasets de entrenamiento citados.
- Traccion muy baja en la comunidad (9 descargas, 1 like), lo que implica ausencia de validacion independiente y soporte limitado.
- No se documentan evaluaciones de sesgo; al entrenarse sobre datasets en turco, puede reflejar sesgos presentes en esos datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gokturk97/AstrumN1Mini-v2
- Modelo base: https://huggingface.co/Gokturk97/AstrumN1Mini
- Dataset MarulAI/Marul-SFT-TR: https://huggingface.co/datasets/MarulAI/Marul-SFT-TR
- Dataset Uunan/turkish-knowledge-sft: https://huggingface.co/datasets/Uunan/turkish-knowledge-sft
