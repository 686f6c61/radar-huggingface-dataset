# Muapi/MiniMax-Hailuo-API

## Resumen

MiniMax Hailuo API es un repositorio de integración publicado por Muapi que documenta el acceso mediante REST API a la familia de modelos MiniMax Hailuo para generación de vídeo a partir de texto (text-to-video) e imagen (image-to-video), además de clonación de voz (text-to-audio). No contiene pesos del modelo: es una guía de uso de un servicio alojado y de pago ofrecido por Muapi, un proveedor independiente que no es la API oficial de MiniMax. La licencia MIT declarada cubre únicamente el código de ejemplo del repositorio.

El recurso resulta relevante porque expone seis endpoints concretos —`minimax-hailuo-02-pro-t2v`, `minimax-hailuo-2.3-pro-t2v`, `minimax-hailuo-02-standard-t2v`, `minimax-hailuo-2.3-standard-t2v`, `minimax-hailuo-2.3-fast` y `minimax-voice-clone`— con precios por petición que van de 0,24 a 1,40 USD según modelo, duración y resolución. Incluye además un servidor MCP remoto y una especificación OpenAPI, lo que facilita la integración en agentes y pipelines.

La información disponible no detalla arquitectura, número de parámetros ni longitud de contexto de los modelos subyacentes, de modo que esta ficha se centra en la interfaz, los parámetros de entrada, los precios y las condiciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (servicio alojado; no se distribuyen pesos) |
| Idiomas soportados | en |
| Licencia | MIT (cubre solo el código de ejemplo; el servicio es de pago) |
| Formato de pesos | no disponible (el repositorio no contiene pesos) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura de los modelos MiniMax Hailuo subyacentes en la documentación disponible: no consta si emplean difusión, transformers sobre latentes, modelos híbridos ni detalles de su entrenamiento (tokens, composición del dataset, RLHF o DPO). Tampoco se especifican innovaciones técnicas como decodificación especulativa o atención lineal.

Lo que sí detalla el repositorio es la capa de servicio: una API REST alojada en `https://api.muapi.ai/api/v1` con endpoints especializados por variante de modelo y calidad (Pro, Standard, Fast; versiones 02 y 2.3), un endpoint de estimación de coste (`/models/{endpoint}/estimate-cost`), un patrón asíncrono de envío y consulta por `request_id` (`/predictions/REQUEST_ID/result`) y un servidor MCP remoto por HTTP con autenticación bearer en `https://api.muapi.ai/mcp`.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) en variantes Pro, Standard y Fast, con duraciones de 6 y 10 segundos según el endpoint.
- Generación de vídeo a partir de imagen (image-to-video) en al menos el endpoint `minimax-hailuo-2.3-fast`, que exige `image_url`.
- Resoluciones configurables: 1080p por defecto en las variantes Pro y 768p por defecto en las Standard y en `minimax-hailuo-2.3-fast`.
- Clonación de voz (`minimax-voice-clone`) a partir de una muestra de audio de referencia (`audio_url`), con selección de modelos de voz (`speech-02-hd`, `speech-02-turbo`, `speech-2.5-hd-preview`, `speech-2.5-turbo-preview`, `speech-2.6-hd`, `speech-2.6-turbo`).
- Controles de calidad de audio: reducción de ruido (`need_noise_reduction`), normalización de volumen (`need_volume_normalization`) y precisión de clonación (`accuracy`, rango 0–1, por defecto 0,7).
- Integración mediante REST API con clave (`x-api-key`) y mediante MCP remoto (streamable HTTP con bearer token), lo que permite invocarlo como herramienta desde agentes compatibles con MCP.
- Ejecución asíncrona por `request_id`, apta para colas y procesamiento por lotes.
- Capacidades de tool calling, razonamiento multi-paso o agentes no disponibles como características del modelo; la integración con agentes se realiza a nivel de transporte MCP.

## Casos de uso

- Prototipado rápido de clips publicitarios: usando `minimax-hailuo-02-standard-t2v` con duración de 6 segundos (0,3 USD por petición) se pueden generar borradores en 768p para validar guiones antes de escalar a variantes Pro en 1080p.
- Producción de piezas cinematográficas para narrativa: `minimax-hailuo-02-pro-t2v` y `minimax-hailuo-2.3-pro-t2v` ofrecen renderizado en 1080p orientado a escenas con profundidad y atmósfera, adecuado para cortometrajes o intros de marca.
- Animación de imágenes fijas existentes: `minimax-hailuo-2.3-fast` acepta `image_url` obligatoria, por lo que permite animar fotografías de producto o ilustraciones ya producidas sin regenerar la escena desde cero.
- Generación de contenido para redes sociales a bajo coste: la combinación de duración de 6 segundos y la variante Fast a 0,24 USD por petición encaja con volúmenes altos de clips cortos donde prima la latencia sobre el acabado cinematográfico.
- Doblaje y locución sintética: `minimax-voice-clone` permite clonar una voz a partir de una muestra de audio y generar nuevas locuciones con control de reducción de ruido y normalización de volumen, útil para audiolibros, vídeos formativos o voces de marca.
- Integración en agentes y asistentes con MCP: registrando el servidor remoto (`claude mcp add --transport http muapi https://api.muapi.ai/mcp`) un asistente puede invocar la generación de vídeo o la clonación de voz como herramientas dentro de un flujo multi-paso.
- Pipelines de generación por lotes con control de coste previo: el endpoint `estimate-cost` permite presupuestar cada petición antes de lanzar trabajos masivos, con precios que oscilan entre 0,24 y 1,40 USD según configuración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

No se dispone de métricas cuantitativas de calidad (FVD, CLIP score, MOS de audio ni comparativas con otros generadores de vídeo). Los únicos datos numéricos publicados son los precios por petición y los parámetros de resolución y duración.

## Requisitos de hardware

- No aplica para inferencia local: el repositorio no contiene pesos y el servicio es una API alojada, por lo que no requiere GPU propia.
- No existe VRAM estimada ni requisito de GPU recomendada en la documentación disponible.
- No cabe plantear despliegue en GPU de consumo (RTX 4090, etc.) porque los modelos no se distribuyen.
- Opciones de despliegue: cliente HTTP/REST desde cualquier lenguaje, el script Python `generate.py` incluido en el repositorio, servidor MCP remoto en `https://api.muapi.ai/mcp` y la especificación `openapi.json` para generar clientes.
- Latencia y throughput no disponibles; el modelo de ejecución es asíncrono (envío de petición y consulta posterior del resultado mediante `request_id`).

## Comparativa con modelos similares

| Aspecto | MiniMax Hailuo API (Muapi) | Modelo local de text-to-video | API oficial de MiniMax |
|---|---|---|---|
| Distribución de pesos | No (solo guía de integración) | Sí (safetensors/GGUF, según modelo) | No (servicio alojado) |
| Licencia del repositorio | MIT (solo código de ejemplo) | Variable según modelo | No aplica |
| Coste | Por petición: 0,24 a 1,40 USD | Coste de hardware propio | No disponible en la información proporcionada |
| Requisitos de hardware | Ninguno local | GPU con VRAM variable | Ninguno local |
| Variantes disponibles | Pro, Standard, Fast; versiones 02 y 2.3 | Depende del modelo | No disponible |
| Clonación de voz incluida | Sí (`minimax-voice-clone`) | No disponible | No disponible |
| Integración MCP | Sí, servidor remoto | No disponible | No disponible |

No se dispone de datos de benchmarks que permitan comparar calidad de salida frente a alternativas.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible ejecutar los modelos localmente ni auditarlos a nivel de arquitectura o datos de entrenamiento.
- Muapi es un proveedor independiente y no la API oficial de MiniMax; la disponibilidad, los precios y el comportamiento pueden cambiar sin relación con el proyecto original.
- La licencia MIT cubre únicamente el código de ejemplo y no otorga derechos sobre los modelos ni sobre las salidas generadas.
- Las salidas deben cumplir los términos de Muapi y la legislación aplicable; no se detallan restricciones específicas de uso comercial más allá de esa cláusula.
- Los precios indicados se leyeron del endpoint `estimate-cost` el 30 de diciembre de 2026 y pueden variar; además, entradas como medios de referencia pueden incrementar el coste, por lo que conviene consultar antes de ejecuciones grandes.
- El único idioma declarado es inglés (`en`).
- No hay información sobre sesgos, riesgo de alucinación en las descripciones generadas ni límites de longitud de prompt; el campo `prompt` no especifica máximo.
- No hay datos de benchmarks ni de calidad objetiva, por lo que la evaluación depende de pruebas propias.
- El campo `image_url` es obligatorio en `minimax-hailuo-2.3-fast`, lo que impide usar ese endpoint solo con texto.
- `custom_voice_id` es obligatorio en `minimax-voice-clone`, de modo que la clonación no funciona sin un identificador de voz previo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/MiniMax-Hailuo-API
- MiniMax Hailuo en MuAPI: https://muapi.ai/minimax-hailuo
- Playground: https://muapi.ai/playground/minimax-hailuo-02-pro-t2v
- Obtención de clave API: https://muapi.ai/access-keys
- Servidor MCP remoto: https://api.muapi.ai/mcp
- Base de la API REST: https://api.muapi.ai/api/v1
- Código de ejemplo Python: `generate.py` (en el repositorio)
- Configuración MCP para Cursor: `mcp_config.json` (en el repositorio)
- Especificación OpenAPI: `openapi.json` (en el repositorio)
