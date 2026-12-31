# annuaicoder/Naseem-Bot

## Resumen

Naseem Bot es un ajuste fino (LoRA) de Qwen2.5-7B-Instruct orientado a la educacion del paciente y la divulgacion en mieloma multiple, hematologia y oncologia, en ingles. Lo publica el usuario annuaicoder en Hugging Face con licencia Apache 2.0 y un peso total de 7,6 mil millones de parametros, con artefactos en safetensors (BF16) y GGUF (cuantizacion Q5_0 de 4,88 GiB).

El modelo resuelve dos tareas concretas: explicar terminologia clinica en lenguaje llano y seleccionar, entre dos pasajes cortos proporcionados por el usuario, la frase exacta que responde a una pregunta, con cita numerica o la respuesta "Insufficient evidence." cuando no hay evidencia. La aplicacion local incluida anade una comprobacion en Python que repite la seleccion invirtiendo el orden de las fuentes y retiene la respuesta si ambas pasadas discrepan.

Es relevante como ejemplo de ajuste fino de dominio muy acotado sobre un modelo abierto de 7B, con evaluacion reproducible incluida en el repositorio. El autor declara explicitamente que es para investigacion educativa, sin busqueda en vivo, sin vision y sin acceso a historiales medicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-7B-Instruct, ajuste fino con LoRA) |
| Parametros totales | 7,6 mil millones (segun model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens en la aplicacion local; el contexto nativo de Qwen2.5-7B-Instruct es 131.072 tokens, pero el autor no confirma que el ajuste lo preserve |
| Tipos de cuantizacion | GGUF Q5_0 (4,88 GiB); BF16 en safetensors (4 shards, ~14,19 GiB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) y GGUF; Modelfile para Ollama |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct, un transformer decoder-only denso con atencion completa y RoPE, y se ajusta mediante LoRA segun las etiquetas del repositorio (`lora`, `base_model_relation: finetune`). El autor indica que ambas descargas (GGUF y safetensors) incluyen las actualizaciones aprendidas. No se publican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, la configuracion de LoRA (rank, alpha, modulos objetivo) ni si hubo fases de RLHF o DPO adicionales.

La innovacion tecnica destacable no esta en la arquitectura sino en el protocolo de respuesta: el ajuste ensena al modelo a devolver una frase literal del pasaje fuente acompanada de una cita entre corchetes, o la cadena "Insufficient evidence." cuando la informacion falta. La aplicacion (`app.py`, `naseem.py`, `native.py`) implementa un verificador que rechaza citas modificadas y repite la consulta con las fuentes en orden invertido para detectar inconsistencias. El codigo de ejemplo recomienda `attn_implementation="eager"` y decodificacion determinista (`do_sample=False`).

## Capacidades

- Generacion de texto conversacional en ingles sobre terminologia de mieloma multiple, hematologia y oncologia.
- Preguntas y respuestas educativas: explicacion de conceptos como celulas plasmaticas, MGUS, aspiracion de medula, biopsia de nucleo, trasplante autologo o resultados de EMR (enfermedad residual minima).
- Seleccion de pasajes con cita: dado un par de fragmentos cortos, devuelve la frase exacta que responde y su indice, o "Insufficient evidence.".
- Ayuda a preparar preguntas para el equipo clinico.
- Soporte de plantilla de chat estilo Qwen2.5 (`apply_chat_template` con mensaje de sistema).
- Inferencia en CPU mediante llama-cpp-python con GGUF, en terminal con Ollama y en Python con Transformers.
- No dispone de tool calling, function calling, busqueda en vivo, comprension de imagenes, audio ni acceso a historiales medicos.

## Casos de uso

- Educacion del paciente: el modelo explica en ingles llano terminos como "MGUS" o "MRD" e interpreta resultados de analiticas, aprovechando el ajuste sobre vocabulario hematologico concreto.
- Preparacion de consulta clinica: genera listas de preguntas que el paciente puede llevar a su equipo de hematologia, una tarea de bajo riesgo que no requiere datos privados.
- Verificacion de material educativo: con el modo de citas, compara dos fragmentos de un folleto o de unas notas de sesion y devuelve la frase exacta que responde a una pregunta, con cita numerica, para revisar coherencia de contenidos.
- Chat local en CPU: el GGUF Q5_0 de 4,88 GiB permite ejecutar el asistente en un portatil sin GPU mediante llama-cpp-python, util en entornos con restricciones de privacidad donde no se pueden enviar datos a la nube.
- Integracion en Ollama: el Modelfile incluido permite `ollama create naseem-bot -f Modelfile` para disponer de un chatbot de terminal sobre divulgacion oncologica.
- Investigacion sobre ajuste fino de dominio: el repositorio publica `benchmark.py`, `scores.py` y los resultados de evaluacion, lo que sirve como referencia reproducible para estudiar LoRA sobre Qwen2.5-7B en tareas de copia textual con abstenccion.
- Filtrado de evidencia en pipelines de documentacion: el verificador de doble pasada con orden invertido puede reutilizarse como componente de control de calidad para seleccionar fragmentos relevantes en corpus cortos y de confianza.

## Benchmarks y rendimiento

El autor publica una evaluacion propia sobre tareas ficticias de dos fuentes con respuesta exacta:

| Modelo y metodo | Citas exactas correctas | Respuestas de ausencia correctas | Total exacto |
|---|---:|---:|---:|
| Qwen2.5-7B-Instruct, desarrollo | 2/36 | 12/18 | 14/54 |
| Naseem Bot BF16, desarrollo | 35/36 | 15/18 | 50/54 |
| Naseem Bot Q5_0, desarrollo | 36/36 | 10/18 | 46/54 |
| Q5_0 con comprobaciones de fuente de la app, desarrollo | 36/36 | 14/18 | 50/54 |

El autor indica ademas que el modelo nativo devolvio la respuesta exacta solicitada en 31 de 36 prompts adicionales, frente a 14 de 36 del modelo base sin modificar. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks clinicos estandar en la informacion disponible.

## Requisitos de hardware

- GGUF Q5_0: 4,88 GiB de pesos; cabe en CPU con llama-cpp-python y en GPUs de consumo con 8 GB de VRAM o mas (RTX 3060 8 GB, RTX 4060, RTX 4070, RTX 4090).
- Safetensors BF16: aproximadamente 14,19 GiB de pesos en cuatro shards; requiere unos 16-18 GB de VRAM para inferencia comoda, por lo que encaja en RTX 4090 (24 GB), A6000, A100 o H100, o en CPU con memoria RAM suficiente.
- El ejemplo oficial usa `attn_implementation="eager"` y `dtype=torch.bfloat16`, lo que incrementa el consumo de memoria frente a atencion optimizada.
- Despliegue: llama-cpp-python, Ollama (Modelfile incluido), Transformers con PyTorch y Gradio para la aplicacion local (probada con Gradio 6.34.0 y llama-cpp-python 0.3.38). El repositorio incluye `text-generation-inference` y `endpoints_compatible` como etiquetas, pero no hay receta de TGI en la model card.
- Latencia y throughput: no disponible; la aplicacion local procesa una pregunta a la vez, con contexto de 2.048 tokens y sin historial de conversacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Naseem Bot | 7,6B | 2.048 en la app; nativo no confirmado | Educacion en mieloma multiple en ingles, con modo de citas | Apache 2.0 | HF, GGUF, Ollama |
| Qwen2.5-7B-Instruct (base) | 7,6B | 131.072 tokens nativos | Asistente generalista | Apache 2.0 | HF, GGUF, Ollama |
| Modelos Med-Gemma / Meditron (referencia de dominio clinico) | no disponible en la informacion proporcionada | no disponible | Medicina general | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada |

Frente a su base, Naseem Bot sacrifica generalidad y contexto largo a cambio de una mejora medida de 14/54 a 50/54 en la tarea exacta de seleccion de fuente. No hay datos publicados que permitan compararlo con otros ajustes finos oncologicos.

## Limitaciones y advertencias

- Uso exclusivamente educativo y de investigacion: no debe emplearse para diagnostico, atencion urgente, dosificacion de medicamentos ni cambios de tratamiento.
- Riesgo de alucinacion: el autor advierte de que el modelo puede alterar numeros, elegir el pasaje equivocado, pasar por alto informacion ausente o dar consejos inseguros.
- El modo de citas puede rechazar evidencia valida y, aun asi, aceptar una frase irrelevante; no se incluye sistema de recuperacion.
- Sensibilidad al formato: el ajuste funciona en tareas cortas de dos fuentes en un formato concreto, no generaliza necesariamente a recuperacion abierta.
- Solo ingles; no hay soporte multilingue confirmado pese a estar basado en un modelo multilingue.
- Sin busqueda en vivo, sin vision ni acceso a registros medicos; el autor recomienda no introducir informacion de salud privada en los prompts.
- Licencia Apache 2.0 permite uso comercial, pero el propio autor desaconseja cualquier aplicacion clinica real.
- La aplicacion local se ejecuta en bucle local con Gradio y analytics deshabilitados, y debe correrse en una maquina de confianza.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria independiente.
- El contexto practico documentado (2.048 tokens) limita conversaciones multi-turno largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/annuaicoder/Naseem-Bot
- GGUF Q5_0: https://huggingface.co/annuaicoder/Naseem-Bot/resolve/main/Naseem-Bot-Q5_0.gguf?download=true
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Archivos de soporte en el repositorio: `app.py`, `naseem.py`, `native.py`, `benchmark.py`, `scores.py`, `Modelfile`, `LICENSE`, `NOTICE`, `SHA256SUMS` (en https://huggingface.co/annuaicoder/Naseem-Bot/tree/main)
