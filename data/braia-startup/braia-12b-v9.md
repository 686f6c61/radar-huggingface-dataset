# BRaia-Startup/BRaia-12B-v9

## Resumen
BRaia-12B-v9 es un ajuste fino (fine-tune) del modelo base google/gemma-4-12b-it, desarrollado por BRaia-Startup, orientado a atencion al cliente automatizada para pequenas y medianas empresas brasilenas. El modelo esta especializado en conversaciones de atencion por WhatsApp, Instagram y web, con soporte nativo de llamada a funciones (function calling) en formato OpenAI y compatibilidad con MCP (Model Context Protocol) a traves de clientes externos.

La propuesta de valor es un asistente virtual que consulta catalogo, agenda y pedidos mediante herramientas de la empresa, y que evita inventar precios, plazos, stock u horarios. El entrenamiento cubre 29 sectores comerciales y de servicios (moda, pet shop, pizzeria, clinica, taller, inmobiliaria, hotel, etc.). Se distribuye en multiples formatos (GGUF, MLX, LoRA) bajo licencia Apache 2.0, lo que facilita su despliegue en local o en infraestructura propia.

Con 12.000 millones de parametros, esta version es la mayor de la familia BRaia y sigue mejor prompts largos y reglas de negocio que la version 4B, a cambio de mayores requisitos de memoria y menor velocidad de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de google/gemma-4-12b-it) |
| Parametros totales | 12.000 millones (12B, segun denominacion del autor) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K_M, Q4_K_M, Q6_K, Q8_0, BF16; MLX: 4, 6 y 8 bits; LoRA (PEFT) |
| Idiomas soportados | portugues (pt, pt-br) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, MLX, LoRA (PEFT) |

## Arquitectura y entrenamiento
El modelo parte de google/gemma-4-12b-it y se ajusta mediante tecnicas de fine-tuning con LoRA y QLoRA (etiquetas del repositorio: `unsloth`, `lora`, `qlora`). La version v9 fue entrenada desde cero respecto a la v8, con un conjunto de datos revisado conversacion por conversacion y descarte de ejemplos defectuosos. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset, aunque se indica que cubre 29 sectores de comercio y servicios en portugues de Brasil.

El modelo utiliza el template nativo de Gemma 4 para llamada a funciones, con soporte de los campos `tools` y `tool_calls` en formato OpenAI. Las acciones como enviar fotos, avisar al equipo o agendar deben implementarse como herramientas externas, no como marcadores en el texto. El modelo solo afirma haber realizado una accion despues de que la herramienta responda con exito.

## Capacidades
- Generacion de texto conversacional en portugues de Brasil, con estilo de atencion por WhatsApp (respuestas cortas, educadas, sin frases hechas).
- Llamada a funciones (function calling) en formato OpenAI mediante el template nativo de Gemma 4.
- Compatibilidad con MCP a traves de clientes externos (n8n, LM Studio, SDK MCP), que traducen las herramientas del servidor MCP a `tools` estandar.
- Razonamiento multi-paso orientado a atencion al cliente: consulta de catalogo, agenda, pedidos y estado de solicitudes.
- Gestion de conversaciones multi-turno con contexto largo.
- Capacidad de derivar a un agente humano cuando falta informacion en la fuente de datos.
- Comportamiento fiel a la fuente: no inventa precios, plazos, stock ni horarios (0% de valores inventados en los tests del autor).
- No se indica soporte de vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso
- Atencion al cliente por WhatsApp: el modelo gestiona conversaciones multi-turno con estilo de atendiente brasileno, consultando catalogo y agenda mediante herramientas, y derivando a la equipe cuando falta informacion en la fuente.
- Comercio electronico y ventas por Instagram: integrado en el flujo de mensajes directos, el modelo responde consultas de producto, disponibilidad y plazos usando las herramientas de la tienda, sin inventar datos.
- Reservas y agenda en clinicas, hoteles y talleres: el modelo consulta la disponibilidad mediante function calling y confirma la cita solo tras la respuesta exitosa de la herramienta.
- Automatizacion de posventa y reclamaciones: con el prompt adecuado, el modelo puede derivar reclamaciones al equipo humano; el autor advierte de que en v9 la seleccion de herramienta en reclamacion y posventa ha bajado respecto a v8.1, por lo que conviene reforzar esta regla en el prompt.
- Integracion en pipelines de agentes via n8n o LiteLLM: el modelo funciona detras de gateways compatibles con OpenRouter y en el nodo AI Agent de n8n, lo que permite orquestar flujos de atencion con multiples herramientas.
- Despliegue en local para PYMES sin infraestructura cloud: gracias a las cuantizaciones GGUF (Q4_K_M en 7,4 GB) y MLX para Mac, una empresa puede ejecutar el asistente en un PC con GPU de 12 GB o en un Apple Silicon sin depender de servicios externos.
- Prototipado rapido de asistentes sectoriales: el modelo puede reutilizarse con el prompt y las herramientas de cada empresa sin reentrenar, cubriendo los 29 sectores incluidos en el entrenamiento.

## Benchmarks y rendimiento
Todos los resultados son del autor, medidos en GGUF Q4_K_M con llama.cpp, mismo template embutido y mismo dia. Solo se evaluo Q4_K_M; las demas cuantizaciones y MLX no se midieron.

| Test | v8.1 | v9 |
|---|---:|---:|
| Acierto general en 120 casos con fuente de datos | 83,3% | 91,7% |
| Deriva al equipo cuando piden precio sin fuente (tienda de moda real) | 70,6% | 94,1% |
| Saludo correcto segun reloj (test de un mensaje) | 90% (136/150) | 93% (147/158) |
| Conversaciones multi-mensaje con saludo incorrecto segun reloj | 22/30 | 7/30 |
| Sondaje general (18 preguntas x 3 rondas) | 51/54 | 53/54 |
| Sondaje de comportamientos nuevos v9 (15 casos x 3) | 44/45 | 42/45 |
| Accion correcta (herramienta x texto), 627 pasos | 86,9% | 86,1% |
| Herramienta correcta, 627 pasos | 88,2% | 81,0% |
| Valor inventado | 0% | 0% |

El autor senala que la diferencia entre 86,9% y 86,1% esta dentro del ruido del test, y que la caida en herramienta correcta (88,2% a 81,0%) se concentra en reclamacion (90% a 76%) y posventa. El caso "el gerente vio mi mensaje?" fallo en las 3 tentativas.

## Requisitos de hardware
- VRAM estimada para inferencia (segun tamanos indicados por el autor): Q4_K_M 7,4 GB (recomendado, GPU de 12 GB o mas), Q6_K 9,8 GB (GPU de 16 GB), Q8_0 12,7 GB (GPU de 16 GB o mas), BF16 23,8 GB (precision total).
- GPU recomendadas: no se especifican modelos concretos; el autor indica "placa de 12 GB o mas" para Q4_K_M y "16 GB" para Q6_K y Q8_0. No se mencionan A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas de VRAM para Q4_K_M; en Apple Silicon mediante MLX 4, 6 y 8 bits.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama, vLLM, LiteLLM, n8n (nodo AI Agent), clientes MCP, mlx-vlm para Mac. El template de chat ya esta embutido en cada GGUF, por lo que no se necesita `--chat-template-file`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| BRaia-12B-v9 | 12B | no disponible | Apache 2.0 | Hugging Face (GGUF, MLX, LoRA) | Fine-tune de gemma-4-12b-it, especializado en atencion pt-br con function calling y MCP |
| BRaia-4B-v9 | 4B | no disponible | Apache 2.0 | Hugging Face | Version menor de la misma familia; mas rapida y ligera, sigue peor prompts largos |
| google/gemma-4-12b-it | 12B | no disponible | no disponible | Hugging Face | Modelo base; no especializado en atencion pt-br ni con entrenamiento de tool use |

No se dispone de datos de benchmarks comparativos con modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no se detallan en la informacion disponible; al estar entrenado solo en portugues de Brasil y sobre 29 sectores concretos, puede presentar sesgos hacia esos dominios.
- Riesgo de alucinacion: el autor reporta 0% de valores inventados en sus tests, pero advierte de que los tests son propios y no sustituyen la evaluacion con datos reales del usuario.
- Limitaciones de contexto e idioma: solo se declara portugues (pt, pt-br); la longitud de contexto no esta disponible. El modelo no "habla MCP" por si solo: necesita un cliente que conecte con el servidor MCP.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base google/gemma-4-12b-it tiene su propia licencia (no disponible en la informacion proporcionada); conviene verificar la compatibilidad antes de produccion.
- Caveats para produccion: la seleccion de herramienta correcta cayo de 88,2% a 81,0% en v9, especialmente en reclamacion y posventa; en algunos casos el modelo pregunta el detalle que falta antes de derivar al equipo, mientras que la conversacion de referencia derivaba directamente. Quien necesite que las reclamaciones se deriven siempre debe reforzarlo en el prompt. Solo se evaluo Q4_K_M; las demas cuantizaciones y MLX no se midieron. El caso "el gerente vio mi mensaje?" fallo en las 3 tentativas. El autor recomienda probar con el prompt y las herramientas propios antes de poner en produccion.
- El recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/BRaia-Startup/BRaia-12B-v9
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/BRaia-Startup/BRaia-demo
- Sitio del desarrollador: https://braia.ia.br
- Modelo base: google/gemma-4-12b-it (referenciado en la model card; no se proporciona URL directa)
- Modelo hermano BRaia 4B: https://huggingface.co/BRaia-Startup/BRaia-4B-v9
