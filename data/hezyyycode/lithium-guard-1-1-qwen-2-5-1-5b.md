# HezyyyCode/lithium-guard-1.1-qwen-2.5-1.5b

## Resumen

Lithium Guard 1.1 es un adaptador LoRA sobre el modelo base Qwen2.5-1.5B-Instruct, desarrollado por el usuario HezyyyCode, orientado a la moderacion de contenido en chino mediante una tarea de clasificacion binaria: detectar si un texto contiene lenguaje toxico o no. El adaptador se ha entrenado con QLoRA de 4 bits sobre un conjunto de datos reducido, etiquetado por el propio autor como "smoke test", lo que indica que se trata de una prueba de concepto mas que de un modelo listo para produccion.

El modelo resuelve un problema acotado: dado un texto en chino, emitir un unico token (`0` para texto normal, `1` para texto con insultos, ataques, discriminacion o amenazas) siguiendo un prompt de sistema que define los criterios de moderacion. Su relevancia actual es limitada pero ilustrativa: demuestra como adaptar un LLM pequeno (1.5B) mediante PEFT para tareas de moderacion con un coste computacional minimo, entrenable en una GPU T4 de Kaggle y desplegable en hardware de consumo.

El repositorio ocupa 0.1 GB, emplea licencia MIT y solo declara soporte para chino (`zh`). No se han publicado metricas de evaluacion ni detalles sobre el volumen exacto de datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (adaptador LoRA con r=16 sobre un base de 1.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | Entrenamiento con QLoRA 4-bit; inferencia no especificada |
| Idiomas soportados | Chino (`zh`) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT) |

Configuracion LoRA declarada: `r=16`, `lora_alpha=16`, `lora_dropout=0.05`, modulos objetivo `q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj`.

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.5B parametros. El ajuste se realiza mediante QLoRA de 4 bits con rango 16 y alpha 16, cubriendo las proyecciones de atencion (q, k, v, o) y las del bloque MLP (gate, up, down). El entrenamiento se llevo a cabo en una GPU Kaggle T4.

La tarea se formula como clasificacion generativa: el prompt de sistema instruye al modelo a actuar como revisor de seguridad de contenido en chino y a emitir unicamente `0` o `1`, sin explicacion. La model card indica explicitamente que los datos de entrenamiento son "pocos ejemplos" y que se trata de una "prueba de humo" (smoke test), por lo que no hay informacion sobre numero de tokens, composicion del dataset ni tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Clasificacion binaria de texto en chino: `0` (normal) frente a `1` (lenguaje insultante, ataque, discriminacion, amenaza).
- Deteccion de formas de agresion mas sutiles segun el prompt del autor: sarcasmo hostil, "阴阳怪气" (sarcasmo pasivo-agresivo) y negatividad hostil.
- Distincion entre discusion neutra, refutacion, aclaracion o cita de terminos sensibles sin intencion atacante.
- Salida restringida a un token (`0` o `1`) con `max_new_tokens=4` y decodificacion greedy (`do_sample=False`), lo que favorece baja latencia.
- No se declaran capacidades de tool calling, agentes, vision, audio ni razonamiento multi-paso; el adaptador esta especializado en una unica tarea.
- Multilingue: no disponible; solo se declara chino.

## Casos de uso

- Moderacion de comentarios en plataformas chinas: el modelo clasifica cada comentario entrante como `0` o `1` en una unica pasada corta, integrándose en un pipeline previo a la publicacion.
- Filtrado de resenas de usuarios: permite marcar automaticamente resenas con insultos o ataques personales antes de que lleguen a un sistema de atencion al cliente.
- Pre-filtro en sistemas de chat: descarta mensajes toxicos antes de pasarlos a un modelo mayor o a un agente humano, reduciendo coste en la fase de moderacion.
- Deteccion de discurso de odio en foros y redes sociales: el prompt cubre ataques a grupos, discriminacion y amenazas, adecuado para triage de reportes.
- Monitorizacion de comunidades en tiempo real: el bajo coste del adaptador sobre 1.5B permite desplegarlo en hardware modesto para clasificar flujos continuos de mensajes.
- Herramienta de anotacion asistida: pre-etiqueta corpus chinos para revision humana posterior, acelerando la construccion de datasets de moderacion.
- Prueba de concepto de moderacion sobre LLM pequeno: sirve como plantilla reproducible para experimentar con QLoRA y prompts de clasificacion en una T4 gratuita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de exactitud, precision, recall ni F1, ni comparativas con otros modelos de moderacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador LoRA ocupa muy poco espacio y el base de 1.5B en FP16 requiere del orden de 3 GB, aunque el dato no esta confirmado en la informacion.
- GPU recomendadas: no disponible; el entrenamiento se realizo en una Kaggle T4, lo que sugiere que el adaptador puede ejecutarse en GPUs modestas.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de 1.5B del base, aunque no se detalla en la model card.
- Opciones de despliegue: segun el ejemplo de uso, se carga con `transformers` (`AutoModelForCausalLM`) y `peft` (`PeftModel.from_pretrained`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lithium Guard 1.1 (Qwen2.5-1.5B LoRA) | Adaptador sobre base de 1.5B | No disponible | Clasificacion binaria en chino | MIT | Hugging Face (PEFT) |
| Qwen2.5-1.5B-Instruct (base) | 1.5B | No disponible en la informacion | Chat general | No disponible en esta ficha | Hugging Face |
| Alternativas de moderacion en chino | No disponible | No disponible | Clasificacion | No disponible | No disponible |

No se dispone de datos comparativos de rendimiento ni de otros modelos de moderacion equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado con datos de "smoke test": el propio autor lo califica como prueba de humo, por lo que la calidad y la generalizacion no estan validadas.
- Sin metricas de evaluacion publicadas: no hay evidencia cuantitativa de precision o recall.
- Solo chino: no se declara soporte multilingue; su uso con textos en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion en la salida: aunque se pide un unico token `0`/`1`, no hay evaluacion de la adherencia al formato en casos limite.
- El ejemplo de uso de la model card referencia un repositorio con otro nombre (`HezyyyCode/lithium-guard-1.1-cold-qwen2.5-1.5b`), lo que puede provocar confusion al cargar el adaptador; debe ajustarse al ID real.
- Licencia MIT: permite uso comercial, pero al tratarse de un adaptador de un modelo base, conviene verificar los terminos de Qwen2.5-1.5B-Instruct.
- Requiere cargar el modelo base ademas del adaptador, lo que anade complejidad de despliegue frente a un modelo clasico de clasificacion.
- Inconsistencia de versionado: el titulo de la model card dice "Lithium Guard 1.0" mientras que el repositorio se llama "1.1".

## Enlaces

- Hugging Face: https://huggingface.co/HezyyyCode/lithium-guard-1.1-qwen-2.5-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
