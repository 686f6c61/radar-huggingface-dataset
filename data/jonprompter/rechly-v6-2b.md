# jonprompter/rechly-v6-2b

## Resumen

rechly-v6-2b es un ajuste fino (fine-tuning) de Qwen/Qwen3.5-2B desarrollado por jonprompter para actuar como asistente local en aleman dentro del software de facturacion Rechly. Su proposito es convertir frases en borradores de factura en JSON, redactar notas, condiciones de pago y recordatorios, y ejecutar llamadas a las 14 herramientas de la aplicacion (clientes, facturas, productos, gastos y estadisticas). Se distribuye bajo licencia Apache 2.0 y esta pensado para ejecutarse en el propio ordenador del usuario.

El modelo tiene aproximadamente 2.000 millones de parametros (heredados del modelo base) y se ofrece en formatos safetensors y GGUF, con un peso de descarga de unos 2,0 GB y un consumo de memoria de alrededor de 1,7 GB en Ollama con cuantizacion Q4_K_M. La model card reporta un 91 % de acierto en tareas especificas de la aplicacion y un 83 % en matematicas basicas, impuestos y preguntas de uso, con unas 70 tokens por segundo en un Apple M1 Pro.

Su relevancia radica en que demuestra un caso de uso muy vertical: un modelo pequeno, ejecutable en local, especializado en un dominio concreto (facturacion alemana) mediante datos sinteticos y entrenamiento para tool calling, en lugar de competir en capacidades generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-2B; detalles internos no disponibles) |
| Parametros totales | Aproximadamente 2.000 millones (modelo base Qwen3.5-2B; recuento sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (usada en las pruebas); otras cuantizaciones GGUF no especificadas |
| Idiomas soportados | Aleman (de); responde en aleman incluso si se le pregunta en ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo fusionado para transformers o MLX) y GGUF (para Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer multimodal de 2.000 millones de parametros con pipeline image-text-to-text. No se documentan en la informacion disponible detalles sobre la arquitectura interna, el numero de capas, la atencion o el mecanismo de vision del modelo base. El ajuste fino se realizo sobre el modelo fusionado, que se publica en safetensors, y se generaron tambien pesos GGUF para su uso en Ollama.

El entrenamiento se baso en ejemplos sinteticos del repositorio myaxyo/rechly_llm, con aproximadamente 6.900 prompts distintos repartidos en varias rondas. La model card indica que el conjunto no contiene datos de clientes. No se especifica el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. El modelo esta optimizado para seguir un system prompt en aleman que define su rol como asistente de Rechly y le instruye a no inventar datos y a dejar campos vacios o preguntar cuando falte informacion. Las pruebas publicadas se realizaron con temperatura 0 y cuantizacion Q4_K_M.

## Capacidades

- Generacion de borradores de factura en JSON a partir de una frase en lenguaje natural.
- Redaccion de notas de factura, condiciones de pago, recordatorios de pago y textos de lineas de factura.
- Llamada a 14 herramientas de Rechly (clientes, facturas, productos, gastos, estadisticas) con soporte de tool calling.
- Comportamiento de confirmacion: pregunta antes de cambiar un estado y solo lo modifica tras una respuesta afirmativa (75/75 en las pruebas).
- Respuestas breves de uso sobre Rechly basadas en el contenido de entrenamiento.
- Matematicas basicas de facturacion: neto a bruto, horas por tarifa mas IVA, descuentos y Skonto, sumas y porcentajes.
- Nociones basicas de fiscalidad alemana y capacidad de admitir cuando un tema no fue entrenado (9/14).
- Comprension de texto proporcionado en el prompt y deteccion de cuando el texto no contiene la respuesta.
- Capacidad de vision heredada del modelo base (entrada de imagen), aunque no fue entrenada ni probada para este modelo.
- Modo de razonamiento configurable mediante el parametro "think"; con "think": false se evita que la respuesta quede en el campo thinking.

## Casos de uso

- Creacion de borradores de factura desde una frase: el usuario describe la factura en lenguaje natural y el modelo genera el JSON con identificadores, importes, IVA, unidades y dias de vencimiento. Es adecuado porque fue entrenado especificamente para el formato de Rechly (43/45 en la aplicacion web).
- Automatizacion de llamadas a herramientas en la aplicacion: el modelo selecciona la herramienta correcta y construye los argumentos para operaciones sobre clientes, facturas, productos, gastos y estadisticas, con una tasa de acierto de 47/50 en las pruebas.
- Redaccion de textos auxiliares de facturacion: notas, condiciones de pago, recordatorios y descripciones de lineas, tareas donde el modelo obtuvo 10/10, 12/12 y 12/12 respectivamente.
- Asistente de conversion de importes en facturas: calcula neto a bruto y horas por tarifa mas IVA (18/18 y 21/24), util como ayuda en la interfaz, aunque la model card advierte de que los importes deben calcularse en codigo propio.
- Gestion de recordatorios de impago: redacta mensajes de dunning (6/6) y respuestas sobre facturas vencidas, aunque los totales en estas respuestas fallan a menudo (4 de 10).
- Flujo de confirmacion en operaciones sensibles: el modelo pregunta antes de cambiar el estado de una factura o documento y solo actua tras confirmacion, lo que permite integrarlo en flujos con aprobacion humana.
- Despliegue local en el ordenador del usuario: con 2,0 GB de descarga y unos 1,7 GB de memoria en Ollama, puede ejecutarse en portatiles sin conexion a servicios en la nube, algo relevante para datos de facturacion.
- Respuestas de ayuda dentro de la aplicacion: contesta preguntas frecuentes sobre el uso de Rechly (18/22) y admite cuando no sabe algo (8/8).

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos el 18 de diciembre de 2026 en Ollama con Q4_K_M, temperatura 0 y Apple M1 Pro. Una tarea solo cuenta como correcta si pasan todas sus comprobaciones.

| Tarea | rechly-v6-2b |
| :--- | ---: |
| Borrador de factura, aplicacion web | 43/45 |
| Borrador de factura, aplicacion de escritorio | 27/30 |
| Llamadas a herramientas | 47/50 |
| Notas de factura | 10/10 |
| Textos de lineas | 12/12 |
| Recordatorios de pago | 12/12 |
| Condiciones de pago | 8/10 |
| Respuestas sobre facturas vencidas | 6/10 |
| Clausulas fiscales | 4/6 |
| Dunning | 6/6 |
| Datos XRechnung | 4/6 |
| Comprobaciones GoBD | 6/6 |
| Total tareas de la aplicacion | 185/203 (91 %) |
| Comprobaciones individuales superadas | 1.768/1.788 (98,9 %) |
| Pregunta antes de cambiar estado | 75/75 |

Con "think": false el total es 186/203. La version no publicada rechly-v4-2b obtuvo 188/203 y la version anterior basada solo en prompt, rechly-de-1.5b, 29/203.

| Grupo | rechly-v6-2b | rechly-v4-2b | Qwen3.5 2B sin ajustar |
| :--- | ---: | ---: | ---: |
| Matematicas, total | 102/120 (85 %) | 33/120 | 25/120 |
| Neto a bruto | 18/18 | 0/18 | 6/18 |
| Horas x tarifa + IVA | 21/24 | 5/24 | 2/24 |
| Varios conceptos | 21/24 | 18/24 | 6/24 |
| Porcentajes | 7/12 | 4/12 | 1/12 |
| Descuento y Skonto | 16/18 | 0/18 | 5/18 |
| Sumas | 11/12 | 6/12 | 5/18 |
| Bruto a neto | 8/12 | 0/12 | 0/12 |
| Nociones fiscales alemanas | 24/31 | 10/31 | 6/31 |
| Uso de Rechly | 18/22 | 3/22 | 2/22 |
| Admite cuando no puede saberlo | 8/8 | 2/8 | 3/8 |
| Responde a partir de un texto dado | 17/20 | 17/20 | 8/20 |
| Detecta que el texto no tiene respuesta | 7/10 | 1/10 | 5/10 |
| Total | 176/211 (83 %) | 66/211 | 49/211 |
| Admite tema no entrenado | 9/14 | no probado | no probado |

Velocidad: aproximadamente 70 tokens por segundo en Apple M1 Pro. No se ha probado en ordenadores poco potentes.

## Requisitos de hardware

- VRAM estimada: alrededor de 1,7 GB de memoria en Ollama con cuantizacion Q4_K_M; la descarga del modelo es de 2,0 GB.
- GPU recomendadas: no disponibles; las pruebas se hicieron en un Apple M1 Pro.
- Cabe en GPU de consumo: si, por tamano (1,7 GB en Q4_K_M), aunque no se han publicado pruebas en GPUs concretas como RTX 4090 u otras.
- Opciones de despliegue: Ollama (ollama run jonprompter/rechly-v6-2b o creando el modelo desde los GGUF con el Modelfile incluido), transformers y MLX con los archivos safetensors.
- Latencia y throughput: unas 70 tokens por segundo en Apple M1 Pro; no se han publicado datos de latencia ni de rendimiento en otras plataformas.
- Nota: la model card indica que el modelo no se ha probado en ordenadores poco potentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tareas Rechly | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rechly-v6-2b | ~2.000 M | no disponible | 185/203 en tareas de aplicacion; 176/211 en matematicas, impuestos y uso | Apache 2.0 | Hugging Face (safetensors y GGUF), Ollama |
| rechly-v4-2b | ~2.000 M | no disponible | 188/203 en tareas de aplicacion; 66/211 en matematicas, impuestos y uso | no disponible | No publicado |
| rechly-de-1.5b | no disponible | no disponible | 29/203 en tareas de aplicacion (solo prompt) | no disponible | Version anterior |
| Qwen3.5 2B (sin ajustar) | ~2.000 M | no disponible | 49/211 en matematicas, impuestos y uso; no evaluado en tareas de aplicacion | Apache 2.0 (segun el modelo base) | Hugging Face |

No se dispone de comparativas con otros modelos de facturacion en aleman o asistentes verticales de tamano similar.

## Limitaciones y advertencias

- Alrededor de 1 de cada 7 calculos es incorrecto; la model card recomienda calcular importes en codigo propio y no usar el modelo para decidir cuestiones fiscales.
- Riesgo de alucinacion: invento respuestas en 5 de 14 temas no entrenados, por ejemplo sobre Gewerbesteuer, y las respuestas erroneas suenan tan seguras como las correctas.
- Los totales en respuestas sobre facturas vencidas fallan a menudo (4 de 10).
- Los textos en aleman pueden contener errores gramaticales, sobre todo fuera de los prompts que usan las aplicaciones de Rechly; las pruebas verifican hechos, no la calidad linguistica.
- Las normas fiscales cambian: las nociones fiscales se comprobaron en diciembre de 2026 y quedaran obsoletas.
- Responde en aleman, normalmente tambien cuando se le pregunta en ingles; no hay soporte documentado de otros idiomas.
- La entrada de imagen proviene del modelo base y no fue entrenada ni probada para este modelo.
- Las pruebas de la aplicacion proceden del mismo generador sintetico que los datos de entrenamiento; muestran que el modelo aprendio los formatos de Rechly, no como maneja frases reales. Cuatro de los 203 prompts aparecen tambien en los datos de entrenamiento.
- Las pruebas fueron escritas por el propio proyecto y nadie independiente las ha verificado.
- No usar para asesoramiento fiscal, legal o contable, ni para numeros de cuenta SKR03/SKR04, lineas DATEV o conocimiento general.
- Licencia Apache 2.0, sin garantia de ningun tipo; Rechly no esta afiliado a Alibaba Cloud, DATEV eG ni a ninguna autoridad fiscal.
- La longitud de contexto no esta documentada en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/jonprompter/rechly-v6-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio de datos de entrenamiento: https://github.com/myaxyo/rechly_llm
- Software Rechly: https://rechly.de
