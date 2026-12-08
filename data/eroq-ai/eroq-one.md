# eroq-ai/eroq-one

## Resumen

Eroq One es un motor de generacion y edicion de imagenes desarrollado por eroq-ai, disenado para construir imagenes a partir de hasta diez referencias visuales (rostros, prendas, productos, escenarios) mediante instrucciones en lenguaje natural. El modelo resuelve el problema de la consistencia de personajes y elementos a lo largo de multiples imagenes, un requisito habitual en produccion de contenido, ficcion y diseno de producto. Es relevante porque combina generacion text-to-image, image-to-image y edicion nativa por instruccion en un mismo motor.

El modelo no publica pesos: el repositorio de Hugging Face es unicamente la model card, y la inferencia se realiza a traves del estudio web o de la API de eroq. Se distribuye bajo la licencia propietaria "eroq-terms" y opera con una politica de contenido que se describe como "sin censura dentro de la politica de uso aceptable". No se han publicado detalles sobre arquitectura, numero de parametros ni longitud de contexto.

La informacion disponible no permite verificar arquitectura, tamano ni datos de entrenamiento; los datos tecnicos de esta ficha se limitan a lo declarado en la model card (referencias, formatos, tiempos y controles).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se publican pesos) |
| Idiomas soportados | no disponible (las instrucciones de prompting estan en ingles) |
| Licencia | eroq-terms (propietaria, "other") |
| Formato de pesos | no disponible (no se publican pesos; acceso solo via API/estudio) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo (transformer, difusion, hibrido u otra), el numero de parametros, el volumen de datos de entrenamiento ni si se emplearon tecnicas de alineacion como RLHF o DPO. La model card no incluye detalles tecnicos del entrenamiento.

Lo unico verificable es el comportamiento funcional declarado: acepta hasta diez imagenes de referencia simultaneas, admite edicion por instruccion manteniendo el encuadre de la imagen de origen, y ofrece un control CFG con rango de 0 a 3 y de 1 a 4 tomas por ejecucion. La generacion es asincrona via API (respuesta 202 con un job por toma y sondeo posterior).

## Capacidades

- Generacion text-to-image a partir de una descripcion en lenguaje natural.
- Generacion image-to-image condicionada por hasta diez imagenes de referencia (rostros, prendas, productos, localizaciones).
- Edicion de imagen por instruccion ("cambiar la chaqueta por una roja", "hacerlo de noche") conservando el encuadre original.
- Consistencia de personajes y elementos entre imagenes (character consistency).
- Soporte de "Characters" y "Elements" guardados, invocables mediante @mention para reutilizar sus referencias.
- Formatos de salida para imagenes nuevas: 1:1, 3:4, 4:3, 9:16 y 16:9.
- Control CFG ajustable (0-3) y de 1 a 4 tomas por ejecucion.
- Integracion en modo "Cinema" como motor de imagen que pinta un fotograma con el aspecto del reparto.
- Acceso programatico via API REST asincrona y via servidor MCP remoto para agentes (Claude, Cursor y otros).
- Modo privado: devuelve la imagen una sola vez en linea sin almacenar nada en los servidores de eroq.
- No dispone de prompt negativo; se describe directamente el resultado deseado.

## Casos de uso

- Consistencia de personajes en narrativa seriada: usando hasta diez referencias de un mismo personaje (rostro, vestuario, accesorios), se generan multiples escenas manteniendo la identidad visual entre capitulos o entregas.
- Fotografia de producto: se introducen referencias del producto y del entorno y se generan "hero shots" (por ejemplo, auriculares negros mate sobre pedestal de piedra con niebla de estudio) manteniendo la etiqueta y el diseno del producto entre variaciones.
- Cambio de vestuario en editorial de moda: se combina la referencia de una persona con la de una prenda para generar la misma persona llevando esa prenda en un escenario descrito, util para catalogos y probadores virtuales.
- Edicion rapida de imagenes existentes: se sube una foto y se escribe el cambio ("cambiar el fondo a una playa al atardecer") conservando el encuadre, lo que agiliza retoques sin herramientas de edicion manual.
- Turnarounds de personaje para produccion: se solicita una vista completa de frente, perfil y espalda de un personaje sobre fondo gris neutro, util como hoja de modelo para animacion o videojuegos.
- Integracion en pipelines automatizados mediante API: generacion asincrona por jobs con sondeo, adecuada para flujos por lotes donde se encolan tomas y se recogen resultados firmados.
- Agentes autonomos via MCP: un agente puede invocar el modelo para generar o editar imagenes dentro de un flujo multi-paso (por ejemplo, un asistente de diseno que itera sobre variaciones).
- Creacion de contenido de ficcion para adultos dentro de la politica de uso: el motor se declara "sin censura dentro de la AUP", orientado a ficcion con personas mayores de 18 anos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento declarados son tiempos de generacion: aproximadamente 10 segundos desde texto y entre 20 y 50 segundos con imagenes de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publican pesos ni arquitectura; la inferencia es remota).
- GPU recomendadas: no disponible; el modelo se ejecuta en la infraestructura de eroq.
- Ejecucion en GPU de consumo: no es posible el despliegue local, ya que no se distribuyen pesos.
- Opciones de despliegue: estudio web en eroq.ai, API REST asincrona (endpoint `/v1/images/generations`) y servidor MCP remoto en `https://eroq.ai/mcp`.
- Latencia y throughput: aproximadamente 10 s desde texto y 20-50 s con referencias por toma; el procesamiento es asincrono con sondeo de jobs.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de arquitectura, parametros ni benchmarks que permitan una comparacion rigurosa con otros modelos de generacion o edicion de imagenes. Ademas, al no publicarse pesos, la comparacion en terminos de despliegue local tampoco es aplicable.

## Limitaciones y advertencias

- No se publican pesos: no es posible inspeccionar, modificar ni desplegar el modelo localmente; el uso queda ligado a la plataforma de eroq.
- Licencia propietaria "eroq-terms": el uso comercial y las condiciones quedan sujetas a los terminos en https://eroq.ai/legal/terms, que deben revisarse antes de integrar el modelo en produccion.
- Politica de contenido: aunque se declara "sin censura", existe una politica de uso aceptable (ficcion unicamente, nada con menores, nada con personas reales identificables sin consentimiento, nada ilegal, solo mayores de 18 anos); las solicitudes que la incumplen se rechazan antes de facturar.
- Sesgos: no se dispone de informacion sobre evaluaciones de sesgo; al ser un modelo opaco, no hay garantias documentadas sobre representacion equitativa.
- Riesgo de alucinacion visual: no hay datos publicados sobre fidelidad a las referencias ni sobre tasas de error en edicion; la consistencia de personajes es una promesa de producto no verificada con metricas.
- Idiomas: no se especifican los idiomas soportados en las instrucciones; los ejemplos de la model card estan en ingles.
- Sin prompt negativo: el control creativo depende de describir el resultado deseado, lo que puede limitar la precision en ciertos casos.
- Opacidad tecnica: al desconocerse arquitectura, parametros y datos de entrenamiento, la evaluacion de riesgos para produccion es limitada.
- Disponibilidad: el modelo figura con 0 descargas y 0 likes en Hugging Face y sin actualizaciones desde su creacion; conviene verificar la vigencia del servicio antes de depender de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eroq-ai/eroq-one
- Estudio web: https://eroq.ai/studio
- Pagina del modelo: https://eroq.ai/models/eroq-one
- Documentacion de la API: https://eroq.ai/docs
- Referencia de la Image API: https://eroq.ai/docs/images
- Servidor MCP: https://eroq.ai/mcp
- Terminos de licencia: https://eroq.ai/legal/terms
- Politica de uso aceptable: https://eroq.ai/legal/aup
- Panel de desarrolladores (API keys): https://eroq.ai/dashboard/developers
