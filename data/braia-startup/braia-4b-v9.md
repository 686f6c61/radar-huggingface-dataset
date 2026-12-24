# BRaia-Startup/BRaia-4B-v9

## Resumen
BRaia-4B-v9 es un modelo de imagen-a-texto conversacional publicado por BRaia-Startup el 14 de diciembre de 2026 y actualizado el 21 de diciembre de 2026. Es un ajuste fino de google/gemma-4-E4B-it orientado a atencion al cliente en portugues de Brasil, con enfasis en uso de herramientas (function calling y MCP) y en no inventar precios, plazos, stock ni horarios. El modelo declara 8.000 millones de parametros totales y 4.000 millones efectivos, y la model card cita hasta 29 sectores de comercio y servicios en el conjunto de entrenamiento.

La relevancia del modelo esta en su distribucion: la ficha del repositorio y la model card ofrecen GGUF de 2 a 16 bits, MLX de 4, 6 y 8 bits y LoRA, y la model card indica que la cuantizacion Q4_K_M ocupa 5,3 GB y puede ejecutarse en GPU de 8 GB, CPU o Mac con Apple Silicon (MLX). El repositorio ocupa 66,5 GB, incluye llama.cpp, Ollama, n8n y agentes entre sus etiquetas, y registra 8.536 descargas y 2 likes en Hugging Face.

La licencia declarada es Apache 2.0. El modelo no es solo un generador de texto: la ficha indica image-text-to-text y la model card menciona vision incluida en las variantes MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer derivado de google/gemma-4-E4B-it; ajuste fino (LoRA/PEFT) |
| Parametros totales | 8.000 millones (segun la model card) |
| Parametros activos | 4.000 millones efectivos (el autor usa la etiqueta 4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q2_K, Q3_K_M, Q4_K_M, Q6_K, Q8_0 y BF16; MLX 4, 6 y 8 bits; LoRA (PEFT) |
| Idiomas soportados | portugues (etiqueta pt y pt-br); no se declaran otros |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF y MLX |

## Arquitectura y entrenamiento
El modelo parte de google/gemma-4-E4B-it y se presenta como un ajuste fino con LoRA y QLoRA realizado con Unsloth. La model card describe una cifra de 8.000 millones de parametros totales y 4.000 millones efectivos, aunque el recuento de parametros de la ficha de Hugging Face aparece sin verificar; no se dispone de una descripcion formal de la arquitectura interna ni de la configuracion de atencion o capas.

Segun la model card, la v9 se entreno "desde cero" y no como continuacion de la v8.1: se reviso conversacion por conversacion la base de la v8, se eliminaron aproximadamente el 12 % de las conversaciones defectuosas y se anadieron diez comportamientos nuevos. El conjunto declara cubrir 29 sectores de comercio y servicios y las tareas de uso de herramientas, llamadas a funciones y MCP. No se indican el numero total de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO.

La model card menciona capacidades o comportamientos especificos: responder con la fuente de datos, ignorar instrucciones incrustadas en resultados de herramientas, ajustar el saludo a la hora real, no prometer acciones sin herramienta disponible, evitar abrir tiendas en dias cerrados y usar genero neutro. No se documenta el metodo de evaluacion ni el detalle tecnico de estas rutinas.

## Capacidades
- Generacion de texto y conversacion multiturno en portugues de Brasil.
- Procesamiento de imagen y texto: la etiqueta del pipeline es image-text-to-text y la model card indica vision incluida en las variantes MLX.
- Llamada a herramientas y funciones, con etiquetas y descripcion de function calling, MCP y uso de herramientas de empresa.
- Integracion en agentes y flujos automatizados, con referencias explicitas a n8n, WhatsApp, Instagram y web.
- Atencion al cliente: consulta de catalogo, agenda y pedidos mediante herramientas y respuesta basada en los datos devueltos.
- Comportamiento de escalado a un humano cuando falta informacion, en particular precios no disponibles.
- Reglas conversacionales: saludo ajustado a la hora, respeto a dias cerrados, genero neutro y negativa a inventar plazos, horarios o productos no mencionados.
- Tolerancia a instrucciones maliciosas embebidas en resultados de herramientas, segun la model card.
- Razonamiento multi-paso orientado a agentes: no se detalla una capacidad general de razonamiento simbolico o matematico.

## Casos de uso
- Atencion al cliente en WhatsApp: el modelo se conecta a las herramientas de catalogo, agenda y pedidos y responde sin inventar precios, plazos o stock. La model card reporta 91,7 % de fuente de datos correcta y 88,2 % de herramienta correcta en Q4_K_M.
- Bot de Instagram y web para pequenas y medianas empresas: se usa como asistente conversacional con prompt propio y herramientas propias, sin reentrenar, con un ajuste orientado a 29 sectores de comercio y servicios.
- Automatizacion con n8n: la model card y el repositorio incluyen ejemplos de integracion, y el modelo esta etiquetado para agentes y flujos n8n, lo que permite encadenar la conversacion con acciones reales de la tienda.
- Escalado de conversaciones a un humano: cuando falta un precio o una accion requiere confirmacion, el modelo puede pasar el caso al equipo con un 76,5 % de exito en la prueba propia Q4_K_M.
- Chatbot local en un PC con GPU de 8 GB o CPU: la cuantizacion Q4_K_M ocupa 5,3 GB y se distribuye en Ollama y llama.cpp, lo que facilita un despliegue sin servidor dedicado.
- Asistente en un Mac con Apple Silicon: las variantes MLX de 4, 6 y 8 bits incluyen vision y permiten ejecutar el modelo localmente en Mac.
- Prototipado de agentes con vision: el modelo acepta imagen y texto, por lo que puede emplearse en escenarios de atencion al cliente que requieran interpretar una captura, fotografia o etiqueta del producto.
- Integracion en servidores compatibles con endpoints: la ficha indica endpoints_compatible, lo que permite desplegarlo detras de APIs compatibles con el formato de chat.

## Benchmarks y rendimiento
La model card publica resultados propios, no benchmarks academicos. Las cifras corresponden a la cuantizacion Q4_K_M salvo indicacion contraria.

| Prueba | BRaia-4B-v9 (Q4_K_M) | BRaia-4B-v9 (rango segun cuantizacion) | Referencia declarada |
|---|---|---|---|
| Fuente de datos correcta | 91,7 % | 86,7 % a 91,7 % | v8.1: 85,0 % |
| Accion correcta | 87,6 % | no disponible | no disponible |
| Herramienta correcta | 88,2 % | 83,6 % a 88,2 % | v8.1: 84,1 % |
| Escalado a equipo sin precio | 76,5 % | 70,6 % a 82,4 % | v8.1: 58,8 % |
| Saludo segun reloj en conversacion larga | 30/30 | no disponible | 0/30 copiando el saludo incorrecto |
| Valor inventado | 0 | no disponible | no disponible |

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks en la informacion disponible.

## Requisitos de hardware
- La model card indica que la cuantizacion Q4_K_M ocupa 5,3 GB y es apta para una GPU de 8 GB, CPU o Mac con Apple Silicon. La VRAM adicional necesaria para el contexto y la vision no esta cuantificada.
- El repositorio pesa 66,5 GB en total, porque incluye varias cuantizaciones GGUF, MLX y LoRA; no es necesario descargarlo completo para ejecutar una sola variante.
- GPU recomendadas: no disponible de forma especifica. La model card solo cita placas de 8 GB como minimo practico para Q4_K_M.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama, MLX, PEFT/LoRA y llama-cpp. La ficha indica endpoints_compatible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Uso principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BRaia-4B-v9 | 8.000 millones totales; 4.000 millones efectivos segun la model card | no disponible | atencion al cliente en portugues de Brasil con herramientas y vision | Apache 2.0 | Hugging Face, GGUF, MLX y Ollama |
| google/gemma-4-E4B-it | no disponible | no disponible | modelo base multimodal y conversacional | no disponible en esta ficha | Hugging Face |
| BRaia 12B de la misma familia | no disponible | no disponible | atencion al cliente en portugues con herramientas | no disponible en esta ficha | Hugging Face |
| BRaia 4B v8.1 | no disponible | no disponible | version anterior de atencion al cliente | no disponible en esta ficha | documentada en la comparacion de la model card |

No se dispone de esta misma ficha de comparativa para otros modelos de atencion al cliente en portugues; los datos de Gemma base y de las otras versiones BRaia no aparecen completos en la informacion disponible.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: la model card reporta valor inventado 0 en su propia prueba Q4_K_M, pero no hay evaluacion independiente ni datos fuera de ese conjunto.
- La model card afirma que el modelo no inventa precios, plazos, stock ni horarios; esta afirmacion procede de pruebas propias del autor y no de una verificacion externa.
- Contexto: la longitud maxima no esta publicada; la model card solo menciona pruebas de conversacion larga sin indicar el numero de tokens.
- Idioma: el modelo esta orientado a portugues de Brasil y declara solo pt. No se garantiza un rendimiento equivalente en castellano u otros idiomas.
- Vision: la ficha indica image-text-to-text y la model card menciona vision en MLX, pero no se detallan los tipos de imagen, resolucion ni calidad.
- Licencia: Apache 2.0, sin restricciones adicionales documentadas. Aun asi, revisar las condiciones del modelo base google/gemma-4-E4B-it antes de un uso comercial.
- El recuento de parametros de la ficha aparece sin verificar; las cifras de 8B y 4B efectivos provienen de la model card.
- La model card incluye promociones de un producto de pago del autor y enlaces a encuestas; no forma parte de las especificaciones tecnicas.
- La seccion sobre genero neutro de la model card esta truncada en la informacion disponible; no se conocen los detalles de esa regla.

## Enlaces
- [BRaia-4B-v9 en Hugging Face](https://huggingface.co/BRaia-Startup/BRaia-4B-v9)
- [Sitio de BRaia](https://braia.ia.br)
- [Demo en navegador del modelo](https://huggingface.co/spaces/BRaia-Startup/BRaia-demo)
- [Repositorio de guias y ejemplos en GitHub](https://github.com/BRaia-Startup/braia)
- [Pagina del modelo en Ollama](https://ollama.com/BRaia-Startup/braia)
- [Coleccion de la familia BRaia v9 en Hugging Face](https://huggingface.co/collections/BRaia-Startup/braia-v9-atendimento-em-portugues-com-ferramentas-6b22a1e3ac73c5e0a9abaaf5)
- [Encuesta de prioridades de BRaia](https://braia.ia.br/enquete?origem=hf-4b)
- [Pagina del atendente BRaia](https://braia.ia.br/braia)
