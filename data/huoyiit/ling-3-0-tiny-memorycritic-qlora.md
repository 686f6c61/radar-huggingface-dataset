# Huoyiit/Ling-3.0-tiny-MemoryCritic-QLoRA

## Resumen

MemoryCritic es un adaptador QLoRA sobre el modelo base inclusionAI/Ling-3.0-tiny, desarrollado por el usuario Huoyiit, que actúa como componente de evaluacion en sistemas de memoria a largo plazo para agentes LLM. Su funcion es decidir, para cada memoria candidata recuperada por un retriever vectorial, si aporta informacion nueva y util para responder la consulta del usuario (decision ADD) o si es redundante, irrelevante o ya cubierta por las memorias seleccionadas (decision SKIP).

El adaptador se inserta entre la fase de recuperacion de memoria y la generacion de la respuesta: el agente evalua las candidatas una a una, actualizando el conjunto de memorias seleccionadas tras cada decision. El modelo base Ling-3.0-tiny emplea una arquitectura MoE con atencion lineal por delta (BailingMoeV3KimiDeltaAttention) y el adaptador anade 2.064.384 parametros entrenables mediante QLoRA supervisado sobre el dataset MemoryCritic-LoCoMo-v1.

Su relevancia radica en que aborda un problema practico poco cubierto: la similitud vectorial entre consulta y memoria no garantiza utilidad informativa. El adaptador esta pensado para despliegues de agentes con memoria persistente donde el presupuesto de contexto es limitado y la seleccion de memorias impacta directamente en la calidad de la respuesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA/QLoRA sobre Ling-3.0-tiny (MoE con atencion lineal delta, BailingMoeV3KimiDeltaAttention) |
| Parametros totales | 2.064.384 parametros entrenables en el adaptador (los del modelo base no se detallan) |
| Parametros activos | No disponible (el modelo base es MoE, pero no se especifica el numero de parametros activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QLoRA 4-bit NF4 con doble cuantizacion (bitsandbytes) para el modelo base; adaptador en safetensors |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | No disponible |
| Formato de pesos | PEFT: adapter_model.safetensors + adapter_config.json; base en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre inclusionAI/Ling-3.0-tiny, un modelo MoE que en el codigo de ejemplo expone 18 capas de tipo BailingMoeV3KimiDeltaAttention, una variante de atencion lineal con modo de ejecucion "fused_recurrent" (requiere flash-linear-attention y fla-core). El entrenamiento se realizo con QLoRA en 4 bits (NF4, doble cuantizacion, dtype de computo float16) y supervisa la tarea de decision binaria ADD/SKIP condicionada por tres entradas: la consulta del usuario, el conjunto de memorias ya seleccionadas y la memoria candidata.

El dataset de entrenamiento es Huoyiit/MemoryCritic-LoCoMo-v1, construido a partir de LoCoMo. La formulacion es un proceso de decision secuencial: en cada paso el modelo recibe el estado actualizado de memorias seleccionadas, de modo que la misma candidata puede recibir ADD o SKIP segun lo que ya se haya seleccionado. El autor muestra un ejemplo en el que el modelo base decide ADD en ambos casos y el adaptador decide ADD y SKIP correctamente segun el contexto de memorias previas (filas 179 y 227 del split de test). No se especifica el numero de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Clasificacion binaria de memoria: emite exactamente `{"decision":"ADD"}` o `{"decision":"SKIP"}`.
- Evaluacion condicionada por contexto: tiene en cuenta la consulta, las memorias ya seleccionadas y la candidata.
- Deteccion de redundancia y de informacion ya cubierta.
- Deteccion de complementariedad: reconoce candidatas que aportan hechos o pistas no presentes en las seleccionadas.
- Decision dinamica: la misma candidata puede cambiar de etiqueta al cambiar el conjunto seleccionado.
- Razonamiento temporal basico: el prompt del sistema indica que el tiempo de sesion se usa para resolver fechas relativas.
- Multilingue limitado a ingles y chino.
- No es un modelo generativo de respuestas: el prompt del sistema prohibe responder la pregunta original.
- El modelo base soporta modo de pensamiento (enable_thinking en la plantilla de chat), desactivado en el ejemplo de inferencia.

## Casos de uso

- Filtrado de memoria en agentes conversacionales de larga duracion: tras la recuperacion vectorial, el agente pasa cada candidata por MemoryCritic y solo incorpora al contexto las marcadas ADD, reduciendo el consumo de tokens y el ruido en la ventana de contexto.
- Control de redundancia en bases de memoria acumulativas: cuando varias memorias describen el mismo hecho, el adaptador evita repetirlas en el prompt, lo que es especialmente util en agentes que acumulan miles de recuerdos de sesiones anteriores.
- Evaluacion de politicas de recuperacion: el adaptador puede usarse como juez offline para medir si un retriever propone memorias realmente utiles y no solo semanticamente similares, comparando las decisiones del modelo con anotaciones del dataset LoCoMo.
- Sistemas de atencion al cliente con historial persistente: en conversaciones multi-turno donde el cliente repite datos o aporta nueva informacion, el agente usa MemoryCritic para decidir que recuerdos del historial entran en el prompt final.
- Agentes de asistencia personal con memoria de eventos y fechas: el modelo puede descartar memorias que solo mencionan un evento sin pista temporal cuando la pregunta exige una fecha, segun la regla del prompt del sistema.
- Pipelines de evaluacion de memoria en investigacion: el paquete memorycritic-eval-v1.zip incluye entradas de evaluacion, puntuaciones de vector y anotaciones separadas, util para reproducir experimentos sobre seleccion de memoria con LoCoMo.
- Componente de un sistema de agentes con presupuesto de contexto estricto: al evaluar candidata a candidata, el agente puede detener la seleccion cuando el presupuesto de tokens esta cubierto, usando las decisiones del adaptador como criterio de parada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor incluye un ejemplo cualitativo (filas 179 y 227 del split de test) que muestra al adaptador eligiendo ADD y SKIP correctamente donde el modelo base elige ADD en ambos casos, pero no se reportan metricas agregadas como precision, recall o F1 sobre el conjunto de evaluacion.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El ejemplo de inferencia carga el modelo base en 4 bits NF4 con BitsAndBytes y device_map a una unica GPU (cuda:0), lo que indica que el despliegue cabe en una GPU consumer de gama alta, aunque el tamano exacto del base no se detalla.
- GPU recomendadas: el ejemplo usa una sola GPU con cuantizacion 4 bits; no se especifica el modelo concreto. Una RTX 4090 o superior es un entorno razonable para el ejemplo, pero no esta confirmado por el autor.
- Cabe en consumer GPU: si, segun el ejemplo con cuantizacion 4 bits en una sola GPU; el modelo concreto no se indica.
- Opciones de despliegue: transformers + peft + bitsandbytes + accelerate, con flash-linear-attention y fla-core 0.4.2. El ejemplo requiere trust_remote_code y cargar el codigo del modelo base desde un commit fijo (9a98e35fe1c9ee255f78dd64771c7ae15a799481). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El ejemplo usa generacion determinista con num_beams=1, use_cache=True y max_new_tokens=24.
- Entorno de referencia: PyTorch 2.11.0+cu130, Transformers 4.57.6, PEFT 0.18.1, BitsAndBytes 0.49.2, Accelerate 1.15.0, huggingface-hub 0.36.2.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores de evaluacion de memoria para agentes). Como referencia interna, el unico punto de comparacion es el modelo base inclusionAI/Ling-3.0-tiny sin el adaptador, que en el ejemplo del autor elige ADD en ambos casos frente a la decision diferenciada del adaptador.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene verificar la licencia del modelo base inclusionAI/Ling-3.0-tiny antes de desplegar.
- Dependencia de version fija: el adaptador requiere el commit 9a98e35fe1c9ee255f78dd64771c7ae15a799481 del modelo base; usar otra revision puede romper la compatibilidad.
- Requiere trust_remote_code y codigo personalizado del modelo base (configuration_bailing_moe_v3.py, modeling_bailing_moe_v3.py), lo que implica revisar el codigo antes de ejecutarlo.
- El adaptador esta entrenado solo en ingles y chino; no hay evidencia de generalizacion a otros idiomas.
- El modelo no responde preguntas: solo emite ADD o SKIP. Usarlo fuera de esa tarea produce salidas no validas.
- Riesgo de alucinacion en las decisiones: no se reportan metricas de precision o recall, por lo que la tasa de falsos ADD y falsos SKIP es desconocida.
- Sensibilidad al formato: el prompt del sistema es parte del ejemplo y define reglas concretas (fechas relativas, preguntas temporales); cambios en el prompt pueden alterar las decisiones.
- Repositorio con tamano de 0.0 GB segun la metadata de Hugging Face, aunque el adaptador tiene 2.064.384 parametros; conviene verificar la descarga con SHA256SUMS (SHA-256 del adaptador: a0ec2e8010321d6fcec756299e16ae383e0740a1a8a4b8a1bca36ab52b8bc745).
- El ejemplo de inferencia fija layer.mode = "fused_recurrent" en las 18 capas de atencion delta; no se documenta el comportamiento en otros modos.
- No se especifica la longitud de contexto del modelo base ni el coste de evaluar memorias una a una en terminos de latencia acumulada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Huoyiit/Ling-3.0-tiny-MemoryCritic-QLoRA
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Revision fija del modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny/tree/9a98e35fe1c9ee255f78dd64771c7ae15a799481
- Dataset de entrenamiento: https://huggingface.co/datasets/Huoyiit/MemoryCritic-LoCoMo-v1
- Paquete de evaluacion: https://huggingface.co/Huoyiit/Ling-3.0-tiny-MemoryCritic-QLoRA/resolve/main/memorycritic-eval-v1.zip
- Pesos LoRA: https://huggingface.co/Huoyiit/Ling-3.0-tiny-MemoryCritic-QLoRA/resolve/main/adapter_model.safetensors
