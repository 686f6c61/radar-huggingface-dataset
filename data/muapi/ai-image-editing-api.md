# Muapi/AI-Image-Editing-API

## Resumen

Muapi/AI-Image-Editing-API no es un modelo de IA con pesos publicados, sino una guia de integracion para una API REST alojada y de pago gestionada por MuAPI, un servicio independiente que actua como intermediario de varios modelos de edicion de imagen de terceros (Nano Banana 2 Edit de Google DeepMind, GPT Image 2, Seedream 5.0 Pro Edit de ByteDance, Flux-2-Pro Edit y Qwen 3.0 Image to Image). El repositorio de Hugging Face no contiene checkpoints, tokenizadores ni configuraciones: solo documentacion, ejemplos de llamadas y codigo de cliente bajo licencia MIT.

La propuesta de valor es unificar el acceso a cinco motores de edicion imagen-a-imagen bajo una sola clave, un unico formato de peticion (`prompt` + `images_list`) y un esquema de sondeo de resultados (`request_id`), con precios por peticion que van desde 0,025 USD hasta 0,18 USD segun modelo, resolucion y calidad. El pipeline declarado es `image-to-image` y el unico idioma listado es ingles.

Es relevante ahora porque permite evaluar y comparar rapidamente varios modelos de edicion de imagen de frontera sin desplegar infraestructura propia, y porque expone un endpoint MCP para integrar la edicion de imagenes en agentes. No obstante, cualquier evaluacion tecnica del modelo subyacente (arquitectura, parametros, contexto) queda fuera del alcance del repositorio, que no publica esos datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene pesos; agrega varios modelos de terceros via API) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (inferencia remota; no hay pesos que cuantizar) |
| Idiomas soportados | en |
| Licencia | MIT (cubre unicamente el codigo de ejemplo; los modelos subyacentes tienen licencias propias no indicadas) |
| Formato de pesos | no disponible (no se distribuyen pesos) |

| Parametro | Valor |
|---|---|
| ID en Hugging Face | Muapi/AI-Image-Editing-API |
| Pipeline declarado | image-to-image |
| Inferencia en HF | false |
| URL base de la API | `https://api.muapi.ai/api/v1` |
| Autenticacion | cabecera `x-api-key` |
| Endpoints documentados | `nano-banana-pro-edit`, `gpt-image-2-image-to-image`, `seedream-5.0-pro-edit`, `flux-2-pro-edit`, `qwen3-image-to-image` |
| Precio minimo por peticion | 0,025 USD (GPT Image 2, 1K, calidad low) |
| Precio maximo por peticion | 0,18 USD (Nano Banana 2 Edit, 4K) |
| Tamano de `images_list` | hasta 3 imagenes en `qwen3-image-to-image`; hasta 16 en `gpt-image-2-image-to-image` |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-30 |

## Arquitectura y entrenamiento

No disponible. El repositorio es una guia de integracion, no una model card de un modelo entrenado: no describe arquitectura, numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion como RLHF o DPO, ni innovaciones tecnicas propias. El autor declara explicitamente que el repositorio no contiene pesos y que MuAPI es un servicio independiente, no la API oficial de los creadores de los modelos.

La unica informacion arquitectonica indirecta aparece en las descripciones de los endpoints: Nano Banana 2 Edit se presenta como modelo de edicion de imagen desarrollado por Google DeepMind, sucesor de Nano Banana (tambien conocido como Gemini 2.5 Flash Image), con capacidades de edicion mejoradas y mayor resolucion; Seedream 5.0 Pro Edit se atribuye a ByteDance y se describe con mayor fidelidad de renderizado, razonamiento visual mas profundo y control tipografico mas fino, con salida de hasta 2K; Flux-2-Pro Edit se orienta a preservar iluminacion, estilo, atmosfera y composicion al modificar objetos o materiales; GPT Image 2 acepta hasta 16 imagenes de entrada; y Qwen 3.0 Image to Image se describe con preservacion precisa de estilo y contenido. Ninguno de estos datos viene acompanado de cifras verificables.

## Capacidades

- Edicion de imagen a partir de una o varias imagenes de referencia mas una instruccion en lenguaje natural (`prompt`).
- Transferencia de estilo, reemplazo de objetos, cambio de materiales y ajuste de elementos del entorno (segun las descripciones de los endpoints).
- Control de relacion de aspecto: `1:1`, `3:4`, `4:3`, `9:16`, `16:9`, `3:2`, `2:3`, `5:4`, `4:5` y `21:9` segun el endpoint, con `auto` disponible en algunos.
- Control de resolucion de salida: 1K, 2K y 4K segun el endpoint.
- Nivel de calidad configurable (`low`, `medium`, `high`) unicamente en `gpt-image-2-image-to-image`.
- Parametro `prompt_extend` (por defecto `true`) y `negative_prompt` (hasta 5000 caracteres) solo en `qwen3-image-to-image`; `prompt` limitado a 800 caracteres en ese mismo endpoint.
- Formato de salida `png` o `jpeg` en `qwen3-image-to-image`.
- Acceso mediante REST API con patron asincrono de envio y sondeo (`POST` al endpoint + `GET /predictions/{REQUEST_ID}/result`).
- Endpoint MCP mencionado en las etiquetas, orientado a integrar la edicion en agentes.
- Consulta de coste previa mediante el endpoint `estimate-cost`.
- Capacidades agenticas, tool calling, razonamiento multi-paso, vision sobre texto, audio o codigo: no disponibles como caracteristicas declaradas del servicio en la informacion proporcionada.

## Casos de uso

- Prototipado rapido de pipelines de edicion: lanzar una misma instruccion contra los cinco endpoints (`nano-banana-pro-edit`, `gpt-image-2-image-to-image`, `seedream-5.0-pro-edit`, `flux-2-pro-edit`, `qwen3-image-to-image`) para comparar calidad percibida antes de decidir un motor, con coste por peticion conocido de antemano via `estimate-cost`.
- Generacion de variantes de producto en comercio electronico: usar `flux-2-pro-edit` o `seedream-5.0-pro-edit` con `images_list` para cambiar materiales, fondos o iluminacion preservando la composicion original, en resolucion 2K.
- Maquetacion de piezas para redes sociales: fijar `aspect_ratio` en `9:16`, `16:9` o `1:1` por endpoint para producir formatos de historia, video horizontal o cuadrado sin reencuadres manuales.
- Integracion en asistentes conversacionales mediante el endpoint MCP: el agente recibe una imagen del usuario, formula un `prompt` de edicion y delega la generacion en la API, sondeando `predictions/{REQUEST_ID}/result` hasta obtener el resultado.
- Automatizacion de lotes editoriales: scripts en Python (ejemplo `generate.py`) que recorren un lote de imagenes y aplican ediciones uniformes con `qwen3-image-to-image` (hasta 3 imagenes de referencia, `negative_prompt` de hasta 5000 caracteres y salida `jpeg` para ahorrar almacenamiento).
- Composicion con multiples referencias: `gpt-image-2-image-to-image` admite hasta 16 imagenes de entrada, lo que permite combinar fotografias de producto, paletas de color y bocetos en una sola peticion con calidad `high` en 4K.
- Evaluacion de coste y calidad en produccion: el servicio permite seleccionar el nivel de calidad (`low` 0,025-0,075 USD; `medium` 0,03-0,09 USD; `high` 0,06-0,15 USD en GPT Image 2) segun la etapa del flujo, usando calidad baja para borradores y alta para entrega final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica para inferencia local: el servicio es una API alojada y el repositorio no distribuye pesos.
- No se requiere VRAM en la maquina del cliente; cualquier entorno capaz de hacer peticiones HTTPS puede consumir la API.
- No hay GPU recomendadas por parte del autor del repositorio.
- No se especifican opciones de despliegue local tipo vLLM, llama.cpp, Ollama o TGI, porque no existen artefactos que desplegar.
- Latencia y throughput: no disponibles. El patron de uso es asincrono (envio y sondeo de `request_id`), lo que implica que el tiempo total por imagen depende de la cola del servicio y del modelo elegido.
- Restricciones de la carga: `images_list` admite hasta 3 imagenes en `qwen3-image-to-image` y hasta 16 en `gpt-image-2-image-to-image`; `prompt` tiene un maximo de 800 caracteres en `qwen3-image-to-image`.

## Comparativa con modelos similares

| Criterio | Muapi/AI-Image-Editing-API | Nano Banana 2 Edit (via MuAPI) | Seedream 5.0 Pro Edit (via MuAPI) | Flux-2-Pro Edit (via MuAPI) |
|---|---|---|---|---|
| Naturaleza | Guia de integracion API | Servicio remoto | Servicio remoto | Servicio remoto |
| Creador del modelo | MuAPI (agregador) | Google DeepMind (segun la model card) | ByteDance (segun la model card) | no disponible |
| Precio por peticion | 0,025-0,18 USD segun motor | 0,12 USD (1K/2K); 0,18 USD (4K) | 0,045 USD (1K); 0,09 USD (2K) | 0,032 USD (1K); 0,045 USD (2K) |
| Resolucion maxima | 4K en dos motores | 4K | 2K | 2K |
| Relaciones de aspecto | 9 opciones | 10 opciones | 7 opciones | 8 opciones |
| Licencia del contenido | MIT solo para el codigo de ejemplo | no indicada | no indicada | no indicada |
| Pesos descargables | No | No | No | No |

Comparativa con motores alternativos adicionales expuestos por el mismo servicio:

| Criterio | GPT Image 2 (via MuAPI) | Qwen 3.0 Image to Image (via MuAPI) |
|---|---|---|
| Precio por peticion | 0,025-0,15 USD | 0,03 USD (1K); 0,05 USD (2K) |
| Entradas admitidas | hasta 16 imagenes | hasta 3 imagenes |
| Resolucion maxima | 4K | 2K |
| Niveles de calidad | low, medium, high | no disponible |
| Extras | relacion de aspecto `auto` | `prompt_extend`, `negative_prompt`, `output_format` |

## Limitaciones y advertencias

- El repositorio no contiene pesos ni modelo entrenado; cualquier intento de tratarlo como una descarga de modelo fallara. Sirve solo como documentacion de cliente para una API de pago.
- Licencia MIT restringida: el autor indica explicitamente que cubre unicamente el codigo de ejemplo; no cubre los modelos subyacentes ni sus condiciones de uso, que no se documentan en el repositorio.
- MuAPI es un servicio independiente; segun el propio aviso no es la API oficial de los creadores de los modelos, lo que implica que la disponibilidad, los precios y el comportamiento pueden cambiar sin control del usuario.
- Precios variables: las tarifas citadas se leyeron del endpoint `estimate-cost` el 30 de diciembre de 2026 y pueden cambiar; las entradas como medios de referencia pueden anadir coste. Conviene consultar el coste antes de ejecutar lotes grandes.
- Idiomas: el unico idioma declarado es `en`; el comportamiento con prompts en castellano u otros idiomas no esta documentado.
- Limites de entrada asimetricos: `qwen3-image-to-image` restringe el `prompt` a 800 caracteres y `images_list` a 3 elementos, mientras `gpt-image-2-image-to-image` admite hasta 16 imagenes. Un flujo portable entre endpoints debe asumir los minimos comunes.
- Sin datos de benchmarks, parametros, arquitectura ni evaluaciones de sesgo: no es posible estimar fiabilidad tecnica ni comportamiento en dominio sensible a partir de este repositorio.
- Riesgo de alucinacion y sesgos: no evaluado ni documentado; las descripciones de los endpoints son material promocional y no estan respaldadas por mediciones.
- Sin garantia de inferencia en Hugging Face (`inference: false`): el tag del repositorio no implica endpoint gestionado por la plataforma.
- El repositorio tiene 0 descargas y 0 likes, lo que no permite apelar a validacion de una comunidad amplia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/AI-Image-Editing-API
- AI Image Editing en MuAPI: https://muapi.ai/playground/nano-banana-pro-edit
- Playground: https://muapi.ai/playground/nano-banana-pro-edit
- Obtener clave de API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/AI-Image-Editing-API
- Base URL de la API: https://api.muapi.ai/api/v1
- Endpoint de estimacion de coste (ejemplo): https://api.muapi.ai/api/v1/models/nano-banana-pro-edit/estimate-cost
