# antoniop-dev/laya-ft-multilingual-a

## Resumen

laya-ft-multilingual-a es un fine-tune del modelo base convaiinnovations/laya, desarrollado por el usuario antoniop-dev, que se utiliza como enrutador (router) de un asistente de preguntas y respuestas sobre polizas de seguros. En una sola pasada forward resuelve tres tareas de clasificacion tipada sobre el mensaje del usuario: comprobacion de alcance (scope_check), clasificacion de funcionalidad requerida (feature_classification) y estimacion de complejidad (complexity_estimation), devolviendo probabilidades calibradas. Un despachador basado en reglas situado sobre las tres cabezas selecciona una de cuatro rutas: quick_reply, lightweight, agentic o refuse.

El modelo deriva de la familia Laya, que segun la atribucion de la model card corresponde a modelos de decision no autorregresivos con probabilidades calibradas (paper "From Laya to Vega"). Con 321.908.998 parametros y un repositorio de 0,7 GB en formato safetensors, es un modelo compacto orientado a clasificacion, no a generacion de texto libre. Su relevancia radica en que ejemplifica el patron de "modelo pequeno como router" dentro de arquitecturas de agentes: decidir de forma barata y calibrada que ruta debe tomar una consulta antes de invocar modelos mayores o herramientas.

El entrenamiento se realizo integramente con datos sinteticos (preguntas sobre documentos de polizas en italiano e ingles, mas prompts sinteticos fuera de tema o inseguros), sin datos reales de clientes, en 2 x Tesla T4 durante aproximadamente 15 minutos. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Laya, no autorregresivo segun el paper citado; detalles no especificados) |
| Parametros totales | 321.908.998 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (los datos de entrenamiento son en italiano e ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint `multilingual` de convaiinnovations/laya (revision `85cc74ddae6109077ebe2853a9b3077fb6606a78`), realizado con la libreria laya 0.4.31. La model card no detalla la arquitectura interna del backbone; la atribucion remite al paper "From Laya to Vega: Open Non-Autoregressive Decision Models with Calibrated Probabilities", que describe modelos de decision no autorregresivos con calibracion de probabilidades. Sobre ese backbone se anaden tres cabezas de clasificacion: `scope_check` (3 clases), `feature_classification` (6 clases) y `complexity_estimation` (2 clases).

El entrenamiento uso exclusivamente datos sinteticos: preguntas generadas sobre documentos de polizas de seguros en italiano e ingles, junto con prompts sinteticos fuera de alcance o inseguros. No se emplearon datos reales de clientes. Se selecciono la epoca 4 como mejor checkpoint, con un entrenamiento de unos 15 minutos en 2 x Tesla T4. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales; la calibracion de las probabilidades es un objetivo de diseno del modelo base, no un post-procesado documentado en esta ficha.

## Capacidades

- Clasificacion de alcance: determina si un mensaje esta `in_scope`, `out_of_scope` o es un `quick_reply`.
- Clasificacion de funcionalidad: asigna el mensaje a `client_drafting`, `comparison`, `ibip_screening`, `none`, `product_policy_analysis` o `regulatory_consultation`.
- Estimacion de complejidad: etiqueta el mensaje como `simple` o `complex`.
- Probabilidades calibradas: las tres cabezas devuelven probabilidades con error de calibracion (ECE) bajo en dos de las tres tareas.
- Enrutamiento: el despachador basado en reglas sobre las tres cabezas produce una de cuatro rutas (`quick_reply`, `lightweight`, `agentic`, `refuse`).
- Multilingue limitado: entrenado con datos en italiano e ingles; no se declaran otros idiomas.
- No soporta generacion de texto, tool calling, agentes multi-paso, vision ni audio: es un clasificador, no un modelo generativo.

## Casos de uso

- Enrutamiento de consultas en un asistente de seguros: el modelo clasifica cada mensaje entrante y decide si responder con una plantilla rapida, derivar a un modelo ligero, activar un flujo agentico o rechazar la consulta. Es adecuado porque resuelve la decision en una sola pasada con latencia mediana de 32 ms en T4.
- Filtrado de alcance previo a un LLM mayor: descarta mensajes fuera de tema o inseguros antes de invocar un modelo costoso, reduciendo el gasto en inferencia y el riesgo de respuestas inapropiadas.
- Despacho por complejidad en pipelines de atencion al cliente: los mensajes `simple` se derivan a un modelo pequeno y los `complex` a un modelo mayor o a un agente con herramientas, optimizando coste y latencia.
- Clasificacion de intencion en documentos de polizas: identificar si una consulta requiere analisis de producto, consulta regulatoria, comparacion o redaccion para el cliente, y encaminarla al equipo o herramienta correspondiente.
- Moderacion de prompts en entornos controlados: la clase `out_of_scope` junto con la ruta `refuse` permite bloquear entradas no soportadas en un asistente vertical.
- Prototipado de routers ligeros: al ser Apache 2.0 y de 322 M de parametros, sirve como punto de partida para experimentar con enrutamiento calibrado en otros dominios, reentrenando las cabezas con datos propios.
- Investigacion sobre calibracion: util para estudiar el comportamiento de probabilidades calibradas en clasificacion multilingue de dominio especifico, comparando ECE entre cabezas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre un split de test sintetico retenido (593 filas; 444 filas para complejidad):

| Metrica | Valor |
|---|---|
| scope_check accuracy / macro-F1 | 0,960 / 0,936 |
| feature_classification accuracy / macro-F1 | 0,889 / 0,891 |
| complexity_estimation accuracy / macro-F1 | 0,881 / 0,880 |
| Route accuracy / macro-F1 (tras despachador) | 0,916 / 0,916 |
| ECE scope / feature / complexity | 0,019 / 0,031 / 0,084 |
| Latencia (T4, en proceso) | mediana 32 ms |

El autor advierte que las cifras provienen de un conjunto de test sintetico y que cabe esperar menor precision en trafico real. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 322 M de parametros en fp32 el peso ronda 1,3 GB, y en fp16 unos 0,65 GB, a lo que hay que sumar activaciones y overhead. Cifras orientativas, no publicadas por el autor.
- GPU recomendadas: el autor reporta entrenamiento en 2 x Tesla T4 y latencia medida en una T4; el modelo es lo bastante pequeno para GPUs consumer.
- Cabe en GPU consumer: si, por tamano (0,7 GB de repositorio); no se especifican modelos concretos.
- Opciones de despliegue: la model card indica instalar `laya==0.4.31` y cargar los pesos con el paquete laya; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia mediana de 32 ms en T4 en proceso; no se publica throughput.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia cualitativa de la misma categoria (clasificadores ligeros para enrutamiento):

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| laya-ft-multilingual-a | 321,9 M | no disponible | Apache 2.0 | Router de 3 cabezas, datos sinteticos, italiano/ingles |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de proposito muy concreto: enrutamiento de preguntas sobre polizas de seguros; no es un clasificador general y no debe reutilizarse fuera de ese dominio sin reentrenamiento.
- Entrenado y evaluado solo con datos sinteticos; no se ha evaluado con datos reales de usuarios, por lo que la precision en produccion puede ser inferior a la reportada.
- La calibracion de `complexity_estimation` es mas debil que la de las otras cabezas (ECE 0,084 frente a 0,019 y 0,031).
- Cobertura linguistica limitada a italiano e ingles en los datos de entrenamiento; no se declaran idiomas soportados oficialmente.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si de clasificacion erronea en mensajes ambiguos o fuera de la distribucion sintetica.
- Sesgos: no documentados; al usar datos sinteticos, los sesgos dependeran del generador de datos y no han sido auditados.
- Licencia Apache 2.0 permite uso comercial, pero la atribucion al modelo base y la cita del paper son recomendables; verificar los terminos del modelo base convaiinnovations/laya.
- Dependencia de la libreria laya (version 0.4.31) para cargar los pesos; no hay formato GGUF ni integracion estandar con transformers pese a la etiqueta de libreria.
- El despachador de rutas es una capa de reglas externa al modelo: su comportamiento debe validarse por separado en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/antoniop-dev/laya-ft-multilingual-a
- Modelo base: https://huggingface.co/convaiinnovations/laya
- Paper citado: M, N.; M, A. "From Laya to Vega: Open Non-Autoregressive Decision Models with Calibrated Probabilities." Preprints 2026, 2026110781. https://doi.org/10.20944/preprints202611.0781.v1
