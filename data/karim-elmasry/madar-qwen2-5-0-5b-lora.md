# karim-elmasry/madar-qwen2.5-0.5b-lora

## Resumen

Madar Dispatch LoRA es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario karim-elmasry sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. Su proposito es muy concreto: convertir mensajes de clientes en arabe egipcio en un JSON de enrutamiento con tres campos (queue, priority y sla) para la empresa ficticia "Madar". No se trata de un modelo generalista, sino de un ajuste fino orientado a una tarea de clasificacion y estructuracion de salida.

El adaptador se entrena con PEFT sobre el modelo base congelado, que mantiene su arquitectura transformer decoder-only de aproximadamente 0,5 mil millones de parametros. El interes practico reside en que demuestra como un modelo pequeno, con un adaptador de rango 16, puede pasar de una precision de enrutamiento del 24,1% a un 100% en el conjunto de test, eliminando ademas las salidas JSON invalidas. Es un ejemplo de destilacion de reglas de negocio en un modelo compacto desplegable en hardware modesto.

La relevancia actual es doble: por un lado, ilustra el patron de adaptadores LoRA especializados para tareas de back-office con idiomas de bajos recursos como el arabe egipcio; por otro, muestra un caso de evaluacion honesta con conjuntos de test y challenge separados, algo poco habitual en adaptadores de bajo perfil. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no declara licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-0.5B-Instruct) con adaptador LoRA |
| Parametros totales | No disponible (modelo base de 0,5B; el adaptador LoRA anade un numero reducido de parametros entrenables, no cuantificado en la informacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | No disponible; el adaptador se distribuye en safetensors y se entrena en fp32 |
| Idiomas soportados | Arabe (ar), con foco en arabe egipcio |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only con atencion causal estandar. La configuracion LoRA es r=16, alpha=32, dropout=0,05, con modulos objetivo q/k/v/o/gate/up/down, es decir, cubre tanto las proyecciones de atencion como las del bloque MLP. Se entrenan 2 epocas con batch de 2, acumulacion de gradiente de 2 y tasa de aprendizaje de 0,0002 en precision fp32. El entrenamiento se realizo en una GPU T4 gratuita de Google Colab con transformers y peft, no con Unsloth.

El dataset es sintetico y se construyo a partir de reglas de una leccion: 176 filas de entrenamiento, 40 de validacion, 108 de test reservado y 32 de challenge, sin solapamiento entre entrenamiento y test. La tarea es generar un JSON con los campos queue, priority y sla a partir del mensaje del cliente. No se documenta el uso de RLHF ni DPO; el ajuste es supervisado sobre pares entrada-salida. La innovacion principal no es arquitectonica, sino metodologica: la separacion de un conjunto challenge para medir generalizacion fuera de la distribucion de entrenamiento.

## Capacidades

- Generacion de JSON estructurado de enrutamiento con los campos queue, priority y sla.
- Comprension de mensajes de clientes en arabe egipcio coloquial.
- Clasificacion de colas de atencion y asignacion de prioridad segun reglas de negocio.
- Asignacion de niveles de SLA derivados de la prioridad y la cola.
- Salida determinista y parseable: el adaptador elimina las salidas JSON invalidas en los conjuntos evaluados.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo thinking.
- Capacidad multilingue limitada al arabe; no hay evidencia de rendimiento en otros idiomas.
- Razonamiento multi-paso no documentado; la tarea es de un solo paso (mensaje a JSON).

## Casos de uso

- Enrutamiento de tickets de soporte: el adaptador recibe el texto libre del cliente en arabe egipcio y devuelve la cola correcta, la prioridad y el SLA, lo que permite automatizar la triage en un sistema de ticketing sin intervencion humana.
- Clasificacion de correos de atencion al cliente: integrado como paso previo a un CRM, transforma cada mensaje en un registro JSON que se inserta directamente en la base de datos, gracias a la tasa de JSON valido del 100% en test.
- Filtrado y priorizacion en bandejas de entrada: al asignar prioridad y SLA, el sistema puede ordenar la cola de trabajo y escalar los casos criticos antes, reduciendo el tiempo de primera respuesta.
- Prototipado rapido de reglas de negocio: el adaptador sirve como banco de pruebas para validar reglas de enrutamiento antes de invertir en un modelo mayor o en un sistema basado en reglas.
- Despliegue en hardware modesto: al ser un adaptador sobre un modelo de 0,5B, puede ejecutarse en CPU o en GPU consumer, lo que lo hace adecuado para entornos con presupuesto limitado o para inferencia en el borde.
- Generacion de datos etiquetados: las salidas del adaptador pueden usarse para etiquetar grandes volumenes de mensajes historicos en arabe egipcio y construir datasets de entrenamiento para modelos mayores.
- Demostracion educativa de LoRA: sirve como ejemplo reproducible de ajuste fino con PEFT en Colab para ensenar el flujo completo de datos, entrenamiento y evaluacion.

## Benchmarks y rendimiento

Resultados publicados por el autor comparando el modelo base con el adaptador activado sobre los mismos prompts:

| Conjunto | Modelo | Precision de cola | JSON exacto | JSON invalido |
|---|---|---|---|---|
| test (108) | base | 24,1% | 6,5% | 15 |
| test (108) | + LoRA | 100,0% | 100,0% | 0 |
| challenge (32) | base | 6,2% | 3,1% | 10 |
| challenge (32) | + LoRA | 75,0% | 75,0% | 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo base de 0,5B, la inferencia en fp16 requiere aproximadamente 1-2 GB de VRAM, incluyendo el adaptador; en cuantizacion de 4 bits podria caber en menos de 1 GB, aunque no se documentan cuantizaciones del adaptador.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM, como GTX 1650, RTX 3050 o superiores; el entrenamiento se realizo en una T4 de 16 GB.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers con peft (documentado por el autor), y potencialmente vLLM o TGI si se fusiona el adaptador con el modelo base; llama.cpp y Ollama requeririan conversion del adaptador a GGUF, no documentada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Madar Dispatch LoRA | ~0,5B (base) + adaptador | No disponible | LoRA especializado en enrutamiento en arabe egipcio | No disponible | Hugging Face |
| Qwen2.5-0.5B-Instruct | ~0,5B | No disponible en la informacion | Modelo generalista multilingue | No disponible en la informacion | Hugging Face |
| Adaptadores LoRA para clasificacion de tickets | Variable | Variable | Ajuste supervisado por tarea | Variable | Segun autor |

No se dispone de datos de benchmarks comparables con otros adaptadores de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta entrenado exclusivamente para la tarea de enrutamiento de la empresa ficticia Madar; fuera de ese dominio su comportamiento no esta garantizado.
- El dataset es sintetico y pequeno (176 filas de entrenamiento), por lo que puede no cubrir la variabilidad real del lenguaje de los clientes.
- La caida de precision en el conjunto challenge (del 100% al 75%) indica sensibilidad a entradas fuera de la distribucion de entrenamiento.
- El idioma soportado es unicamente el arabe, con foco en egipcio; no hay evidencia de robustez en otros dialectos arabes ni en arabe estandar.
- No se declara licencia, lo que impide determinar si el uso comercial esta permitido; es un caveat importante para produccion.
- El modelo base puede heredar sesgos de Qwen2.5-0.5B-Instruct; no se documenta ninguna mitigacion.
- Riesgo de alucinacion en campos JSON fuera de las reglas aprendidas, especialmente si el mensaje del cliente es ambiguo o contiene instrucciones adversariales.
- No se documentan medidas de seguridad, filtrado de contenido ni evaluacion de robustez frente a prompt injection.
- El repositorio no tiene descargas ni likes, y el autor no declara mantenimiento ni soporte; conviene tratarlo como experimento reproducible mas que como componente de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karim-elmasry/madar-qwen2.5-0.5b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/karim-elmasry/madar-dispatch-ar
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria Transformers: https://github.com/huggingface/transformers
