# changh95/DeepSeek-OCR

## Resumen

DeepSeek-OCR es un modelo de visión-lenguaje especializado en conversión de documentos e imágenes a texto estructurado, desarrollado originalmente por DeepSeek. Este repositorio concreto (`changh95/DeepSeek-OCR`) es un port de terceros que empaqueta los pesos oficiales sin modificar para ejecutarlos sobre hardware Tenstorrent p150, un acelerador de inferencia alternativo a las GPU tradicionales. No está afiliado ni respaldado por DeepSeek.

La arquitectura combina un codificador visual DeepEncoder (SAM-ViT-B con atención de ventana sobre parches de 16x16 píxeles, seguido de CLIP-L) que comprime cada vista de 1024x1024 píxeles en 256 tokens visuales, con un decodificador estilo DeepSeek-V2 de 12 capas y mezcla de expertos (64 expertos enrutados más 2 compartidos por capa). El modelo totaliza 3B parámetros con aproximadamente 570M activos por token.

Su relevancia radica en dos frentes: por un lado, propone la compresión óptica de contexto como técnica para reducir drásticamente el número de tokens necesarios para representar documentos visuales; por otro, este port demuestra la viabilidad de ejecutar modelos de visión-lenguaje sobre silicio no-GPU (Tenstorrent), abriendo la puerta a despliegues en hardware especializado de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder (SAM-ViT-B + CLIP-L) + decodificador MoE estilo DeepSeek-V2 |
| Parametros totales | 3B |
| Parametros activos | ~570M por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos empaquetados para tt-nn; no se documentan cuantizaciones estándar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos originales de DeepSeek-OCR (checkpoint de ~6,7 GB); grafos tt-nn compilados para p150 |

## Arquitectura y entrenamiento

El modelo sigue un diseño de compresión óptica de contexto: el codificador visual DeepEncoder procesa la imagen en vistas de 1024x1024 píxeles mediante SAM-ViT-B con atención de ventana sobre parches de 16x16 y CLIP-L, produciendo 256 tokens visuales por vista (16 veces menos que el número de parches). Estos tokens alimentan un decodificador de 12 capas con mezcla de expertos: 64 expertos enrutados más 2 compartidos por capa, con unos 570M parámetros activos por token sobre un total de 3B.

El modelo admite cinco modos de resolución que intercambian velocidad por detalle: Tiny (512x512, 73 tokens de imagen), Small (640, 111 tokens), Base (1024, 273 tokens manteniendo relación de aspecto), Large (1280, 421 tokens) y Gundam (el modo oficial por defecto: una vista global de 1024x1024 más entre 2 y 9 teselas de 640x640, totalizando entre 273 y 1263 tokens de imagen). El paquete incluye las vistas y el teselado oficiales, los prompts, el token de parada, la regla de no repetición de n-gramas y el posprocesamiento Markdown oficial. Los detalles de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) no se documentan en esta ficha; se remite a la model card original de DeepSeek.

En este port, el codificador visual y el prefill se ejecutan en el dispositivo como grafos tt-nn trazados (uno por tamaño de vista y bucket de longitud de prompt), y el decodificador genera cada token con un paso de decodificación tt-nn trazado sobre los 6 expertos a los que se enruta el token. Existe un megakernel experimental del decodificador (las 12 capas, el enrutamiento y el muestreo en un único programa de dispositivo por token, aproximadamente 4 veces más rápido) que puede colgar la tarjeta. La decodificación de imagen y el teselado se ejecutan en la CPU host.

## Capacidades

- Conversión de documentos a Markdown con regiones de maquetación marcadas mediante cajas.
- OCR de texto con o sin cajas delimitadoras (líneas, párrafos, fórmulas).
- Análisis de figuras y descripción de imágenes.
- Localización de un objeto o texto referido dentro de la imagen (tarea "locate"), devolviendo cajas en píxeles en JSON.
- Lectura de documentos, diapositivas y tablas con estructura preservada.
- Procesamiento de imágenes en PNG, JPEG, WebP, BMP, TIFF o GIF (primer fotograma); las páginas PDF deben rasterizarse antes.
- Servidor HTTP propio en el puerto 20000 con endpoint `/ocr` (tareas `free`, Markdown por defecto, `locate`) y soporte de streaming SSE.
- Endpoint `/v1/chat/completions` compatible con la API de OpenAI: imagen en `image_url` como data URL base64, prompt en parte de texto, con soporte de `stream`, `max_tokens`, `temperature`, `top_p`, `seed` y `stream_options.include_usage`.
- No se documentan capacidades de tool calling, agentes, audio ni modo de razonamiento extendido.

## Casos de uso

- Digitalización masiva de archivos documentales: el modelo convierte páginas escaneadas a Markdown con estructura y cajas de maquetación, adecuado para pipelines offline de digitalización donde se procesa un documento a la vez sobre una p150.
- Extracción de datos de facturas y formularios: usando la tarea `locate` con una referencia como "the date" o "Invoice No.", devuelve cajas en píxeles que permiten recortar y validar campos concretos sin OCR genérico.
- Conversión de diapositivas y presentaciones a texto estructurado: el modo Gundam (vista global más teselas) captura tanto el título como el contenido detallado de cada diapositiva en una sola pasada.
- Procesamiento de tablas financieras o técnicas: el modo Base mantiene la relación de aspecto y 273 tokens de imagen, suficiente para tablas de densidad media con estructura preservada en Markdown.
- Descripción automática de figuras en artículos científicos: la tarea de análisis de figuras permite generar pies descriptivos o resúmenes de gráficos para repositorios documentales.
- Búsqueda visual en documentos: la tarea `locate` permite encontrar y delimitar un elemento referido (por ejemplo, un logotipo o una firma) para sistemas de indexación o verificación.
- Despliegue en entornos con hardware Tenstorrent: organizaciones con aceleradores p150 pueden servir OCR de documentos sin depender de GPU NVIDIA, con un servidor HTTP propio y perfil `ttnn` por defecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: una tarjeta Tenstorrent p150 (no es un modelo para GPU convencional en este port).
- Espacio en disco: aproximadamente 6,7 GB para el checkpoint, más la imagen de contenedor y unos 2,6 GB para los kernels compilados en la caché persistente del contenedor (3,2 GB adicionales con el megakernel experimental por sus pesos empaquetados).
- Tiempo de primer arranque: unos 17 minutos en el host de pruebas (compila los kernels de dispositivo); los arranques posteriores reutilizan la caché y tardan pocos minutos.
- Despliegue: `tt serve changh95/DeepSeek-OCR` (Tenstorrent CLI) o `tt-model serve changh95/DeepSeek-OCR`; requiere Docker y el CLI `tt` (`uv tool install tenstorrent`).
- Perfiles de servicio: `ttnn` (por defecto, decodificador tt-nn) y `megakernel` (experimental, aproximadamente 4 veces más rápido en decodificación, puede colgar la tarjeta y requerir reinicio).
- Procesamiento: una petición a la vez.
- VRAM estimada, GPU recomendadas, idoneidad en GPU de consumo, latencia y throughput: no disponibles para este port sobre p150.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Hardware |
|---|---|---|---|---|---|
| DeepSeek-OCR (este port) | 3B totales, ~570M activos | no disponible | OCR y compresión óptica de contexto | Apache 2.0 | Tenstorrent p150 |
| DeepSeek-OCR (original) | 3B totales, ~570M activos | no disponible | OCR y compresión óptica de contexto | Apache 2.0 | GPU (no especificado en esta ficha) |
| Alternativas OCR VLM de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Este repositorio es un port de terceros no afiliado ni respaldado por DeepSeek; los pesos son los oficiales sin modificar, pero la implementación de inferencia es propia de Tenstorrent.
- El perfil `megakernel` es experimental y puede colgar la tarjeta, que después necesita un reinicio.
- Solo procesa una petición a la vez; no está pensado para servir cargas concurrentes.
- Las páginas PDF deben rasterizarse a imagen antes de enviarlas; no acepta PDF directamente.
- El servidor expone la API propia del modelo (endpoint `/ocr`), no una API de chat OpenAI estándar; `/v1/chat/completions` es compatible pero la respuesta incluye las etiquetas de grounding del modelo en crudo.
- El primer arranque tarda varios minutos por la compilación de kernels; no es adecuado para despliegues efímeros sin caché persistente.
- Idiomas soportados no documentados; el comportamiento multilingüe no puede garantizarse a partir de esta ficha.
- Riesgo de alucinación en textos poco legibles o imágenes de baja calidad no cuantificado en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la model card original de DeepSeek para condiciones adicionales de los pesos.

## Enlaces

- Repositorio Hugging Face de este port: https://huggingface.co/changh95/DeepSeek-OCR
- Modelo original: https://huggingface.co/deepseek-ai/DeepSeek-OCR
- Paper: https://arxiv.org/abs/2510.18234 (DeepSeek-OCR: Contexts Optical Compression)
- Código oficial: https://github.com/deepseek-ai/DeepSeek-OCR
- Tenstorrent tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Tenstorrent CLI (prerrequisitos): https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
