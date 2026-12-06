# gabadorno/bertimbau-lora-restaurant-intents

## Resumen

El modelo `gabadorno/bertimbau-lora-restaurant-intents` es un clasificador de intenciones en portugues para el dominio de restaurantes, construido mediante adaptadores LoRA (PEFT) sobre el modelo base `neuralmind/bert-base-portuguese-cased` (BERTimbau). Lo desarrolla el usuario de Hugging Face gabadorno y resuelve una tarea acotada de clasificacion de texto: asignar un mensaje de cliente a una de ocho intenciones predefinidas (consulta de carta, pedido, entrega, horario, reserva, reclamacion, cancelacion u otros).

La relevancia del modelo es practica: demuestra un patron de fine-tuning eficiente en parametros (PEFT/LoRA) sobre un encoder BERT de dominio portugues, lo que permite adaptar un modelo base ya entrenado a una tarea vertical de atencion al cliente sin reentrenar todos los pesos. El repositorio es de tamano minimo (0,0 GB segun Hugging Face), lo que sugiere que solo se publican los adaptadores LoRA y no los pesos completos del modelo base.

Se trata de un modelo de clasificacion (no generativo), con licencia MIT, orientado exclusivamente al idioma portugues y con un volumen de descargas bajo (74 descargas, 1 like en el momento de la consulta), lo que indica un uso experimental o educativo mas que un despliegue a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base) con adaptadores LoRA (PEFT) |
| Parametros totales | no disponible (el repo publica solo adaptadores LoRA sobre `neuralmind/bert-base-portuguese-cased`) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (el modelo base BERTimbau usa 512 tokens, pero no se confirma en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | portugues (pt) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptadores LoRA en formato PEFT) |

## Arquitectura y entrenamiento

El modelo se basa en BERTimbau (`neuralmind/bert-base-portuguese-cased`), un encoder transformer de tipo BERT entrenado en portugues, al que se le anaden adaptadores LoRA mediante la libreria PEFT. LoRA congela los pesos del modelo base e inserta matrices de baja dimension en determinadas capas, de modo que solo se entrenan esos parametros adicionales. El resultado es un checkpoint ligero que se carga junto al modelo base.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el regimen de entrenamiento (epocas, learning rate, rango de LoRA, capas objetivo) ni si se aplicaron tecnicas de ajuste adicionales como RLHF o DPO. La model card solo indica que el modelo fue entrenado para identificar intenciones de mensajes de clientes en portugues y enumera las ocho clases soportadas. Tampoco se documenta ninguna innovacion tecnica mas alla del uso de LoRA sobre un encoder BERT.

## Capacidades

- Clasificacion de texto en portugues: asigna un mensaje de cliente a una de ocho intenciones (CONSULTAR_CARDAPIO, FAZER_PEDIDO, ENTREGA, HORARIO, RESERVA, RECLAMACAO, CANCELAMENTO, OUTROS).
- Clasificacion de intenciones de dominio especifico: disenado para el sector de restauracion (pedidos, reservas, entregas, reclamaciones).
- Procesamiento de mensajes cortos de atencion al cliente en portugues.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No es un modelo generativo: no produce texto, solo etiquetas de clasificacion.
- No dispone de capacidades de vision ni audio.
- Capacidad multilingue limitada al portugues (idioma declarado: pt).

## Casos de uso

- Enrutamiento de mensajes en atencion al cliente: clasificar cada mensaje entrante de un cliente de restaurante en una de las ocho intenciones para dirigirlo al flujo o departamento adecuado (pedidos, reservas, reclamaciones).
- Automatizacion de chatbots de pedidos: detectar cuando un mensaje corresponde a FAZER_PEDIDO o CANCELAMENTO para activar el flujo transaccional correspondiente.
- Triaje de reclamaciones: identificar mensajes de tipo RECLAMACAO para priorizarlos o escalarlos a un agente humano.
- Gestion de reservas: detectar intenciones de RESERVA y HORARIO para responder automaticamente con disponibilidad o formularios de reserva.
- Analisis de bandeja de entrada: etiquetar grandes volumenes de mensajes historicos de clientes para analitica y segmentacion por tipo de consulta.
- Filtrado de consultas fuera de alcance: usar la clase OUTROS para descartar o derivar mensajes que no encajan en los flujos automatizados del restaurante.
- Prototipado rapido con PEFT: servir como ejemplo reproducible de fine-tuning con LoRA sobre BERTimbau para equipos que quieran adaptar un encoder portugues a su propio dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un BERT base (aproximadamente 110 millones de parametros en el modelo base) con adaptadores LoRA, la huella es reducida y cabe holgadamente en GPUs de consumo, aunque no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponible. Por el tamano del modelo base, cualquier GPU con al menos unos pocos GB de VRAM deberia ser suficiente, pero no se aporta dato oficial.
- Cabe en GPU de consumo: previsiblemente si (modelo base BERT base), sin confirmacion oficial.
- Opciones de despliegue: la libreria declarada es `peft`, por lo que el despliegue requiere cargar el modelo base `neuralmind/bert-base-portuguese-cased` junto con los adaptadores LoRA. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gabadorno/bertimbau-lora-restaurant-intents | no disponible (adaptadores LoRA sobre BERT base) | no disponible | Clasificacion de intenciones (pt) | MIT | Hugging Face |
| neuralmind/bert-base-portuguese-cased | no disponible en la informacion | no disponible | Modelo base encoder (pt) | no disponible en la informacion | Hugging Face |
| Alternativas de clasificacion de intenciones en portugues | no disponible | no disponible | Clasificacion de texto | no disponible | no disponible |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con modelos alternativos de la misma categoria. Los datos del modelo base y de posibles competidores no estan incluidos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de dominio muy acotado: solo cubre ocho intenciones del sector de restauracion; mensajes fuera de ese esquema caeran en OUTROS o se clasificaran de forma incorrecta.
- Idioma unico: solo portugues; no se garantiza comportamiento en otros idiomas.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si de clasificacion erronea (falsos positivos y negativos) en mensajes ambiguos, ironicos o con ruido.
- Sesgos desconocidos: no se documenta la composicion del dataset de entrenamiento ni posibles sesgos en los datos.
- Licencia MIT: permite uso comercial, pero el modelo base BERTimbau puede tener sus propias condiciones que deben verificarse por separado.
- Solo se publican adaptadores LoRA: es necesario descargar y cargar el modelo base para poder usar el modelo, lo que anade una dependencia externa.
- Sin datos de evaluacion: no hay metricas publicadas (precision, recall, F1) que permitan estimar el rendimiento en produccion.
- Volumen de uso bajo (74 descargas, 1 like): no hay evidencia de validacion por parte de la comunidad.
- No apto para generacion de texto, agentes ni tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gabadorno/bertimbau-lora-restaurant-intents
- Modelo base BERTimbau: https://huggingface.co/neuralmind/bert-base-portuguese-cased
- Video explicativo sobre LoRA citado en la model card: https://www.youtube.com/watch?v=UU1B_RoLBkM
