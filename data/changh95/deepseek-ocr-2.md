# changh95/DeepSeek-OCR-2

## Resumen

DeepSeek-OCR-2 es un modelo de visión-lenguaje especializado en OCR de documentos, desarrollado originalmente por DeepSeek y empaquetado en este repositorio por el usuario changh95 para su ejecución sobre hardware Tenstorrent p150. El modelo convierte imágenes de páginas, diapositivas y tablas en Markdown con las regiones de maquetación delimitadas por cajas, o extrae texto plano sin cajas ("free OCR"). Su codificador visual, DeepEncoder V2, combina un SAM-ViT-B con un codificador de lenguaje de 24 capas estilo Qwen2 que implementa el denominado "visual causal flow".

La arquitectura sigue el esquema de DeepSeek-OCR: un decodificador estilo DeepSeek-V2 de 12 capas con mezcla de expertos (64 expertos enrutados más 2 compartidos por capa), 3B parámetros totales y aproximadamente 570M activos por token. El modelo admite tres modos de resolución (Gundam, Base y Small) que intercambian velocidad por detalle, generando entre 145 y 1121 tokens de imagen según el modo.

Este repositorio no contiene los pesos originales en formato convencional, sino un paquete de despliegue para Tenstorrent p150 basado en tt-model-manager 0.1.0, con grafos tt-nn trazados para el codificador visual, el prefill y cada paso de decodificación. Es relevante para quienes necesitan ejecutar OCR de documentos de forma local sobre aceleradores Tenstorrent sin depender de GPUs convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje: DeepEncoder V2 (SAM-ViT-B + codificador Qwen2 de 24 capas) + decodificador MoE estilo DeepSeek-V2 de 12 capas |
| Parametros totales | 3B |
| Parametros activos | Aproximadamente 570M por token (64 expertos enrutados + 2 compartidos por capa) |
| Longitud de contexto | No disponible (los tokens de imagen varian entre 145 y 1121 segun el modo de resolucion) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint para Tenstorrent p150 (aproximadamente 6,8 GB); no se indica safetensors ni GGUF en la informacion disponible |

## Arquitectura y entrenamiento

El modelo emplea un codificador visual denominado DeepEncoder V2. La primera etapa es un SAM-ViT-B con atención de ventana sobre parches de 16 x 16 píxeles y compresión de tokens de 16x. La segunda etapa es un codificador de lenguaje de 24 capas estilo Qwen2 que implementa el "visual causal flow": consultas aprendidas (256 para una vista de 1024 x 1024 y 144 para un mosaico de 768 x 768) leen los tokens de imagen comprimidos y entre sí en un orden causal aprendido, y se convierten en los tokens de visión. Estos tokens entran en el mismo decodificador que DeepSeek-OCR, un modelo estilo DeepSeek-V2 de 12 capas con 64 expertos enrutados y 2 compartidos por capa, que genera la respuesta token a token.

El paquete incluye las vistas de imagen y el mosaico oficiales, los prompts, el token de parada y la regla de no repetición de n-gramas, así como el posprocesamiento oficial de Markdown. El codificador visual y el prefill se ejecutan en el dispositivo como grafos tt-nn trazados, uno por tamaño de vista y bucket de longitud de prompt, y el decodificador genera cada token con un paso de decodificación tt-nn trazado que abarca la mezcla de expertos sobre los 6 expertos a los que se enruta el token. Existe un megakernel de decodificador experimental (las 12 capas, el enrutamiento y el muestreo en un único programa de dispositivo por token, aproximadamente 3,5x más rápido) que puede activarse. La decodificación de imágenes y el mosaico se ejecutan en la CPU host. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Conversión de documentos a Markdown con las regiones de maquetación delimitadas por cajas (tarea por defecto).
- OCR de texto plano sin cajas ("free OCR") de líneas, párrafos y fórmulas.
- Soporte de tres modos de resolución: Gundam (vista global de 1024 x 1024 más 2 a 6 mosaicos de 768 x 768 para imágenes mayores de 768 x 768, 257 a 1121 tokens de imagen), Base (1024 x 1024, 257 tokens) y Small (768 x 768, 145 tokens).
- Salida en formato JSON con las cajas en píxeles.
- Streaming de texto mediante SSE (deltas de texto).
- Endpoint `/v1/chat/completions` compatible con la API de OpenAI: la imagen se envía como data URL base64 en una parte `image_url` y el prompt en una parte de texto.
- Lectura de imágenes en PNG, JPEG, WebP, BMP, TIFF o GIF (primer fotograma); las páginas PDF deben renderizarse a imagen previamente.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades de audio en la información disponible.

## Casos de uso

- Digitalización de facturas y documentos financieros: el modelo extrae el texto de una imagen de factura y lo devuelve como texto plano o Markdown; el ejemplo de la model card muestra la lectura de un número de factura y una fecha de vencimiento.
- Conversión de páginas de documentos a Markdown con maquetación: útil para pipelines de ingestión documental que necesitan preservar la estructura de tablas, títulos y bloques de texto mediante las cajas de región.
- Procesamiento de diapositivas y presentaciones: el modo Gundam permite manejar imágenes grandes con mosaicos de 768 x 768, adecuado para capturas de diapositivas con texto pequeño.
- Extracción de fórmulas y párrafos sueltos: la tarea "free OCR" en modo Base o Small sirve para recortes de líneas o expresiones matemáticas donde no se necesita la maquetación completa.
- Procesamiento offline por lotes: el despliegue sobre una p150 con un servidor HTTP local permite ejecutar OCR en entornos sin conexión, con una sola petición a la vez.
- Integración en aplicaciones mediante API compatible con OpenAI: el endpoint `/v1/chat/completions` permite usar el cliente Python de OpenAI para enviar imágenes y recibir la transcripción, facilitando la integración en aplicaciones existentes.
- Obtención de coordenadas de regiones para tareas posteriores: la salida JSON con las cajas en píxeles permite recortar regiones o alimentar etapas de posprocesamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware específico: una tarjeta Tenstorrent p150 (no se ejecuta en GPU convencionales según la información disponible).
- Disco: aproximadamente 6,8 GB para el checkpoint, más la imagen del contenedor y aproximadamente 2,3 GB para los kernels compilados en la caché persistente (3,2 GB adicionales con el megakernel experimental por sus pesos empaquetados).
- Primer arranque: aproximadamente 18 minutos en el host de pruebas por la compilación de kernels; los arranques posteriores reutilizan la caché y tardan unos minutos.
- Despliegue: mediante Tenstorrent CLI (`tt serve changh95/DeepSeek-OCR-2`) o `tt-model serve changh95/DeepSeek-OCR-2`, con Docker como requisito. El servidor HTTP propio escucha en el puerto 20000 (o el siguiente libre).
- Perfiles de servicio: `ttnn` (por defecto, decodificador tt-nn) y `megakernel` (experimental, aproximadamente 4x más rápido en decodificación, puede colgar la tarjeta y requerir reinicio).
- Throughput y latencia: no disponible; solo se indica que procesa una petición a la vez.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-OCR-2 (este paquete) | 3B totales, ~570M activos | No disponible | Tenstorrent p150 | Apache 2.0 | Hugging Face (changh95/DeepSeek-OCR-2) |
| DeepSeek-OCR-2 (original) | 3B totales, ~570M activos | No disponible | GPU convencionales (segun el repositorio original) | Apache 2.0 | Hugging Face (deepseek-ai/DeepSeek-OCR-2) |
| DeepSeek-OCR | No disponible en la informacion | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un port de terceros, no afiliado ni respaldado por DeepSeek; los detalles de entrenamiento deben consultarse en la model card original.
- El megakernel experimental puede colgar la tarjeta, que después requiere un reinicio.
- Procesa una sola petición a la vez, lo que limita el uso en producción con alta concurrencia.
- El servidor expone la API propia del modelo, no una API de chat compatible con OpenAI en todos los endpoints; solo `/v1/chat/completions` es compatible.
- La respuesta incluye las etiquetas de grounding del modelo en la salida en bruto.
- Las páginas PDF deben renderizarse a imagen antes de enviarlas.
- El primer arranque requiere compilar kernels (unos 18 minutos en el host de pruebas).
- No se dispone de información sobre sesgos, riesgo de alucinación, limitaciones de idioma ni restricciones adicionales de licencia más allá de Apache 2.0.
- El repositorio no contiene los pesos en formatos convencionales (safetensors, GGUF), lo que limita su uso fuera del stack de Tenstorrent.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/changh95/DeepSeek-OCR-2
- Modelo original: https://huggingface.co/deepseek-ai/DeepSeek-OCR-2
- Paper "DeepSeek-OCR 2: Visual Causal Flow": https://arxiv.org/abs/2601.20552
- Código oficial: https://github.com/deepseek-ai/DeepSeek-OCR-2
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Tenstorrent CLI (prerrequisitos): https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
