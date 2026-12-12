# always-rishikesh/adaption_india_cyber_scam_qa

## Resumen

`adaption_india_cyber_scam_qa` es un adaptador LoRA (PEFT) entrenado mediante SFT sobre el modelo base `Qwen/Qwen3-4B-Base`, un transformer denso de 4.000 millones de parametros desarrollado por Alibaba Qwen. El adaptador ha sido producido por el usuario `always-rishikesh` utilizando AutoScientist, la plataforma de entrenamiento de Adaption Labs, y esta orientado a tareas de pregunta-respuesta en el dominio de ciberseguridad y estafas digitales en la India.

El modelo no es un modelo autonomo: requiere cargar el base Qwen3-4B-Base y aplicar despues los pesos LoRA (o fusionarlos con `merge_and_unload`). El entrenamiento se realizo sobre 19.330 filas de datos en formato chat, con un marcado sesgo hacia el dominio tecnologico (52% de la distribucion), lo que sugiere un uso previsto como asistente especializado en consultas tecnicas y de seguridad.

Es relevante ahora porque ejemplifica el patron de adaptacion barata de modelos abiertos de 4B para dominios verticales concretos, con un coste de almacenamiento minimo (0,5 GB para el adaptador) y una receta de hiperparametros publicada. No obstante, la informacion publica es escasa y no hay benchmarks estandar disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen3-4B-Base |
| Parametros totales | 4B (modelo base) + adaptador LoRA (r=64); numero exacto de parametros del adaptador no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3-4B-Base; no confirmada en la informacion) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite cuantizacion estandar de transformers/PEFT) |
| Idiomas soportados | en (ingles) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Base, un transformer decoder-only denso de 4.000 millones de parametros. El entrenamiento es un SFT con LoRA de rango 64 y alpha 128, dropout 0, sobre los modulos `k_proj, up_proj, o_proj, q_proj, down_proj, v_proj, gate_proj`. Los hiperparametros publicados incluyen 7 epocas, learning rate 1e-5, scheduler coseno con 0,5 ciclos, warmup ratio 0,05, weight decay 0,01, max grad norm 1, `train_on_inputs=false` y 5 evaluaciones intermedias. El batch size se fijo en "max", sin valor numerico concreto.

Los datos de entrenamiento son 19.330 filas en formato chat con la siguiente distribucion por dominio: tecnologia (52%), governance (14%), how-to (10%), personal-finance (5%), corporate-business (5%), code (4%), math (3%), legal (2%), career-workplace (2%), writing-editing-communication (2%) y language (1%). No se especifica el numero de tokens, la procedencia del dataset `india_cyber_scam_qa` ni si hubo etapas de RLHF o DPO posteriores al SFT. La evaluacion publicada se limita a una win rate del 91% frente al modelo base en el dominio "technology" sobre un test set held-out y un test set de dominio mas amplio para medir generalizacion.

## Capacidades

- Generacion de texto y respuesta a preguntas en ingles, con especializacion en el dominio de ciberseguridad y estafas digitales en la India.
- Razonamiento tecnico dentro del dominio de entrenamiento (tecnologia representa el 52% de los datos).
- Soporte de conversaciones en formato chat multi-turno (el dataset de entrenamiento usa formato chat).
- Capacidad residual de codigo (4% de los datos) y matematicas (3%), aunque no es el foco del adaptador.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documenta modo thinking, vision ni audio.
- Multilingue limitado: la model card declara unicamente ingles.

## Casos de uso

- Asistente de concienciacion sobre estafas: el adaptador puede responder consultas de usuarios sobre tecnicas de fraude digital (phishing, fraude telefonico, estafas UPI) en ingles, aprovechando el sesgo tecnologico de los datos de entrenamiento.
- Base para un chatbot de soporte en ciberseguridad orientado al mercado indio: al estar entrenado sobre un dataset especifico de `india_cyber_scam_qa`, es adecuado como punto de partida para un asistente vertical que luego se refine con datos propios.
- Clasificacion y explicacion de incidentes: dado su entrenamiento en formato QA, puede emplearse para generar respuestas explicativas a partir de descripciones de incidentes de seguridad.
- Prototipado rapido de asistentes de dominio: al ser un adaptador de 0,5 GB sobre un base de 4B, permite iterar y desplegar en entornos con recursos limitados sin reentrenar el modelo completo.
- Generacion de material formativo: puede redactar guias y respuestas de concienciacion sobre fraude digital para programas de formacion internos.
- Filtrado y triaje en pipelines de moderacion: puede integrarse como primer nivel de clasificacion de mensajes sospechosos, con validacion humana posterior dado el riesgo de alucinacion.
- Experimentacion academica sobre adaptacion LoRA: la receta de hiperparametros publicada sirve como referencia reproducible para estudiar el efecto del rango y los modulos objetivo en dominios verticales.

## Benchmarks y rendimiento

| Dominio | Win rate frente al modelo base |
|---|---|
| technology | 91% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica metrica publicada es la win rate del 91% en el dominio "technology" frente al base, sin detalle del juez, tamano del test set ni metodologia de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: el base Qwen3-4B-Base en fp16 requiere aproximadamente 8 GB; en cuantizacion de 8 bits, unos 4-5 GB; en 4 bits, unos 2,5-3 GB. El adaptador LoRA anade una sobrecarga minima (0,5 GB en disco).
- GPU recomendadas: A100 40/80 GB o H100 para despliegue en fp16 con throughput alto; L40S o RTX 6000 Ada para inferencia en produccion; RTX 4090 (24 GB) para fp16 sin problema.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 4080, RTX 3090 y, con cuantizacion 4 bits, en GPUs de 8 GB como RTX 3070.
- Opciones de despliegue: transformers + PEFT (con `merge_and_unload` para fusionar el adaptador), vLLM (tras fusionar), TGI (tras fusionar), llama.cpp u Ollama (requiere convertir el modelo fusionado a GGUF).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_india_cyber_scam_qa | 4B (base) + LoRA | no disponible | Adaptador LoRA especializado | other | Hugging Face |
| Qwen/Qwen3-4B-Base | 4B | no disponible en la informacion | Modelo base denso | no disponible en la informacion | Hugging Face |
| Adaptadores LoRA comunitarios sobre Qwen3-4B | 4B (base) + LoRA | heredado del base | Adaptacion vertical | variable | Hugging Face |

No se dispone de datos de rendimiento comparables con alternativas de la misma categoria en la informacion proporcionada. La comparacion con el modelo base es la unica disponible (win rate del 91% en tecnologia).

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: requiere descargar y cargar Qwen3-4B-Base, lo que anade dependencia y coste de almacenamiento.
- La licencia es "other" y no se detallan sus terminos; es imprescindible revisar las condiciones del modelo base y del adaptador antes de un uso comercial.
- El modelo solo declara soporte de ingles, lo que limita su uso en contextos multilingues o en hindi y otras lenguas de la India.
- El dominio de entrenamiento esta fuertemente sesgado hacia tecnologia (52%), lo que puede degradar el rendimiento en otros dominios cubiertos con muy pocos datos (language 1%, legal 2%, math 3%).
- Riesgo de alucinacion elevado en un dominio sensible como la ciberseguridad y el fraude: las respuestas deben validarse y no deben presentarse como asesoramiento legal o financiero definitivo.
- La evaluacion publicada es muy limitada (una sola win rate del 91% en tecnologia, sin detalle metodologico) y no hay benchmarks estandar, por lo que no puede establecerse una comparacion objetiva con alternativas.
- El dataset de entrenamiento `india_cyber_scam_qa` no se describe en detalle (procedencia, calidad, posibles sesgos), lo que impide auditar el comportamiento del adaptador.
- Sin pipeline declarado ni datos de throughput: no hay garantias de rendimiento en produccion.
- El identificador del modelo incluye un toponimo y un dominio sensible; conviene revisar que el contenido generado no perpetue estereotipos ni generalizaciones sobre la India o sus ciudadanos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/always-rishikesh/adaption_india_cyber_scam_qa
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Plataforma Adaption Labs (AutoScientist): https://adaptionlabs.ai
