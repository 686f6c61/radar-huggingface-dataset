# AhiskaAI/AhiskaAI-v0.5.5-120M-IT

## Resumen

AhıskaAI v0.5.5 120M IT es un modelo de lenguaje pequeno (SLM) de aproximadamente 119 millones de parametros, desarrollado por el proyecto independiente AhıskaAI y orientado especificamente al turco y al turco de Ahıska. Se trata de un ajuste por instrucciones (instruction-tuned) construido sobre el modelo base AhıskaAI v0.5 120M Base, que fue entrenado desde cero sobre aproximadamente 5.100 millones de tokens de FineWeb-2 HQ Turkish. La version v0.5.5 mantiene intactos la arquitectura, el tokenizador y el preentrenamiento, y solo rehace la fase de SFT con 24.000 ejemplos sinteticos generados internamente.

El modelo emplea la arquitectura LlamaForCausalLM (transformer causal con 16 capas, 768 de dimension oculta, 12 cabezas de atencion, 4 cabezas KV y ventana de contexto de 1024 tokens) y un tokenizador BPE propio de 24.000 entradas disenado para la morfologia turca. Su relevancia radica en que demuestra que es posible entrenar y ajustar modelos utiles para un idioma de recursos medios como el turco con hardware modesto (TPU v5e-8 en Kaggle, unas 7 horas de preentrenamiento) y publicarlo bajo licencia Apache 2.0, lo que facilita experimentos reproducibles de bajo coste.

La ficha se centra en un modelo experimental de investigacion: su tamano y su contexto limitado lo hacen adecuado para tareas acotadas de generacion y transformacion de texto en turco, no para cargas de trabajo de razonamiento complejo o contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer causal, decoder-only) |
| Parametros totales | ~119M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; cuantizacion a FP16/INT8/INT4 no documentada) |
| Idiomas soportados | Turco (tr), incluido turco de Ahıska |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Dimension oculta | 768 |
| Capas ocultas | 16 |
| Cabezas de atencion | 12 |
| Cabezas KV | 4 |
| Tamano intermedio | 2048 |
| Dimension de cabeza | 64 |
| Vocabulario | 24.000 (BPE propio) |
| Funcion de activacion | SiLU |
| Tipo de dato | bfloat16 |
| Codificacion posicional | RoPE (theta 10.000) |
| Embeddings | atados (tied) |
| Dropout de atencion | 0.0 |
| Sesgo en atencion / MLP | ninguno |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura LlamaForCausalLM con atencion por grupos (GQA, 12 cabezas de consulta y 4 de clave/valor), embeddings atados, RoPE con theta 10.000 y sin sesgos en atencion ni en las capas MLP. Aunque la arquitectura es la de Llama, el modelo base se entreno desde cero, sin inicializar ni ajustar pesos de ningun Llama preentrenado. El numero de capas se mantuvo deliberadamente bajo (16) para aumentar la MFU (Model FLOPs Utilization) durante el entrenamiento.

El preentrenamiento del base se realizo sobre FineWeb-2 HQ Turkish con aproximadamente 5.100 millones de tokens, en una TPU v5e-8 de Kaggle y en torno a 7 horas y 21 minutos. La fase de instruccion (SFT) de esta version v0.5.5 se hizo con 24.000 ejemplos completamente sinteticos generados por el propio proyecto, en formato de conversacion estilo ChatML con roles system, user y assistant. El autor no publica los hiperparametros de SFT (tecnicas, hardware, tiempo, batch size, pasos de acumulacion, epocas ni learning rate), que aparecen como TBD en la model card. El dataset de SFT no es publico.

## Capacidades

- Generacion de texto en turco con estilo conversacional.
- Respuesta a preguntas (question answering) en turco.
- Seguimiento de instrucciones sencillas en formato ChatML.
- Transformacion de texto: reformateo, reescritura y simplificacion de frases.
- Conversacion multi-turno basica dentro de la ventana de 1024 tokens.
- Enfoque en relevancia tematica y correccion de respuesta tras el rediseno del SFT.
- No se documenta soporte de tool calling ni function calling.
- No se documenta modo de razonamiento explicito (etiquetas think) ni capacidades de vision o audio.
- Capacidad multilingue limitada al turco (y variante de Ahıska); no hay evidencia de otros idiomas.

## Casos de uso

- Asistente conversacional turco de dominio acotado: el modelo puede gestionar dialogos breves de una o dos interacciones con respuestas en turco, adecuado para demos y prototipos de chatbots donde no se requiera contexto largo.
- Transformacion y reformateo de texto: reescribir frases, mejorar la legibilidad o normalizar texto en turco, tarea para la que fue explicitamente ajustado segun la model card.
- Respuesta a preguntas sobre un fragmento corto: con 1024 tokens de contexto, puede responder preguntas sobre parrafos o documentos breves introducidos en el prompt.
- Generacion de texto turco en entornos con recursos muy limitados: al tener ~119M de parametros, puede ejecutarse en CPU o en GPUs de gama baja para experimentos de investigacion.
- Filtrado o clasificacion ligera de texto turco: usar el modelo como generador de etiquetas o resumenes muy cortos en pipelines de preprocesamiento.
- Investigacion sobre tokenizacion y morfologia turca: el tokenizador BPE propio de 24K entradas permite estudiar el efecto de la tokenizacion en tareas de turco y turco de Ahıska.
- Base para experimentos de SFT reproducibles: al ser Apache 2.0 y de tamano reducido, sirve como punto de partida para probar recetas de ajuste en idiomas de bajos recursos.

## Benchmarks y rendimiento

La model card publica una evaluacion interna comparando v0.5 120M IT y v0.5.5 120M IT sobre 99 preguntas (segun se deduce del texto "3 questions out of 99"). No se especifica el conjunto de evaluacion ni la metodologia mas alla de las cuatro metricas.

| Metrica | v0.5 120M IT | v0.5.5 120M IT | Cambio |
|---|---|---|---|
| Overall | 57,91 % | 63,97 % | +6,06 |
| Fluidez en turco | 98,99 % | 95,96 % | −3,03 |
| Relevancia tematica | 55,56 % | 72,73 % | +17,17 |
| Correccion | 19,19 % | 23,23 % | +4,04 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 0,24 GB solo para pesos (~119M parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica cabe en cualquier GPU con 1-2 GB de VRAM.
- En cuantizacion INT8 o INT4 el modelo ocuparia aproximadamente 120 MB o 60 MB de pesos, aunque el autor no documenta cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien puede ejecutarse en CPU para pruebas.
- Cabe en GPU consumer y en placas integradas; el cuello de botella no es la memoria sino la velocidad de generacion.
- Opciones de despliegue: transformers (libreria oficial del modelo), y en principio vLLM, llama.cpp u Ollama si se convierte a GGUF, aunque no hay conversiones publicadas por el autor.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks de modelos comparables en la informacion disponible. Como referencia estructural, se puede comparar con otros SLM de tamano similar, aunque sin cifras de rendimiento verificadas:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AhıskaAI v0.5.5 120M IT | ~119M | 1024 | Turco | Apache 2.0 | Hugging Face |
| SmolLM2-135M-Instruct | ~135M | 8192 | Ingles (principalmente) | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct | ~494M | 32768 | Multilingue | Apache 2.0 | Hugging Face |
| Llama-3.2-1B-Instruct | ~1.240M | 131072 | Multilingue | Llama 3.2 Community | Hugging Face |

La comparativa de rendimiento entre estos modelos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental de investigacion: el propio autor lo describe como experimental y no garantiza calidad de produccion.
- Ventana de contexto muy corta (1024 tokens), lo que limita conversaciones largas y documentos extensos.
- Correccion baja en la evaluacion interna (23,23 %), lo que indica una tasa alta de respuestas incorrectas.
- Fluidez en turco ligeramente degradada respecto a v0.5 (95,96 % frente a 98,99 %).
- Dataset de SFT completamente sintetico y no publico: riesgo de sesgos y artefactos derivados de la generacion sintetica, sin posibilidad de auditoria.
- Tokenizador propio no intercambiable con la version v0.4; hay que usar el tokenizador especifico del modelo.
- Solo soporta turco; no hay evidencia de capacidades en otros idiomas.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso.
- Licencia Apache 2.0: permite uso comercial, pero al ser un modelo de 119M con correccion limitada, conviene validar su salida en cualquier aplicacion real.
- Riesgo de alucinacion elevado por el tamano reducido del modelo y el entrenamiento limitado (~5.100M tokens).

## Enlaces

- Hugging Face: https://huggingface.co/AhiskaAI/AhiskaAI-v0.5.5-120M-IT
- Modelo base: https://huggingface.co/AhiskaAI/AhiskaAI-v0.5-120M-Base
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
