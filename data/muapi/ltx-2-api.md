# Muapi/LTX-2-API

## Resumen
Muapi/LTX-2-API no es un modelo con pesos publicados, sino una guia de integracion para acceder a la familia de modelos de generacion de video a partir de texto LTX (desarrollados por Lightricks) mediante una API REST alojada y de pago operada por Muapi, un servicio independiente que no es la API oficial de Lightricks. El repositorio no contiene checkpoints: incluye unicamente ejemplos y documentacion de los endpoints. La licencia MIT declarada cubre solo el codigo de ejemplo de la integracion.

La API expone seis endpoints con versiones distintas de LTX, como LTX 2.3, LTX 2.5, LTX 2 19B, LTX 2 Pro, LTX 2 Fast y LTX 2.5 Pro. Se trata de modelos de difusion para video (text-to-video) con variantes de hasta 19B parametros y una variante 2.3B optimizada, con soporte de audio sincronizado en las versiones 2.5 y Pro. La relevancia de la ficha esta en documentar el acceso por API, los precios por peticion, los parametros de entrada (resolucion, duracion, aspecto, seed) y los limites de uso, dado que no permite inferencia local.

Es importante senalar que la informacion disponible no incluye detalles tecnicos internos de los modelos (contexto, cuantizacion, datossets de entrenamiento) y que los datos corresponden a la API de Muapi. El precio minimo indicado es de 0,078 USD por peticion en el endpoint `ltx-2-19b-text-to-video` a 480p y 5 segundos.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Difusion text-to-video (detalle interno no disponible); variante 2.3B en LTX 2.3 y variante 19B en LTX 2 19B |
| Parametros totales | 2,3B (LTX 2.3) / 19B (LTX 2 19B); resto de variantes no disponible |
| Parametros activos | No aplica (no consta que sea MoE) |
| Longitud de contexto | No aplica (entrada: prompt de texto; longitud maxima no disponible) |
| Tipos de cuantizacion | No disponible (servicio alojado, sin pesos publicados) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT (cubre solo el codigo de ejemplo; el acceso a la API es de pago) |
| Formato de pesos | No disponible (el repositorio no contiene pesos) |

## Arquitectura y entrenamiento
El repositorio documenta un servicio alojado en `https://api.muapi.ai/api/v1` con endpoints `POST` para cada variante: `ltx-2.3-text-to-video`, `ltx-2.5-text-to-video`, `ltx-2-19b-text-to-video`, `ltx-2-pro-text-to-video`, `ltx-2-fast-text-to-video` y `ltx-2.5-pro-text-to-video`. El campo `prompt` es obligatorio; el resto permite controlar `duration`, `aspect_ratio`, `resolution`, `seed` y, en la variante Pro, `generate_audio`. La variante 2.3 se describe como arquitectura actualizada de 2,3B con mejor consistencia temporal y control de movimiento; la 19B enfatiza estabilidad temporal y claridad conceptual; las 2.5 anaden audio sincronizado nativo y resoluciones hasta 4K.

No se proporcionan datos de entrenamiento (numero de tokens, composicion del dataset, tecnicas de RLHF/DPO), innovaciones internas de atencion ni detalles de decodificacion. La variante Fast se describe como optimizada para generacion en tiempo real o casi real, apoyada en LTX-Video. Tambien se menciona una interfaz basada en MCP, aunque la model card no detalla sus endpoints.

## Capacidades
- Generacion de video a partir de texto (text-to-video) con control de duracion, relacion de aspecto y resolucion.
- Resoluciones disponibles segun endpoint: 480p, 720p y 1080p en LTX 2.3, LTX 2 19B y LTX 2 Pro; 720p a 4K en LTX 2.5.
- Duraciones flexibles: 5–20 segundos en LTX 2.3, LTX 2.5 y LTX 2 19B; 6, 8 o 10 segundos en Pro; 6–12 segundos en Fast.
- Audio sincronizado nativo en LTX 2.5 y en LTX 2 Pro (campo `generate_audio`).
- Generacion de clips cinematicos con movimiento de camara, iluminacion y estilizado.
- Modo Fast para generacion rapida o casi en tiempo real.
- Entrada por prompt en ingles; soporte de `seed` para reproducibilidad en algunas variantes.
- No consta soporte de image-to-video en la documentacion de este repositorio, aunque la descripcion de LTX 2 Pro menciona imagenes como entrada.

## Casos de uso
- Prototipado de conceptos audiovisuales: generar clips cortos a partir de prompts para validar ideas de escenas antes de produccion, usando LTX 2.3 a 480p/720p con coste bajo por peticion (desde 0,65 USD a 480p/5s).
- Produccion de anuncios y contenido para redes sociales: LTX 2.5 permite duraciones de hasta 20 segundos y resoluciones hasta 4K con audio sincronizado, adecuado para piezas verticales 9:16 o 16:9.
- Flujos de trabajo profesionales de edicion: LTX 2 Pro y LTX 2.5 Pro ofrecen audio sincronizado y clips de 6–10 segundos con resolucion 1080p, integrables en pipelines de edicion por timeline mediante llamadas REST.
- Generacion rapida de clips para storyboards y animaticos: LTX 2 Fast con duraciones de 6–12 segundos y precios desde 0,31 USD, optimizado para iteracion rapida.
- Creacion de contenido educativo y visualizacion de conceptos: LTX 2 19B enfatizado en estabilidad temporal y claridad conceptual, con coste minimo de 0,078 USD por peticion a 480p/5s.
- Automatizacion mediante agentes o herramientas MCP: integracion de los endpoints REST en flujos automatizados que generen clips a partir de textos estructurados y controlen coste mediante el endpoint `estimate-cost`.
- Control de costes en produccion: consultar `POST /models/{endpoint}/estimate-cost` antes de lotes grandes para presupuestar peticiones segun resolucion y duracion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- No aplica para inferencia local: el repositorio no contiene pesos y el acceso es exclusivamente mediante API REST alojada por Muapi.
- No se especifican requisitos de VRAM, GPU recomendadas ni compatibilidad con GPU de consumo, ya que el calculo ocurre en la infraestructura de Muapi.
- Opciones de despliegue: llamadas HTTP a `https://api.muapi.ai/api/v1` con clave de API; tambien se menciona integracion via MCP.
- No se dispone de datos de latencia ni throughput. Existen variantes "Fast" descritas como optimizadas para generacion rapida o casi en tiempo real, pero sin cifras concretas.
- Autenticacion: obtencion de API key en `https://muapi.ai/access-keys`.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye benchmarks ni comparativas con otros modelos de generacion de video, ni datos de peso, contexto o rendimiento de alternativas como Sora, Veo, Runway o Kling.

## Limitaciones y advertencias
- El repositorio no contiene pesos: no es posible ejecutar el modelo localmente ni auditar sus datos de entrenamiento.
- Muapi es un servicio independiente; no es la API oficial de Lightricks. La disponibilidad y los precios pueden cambiar.
- La licencia MIT del repositorio cubre solo el codigo de ejemplo, no el modelo subyacente ni el uso de la API, que es de pago.
- Precios por peticion: la informacion indica tarifas desde 0,078 USD hasta 8,58 USD segun endpoint, resolucion y duracion; entradas adicionales como medios de referencia pueden incrementar el coste.
- Idioma de los prompts limitado a ingles segun la metadatos del repositorio.
- Riesgo de alucinacion visual o incoherencia temporal no cuantificado; no hay benchmarks publicados en la informacion disponible.
- No se detallan politicas de sesgo, seguridad de contenido ni limites de tasa de la API; conviene verificarlas antes de uso en produccion.
- La variante LTX 2 Pro menciona entrada de imagen, pero los campos documentados de los endpoints listados solo muestran `prompt` y parametros de generacion, por lo que el soporte exacto de image-to-video no esta confirmado.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Muapi/LTX-2-API
- LTX 2 en Muapi: https://muapi.ai/ltx-2
- Playground: https://muapi.ai/playground/ltx-2.3-text-to-video
- Obtener clave de API: https://muapi.ai/access-keys
