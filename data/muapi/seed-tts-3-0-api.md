# Muapi/Seed-TTS-3.0-API

## Resumen

Seed TTS 3.0 API es un repositorio de Hugging Face publicado por Muapi que documenta el acceso a través de una API REST alojada de pago al modelo de síntesis de voz Seed TTS 3.0 de ByteDance. El repositorio no contiene pesos del modelo: es una guía de integración que cubre los endpoints, los campos de la petición y las voces predefinidas disponibles. Muapi es un servicio independiente y no la API oficial de ByteDance.

El modelo subyacente es un sistema de text-to-speech con 520 voces predefinidas, control de estilo en lenguaje natural, etiquetas de audio en línea y control de velocidad, volumen y tono. Admiten peticiones de hasta 10.000 caracteres y devuelven archivos MP3 u Ogg Opus. Es relevante ahora porque expone una alternativa gestionada para generar audio sin necesidad de infraestructura de inferencia propia, incluyendo un endpoint compatible con flujos de agentes mediante MCP.

La ficha cubre la integración de la API, no los detalles internos del modelo, que no se publican en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo alojado, sin pesos en el repositorio) |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible; entrada de texto de hasta 10.000 caracteres por petición |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | más de 100 idiomas según la documentación de la API, incluidos cantonés y dialectos chinos; la metadato del repositorio declara únicamente inglés (en) |
| Licencia | MIT para el código de ejemplo; pesos y acceso sujetos a términos de servicio del servicio alojado |
| Formato de pesos | no aplica (sin pesos); salida en MP3 u Ogg Opus |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo Seed TTS 3.0 ni sobre su proceso de entrenamiento: el repositorio no publica detalles técnicos de red, datos de entrenamiento, composición del dataset ni técnicas de alineación como RLHF o DPO. El repositorio describe exclusivamente la interfaz del servicio alojado.

La innovación visible desde la API es funcional: 520 voces predefinidas con identificadores por idioma (por ejemplo, sufijos `_en`, `_zh`, `_id`, `_ja`, `_ko`, `_ms`), instrucciones de estilo en lenguaje natural, etiquetas de audio insertadas en el texto y parámetros de control de velocidad, volumen y tono. La API está expuesta en una base URL REST (`https://api.muapi.ai/api/v1`) con un endpoint `POST /seed-tts-3.0` y soporte de MCP.

## Capacidades

- Generación de voz a partir de texto en más de 100 idiomas, incluidos cantonés y dialectos chinos.
- 520 voces predefinidas identificables mediante el campo `voice_id`.
- Instrucciones de estilo en lenguaje natural para controlar la interpretación de la voz.
- Etiquetas de audio en línea dentro del texto de entrada.
- Control de velocidad, volumen y tono.
- Peticiones de hasta 10.000 caracteres por llamada.
- Salida en MP3 u Ogg Opus.
- Integración mediante API REST y soporte de MCP para flujos de agentes.

## Casos de uso

- Narración de contenido en audio: se envía un texto de hasta 10.000 caracteres con una voz y parámetros de velocidad y tono para producir un MP3 listo para un pódcast o un artículo locutado.
- Atención al cliente con respuestas habladas: la API puede convertir respuestas de texto de un chatbot en audio con una voz coherente y etiquetas de estilo para ajustar el tono.
- Localización de audio multilingüe: usar las voces por idioma disponibles (inglés, chino, cantonés, japonés, coreano, indonesio, malayo, tailandés, entre otros) para generar locuciones en varios mercados desde la misma fuente de texto.
- Prototipado de audiolibros y audioguías: dividir el contenido en segmentos de hasta 10.000 caracteres y solicitar una voz concreta para cada personaje o sección.
- Integración en agentes conversacionales mediante MCP: conectar el endpoint a un agente que decida qué decir y delegue la síntesis de voz en la API.
- Generación de audio para vídeo y contenido social: ajustar velocidad, volumen y tono desde los parámetros de la petición para sincronizar locuciones con piezas de duración fija.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU ni VRAM propia: la inferencia se ejecuta en el servicio alojado de Muapi.
- El cliente solo necesita conexión HTTPS a `https://api.muapi.ai/api/v1` y una clave de API obtenida en el panel de Muapi.
- Opciones de despliegue: cualquier lenguaje con cliente HTTP; la API expone un endpoint REST y soporte de MCP. No hay pesos que cargar en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; dependen del servicio gestionado y del tamaño del texto (hasta 10.000 caracteres por petición).
- Coste: facturación por uso según la tarifa vigente de Muapi.

## Comparativa con modelos similares

| Modelo | Tipo de acceso | Voces | Idiomas | Licencia | Pesos disponibles |
|---|---|---|---|---|---|
| Seed TTS 3.0 (vía Muapi) | API REST gestionada, de pago | 520 predefinidas | más de 100 según la API; metadato del repo: en | MIT para el código de ejemplo | No |
| Seed TTS oficial de ByteDance | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos TTS comparables en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos del modelo; cualquier despliegue local o autoalojado de Seed TTS 3.0 no está cubierto por esta guía.
- Muapi es un servicio independiente y no la API oficial de ByteDance; la disponibilidad, el precio y el comportamiento pueden variar y no están garantizados por ByteDance.
- La licencia MIT cubre únicamente el código de ejemplo del repositorio, no el acceso al modelo ni los términos comerciales del servicio alojado.
- Existe una discrepancia entre los idiomas declarados en la metadato del repositorio (solo inglés) y los más de 100 idiomas anunciados en la documentación de la API; conviene verificar la cobertura real por idioma.
- No se publican datos de sesgo, calidad de voz, robustez ante texto difícil (números, siglas, nombres propios) ni métricas objetivas de naturalidad o inteligibilidad.
- El límite de 10.000 caracteres por petición obliga a trocear textos largos y gestionar la concatenación y la coherencia de prosodia entre segmentos.
- El uso en producción depende de la latencia y la disponibilidad del servicio de terceros, sin SLA publicado en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Seed-TTS-3.0-API
- Seed TTS 3.0 en Muapi: https://muapi.ai/seed-tts-api
- Playground: https://muapi.ai/playground/seed-tts-3.0
- Obtención de clave de API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/Seed-TTS-API
