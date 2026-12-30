# Muapi/AI-3D-Model-API

## Resumen

Muapi/AI-3D-Model-API no es un modelo de IA en sentido estricto: es un repositorio de integracion que documenta el acceso, a traves de una API REST alojada y de pago operada por MuAPI, a varios modelos de generacion 3D de terceros (Tripo3D H3.1, Meshy V7, Meshy 6 y Seed3D 3.0) en tareas de image-to-3D y text-to-3D. El autor del repositorio es Muapi, un intermediario independiente que no desarrolla los modelos subyacentes ni publica sus pesos.

El problema que aborda es la orquestacion de conversiones de imagen o texto a malla 3D con texturas PBR, topologia seleccionable y exportacion en multiples formatos, exponiendo un unico punto de entrada (`https://api.muapi.ai/api/v1`) con una sola clave de API y tarifas por peticion que van de 0,2 a 1,716 USD segun el endpoint. Resulta relevante para equipos que necesitan generar activos 3D sin desplegar infraestructura propia de inferencia.

El repositorio no contiene pesos, no tiene pipeline de inferencia local (`inference: false`) y su licencia MIT cubre unicamente el codigo de ejemplo. Los datos tecnicos de arquitectura, parametros, entrenamiento y contexto de los modelos subyacentes no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (API alojada de terceros; modelos subyacentes Tripo3D H3.1, Meshy V7, Meshy 6 y Seed3D 3.0) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (prompts de texto limitados a 600-1024 caracteres segun endpoint) |
| Tipos de cuantizacion | no disponible (inferencia solo en servidor) |
| Idiomas soportados | ingles |
| Licencia | MIT (solo codigo de ejemplo; el servicio API es de pago y propietario) |
| Formato de pesos | no disponible; formatos de salida 3D: GLB, OBJ, USD, USDZ, FBX, 3MF, STL |
| Tipo de tarea | image-to-3D y text-to-3D |
| Transporte de acceso | REST API y MCP |
| Tarifa por peticion | 0,20 USD (tripo3d-h31-text-to-3d) a 1,716 USD (meshy-v7-image-to-3d) |
| Descargas / likes en Hugging Face | 0 / 0 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura de los modelos subyacentes, el numero de tokens de entrenamiento, la composicion de los datasets ni el uso de RLHF o DPO. El repositorio opera como capa de integracion: recibe parametros JSON por endpoint y devuelve una malla 3D generada por el servicio remoto.

Los elementos tecnicos documentados son los parametros de control de cada endpoint: calidad de textura y geometria (`standard`/`detailed`), materiales PBR opcionales, topologia en quads o triangulos, limites de caras entre 1.000 y 2.000.000, remallado, simetria, rigging con altura en metros, animacion humanoide con identificadores de accion de 0 a 696, y para Seed3D 3.0 la entrada de hasta seis vistas (frontal, trasera, izquierda, derecha, superior e inferior), cinco niveles de calidad geometrica, texturas 4K u 8K y siete formatos de exportacion.

## Capacidades

- Generacion de modelos 3D texturizados a partir de una sola imagen (image-to-3D) mediante Tripo3D H3.1, Meshy V7 y Seed3D 3.0.
- Generacion de modelos 3D a partir de texto (text-to-3D) mediante Tripo3D H3.1 y Meshy 6, con prompt y prompt negativo de hasta 1024 caracteres (600 en Meshy 6).
- Reconstruccion multivista con Seed3D 3.0 usando hasta seis imagenes de referencia.
- Materiales PBR opcionales y texturas de hasta 4K/8K.
- Control de topologia (quads o triangulos), limite de poligonos entre 100 y 300.000, remallado y simetria.
- Rigging de personajes (`enable_rigging`, altura configurable de 0,1 a 1,7 m por defecto) y animaciones humanoides con 697 acciones posibles.
- Exportacion en GLB, OBJ, USD, USDZ, FBX, 3MF y STL.
- Exposicion como REST API con clave unica y soporte MCP para integracion con agentes.
- No incluye capacidades de lenguaje natural conversacional, vision general ni tool calling en sentido LLM: el servicio se limita a la generacion 3D.

## Casos de uso

- Generacion de assets para videojuegos: Meshy 6 y Tripo3D H3.1 permiten producir props y personajes con topologia en quads y un limite de poligonos ajustable, con salida directa en FBX o GLB lista para motores como Unity o Unreal.
- Visualizacion de producto en comercio electronico: a partir de una fotografia del articulo, Tripo3D H3.1 genera una malla texturizada en modo `detailed` que se puede embeber en un visor web 3D en formato GLB.
- Prototipado rapido de personajes: Meshy V7 admite rigging con `rigging_height_meters` y animacion humanaide con seleccion de `animation_action_id`, util para animaticos y pruebas de direccion.
- Reconstruccion de objetos fisicos con multiples vistas: Seed3D 3.0 procesa hasta seis fotografias y permite salida en USDZ, adecuada para catalogos de AR en dispositivos Apple.
- Impresion 3D: la exportacion a STL o 3MF con control de `face_limit` y `geometry_detail` (`micro` o `smooth`) permite preparar mallas para fabricacion aditiva.
- Pipelines automatizados de contenido: el endpoint REST, con estimacion de coste previa (`/estimate-cost`), se puede integrar en flujos batch que generen variantes de un mismo activo usando `model_seed` y `texture_seed`.
- Agentes y herramientas MCP: la etiqueta `mcp` indica compatibilidad con servidores MCP, lo que permite exponer la generacion 3D como herramienta a un agente externo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU local: la inferencia se ejecuta en los servidores de MuAPI (`inference: false` y sin pesos publicados).
- No aplica el calculo de VRAM por cuantizacion; el coste se mide en dolares por peticion (0,20-1,716 USD por defecto segun endpoint, con recargos potenciales por entradas como medios de referencia).
- No aplica despliegue con vLLM, llama.cpp, Ollama ni TGI: el unico modo de uso documentado es la llamada HTTP a `https://api.muapi.ai/api/v1` con cabecera `x-api-key`.
- La latencia y el throughput no estan documentados en la informacion disponible.
- Requiere conectividad de red y una clave de API obtenida en `https://muapi.ai/access-keys`.

## Comparativa con modelos similares

| Aspecto | Muapi/AI-3D-Model-API | Tripo3D H3.1 (via MuAPI) | Meshy V7 (via MuAPI) | Seed3D 3.0 (via MuAPI) |
|---|---|---|---|---|
| Tipo | Repositorio de integracion / API | Endpoint image-to-3D y text-to-3D | Endpoint image-to-3D | Endpoint image-to-3D multivista |
| Pesos publicados | No | No | No | No |
| Entradas | REST / MCP | Imagen o texto (hasta 1024 caracteres) | Imagen | Hasta seis imagenes |
| PBR | Configurable por endpoint | Opcional | Opcional | Opcional |
| Formatos de salida | GLB, OBJ, USD, USDZ, FBX, 3MF, STL (segun endpoint) | no disponible | no disponible | GLB, OBJ, USD, USDZ, FBX, 3MF, STL |
| Rigging y animacion | Solo en Meshy V7 | No documentado | Si (697 acciones) | No documentado |
| Precio por peticion | 0,20-1,716 USD | 0,30 USD (imagen), 0,20 USD (texto) | 1,716 USD | 0,504 USD |
| Licencia | MIT (solo codigo de ejemplo) | Propietaria, via API de pago | Propietaria, via API de pago | Propietaria, via API de pago |

Necesidades comparativas fuera del ecosistema MuAPI: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni codigo de inferencia: no es posible ejecutar los modelos en local.
- MuAPI es un servicio independiente y no la API oficial de los creadores de los modelos; la disponibilidad, los precios y el comportamiento pueden cambiar sin aviso.
- Las tarifas indicadas fueron leidas del endpoint `estimate-cost` el 30 de diciembre de 2026 y pueden variar; las entradas de referencia (imagenes) pueden incrementar el coste.
- La licencia MIT cubre unicamente el codigo de ejemplo, no el uso del servicio ni los activos generados, cuyas condiciones no se detallan.
- Solo se declara soporte de ingles; los prompts en castellano no tienen garantia documentada.
- Los prompts de texto estan limitados a 1024 caracteres (Tripo3D) y 600 caracteres (Meshy 6).
- No hay datos publicados de calidad objetiva (benchmarks) que permitan comparar la fidelidad geometrica o textural entre endpoints.
- No se documentan politicas de privacidad sobre las imagenes enviadas ni retencion de datos; relevante si se procesan fotografias de productos o personas.
- Riesgo de resultados inconsistentes entre llamadas si no se fijan `model_seed`, `texture_seed` o `seed`; la generacion 3D desde una sola vista puede producir geometria ambigua en la cara no visible.
- Uso comercial sujeto a los terminos del servicio MuAPI y a los terminos de cada proveedor subyacente, no especificados en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Muapi/AI-3D-Model-API
- AI 3D Model en MuAPI: https://muapi.ai/playground/tripo3d-h31-image-to-3d
- Playground: https://muapi.ai/playground/tripo3d-h31-image-to-3d
- Claves de API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/AI-3D-Model-API
