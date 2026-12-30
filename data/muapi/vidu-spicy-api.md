# Muapi/Vidu-Spicy-API

## Resumen

Muapi/Vidu-Spicy-API es un repositorio de integracion publicado por Muapi que documenta el acceso a la API REST alojada de Vidu Spicy, una familia de modelos de generacion de video de la compania Vidu (text-to-video, image-to-video y reference-to-video). El repositorio no contiene pesos del modelo: es una guia de integracion para un servicio alojado de pago, con una clave unica de API y endpoints REST. Incluye ademas soporte documentado para MCP, lo que permite exponer la generacion de video como herramienta en agentes y clientes compatibles.

La familia cubre seis endpoints organizados en dos generaciones (Q3 y Q4) y tres modalidades: Q3 Pro y Q3 Turbo en text-to-video e image-to-video, y Q4 en image-to-video y reference-to-video. Q4 admite clips de 3 a 16 segundos a resoluciones de hasta 4K y genera dialogo y efectos de sonido sincronizados, y la variante reference-to-video acepta hasta 15 imagenes de referencia y 3 clips de audio de referencia. Q3 Pro llega a 1080p con clips de 1 a 4 segundos y Q3 Turbo prioriza coste y velocidad.

Su relevancia es comercial y de coste: el precio publicado por peticion arranca en 0,0403 USD (Q3 Turbo text-to-video a 360p y 1 segundo) y encarece de forma lineal con la duracion y la resolucion, hasta 7,176 USD por un clip de 16 segundos a 4K con Q4 image-to-video. Los parametros, la arquitectura y la longitud de contexto del modelo subyacente no se publican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo alojado, pesos no distribuidos) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (inferencia solo mediante API REST) |
| Idiomas soportados | Ingles (segun la model card); capacidades multilingues no disponibles |
| Licencia | MIT para el codigo de ejemplo; el servicio es una API de pago sujeta a los terminos de MuAPI |
| Formato de pesos | No disponible (el repositorio no contiene pesos) |

Especificaciones de servicio y soporte:

| Aspecto | Valor |
|---|---|
| Pipeline | text-to-video (etiqueta de Hugging Face) |
| Inferencia | No (inference: false) |
| URL base | https://api.muapi.ai/api/v1 |
| Endpoints | 6 (Q3 Pro/Turbo text-to-video e image-to-video; Q4 image-to-video y reference-to-video) |
| Resoluciones | 360p, 540p, 720p, 1080p en Q3; hasta 2K y 4K en Q4 |
| Duracion | Q3: 1 a 4 s; Q4: 3 a 16 s |
| Entradas de referencia | Hasta 15 imagenes y 3 clips de audio (reference-to-video) |
| Audio | Dialogo y efectos de sonido sincronizados en Q4 |
| Precio minimo | 0,0403 USD por peticion |
| Precio maximo publicado | 7,176 USD (Q4 image-to-video, 4K, 16 s) |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-30 |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo subyacente: la model card describe la familia como modelos de video de Vidu expuestos mediante API y no detalla si se trata de difusion, transformers de video u otra familia. Tampoco se indican numero de parametros, datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo alineamiento mediante RLHF o DPO.

Las unicas innovaciones documentadas son funcionales, no arquitectonicas: consistencia temporal y fidelidad al prompt en Q3, preservacion de identidad de personaje, iluminacion y composicion en image-to-video, generacion de audio sincronizado con dialogo y efectos de sonido en Q4, y control por imagenes y audio de referencia con hasta 15 imagenes y 3 clips de audio en Q4 reference-to-video. La variante Turbo esta optimizada para iteracion rapida, storyboards y generacion de alto volumen.

## Capacidades

- Generacion de video a partir de texto (text-to-video) en tier Spicy, con tiers Pro (hasta 1080p) y Turbo (mas rapido y barato).
- Generacion de video a partir de una imagen inicial (image-to-video), preservando identidad del personaje, iluminacion y composicion, con movimiento guiado por prompt opcional.
- Generacion de video a partir de multiples referencias (reference-to-video) con hasta 15 imagenes y 3 clips de audio, manteniendo consistencia de sujetos.
- Clips de 3 a 16 segundos hasta 4K en Q4, con relacion de aspecto heredada de la imagen de origen.
- Generacion de audio: dialogo y efectos de sonido sincronizados en los endpoints Q4.
- Control de camara y atmosfera mediante prompt de movimiento.
- Acceso programatico mediante API REST con clave unica y endpoints separados por modelo/tarea.
- Integracion mediante MCP, segun las etiquetas de la model card.
- Idiomas: unicamente ingles como idioma declarado; no hay evidencia de soporte multilingue.

## Casos de uso

- Produccion de spots publicitarios y hero shots: con Q3 Pro text-to-video se generan clips de hasta 1080p con alta fidelidad visual a partir de una descripcion textual, adecuado cuando se necesita coherencia temporal en una toma unica.
- Storyboards y previsualizacion rapida: Q3 Turbo text-to-video produce clips de 1 a 4 segundos desde 0,0403 USD por peticion, lo que permite iterar decenas de variantes en fases de guion y revision creativa a coste bajo.
- Animacion de concept art y fotografias de producto: Q3 Pro image-to-video anima una imagen fija preservando iluminacion y composicion, util para pasar renders de producto a video promocional corto.
- Creacion de contenido para redes sociales a alto volumen: Q3 Turbo image-to-video con duraciones de 1 a 4 segundos y resoluciones de 720p a 1080p (0,069 a 0,368 USD) encaja en pipelines por lotes de titulos cortos.
- Escenas con dialogo y sonido: Q4 image-to-video genera clips de 3 a 16 segundos con dialogo y efectos de sonido sincronizados, util para cortometrajes generativos o doblaje creativo sin postproduccion de audio separada.
- Personajes consistentes en serie: Q4 reference-to-video permite mantener un mismo personaje entre planos usando hasta 15 imagenes y 3 clips de audio de referencia, aplicable a series cortas, avatares y continuidad narrativa.
- Integracion en agentes y herramientas: el soporte MCP y los endpoints REST permiten que un agente de IA invoque generacion de video como una herramienta mas dentro de un flujo automatizado (por ejemplo, un pipeline que convierte un articulo en clips de apoyo).
- Generacion de video en resolucion 4K: Q4 cubre hasta 4K con clips de 3 a 16 segundos (desde 2,2425 USD a 5 segundos y 7,176 USD a 16 segundos), para piezas que requieren alta resolucion de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de calidad (FVD, CLIP score, fidelidad de prompt ni evaluaciones humanas) ni comparativas cuantitativas con otros modelos de video.

Los unicos datos cuantitativos publicados son de precio y de prestaciones de servicio: resolucion, duracion y coste por peticion.

## Requisitos de hardware

- VRAM para inferencia: no aplica. El repositorio no contiene pesos y la generacion se realiza exclusivamente mediante API alojada; el cliente solo necesita conectividad HTTP.
- GPU recomendadas: ninguna en local. El computo se ejecuta en la infraestructura de MuAPI.
- GPU de consumo: no es posible ejecutar el modelo en GPU de consumo porque los pesos no se distribuyen y el repositorio se declara como de integracion (inference: false).
- Opciones de despliegue: llamadas HTTP a https://api.muapi.ai/api/v1, integracion MCP y cualquier entorno capaz de hacer peticiones REST; no hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. No se publican tiempos de generacion por clip ni colas del servicio.
- Coste como sustituto del hardware: el gasto se mide por peticion; el endpoint `estimate-cost` permite consultar el precio antes de ejecutar lotes grandes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Disponibilidad | Licencia / uso | Precio de referencia |
|---|---|---|---|---|---|
| Vidu Spicy via MuAPI (Q3 Pro/Turbo, Q4) | No disponible | Q3: 1-4 s hasta 1080p; Q4: 3-16 s hasta 4K con audio | API REST y MCP, alojado por MuAPI (servicio independiente, no oficial de Vidu) | MIT solo para codigo de ejemplo; API de pago | Desde 0,0403 USD por peticion |
| Vidu (API oficial) | No disponible | No disponible en esta busqueda | No disponible en esta busqueda | No disponible | No disponible |
| Otros modelos text-to-video alojados (Sora, Runway, Kling, Pika) | No disponible | No disponible | No disponible en esta busqueda | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa tecnica con alternativas concretas; los modelos comparables no aparecen en la informacion proporcionada y no se han inventado cifras.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible desplegar, auditar ni ajustar el modelo en local. El MIT declarado cubre unicamente el codigo de ejemplo, no el servicio ni el modelo.
- MuAPI es un servicio independiente y no la API oficial de Vidu; la disponibilidad, calidad y estabilidad dependen de terceros.
- Licencia y uso comercial: el uso comercial esta condicionado a los terminos de MuAPI, no a la licencia MIT del repositorio; conviene revisarlos antes de integrar en produccion.
- Riesgo de alucinacion y artefactos propio de los modelos generativos de video (inconsistencias anatomicas, fisicas o de texto en escena); no se publican evaluaciones que cuantifiquen estos fallos.
- Idioma: solo ingles declarado; rendimiento con prompts en castellano no disponible.
- Costes variables: las tarifas pueden cambiar y las entradas de referencia (imagenes y audio) pueden incrementar el coste; el precio publicado se leyo el 30 de diciembre de 2026 y debe verificarse con `estimate-cost`.
- Inconsistencia documental: la model card declara clips Q4 de 3 a 16 segundos, pero la tabla de precios incluye duraciones de 5 y 16 segundos; la tabla de precios de reference-to-video aparece truncada en la informacion disponible.
- Vigencia del tag "spicy": no se detalla que significa el tier Spicy ni sus restricciones de uso o contenidos.
- Sin senales de adopcion: 0 descargas y 0 likes en Hugging Face; sin evidencia publica de uso en produccion.
- Sin informacion sobre retencion de datos, privacidad de prompts e imagenes enviadas a la API, ni sobre limites de tasa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Vidu-Spicy-API
- Pagina del modelo en MuAPI: https://muapi.ai/vidu-spicy
- Playground: https://muapi.ai/playground/vidu-q3-pro-spicy-text-to-video
- Claves de API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/Vidu-Spicy-API
