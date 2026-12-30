# Muapi/Meshy-API

## Resumen

Meshy API, publicado en Hugging Face bajo el identificador Muapi/Meshy-API, no es un modelo de pesos abiertos sino una guía de integración para acceder a la API REST alojada de Meshy a través del servicio independiente MuAPI. El repositorio no contiene pesos del modelo y su licencia MIT cubre únicamente el código de ejemplo; el uso de la API es de pago, con precios desde 0,5 dólares por petición según la estimación en vivo del 30 de diciembre de 2026.

El servicio resuelve la generación de modelos 3D a partir de texto o de una a cuatro imágenes de referencia, con control fino sobre topología (quad o triángulo), recuento objetivo de polígonos (100 a 300.000, por defecto 30.000), simetría, remallado, materiales PBR, rigging y animaciones humanoides. Se ofrece en dos generaciones de la familia Meshy: Meshy 6 y Meshy V7, cada una con variantes texto-a-3D, imagen-a-3D y multi-imagen-a-3D.

Es relevante ahora porque expone la capacidad de generación 3D de Meshy mediante una única clave de API, con endpoints REST y soporte declarado de MCP, lo que facilita integrarla en pipelines de assets para videojuegos, e-commerce o prototipado, sin necesidad de infraestructura propia de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (servicio de generacion 3D alojado; no se publica la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos) |
| Idiomas soportados | en |
| Licencia | MIT (cubre solo el codigo de ejemplo; la API es de pago) |
| Formato de pesos | no disponible; formatos de salida: GLB, FBX, OBJ y USDZ |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna ni sobre los datos de entrenamiento de los modelos Meshy 6 y Meshy V7 en la informacion disponible. El repositorio de Hugging Face no incluye pesos, configuraciones de modelo ni tarjetas tecnicas de la red neuronal; se limita a documentar los endpoints, campos de peticion y precios de la API gestionada por MuAPI.

Las unicas caracteristicas tecnicas documentadas son las opciones de generacion expuestas por los endpoints: seleccion de topologia quad o triangular, objetivo de poligonos configurable entre 100 y 300.000, remallado opcional, simetria automatica o manual, materiales PBR opcionales, reconstruccion a partir de multiples vistas (hasta cuatro imagenes), rigging con altura configurable en metros (por defecto 1,7) y animaciones humanoides seleccionables por identificador (0 a 696).

## Capacidades

- Generacion de texto a 3D mediante el endpoint meshy-6-text-to-3d, con prompts de hasta 600 caracteres y modo preview o full.
- Generacion de imagen a 3D a partir de una unica imagen de referencia, con texturizado opcional y poses a-pose o t-pose.
- Reconstruccion multi-vista: de una a cuatro imagenes del mismo objeto para geometrias complejas o asimetricas.
- Control de topologia (quad o triangulo), remallado y recuento de poligonos objetivo entre 100 y 300.000.
- Materiales PBR opcionales y prompt de textura adicional o imagen de textura en las variantes V7.
- Rigging y animaciones humanoides en las variantes V7, con altura de rigging configurable.
- Exportacion en GLB, FBX, OBJ y USDZ.
- Integracion mediante API REST con autenticacion por cabecera x-api-key y, segun las etiquetas del repositorio, soporte de MCP.
- Endpoint de estimacion de coste por peticion antes de lanzar un lote.

## Casos de uso

- Generacion de assets para videojuegos: el endpoint meshy-6-text-to-3d produce mallas listas para juego con topologia quad opcional, recuento de poligonos ajustable y simetria automatica, adecuadas para personajes y props con presupuesto de geometria controlado.
- Prototipado rapido de productos a partir de bocetos: con meshy-6-image-to-3d se convierte una unica foto o render en un GLB texturizado en una llamada, util para revisiones de diseño antes de modelar en CAD.
- Reconstruccion de objetos reales a partir de varias fotos: meshy-6-multi-image-to-3d acepta hasta cuatro vistas para mejorar la geometria en piezas asimetricas o con oclusiones, como mobiliario o piezas de repuesto.
- Personajes riggeados y animados para prototipos: meshy-v7-image-to-3d con enable_rigging y enable_animation genera mallas con esqueleto y accion humana predefinida, reduciendo el tiempo de preparacion en animacion y previsualizacion.
- Catalogos de e-commerce en 3D: generar versiones 3D de productos a partir de fotografia de catalogo para visores web, gracias a la exportacion en GLB y a los materiales PBR opcionales.
- Pipelines automatizados de contenido: la API REST permite encolar generaciones desde scripts o agentes, consultar el resultado por request_id y estimar el coste previo con estimate-cost, lo que facilita el control presupuestario en lotes grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU local: la inferencia se ejecuta en la infraestructura de MuAPI, por lo que el cliente solo necesita conectividad HTTPS.
- Cualquier maquina capaz de enviar peticiones HTTP (incluidos contenedores ligeros, funciones serverless o portatiles) puede consumir la API.
- No aplica VRAM estimada ni modelos recomendados de GPU, ya que no se distribuyen pesos.
- Opciones de despliegue: cliente REST propio, integracion via MCP segun las etiquetas del repositorio; no hay despliegue local con vLLM, llama.cpp, Ollama ni TGI porque los pesos no estan disponibles.
- Latencia y throughput: no disponibles; dependen de la cola del servicio y del modo seleccionado (preview o full, ultra_mode).
- Coste por peticion segun la estimacion en vivo del 30 de diciembre de 2026: 0,5 USD en meshy-6-text-to-3d, meshy-6-image-to-3d y meshy-6-multi-image-to-3d; 1,716 USD en meshy-v7-image-to-3d y meshy-v7-multi-image-to-3d. Las opciones no listadas usan valores por defecto y las entradas como medios de referencia pueden incrementar el coste.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Muapi/Meshy-API (Meshy 6 y V7) | API alojada de texto/imagen a 3D | no disponible | no disponible | no disponible | MIT (solo codigo de ejemplo); API de pago | REST y MCP via MuAPI |
| Meshy oficial | API alojada de texto/imagen a 3D | no disponible | no disponible | no disponible | no disponible | API oficial de Meshy |
| Modelos open source de imagen a 3D | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de parametros, contexto ni rendimiento en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible ejecutar el modelo en local ni auditarlo.
- MuAPI es un servicio independiente y no la API oficial de Meshy; la disponibilidad, precios y resultados dependen de un tercero.
- La licencia MIT cubre solo el codigo de ejemplo, no los modelos ni el servicio; el uso de la API conlleva coste economico por peticion.
- Los precios pueden cambiar y las entradas como medios de referencia pueden incrementar el coste; conviene consultar estimate-cost antes de lanzar lotes grandes.
- El idioma declarado es unicamente ingles, lo que puede limitar la calidad de los prompts en otros idiomas.
- Los prompts de texto a 3D estan limitados a 600 caracteres.
- No se publican datos de sesgos, riesgo de alucinacion geometrica, fidelidad de texturas ni metricas de calidad, por lo que en produccion conviene validar manualmente las mallas generadas.
- No se documentan limites de tasa, politicas de retencion de datos ni acuerdos de nivel de servicio en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Meshy-API
- Meshy en MuAPI: https://muapi.ai/meshy
- Playground (meshy-6-text-to-3d): https://muapi.ai/playground/meshy-6-text-to-3d
- Obtencion de clave de API: https://muapi.ai/access-keys
- Base URL de la API: https://api.muapi.ai/api/v1
