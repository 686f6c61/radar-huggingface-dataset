# Huoyiit/Ling-3.0-tiny-MemoryCritic-QLoRA

## Resumen

MemoryCritic es un adaptador QLoRA sobre el modelo base inclusionAI/Ling-3.0-tiny, publicado por el usuario Huoyiit, que funciona como componente de evaluación de memoria en sistemas de agentes con memoria a largo plazo. Su tarea no es responder preguntas, sino decidir si una memoria candidata recuperada por búsqueda vectorial aporta información nueva y útil dado un conjunto de memorias ya seleccionadas, emitiendo una decisión ADD o SKIP. El modelo está diseñado para insertarse entre la recuperación de memorias y la generación de la respuesta final.

El problema que resuelve es concreto: en los sistemas de memoria de agentes LLM, la similitud vectorial entre consulta y memoria no garantiza utilidad. Una memoria puede ser semánticamente cercana pero redundante, estar ya cubierta por memorias seleccionadas o actuar como distractor. MemoryCritic convierte la selección de memoria en una decisión secuencial y dinámica: la misma memoria candidata puede recibir ADD o SKIP según lo que ya se haya seleccionado en rondas anteriores.

El adaptador contiene 2,06 millones de parámetros entrenables, se apoya en Ling-3.0-tiny (arquitectura BailingMoE v3 con capas Kimi Delta Attention) y está pensado para uso en inglés y chino. Según la model card, ha sido integrado en el repositorio oficial de Ant Ling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA/QLoRA) sobre inclusionAI/Ling-3.0-tiny, arquitectura BailingMoE v3 con capas BailingMoeV3KimiDeltaAttention |
| Parametros totales | Modelo base Ling-3.0-tiny (cifra no disponible); adaptador: 2.064.384 parámetros entrenables |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QLoRA 4 bits NF4 con doble cuantización (bnb_4bit_use_double_quant) en el procedimiento de referencia; adaptador en safetensors |
| Idiomas soportados | en, zh |
| Licencia | no disponible |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json) |

## Arquitectura y entrenamiento

El componente es un adaptador PEFT (LoRA en configuración QLoRA) de 2.064.384 parámetros entrenables que se carga sobre el modelo base inclusionAI/Ling-3.0-tiny en su revisión fijada 9a98e35fe1c9ee255f78dd64771c7ae15a799481. El modelo base emplea la arquitectura BailingMoE v3 y contiene 18 capas del tipo BailingMoeV3KimiDeltaAttention, que en la inferencia de referencia se configuran en modo fused_recurrent. El código de modelo personalizado (configuration_bailing_moe_v3.py y modeling_bailing_moe_v3.py) debe cargarse con trust_remote_code desde la revisión fijada del modelo base.

El ajuste es supervisado sobre el dataset Huoyiit/MemoryCritic-LoCoMo-v1, orientado a LoCoMo. El objetivo de entrenamiento cubre cuatro habilidades: detección de validez de una memoria candidata, identificación de redundancia frente a las ya seleccionadas, detección de complementariedad y decisión dinámica dependiente del estado del conjunto seleccionado. La salida se restringe a un objeto JSON con decision ADD o SKIP. No se detalla en la información disponible el número de tokens de entrenamiento, la composición completa del dataset ni si se aplicó RLHF o DPO; tampoco se especifican innovaciones de decodificación.

## Capacidades

- Clasificación de memoria candidata en sistemas de memoria de agentes: decide ADD o SKIP evaluando consulta, memorias seleccionadas y memoria candidata.
- Razonamiento sobre redundancia y complementariedad de información entre memorias.
- Decisión dinámica dependiente del estado: la misma memoria candidata puede recibir ADD o SKIP según lo ya seleccionado.
- Generación de salida estructurada restringida: `{"decision":"ADD"}` o `{"decision":"SKIP"}`.
- Comprensión y generación de texto en inglés y chino con el chat template del modelo base.
- El ejemplo de inferencia desactiva el modo thinking mediante enable_thinking=False en el chat template; la model card referencia etiquetas think del modelo base.
- No dispone de capacidades de visión, audio, tool calling ni agentes por sí mismo; su papel es una etapa de evaluación dentro de un agente externo.

## Casos de uso

- Filtro de recuperación en agentes con memoria a largo plazo: colocar MemoryCritic después de la búsqueda vectorial y antes de construir el prompt, evaluando cada candidata de forma secuencial para admitir solo las que añaden información no cubierta.
- Control de presupuesto de contexto: reducir el número de memorias inyectadas en el prompt descartando redundantes, lo que ahorra tokens en ventanas limitadas.
- Soporte conversacional multi-turno con historial acumulado: evitar que el agente repita la misma memoria en cada turno y minimizar la deriva de respuesta por distracción.
- Reducción de respuestas contaminadas por distractores: filtrar memorias semánticamente cercanas pero sin relación real con la consulta, que empeoran la fidelidad de la respuesta.
- Evaluación de sistemas de memoria LoCoMo: usar el paquete memorycritic-eval-v1.zip para reproducir el protocolo de evaluación y comparar estrategias de selección de memoria o de recuperación vectorial.
- Investigación sobre planificación de contexto en agentes de LLM: el modelo permite estudiar el efecto de la selección incremental de memoria frente a la selección directa de subconjuntos óptimos.
- Benchmarking de políticas de memoria: usar ADD/SKIP como señal cuantitativa para medir precisión de recuperación y mejora de la calidad de respuesta en pipelines propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye un ejemplo cualitativo con una consulta y dos configuraciónes de memorias seleccionadas, donde el modelo base responde ADD en ambos casos y el modelo ajustado responde ADD y SKIP según el estado, sin métricas agregadas.

## Requisitos de hardware

- El adaptador por sí solo ocupa pocos megabytes; el requisito real es el modelo base Ling-3.0-tiny en cuantización 4 bits NF4.
- El ejemplo de referencia carga el modelo base con BitsAndBytes 4 bits (NF4, doble cuantización, compute float16) en device_map {"": 0}, es decir, en una única GPU.
- Requiere GPU con soporte de PyTorch CUDA (el entorno de referencia usa PyTorch 2.11.0+cu130) y las dependencias flash-linear-attention y fla-core 0.4.2.
- La VRAM total necesaria está dominada por el modelo base Ling-3.0-tiny; la cifra concreta no está disponible en la información proporcionada.
- Opciones de despliegue: Transformers 4.57.6 + PEFT 0.18.1 + BitsAndBytes 0.49.2 + Accelerate 1.15.0, con trust_remote_code y revisión fijada del modelo base. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput no disponibles; la generación de referencia usa decodificación greedy con num_beams=1 y max_new_tokens=24.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MemoryCritic (Huoyiit, Ling-3.0-tiny QLoRA) | adaptador de 2,06 M sobre base no disponible | no disponible | no disponible | Hugging Face, PEFT | Clasificador ADD/SKIP de memoria; requiere revisión fijada del base |
| inclusionAI/Ling-3.0-tiny | no disponible | no disponible | no disponible | Hugging Face | Modelo base sin ajuste; en el ejemplo elige ADD en ambos casos |
| Alternativas especializadas en selección de memoria | no disponible | no disponible | no disponible | no disponible | No se dispone de modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- La licencia no está declarada, lo que impide confirmar condiciones de uso comercial sin verificación adicional.
- El adaptador depende de una revisión concreta del modelo base (9a98e35fe1c9ee255f78dd64771c7ae15a799481); usar otra revisión puede romper la carga del código personalizado o el comportamiento.
- El modelo base contiene código personalizado (trust_remote_code), por lo que se deben revisar configuración y scripts antes de ejecutarlos en entornos propios.
- La salida esperada es JSON restrictivo; no es un generador de respuestas y no debe usarse para responder la pregunta del usuario.
- La evaluación cualitativa mostrada se limita a casos concretos de LoCoMo (filas 179 y 227 del split de test); no hay métricas agregadas publicadas.
- Con contexto ambiguo o fechas relativas mal interpretadas puede emitir ADD o SKIP incorrectos; el prompt de referencia indica que el tiempo de sesión solo debe usarse para resolver fechas relativas.
- Soporte idiomático declarado en inglés y chino; otros idiomas no verificados.
- Riesgo de falsos ADD por coincidencia temática y de falsos SKIP por resúmenes incompletos; el propio ejemplo muestra decisiones sensibles al conjunto ya seleccionado.
- Requiere las versiones del entorno indicadas (Transformers 4.57.6, PEFT 0.18.1, BitsAndBytes 0.49.2, Accelerate 1.15.0, fla-core 0.4.2); versiones distintas pueden causar incompatibilidades.
- No hay datos de throughput ni latencia; en producción conviene medir el coste de evaluar cada memoria candidata de forma secuencial.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Huoyiit/Ling-3.0-tiny-MemoryCritic-QLoRA
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Revisión fijada del modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny/tree/9a98e35fe1c9ee255f78dd64771c7ae15a799481
- Dataset de entrenamiento: https://huggingface.co/datasets/Huoyiit/MemoryCritic-LoCoMo-v1
- Paquete de evaluación: https://huggingface.co/Huoyiit/Ling-3.0-tiny-MemoryCritic-QLoRA/resolve/main/memorycritic-eval-v1.zip
- Pesos del adaptador LoRA: https://huggingface.co/Huoyiit/Ling-3.0-tiny-MemoryCritic-QLoRA/resolve/main/adapter_model.safetensors
