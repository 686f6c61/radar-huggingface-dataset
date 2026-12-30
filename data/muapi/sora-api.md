# Muapi/Sora-API

## Resumen

Muapi/Sora-API no es un modelo de pesos abiertos, sino una guía de integración y un conjunto de ejemplos de código para consumir los modelos de generación de vídeo Sora y Sora 2 de OpenAI a través de la API REST alojada de MuAPI. El repositorio de Hugging Face no contiene checkpoints ni ficheros de pesos: su función es documentar los endpoints disponibles, los campos de petición y la estructura de precios de un servicio de pago gestionado por un tercero independiente de OpenAI.

La propuesta cubre seis endpoints que abarcan generación de vídeo a partir de texto (Sora original y Sora 2 en variantes estándar y Pro), animación de imagen a vídeo (Sora 2 y Sora 2 Pro) y composición de narrativas multi-escena mediante storyboard en Sora 2 Pro. Los clips generados incluyen audio sincronizado en las variantes Sora 2, con duraciones configurables de 4 a 20 segundos y resoluciones de 480p a 1080p según el endpoint.

Su relevancia radica en que ofrece acceso unificado con una única clave de API y precios por petición que arrancan en 0,3 USD para Sora a 480p, lo que simplifica la evaluación de modelos de vídeo cerrados desde pipelines propios, además de exponer un endpoint de estimación de coste previo a la ejecución. Para desarrolladores e investigadores que comparan generadores de vídeo, este repositorio actúa como referencia de integración, no como artefacto desplegable localmente.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (servicio de API alojado; el repositorio no contiene pesos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (inferencia remota; no aplica) |
| Idiomas soportados | en |
| Licencia | MIT (solo cubre el código de ejemplo; el servicio es de pago) |
| Formato de pesos | no disponible (no se distribuyen pesos) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna de los modelos Sora y Sora 2, ni sobre el volumen de datos de entrenamiento, la composición del dataset o si se emplearon técnicas de ajuste como RLHF o DPO. El repositorio es exclusivamente una capa de integración HTTP sobre la API de MuAPI, que a su vez actúa como intermediario hacia los modelos de generación de vídeo de OpenAI.

La única información técnica operativa disponible describe la interfaz: una URL base (`https://api.muapi.ai/api/v1`), seis endpoints POST diferenciados por modalidad (texto a vídeo, imagen a vídeo y storyboard), campos de entrada como `prompt`, `aspect_ratio`, `resolution`, `duration`, `shots` e `images_list`, y un endpoint `estimate-cost` para consultar el precio antes de lanzar una petición. También se menciona soporte MCP entre las etiquetas del repositorio, aunque la model card no detalla su implementación.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con Sora original y con Sora 2 en variantes estándar y Pro.
- Generación de vídeo a partir de imagen (image-to-video) con Sora 2 y Sora 2 Pro, animando imágenes fijas con movimiento natural, iluminación realista y audio sincronizado.
- Audio sincronizado en las variantes Sora 2, incluyendo efectos de sonido y diálogo opcional en las modalidades de imagen a vídeo.
- Composición multi-escena mediante storyboard en Sora 2 Pro, encadenando tarjetas o "cards" que definen escenario, personajes, acciones y tiempos para producir un vídeo cohesionado.
- Control de parámetros de salida: relación de aspecto (9:16, 16:9 y 1:1 en Sora original), resolución (480p, 720p, 1080p) y duración (4, 8, 12, 16 y 20 segundos según endpoint).
- Estimación de coste previa a la ejecución mediante el endpoint `estimate-cost`.
- Integración mediante API REST con una única clave y mención de soporte MCP en las etiquetas.
- No se documentan capacidades de tool calling, razonamiento multi-paso ni agentes más allá del soporte MCP citado en las etiquetas.

## Casos de uso

- Publicidad y contenido para redes sociales: generación de clips verticales de 4 a 16 segundos en 9:16 con Sora 2, incluyendo audio sincronizado, para campañas que requieren producción rápida sin equipo de rodaje.
- Prototipado de guiones audiovisuales: uso del endpoint de storyboard de Sora 2 Pro para encadenar varias escenas con duraciones de 10, 15 o 25 segundos y validar ritmo y transiciones antes de una producción real.
- Animación de material fotográfico existente: la modalidad imagen a vídeo de Sora 2 Pro permite convertir fotos de producto, paisajes o ilustraciones en clips de 4 a 16 segundos en 720p o 1080p con movimiento de cámara y ambiente descritos en el prompt.
- Creación de vídeo explicativo para documentación técnica: Sora 2 texto a vídeo con prompts descriptivos de escenas, ángulos de cámara y efectos de sonido para ilustrar procesos o conceptos en portales de desarrolladores.
- Evaluación comparativa de generadores de vídeo: investigadores que necesitan medir calidad de vídeo generado pueden invocar los seis endpoints desde un script y usar `estimate-cost` para presupuestar experimentos antes de ejecutarlos, con precios desde 0,3 USD por petición.
- Integración en herramientas de creación asistida: al exponerse como API REST con una sola clave y con soporte MCP citado, el servicio puede conectarse a asistentes o entornos de desarrollo que orquesten la generación de clips bajo demanda.
- Generación de fondos y transiciones para montaje: clips cortos de 4 segundos en 480p o 720p con coste de 0,3 a 1,2 USD por petición, adecuados para material de relleno en edición no lineal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No aplica hardware local para la inferencia: los modelos Sora y Sora 2 se ejecutan en la infraestructura de MuAPI y se consumen mediante peticiones HTTP.
- No se requiere VRAM ni GPU en el cliente; basta con conectividad de red y una clave de API de MuAPI.
- No es posible el despliegue con vLLM, llama.cpp, Ollama ni TGI, ya que el repositorio no contiene pesos ni código de inferencia.
- No se proporcionan datos de latencia ni throughput por petición en la documentación disponible; el único dato operativo es el precio por petición según resolución y duración.
- El único requisito de software documentado es la capacidad de realizar peticiones HTTP POST a `https://api.muapi.ai/api/v1`, con ejemplos en `curl`.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El repositorio no incluye datos de rendimiento ni referencias a alternativas, por lo que no es posible establecer una comparación con otros generadores de vídeo.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muapi/Sora-API (guía de integración) | no disponible | no disponible | no disponible | MIT (código de ejemplo) | API de pago en MuAPI |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos ni modelo descargable: es una guía de integración de un servicio de pago, y la inferencia depende por completo de la disponibilidad de la API de MuAPI.
- MuAPI es un servicio independiente y no la API oficial de OpenAI; esto implica dependencias de terceros en cuanto a disponibilidad, latencia y condiciones de servicio.
- La licencia MIT cubre únicamente el código de ejemplo, no los vídeos generados ni el uso del servicio, cuyas condiciones comerciales no se detallan en la model card.
- Los precios indicados se leyeron del endpoint `estimate-cost` el 30 de diciembre de 2026 y pueden cambiar; además, entradas como medios de referencia pueden incrementar el coste.
- Las modalidades de imagen a vídeo de Sora 2 no permiten retratos realistas de personas en el lanzamiento; solo objetos, paisajes, personajes estilizados o escenas.
- El único idioma declarado es inglés (`en`), lo que limita la calidad esperada de prompts y audio en otros idiomas.
- No se documentan sesgos, tasas de alucinación visual ni limitaciones de contenido detalladas, más allá de la restricción mencionada sobre retratos realistas.
- La cobertura de la documentación es parcial: no se detallan límites de tasa, tiempos de espera, formatos de respuesta ni mecanismos de reintento, aspectos críticos para uso en producción.
- El campo `images_list` aparece como obligatorio en `openai-sora-2-image-to-video`, pero la descripción del endpoint se trunca en la información disponible, por lo que no se puede confirmar el resto de campos requeridos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Sora-API
- Página de Sora en MuAPI: https://muapi.ai/sora
- Playground: https://muapi.ai/playground/openai-sora
- Obtención de clave de API: https://muapi.ai/access-keys
