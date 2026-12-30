# Muapi/Vidu-API

## Resumen

Muapi/Vidu-API no es un modelo con pesos publicados, sino una guía de integración para la API REST alojada de MuAPI, un servicio independiente que da acceso a los modelos generativos Vidu (texto a vídeo y texto a imagen) con una única clave. El repositorio de Hugging Face no contiene pesos: su licencia MIT cubre únicamente el código de ejemplo y la documentación, mientras que el uso del modelo subyacente se factura por petición a través de la plataforma de MuAPI.

La oferta abarca tres generaciones de la familia Vidu: Vidu 2.0 (`vidu-v2.0-t2v`), orientada a calidad visual mejorada y soporte de flujos de trabajo con múltiples resoluciones; Vidu Q2, con variantes Pro, Turbo y texto a imagen (`vidu-q2-pro-text-to-video`, `vidu-q2-turbo-text-to-video`, `vidu-q2-text-to-image`); y Vidu Q3, con variantes Pro y Turbo (`vidu-q3-pro-text-to-video`, `vidu-q3-turbo-text-to-video`), que añaden coherencia temporal, precisión de movimiento y resoluciones de hasta 1080p.

Su relevancia práctica reside en que permite generar clips de vídeo de 1 a 4 segundos (hasta 8 en Q2 Pro) desde texto con precios que arrancan en 0,035 USD por petición en el tramo Turbo a 360p, sin necesidad de infraestructura GPU propia. La API es accesible mediante REST y ofrece soporte de MCP, lo que facilita integrarla en agentes y pipelines automatizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (servicio de API alojado; no se publica arquitectura del modelo) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (inferencia gestionada en servidor) |
| Idiomas soportados | Ingles (según metadatos del repositorio) |
| Licencia | MIT (cubre únicamente el código de ejemplo; el modelo subyacente es un servicio de pago) |
| Formato de pesos | No disponible (el repositorio no contiene pesos) |
| Interfaz de acceso | REST API en `https://api.muapi.ai/api/v1`, con soporte MCP |
| Precio | Desde 0,035 USD por petición (Vidu Q3 Turbo, 360p, 1 segundo) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura de los modelos Vidu subyacentes ni sobre sus datos de entrenamiento, número de tokens, composición del dataset o métodos de alineación como RLHF o DPO. El repositorio Muapi/Vidu-API es exclusivamente una guía de integración de una API REST alojada en `https://api.muapi.ai/api/v1`; no incluye pesos, código de inferencia ni documentación técnica del modelo.

La característica técnica destacable desde el punto de vista del integrador es la exposición de seis endpoints diferenciados según la generación y gama del modelo:

| Endpoint | Función |
|---|---|
| `POST /vidu-v2.0-t2v` | Vidu 2.0 texto a vídeo, múltiples resoluciones |
| `POST /vidu-q2-pro-text-to-video` | Vidu Q2 Pro texto a vídeo, hasta 1080p |
| `POST /vidu-q3-pro-text-to-video` | Vidu Q3 Pro texto a vídeo, la gama de mayor fidelidad visual |
| `POST /vidu-q2-turbo-text-to-video` | Vidu Q2 Turbo texto a vídeo, orientado a velocidad y coste |
| `POST /vidu-q3-turbo-text-to-video` | Vidu Q3 Turbo texto a vídeo, rápido y económico |
| `POST /vidu-q2-text-to-image` | Vidu Q2 texto a imagen (1k, 2k y 4k) |

Existe además un endpoint de estimación de coste (`/models/{modelo}/estimate-cost`) que devuelve el precio antes de lanzar una petición.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) en las generaciones 2.0, Q2 y Q3, con variantes Pro y Turbo.
- Generación de imágenes cinematográficas a partir de texto (text-to-image) con Vidu Q2, en resoluciones de 1k, 2k y 4k.
- Control de resolución de salida: 360p, 540p, 720p y 1080p en los modelos Q3; 720p y 1080p en los Q2; 1080p por defecto en Vidu 2.0.
- Control de duración: 1 a 4 segundos en los endpoints documentados de Q3 y Vidu 2.0; 2 a 8 segundos en Q2 Pro (valor por defecto 5).
- Control de relación de aspecto: 16:9, 9:16 y 1:1 en Q2 Pro (por defecto 16:9).
- Opciones adicionales en Q2 Pro: banda sonora de fondo (`bgm`, por defecto `false`) y amplitud de movimiento (`movement_amplitude`: `auto`, `small`, `medium`, `large`).
- Acceso mediante API REST con una sola clave y soporte de MCP para integración en agentes.
- Estimación de coste previa a la generación mediante el endpoint `estimate-cost`.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión por entrada ni modo de pensamiento.

## Casos de uso

- **Storyboards y previsualización ágil:** usar `vidu-q3-turbo-text-to-video` a 360p o 540p con duraciones de 1 a 2 segundos (0,035-0,08 USD por petición) para iterar rápidamente sobre ideas visuales antes de generar versiones finales en Q3 Pro a 1080p.
- **Contenido para redes sociales en formato vertical:** `vidu-q2-pro-text-to-video` admite `aspect_ratio: 9:16` con duraciones de 2 a 8 segundos y opción de música de fondo (`bgm: true`), lo que permite generar clips directamente en formato de historia o reel.
- **Tomas de héroe y secuencias narrativas:** `vidu-q3-pro-text-to-video` a 1080p con 4 segundos de duración (0,64 USD) está pensado para planos que exigen máxima fidelidad visual, coherencia temporal y precisión de movimiento a partir de texto puro.
- **Producción de alto volumen a coste controlado:** `vidu-q2-turbo-text-to-video` ofrece 720p durante 2-3 segundos por 0,06 USD, adecuado para catálogos, pruebas A/B de creatividades o cortes sociales donde la velocidad y el coste pesan más que el acabado.
- **Generación de stil frames y cabeceras:** `vidu-q2-text-to-image` produce imágenes cinematográficas en 1k, 2k o 4k (0,04-0,06 USD) con profundidad atmosférica e iluminación expresiva, útil para miniaturas, fondos o key art.
- **Integración en agentes y automatizaciones:** el soporte de MCP y la API REST permiten que un agente llame al endpoint de estimación de coste y después al de generación dentro de un flujo multi-paso, por ejemplo para construir vídeos a partir de guiones generados por un LLM.
- **Pipelines de aprobación con control de gasto:** invocar `POST /models/{endpoint}/estimate-cost` antes de cada generación permite presupuestar lotes grandes y evitar sorpresas, ya que los precios varían según resolución y duración.
- **Pruebas de concepto sin infraestructura GPU:** al ser una API alojada, un equipo puede validar ideas de vídeo generativo sin aprovisionar GPUs ni gestionar pesos, pagando solo por petición.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No se requiere hardware propio: la inferencia se ejecuta en los servidores de MuAPI y se accede mediante llamadas HTTP a `https://api.muapi.ai/api/v1`.
- No aplica VRAM, GPU recomendada ni opciones de despliegue local como vLLM, llama.cpp, Ollama o TGI, ya que el repositorio no contiene pesos.
- Los requisitos de red se limitan a conectividad HTTPS y una clave de API obtenida en `https://muapi.ai/access-keys`.
- No se documentan latencias ni throughput estimados por petición; el único dato operativo disponible es el precio por combinación de resolución y duración.
- El coste por petición oscila entre 0,035 USD (Q3 Turbo, 360p, 1 segundo) y 0,64 USD (Q3 Pro, 1080p, 4 segundos), además de 0,6 USD para Vidu 2.0 con duración 4.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de arquitectura de los modelos subyacentes que permitan una comparación técnica fiable. La comparación se limita a los servicios expuestos en este repositorio:

| Servicio | Tipo | Resoluciones | Duración | Precio mínimo documentado | Idiomas | Licencia |
|---|---|---|---|---|---|---|
| Vidu 2.0 (`vidu-v2.0-t2v`) | Texto a vídeo | 1080p (por defecto) | 4 s | 0,6 USD | Inglés | MIT (solo código de ejemplo) |
| Vidu Q2 Pro | Texto a vídeo | 720p, 1080p | 2-8 s | 0,125 USD | Inglés | MIT (solo código de ejemplo) |
| Vidu Q2 Turbo | Texto a vídeo | 720p, 1080p | 2-5 s | 0,06 USD | Inglés | MIT (solo código de ejemplo) |
| Vidu Q3 Pro | Texto a vídeo | 360p, 540p, 720p, 1080p | 1-4 s | 0,05 USD | Inglés | MIT (solo código de ejemplo) |
| Vidu Q3 Turbo | Texto a vídeo | 360p, 540p, 720p, 1080p | 1-4 s | 0,035 USD | Inglés | MIT (solo código de ejemplo) |
| Vidu Q2 Text-to-Image | Texto a imagen | 1k, 2k, 4k | No aplica | 0,04 USD | Inglés | MIT (solo código de ejemplo) |

No hay información disponible sobre modelos alternativos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni código de inferencia: es una guía de integración de un servicio de pago, y la licencia MIT solo cubre el código de ejemplo, no el modelo subyacente.
- MuAPI es un servicio independiente y no la API oficial de Vidu; la calidad, disponibilidad y condiciones del servicio dependen de MuAPI.
- Los precios pueden cambiar y los campos no listados en las tablas de precios se facturan según sus valores por defecto; las entradas adicionales como medios de referencia pueden incrementar el coste.
- No se documentan sesgos conocidos, tasas de alucinación visual ni evaluaciones de seguridad del contenido generado.
- Los idiomas soportados se limitan al inglés según los metadatos; no se describe comportamiento multilingüe.
- El ajuste de duración y resolución es acotado por endpoint (por ejemplo, Q3 Pro permite 1-4 segundos y Vidu 2.0 solo 4 segundos en la tabla de precios), lo que limita la flexibilidad en comparación con un despliegue propio.
- No se especifican límites de tasa, disponibilidad (SLA) ni política de retención de datos de las peticiones.
- No hay datos de arquitectura, entrenamiento ni benchmarks que permitan evaluar el rendimiento real de los modelos Vidu subyacentes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Vidu-API
- Vidu en MuAPI: https://muapi.ai/vidu
- Playground de Vidu 2.0 texto a vídeo: https://muapi.ai/playground/vidu-v2.0-t2v
- Obtención de clave de API: https://muapi.ai/access-keys
- Base URL de la API: https://api.muapi.ai/api/v1
