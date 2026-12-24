# emondev/banglish-shop-intent

## Resumen

Banglish Shop Intent es un clasificador de intenciones para consultas de comercio electronico recibidas en ingles, bengali o banglish (bengali romanizado). Lo desarrolla el usuario emondev y se publica en Hugging Face como modelo de la libreria transformers.js, pensado para ejecutarse tanto en navegador como en servidor. Su tarea es asignar una etiqueta entre diez categorias: delivery, order_status, returns, payment, discount, stock, product, warranty, human y greeting.

Tecnicamente es un fine-tuning muy ligero (160 KB de pesos adicionales) sobre el encoder multilingue intfloat/multilingual-e5-small, que permanece congelado. Ademas de la representacion semantica del texto, el sistema incorpora un componente que analiza n-gramas de dos a cuatro letras tras normalizar variantes ortograficas frecuentes del banglish (sh/s, ph/f, v/bh). El resultado es un modelo pequeno, con licencia MIT, orientado a la preatencion de tickets en tiendas online.

Su relevancia practica esta en el nicho: el banglish es una mezcla informal de bengali e ingles muy comun en mensajes reales de clientes de Bangladesh e India, y los clasificadores genericos suelen degradarse en ese registro. El autor declara un 78% de accuracy sobre 100 preguntas no vistas, con un 90% de acierto si se consideran las dos primeras predicciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (base: intfloat/multilingual-e5-small) con cabecera de clasificacion y features de n-gramas de caracteres normalizados |
| Parametros totales | No disponible (los pesos adicionales de la cabecera ocupan 160 KB; los parametros del modelo base no se declaran en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El ejemplo de uso emplea dtype q8 en transformers.js; no se listan otras cuantizaciones |
| Idiomas soportados | Ingles (en), bengali (bn) y banglish (bengali romanizado) |
| Licencia | MIT |
| Formato de pesos | Compatible con transformers.js; no se detalla el formato concreto (safetensors/GGUF) |

## Arquitectura y entrenamiento

El modelo parte de intfloat/multilingual-e5-small, un encoder transformer multilingue que se mantiene sin modificar. Sobre sus representaciones (con pooling de media y normalizacion L2, segun el ejemplo de la ficha) se entrena una cabecera de clasificacion de 160 KB que produce una de las diez etiquetas de intencion. Adicionalmente, el pipeline aplica una funcion de limpieza del texto y extrae n-gramas de dos a cuatro letras despues de plegar variantes ortograficas tipicas del banglish (por ejemplo, sh y s, ph y f, v y bh), de modo que el clasificador combina senal semantica con senal lexica superficial.

El entrenamiento se realiza como fine-tuning sobre el dataset emondev/banglish-shop-questions. No se informa del numero de tokens de entrenamiento, de la composicion detallada del dataset, ni de si se aplicaron tecnicas de RLHF o DPO (en un clasificador de este tipo no serian el mecanismo habitual). La evaluacion se hace sobre 100 preguntas no vistas, de las cuales 30 son en ingles, 30 en bengali y 40 en banglish. Tanto el conjunto de entrenamiento como el de test se generaron con ayuda de IA, segun advierte el propio autor.

## Capacidades

- Clasificacion de texto en diez intenciones de atencion al cliente de comercio electronico: delivery, order_status, returns, payment, discount, stock, product, warranty, human y greeting.
- Manejo de tres registros linguisticos: ingles, bengali y banglish, con normalizacion de variantes ortograficas del bengali romanizado.
- Devuelve distribucion de probabilidad por etiqueta, lo que permite fijar umbrales de confianza y consultar las dos primeras predicciones (top-2).
- Inferencia en navegador mediante transformers.js, sin backend.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multipaso, vision, audio ni modo thinking.

## Casos de uso

- Enrutado inicial de tickets en tiendas online: cada mensaje entrante se clasifica en una de las diez intenciones y se deriva al flujo o departamento correspondiente (logistica, devoluciones, pagos, soporte humano) antes de que lo lea un agente.
- Deteccion de peticiones de atencion humana: la etiqueta human permite escalar automaticamente a un operador los mensajes que piden hablar con una persona, evitando que caigan en respuestas automaticas.
- Preguntas frecuentes sobre envios y plazos: los mensajes etiquetados como delivery se pueden responder con una plantilla de tarifas y tiempos de entrega, y los de order_status con una consulta al sistema de pedidos.
- Clasificacion previa a busqueda de producto: los mensajes de tipo product o stock pueden redirigirse a un buscador interno o a una ficha de catalogo en lugar de a un agente.
- Filtrado de ruido conversacional: la etiqueta greeting permite separar saludos y mensajes sin contenido de negocio, reduciendo el coste de procesar el resto con modelos mas grandes.
- Ejecucion en el cliente (navegador o app movil ligera): al estar distribuido para transformers.js con pesos de cabecera de 160 KB, puede ejecutarse en el dispositivo del usuario y clasificar el mensaje antes de enviarlo, lo que facilita el enrutado incluso con conectividad deficiente.
- Analitica de motivos de contacto: agregando las etiquetas sobre un historico de conversaciones se obtiene la distribucion de motivos (devoluciones, pagos, descuentos) para priorizar mejoras en el proceso de compra.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 100 preguntas no vistas del split de test del dataset emondev/banglish-shop-questions (metricas no verificadas):

| Metrica | Valor |
|---|---|
| Accuracy global (100 preguntas) | 78% |
| Accuracy en ingles | 83,3% (25 de 30) |
| Accuracy en bengali | 76,7% (23 de 30) |
| Accuracy en banglish | 75% (30 de 40) |
| Respuesta correcta en las dos primeras predicciones | 90% |
| Cobertura con umbral de confianza 35% | 79 de 100 respuestas, 86% correctas |
| Cobertura con umbral de confianza 55% | 47 de 100 respuestas, 94% correctas |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al apoyarse en multilingual-e5-small y usar dtype q8 en el ejemplo oficial, cabe holgadamente en GPU consumer de gama media y baja, aunque el autor no publica cifras de memoria.
- GPU recomendadas: no disponibles en la informacion proporcionada. El modelo esta pensado para ejecutarse en CPU o en GPU integrada dentro del navegador.
- Cabida en GPU consumer: si, al estar disenado para transformers.js con cuantizacion q8 y pesos adicionales de 160 KB.
- Opciones de despliegue: transformers.js (ejemplo oficial con `@huggingface/transformers` 4.3.2 y `pipeline('feature-extraction')`); no se documentan otras alternativas como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparativas con otros clasificadores de intenciones para banglish ni con modelos de la misma categoria.

## Limitaciones y advertencias

- Los conjuntos de entrenamiento y test se redactaron con ayuda de IA, por lo que el rendimiento sobre mensajes reales de clientes diferira del reportado.
- El conjunto de test tiene solo 100 preguntas: cada pregunta equivale a un punto porcentual y las estimaciones tienen una varianza alta.
- El autor recomienda explicitamente incorporar preguntas propias de la tienda antes de usar el modelo en produccion.
- La accuracy en banglish (75%) y en bengali (76,7%) es inferior a la de ingles (83,3%), de modo que el registro romanizado, que es el objetivo principal, es tambien el mas debil.
- No hay datos sobre sesgos, riesgos de alucinacion (en un clasificador se manifiesta como etiquetas erroneas) ni sobre el comportamiento ante entradas fuera de dominio.
- Licencia MIT: permite uso comercial y modificacion sin restricciones relevantes, aunque no se documentan condiciones adicionales del dataset de entrenamiento.
- No se declara longitud maxima de entrada ni comportamiento con mensajes muy largos o con mezcla de varios idiomas en la misma frase.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/emondev/banglish-shop-intent
- Dataset: https://huggingface.co/datasets/emondev/banglish-shop-questions
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Demo en Hugging Face Spaces (Ask the Shop): https://huggingface.co/spaces/emondev/ask-the-shop
- Libreria de inferencia en navegador: https://cdn.jsdelivr.net/npm/@huggingface/transformers@4.3.2
