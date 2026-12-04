# changh95/Unlimited-OCR-2

## Resumen

Unlimited-OCR-2 es un modelo de visión-lenguaje especializado en el análisis de documentos completos, desarrollado por Baidu. Toma como entrada una o varias imágenes de páginas y genera, en una sola petición, la transcripción ordenada de cada página en forma de bloques de maquetación etiquetados (título, texto, tabla, ecuación, imagen), cada uno con su caja delimitadora y su contenido en Markdown, HTML o LaTeX. Es la segunda iteración de la familia Unlimited OCR y se apoya en DeepSeek-OCR como punto de partida técnico.

La arquitectura combina un codificador visual DeepEncoder (SAM-ViT-B seguido de CLIP-L, con compresión de tokens 16x) con un decodificador de estilo DeepSeek-V2 de 12 capas y mezcla de expertos. El decodificador tiene 3B parámetros totales, de los que unos 570M están activos por token, con 64 expertos enrutados y 2 compartidos por capa. Su atención es de bloques dispersos (SR-SWA, "DASH"), lo que le permite procesar documentos de longitud arbitraria manteniendo un coste de atención acotado.

La ficha que nos ocupa, `changh95/Unlimited-OCR-2`, es un port de terceros de los pesos originales de Baidu para hardware Tenstorrent p150, empaquetado con tt-model-manager. No está afiliado ni respaldado por Baidu ni por DeepSeek, y su relevancia radica en que demuestra la ejecución de un modelo de OCR documental de gran contexto sobre aceleradores Tenstorrent, un ecosistema alternativo a las GPU convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje: codificador DeepEncoder (SAM-ViT-B + CLIP-L) y decodificador transformer MoE estilo DeepSeek-V2 con atención de bloques dispersos (SR-SWA/DASH) |
| Parametros totales | 3B (decodificador); codificador visual no especificado |
| Parametros activos | Aproximadamente 570M por token (64 expertos enrutados + 2 compartidos por capa) |
| Longitud de contexto | No disponible como cifra de tokens; atención acotada a 512 posiciones previas por token más ventana local de 128 tokens, lo que permite documentos de longitud arbitraria |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos originales de `baidu/Unlimited-OCR-2` (commit cb16b920ec2249c4b280f3aa67942e00b5099122); formato de fichero no especificado en la información disponible |

## Arquitectura y entrenamiento

El modelo sigue un esquema de dos etapas. Primero, cada página se codifica con DeepEncoder: SAM-ViT-B seguido de CLIP-L con compresión de tokens de 16x, que produce 273 tokens de imagen para una vista de 1024 x 1024 y unos 100 tokens adicionales por cada tesela de 640 x 640. Después, los tokens de todas las páginas entran en un decodificador de 12 capas con 64 expertos enrutados y 2 compartidos por capa, con atención de bloques dispersos: en cada capa un enrutador aprendido selecciona, para cada token, 12 bloques previos de 32 tokens (mientras se escribe una página, bloques de la imagen de esa página) y los suma a una ventana local de 128 tokens, con posición rotatoria 2-D consciente de la página. Así, cada token lee como máximo 512 posiciones previas con independencia de la longitud del documento.

El modelo ofrece dos modos de resolución: Gundam, la opción oficial para una sola página (vista global de 1024 x 1024 más entre 2 y 16 teselas de 640 x 640, de 273 a 2033 tokens de imagen), y Base, la opción oficial para varias páginas (una vista de 1024 x 1024 por página). La salida comienza cada página con la etiqueta de página y respeta un guardián de recuento de páginas. Los detalles de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada; se remite a la model card original de Baidu. El paquete de este port incluye la construcción oficial de entradas, decodificación greedy con el guardián de páginas y una lectura Markdown/JSON de las etiquetas de página y bloque.

## Capacidades

- Análisis de documentos multipágina: lee una o varias imágenes de página en una sola petición y escribe cada página en orden.
- Salida estructurada por bloques de maquetación, con etiqueta (título, texto, tabla, ecuación, imagen), caja delimitadora y contenido.
- Conversión de tablas a HTML y de ecuaciones a LaTeX; texto en Markdown.
- OCR de documentos completos: artículos, informes, papers y libros renderizados como imágenes.
- Dos modos de resolución configurables (Gundam para una página, Base para varias).
- Servidor HTTP propio con endpoints `/ocr` y `/v1/chat/completions` compatible con la API de OpenAI para el formato de mensajes.
- Salida en streaming mediante SSE (`stream=true`).
- Formato de salida seleccionable: crudo, Markdown por página o JSON con páginas, bloques y cajas.
- Soporte de imágenes en PNG, JPEG, WebP, BMP, TIFF y GIF (primer fotograma); las páginas PDF deben rasterizarse antes.

## Casos de uso

- Digitalización de artículos y papers académicos: el modelo procesa las páginas como imágenes y devuelve el texto con ecuaciones en LaTeX y tablas en HTML, lo que facilita su integración en repositorios de investigación y bases de datos bibliográficas.
- Extracción de tablas financieras: gracias a la salida por bloques con cajas delimitadoras, se pueden aislar tablas concretas de informes anuales y convertirlas a HTML estructurado para su carga en hojas de cálculo o bases de datos.
- Procesamiento por lotes de libros escaneados: el modo Base permite pasar varias páginas en una sola petición manteniendo el contexto entre ellas, adecuado para digitalizaciones masivas fuera de línea.
- Archivado y búsqueda documental: la conversión a Markdown con etiquetas de maquetación permite indexar el contenido y recuperar secciones por tipo de bloque (título, texto, tabla).
- Investigación y prototipado en hardware Tenstorrent: sirve para validar flujos de OCR sobre aceleradores p150 sin depender de GPU convencionales.
- Automatización de extracción de fórmulas: la salida LaTeX de las ecuaciones permite reutilizar contenido matemático en publicaciones o sistemas de cálculo simbólico.
- Procesamiento offline de documentación sensible: al ejecutarse en local sobre el p150, evita enviar documentos a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: una tarjeta Tenstorrent p150 (malla `P150`), una petición a la vez.
- Espacio en disco: unos 6,7 GB para el checkpoint, más la imagen del contenedor y unos 2,6 GB para los kernels compilados en la caché persistente.
- Tiempo de primer arranque: unos 24 minutos en el host de pruebas, por la compilación de kernels; los arranques posteriores reutilizan la caché y tardan unos minutos.
- Software: CLI de Tenstorrent (`tt`, instalable con `uv tool install tenstorrent`), Docker y `tt serve changh95/Unlimited-OCR-2` o `tt-model serve changh95/Unlimited-OCR-2`.
- Servidor HTTP en el puerto 20000 (o el siguiente libre).
- VRAM estimada: no disponible; el modelo está empaquetado para el acelerador p150, no para GPU.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware |
|---|---|---|---|---|
| Unlimited-OCR-2 (este port) | 3B (570M activos) | Documentos de longitud arbitraria (atención acotada a 512 posiciones) | Apache 2.0 | Tenstorrent p150 |
| DeepSeek-OCR | No disponible en la información | No disponible | No disponible | No disponible |
| Unlimited-OCR (primera versión) | No disponible en la información | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un port de terceros no afiliado ni respaldado por Baidu ni por DeepSeek; la responsabilidad sobre los pesos originales recae en sus autores.
- Solo funciona sobre hardware Tenstorrent p150; no hay soporte para GPU en este paquete.
- Procesa una petición a la vez, lo que limita el throughput en producción.
- El endpoint `/v1/chat/completions` es compatible en forma con la API de OpenAI, pero el servidor expone también endpoints propios con formatos de petición y respuesta específicos del modelo; no es un servicio de chat general.
- Las páginas PDF deben rasterizarse a imágenes antes de la inferencia.
- Los idiomas soportados no están documentados en la información disponible.
- No hay datos publicados de sesgos, tasas de alucinación ni rendimiento en benchmarks para este port.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los pesos originales de Baidu.
- El primer arranque requiere compilación de kernels (unos 24 minutos), lo que complica despliegues efímeros.

## Enlaces

- Repositorio Hugging Face del port: https://huggingface.co/changh95/Unlimited-OCR-2
- Modelo original de Baidu: https://huggingface.co/baidu/Unlimited-OCR-2
- Paper: https://arxiv.org/abs/2610.39308
- Código oficial: https://github.com/baidu/Unlimited-OCR
- Modelo base técnico (DeepSeek-OCR): https://huggingface.co/deepseek-ai/DeepSeek-OCR
- Herramienta de empaquetado tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Prerrequisitos de la CLI de Tenstorrent: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
