# ggbondxxjj/smollm2-ticket-lora-4d6f5f11

## Resumen

smollm2-ticket-lora-4d6f5f11 es un adaptador LoRA de tipo PEFT publicado por el usuario ggbondxxjj sobre el modelo base HuggingFaceTB/SmolLM2-135M-Instruct. Su unica funcion es clasificar una consulta de soporte tecnico escrita en ingles en una de tres etiquetas fijas: LOGIN (acceso a cuenta), BILL (facturacion) o SHIP (envio y entrega). No es un modelo de proposito general, sino un ajuste fino muy acotado para una tarea de enrutamiento de tickets de una sola intencion.

El adaptador se entrena unicamente sobre los modulos de atencion q_proj y v_proj con rango r=8 y alpha=16, lo que da un incremento de parametros muy pequeno respecto a los 135 millones del modelo base. El conjunto de datos es sintetico y escrito a mano: 24 ejemplos de entrenamiento y 12 de validacion, con 4 epocas, batch de 4, learning rate de 0.001 y semilla 42. El autor reporta que la tasa de coincidencia exacta en el conjunto de validacion pasa de 0.0% a 50.0% con el mismo prompt y generacion codiciosa.

Su relevancia es limitada y experimental: sirve como ejemplo reproducible de como aplicar LoRA a un modelo pequeno para una tarea de clasificacion con formato de chat, y como caso de estudio de las limitaciones de entrenar con muy pocos datos. El autor advierte explicitamente de que los resultados no deben extrapolarse a escenarios reales de atencion al cliente, multilingues o con multiples intenciones por ticket.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only SmolLM2-135M-Instruct |
| Parametros totales | no disponible (adaptador LoRA de bajo rango; el base tiene 135 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base SmolLM2-135M-Instruct) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el base admite las cuantizaciones habituales de transformers) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre SmolLM2-135M-Instruct, un transformer decoder-only de 135 millones de parametros afinado para instrucciones. La intervencion LoRA se limita a las proyecciones q_proj y v_proj de la atencion, con r=8, alpha=16 y dropout de 0.05. No se modifican las capas MLP ni las proyecciones de salida, de modo que la capacidad de adaptacion es muy reducida y esta concentrada en el enrutamiento de la atencion hacia las etiquetas de salida.

El entrenamiento usa 24 tickets sinteticos escritos a mano (ejemplos en examples.json) y reserva 12 para validacion, con 4 epocas, batch de 4, learning rate de 0.001 y semilla 42. No se documenta el numero total de tokens vistos, la composicion exacta del dataset ni el uso de RLHF o DPO; el autor solo describe el ajuste supervisado sobre pares de ticket y etiqueta. El prompt de sistema define la tarea y las tres etiquetas permitidas, y la evaluacion se hace con generacion codiciosa y max_new_tokens=8.

## Capacidades

- Clasificacion de tickets de soporte en ingles en tres categorias cerradas: LOGIN, BILL y SHIP.
- Generacion de una unica etiqueta como respuesta, pensada para integrarse en un pipeline de enrutamiento.
- Formato de chat: usa la plantilla de chat del modelo base con un mensaje de sistema que define la tarea.
- No soporta tool calling ni function calling de forma nativa.
- No esta disenado para agentes ni razonamiento multi-paso.
- Multilingue: no; solo ingles segun la model card.
- No dispone de modo thinking, vision ni audio.
- No se documentan capacidades de codigo, matematicas o generacion de texto libre mas alla de la etiqueta.

## Casos de uso

- Enrutamiento de tickets de acceso a cuenta: el adaptador recibe una consulta como "I cannot log in" y devuelve LOGIN, lo que permite dirigirla automaticamente a la cola de identidad sin intervencion humana.
- Triaje de facturacion: consultas del tipo "Why was I charged twice?" se clasifican como BILL y se enrutan al equipo de cobros, reduciendo el tiempo medio de primera respuesta.
- Clasificacion de incidencias de envio: preguntas como "Where is my parcel?" se etiquetan como SHIP y se derivan a logistica.
- Prototipado rapido de pipelines de clasificacion: al ser un adaptador de 0.0 GB y licencia apache-2.0, sirve para validar la integracion de un clasificador basado en LLM en un sistema de tickets antes de invertir en un modelo mayor.
- Ejemplo docente de LoRA: util para demostrar como ajustar un modelo de 135 M con PEFT, con hiperparametros y semilla documentados y reproducibles.
- Filtro de primera pasada en un sistema mayor: puede actuar como clasificador barato que descarta o preetiqueta tickets de una sola intencion antes de pasarlos a un modelo de mayor capacidad.
- Pruebas de regresion de infraestructura: sirve para verificar que un despliegue con transformers y peft carga correctamente un adaptador y respeta la plantilla de chat.

## Benchmarks y rendimiento

| Metrica | Antes (base) | Despues (adaptador) |
|---|---|---|
| Coincidencia exacta en validacion (12 ejemplos, generacion codiciosa) | 0.0% | 50.0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo base de 135 M en fp32 ocupa aproximadamente 0.5 GB y en fp16 alrededor de 0.27 GB, a lo que se suma el adaptador LoRA, de tamano despreciable.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1-2 GB de VRAM, e incluso en CPU para cargas bajas.
- Opciones de despliegue: transformers con peft (el autor fija transformers==4.55.4 y peft==0.17.1), y potencialmente vLLM o TGI tras fusionar el adaptador con el base; llama.cpp y Ollama requeririan convertir el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smollm2-ticket-lora-4d6f5f11 | 135 M (base) + LoRA | no disponible | Clasificacion de tickets en 3 etiquetas | apache-2.0 | Hugging Face |
| HuggingFaceTB/SmolLM2-135M-Instruct | 135 M | no disponible | Generacion de texto e instrucciones | apache-2.0 | Hugging Face |
| Clasificador clasico (p. ej. regresion logistica sobre TF-IDF) | no aplica | no aplica | Clasificacion de texto | depende | Amplia |

No se dispone de datos de rendimiento comparables entre estas alternativas en la informacion proporcionada. Frente a un clasificador clasico, el adaptador aporta la flexibilidad del formato conversacional pero con un conjunto de entrenamiento de solo 24 ejemplos, lo que hace esperable un rendimiento inferior en produccion.

## Limitaciones y advertencias

- Entrenado con solo 24 ejemplos sinteticos; el 50.0% de coincidencia exacta en validacion indica un rendimiento insuficiente para produccion.
- El autor advierte de que los resultados no se pueden extrapolar a atencion al cliente real, escenarios multilingues ni tickets con multiples intenciones.
- Solo admite ingles; no hay soporte documentado para otros idiomas.
- La salida esta restringida a tres etiquetas; cualquier ticket fuera de LOGIN, BILL o SHIP queda mal cubierto.
- Riesgo de alucinacion y de generar texto fuera de las etiquetas permitidas, ya que no hay una restriccion gramatical documentada.
- No se documentan sesgos especificos, pero al usar datos sinteticos el modelo puede reflejar los sesgos de quien los escribio.
- La licencia apache-2.0 permite uso comercial, pero la calidad del adaptador hace desaconsejable su uso en produccion sin un reentrenamiento con datos reales y una evaluacion exhaustiva.
- Depende de una revision concreta del modelo base (12fd25f77366fa6b3b4b768ec3050bf629380bac); usar otra revision puede alterar el comportamiento.
- El repositorio tiene 0 descargas y 0 likes, sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ggbondxxjj/smollm2-ticket-lora-4d6f5f11
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria transformers: https://github.com/huggingface/transformers
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
