# Muapi/Gemini-TTS-API

## Resumen

`Muapi/Gemini-TTS-API` no es un modelo con pesos publicados, sino una guia de integracion para acceder mediante una clave unica al servicio alojado de texto a voz de Gemini a traves de la API REST de MuAPI. El repositorio lo mantiene MuAPI, un proveedor independiente que no tiene relacion oficial con Google, y expone cuatro rutas: `gemini-2-5-pro-tts`, `gemini-3-1-flash-tts`, `gemini-3-8-flash-tts` y `gemini-3-8-flash-lite-tts`. Segun la documentacion del autor, estas rutas permiten generar voz multi-hablante con control de voz, acento, estilo emocional y ritmo, ademas de contexto de escena y temperatura ajustable.

La relevancia de esta ficha es funcional: sirve para evaluar la integracion con Gemini TTS sin ejecutar inferencia local. El autor indica explicitamente que no contiene pesos, que es un servicio de pago y que la licencia MIT cubre solo el codigo de ejemplo. El repositorio incluye un ejemplo de Python para enviar y consultar la peticion, un servidor MCP remoto y un esquema OpenAPI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (servicio alojado de texto a voz; el repositorio no incluye pesos ni detalle arquitectonico) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no aplica; no es un MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (inferencia remota; no aplica al repositorio) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT (solo el codigo de ejemplo; el servicio lo rige el contrato de MuAPI) |
| Formato de pesos | no disponible (no se distribuyen pesos) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna, el numero de parametros ni el proceso de entrenamiento de los modelos Gemini TTS accesibles a traves de estas rutas. El repositorio es una capa de integracion REST sobre una API tercerizada: define base URL `https://api.muapi.ai/api/v1`, endpoints, campos de peticion y un flujo de envio y consulta asincrona con `request_id`.

Los campos aceptados por las cuatro rutas son los mismos: `speakers` y `dialogue_turns` obligatorios, `scene`, `sample_context` y `temperature` opcionales (rango 0 a 2, valor por defecto 1). Existe un servidor MCP remoto en `https://api.muapi.ai/mcp` con transporte streamable HTTP y autenticacion Bearer, pensado para integrar la generacion de voz en agentes y clientes compatibles con MCP.

## Capacidades

- Generacion de audio de texto a voz y de dialogo a voz con multiples hablantes mediante `speakers` y `dialogue_turns`.
- Control por hablante de voz, acento, estilo emocional y ritmo, segun la descripcion de los endpoints.
- Ajuste de temperatura entre 0 y 2 para modular la variacion de la salida.
- Soporte opcional de contexto de escena (`scene`) y de contexto de muestra (`sample_context`).
- Integracion asincrona mediante `request_id` y consulta posterior del resultado.
- Integracion con agentes y herramientas a traves del servidor MCP remoto.
- Documentacion de la API en OpenAPI (`openapi.json`) y ejemplo en Python (`generate.py`).
- No se documentan capacidades de reconocimiento de voz, traduccion, vision ni clonacion de voz.

## Casos de uso

- Locucion de produccion en ingles: la ruta `gemini-2-5-pro-tts` se describe como opcion premium para audio multi-hablante de alta fidelidad, adecuada para piezas que requieren calidad de estudio.
- Dialogos de personajes en videojuegos o audiolibros: los campos `speakers` y `dialogue_turns` permiten asignar una voz distinta a cada personaje y controlar acento y estilo emocional.
- Narracion de alto volumen: `gemini-3-8-flash-lite-tts` se presenta como la ruta de mayor rendimiento y menor coste, orientada a voz en off y narracion con presupuesto ajustado.
- Asistentes de voz en tiempo real: la ruta Flash Lite se describe con baja latencia, lo que encaja en respuestas conversacionales donde el tiempo hasta el primer audio resulta critico.
- Integracion en agentes MCP: un cliente compatible con MCP puede invocar el servidor remoto para generar voz dentro de flujos multi-paso sin implementar el cliente REST a mano.
- Generacion automatizada de audio en pipelines: el patron de envio y consulta por `request_id` permite encolar trabajos y recuperar el resultado desde un proceso en segundo plano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MOS, WER, RNA ni latencias medidas para ninguna de las cuatro rutas.

## Requisitos de hardware

- No aplica en local: no se distribuyen pesos y la inferencia se ejecuta en la infraestructura de MuAPI.
- No se requiere VRAM. Solo se necesita conectividad HTTPS al endpoint `https://api.muapi.ai/api/v1` con una clave en la cabecera `x-api-key`.
- Para el servidor MCP remoto basta un cliente MCP con soporte de streamable HTTP y token Bearer.
- GPUs recomendadas: no disponible; no existe requisito de GPU para el consumidor del servicio.
- Opciones de despliegue: cliente HTTP propio, el ejemplo `generate.py` del repositorio, o cualquier cliente MCP compatible (la documentacion muestra configuracion para Claude y Cursor).
- Latencia y throughput: no disponibles de forma cuantitativa. La model card describe la ruta Lite como de baja latencia y alto rendimiento, sin cifras.

## Comparativa con modelos similares

| Criterio | Muapi/Gemini-TTS-API | Google Gemini TTS oficial | Modelos TTS locales (p. ej. Piper, Coqui XTTS) |
|---|---|---|---|
| Tipo | Integracion REST sobre servicio alojado | API oficial del proveedor del modelo | Pesos descargables |
| Pesos en el repositorio | No | No | Si |
| Idiomas | Ingles | no disponible en esta ficha | Habitualmente multiples |
| Licencia | MIT solo para el codigo de ejemplo; el servicio es de pago | Regida por los terminos de Google | MIT, Apache 2.0 o similares segun proyecto |
| Coste | Por uso | Por uso | Coste de hardware |
| Control de voz y emocion | Voz, acento, estilo emocional y ritmo por hablante | no disponible en esta ficha | Variable |
| Soporte MCP | Si (servidor remoto) | no disponible en esta ficha | No |
| Benchmarks publicados | No disponible | No disponible | Depende del proyecto |

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es ejecutable en local ni apto para evaluaciones offline.
- MuAPI es un servicio independiente y no la API oficial de Google; el autor lo advierte explicitamente.
- El servicio es de pago y se factura por uso; la licencia MIT no cubre el acceso al modelo, solo el codigo de ejemplo.
- La tarjeta solo declara soporte de ingles; no se documentan otros idiomas.
- No se publican datos de arquitectura, contextos, latencias ni metricas de calidad, por lo que la evaluacion tecnica queda limitada a la interfaz de la API.
- Al tratarse de voz sintetica, existe riesgo de uso indebido (suplantacion, desinformacion); la model card indica que las salidas deben seguir los terminos de MuAPI y la legislacion aplicable.
- No se describe ningun mecanismo de clonacion de voz ni de identificacion de voces; cualquier expectativa en ese sentido no esta respaldada por la documentacion.
- Dependencia operativa de un tercero: cambios de precio, rutas o limites de velocidad afectarian a produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Gemini-TTS-API
- Gemini TTS en MuAPI: https://muapi.ai/gemini-tts
- Playground: https://muapi.ai/playground/gemini-2-5-pro-tts
- Claves de API: https://muapi.ai/access-keys
- Servidor MCP remoto: https://api.muapi.ai/mcp
- Base URL de la API: https://api.muapi.ai/api/v1
