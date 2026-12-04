# changh95/schift-ocr-1-beta

## Resumen

schift-ocr-1-beta es un modelo de OCR de documentos coreano publicado por Schift (schift-io) como pesos abiertos en version beta. Se trata de un fine-tune del Unlimited-OCR de Baidu, que a su vez se construye sobre la arquitectura de DeepSeek-OCR. El modelo recibe una imagen de una pagina de documento y devuelve su contenido en orden de lectura, estructurado en bloques de layout: cada bloque incluye una etiqueta (title, text, table, footer, image, etc.), una caja en coordenadas 0-1000 y su contenido textual, con las tablas representadas en HTML.

La ficha que nos ocupa (changh95/schift-ocr-1-beta) es un port de terceros de los pesos originales de Schift para hardware Tenstorrent p150, empaquetado con tt-model-manager 0.1.0. No modifica los pesos: los descarga del repositorio del autor original y los ejecuta como grafos tt-nn trazados sobre el acelerador, con el decodificador de imagenes y el troceado ejecutandose en CPU del host. Esta pensado para investigacion, prototipado y procesamiento offline de documentos coreanos.

La relevancia del modelo radica en su enfoque de atencion limitada durante la generacion (cada token atiende a la imagen completa, al prompt y solo a los ultimos 128 tokens generados), lo que mantiene la memoria acotada independientemente de la longitud de salida, hasta 16384 tokens. Con unos 3,6B de parametros en un decodificador MoE, es un modelo compacto orientado a una tarea muy especifica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision encoder DeepEncoder (SAM-ViT-B + CLIP-L, compresion 16x) + decodificador MoE estilo DeepSeek-V2, 12 capas |
| Parametros totales | Aproximadamente 3,6B |
| Parametros activos | 6 expertos enrutados por token de 72 totales (64 del modelo base + 8 anadidos), mas 2 expertos compartidos por capa |
| Longitud de contexto | 16384 tokens de salida; 273 tokens de imagen para vista global 1024x1024 mas unos 100 por tile de 640x640 (hasta 32 tiles) |
| Tipos de cuantizacion | Perfiles de servicio bfp8 (HiFi2, por defecto) y bf16 (HiFi4) para pesos del MLP/decodificador |
| Idiomas soportados | Coreano (documentos); no se detallan otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos del modelo original (checkpoint de aproximadamente 7,3 GB); ejecucion via contenedor Docker con grafos tt-nn compilados |

## Arquitectura y entrenamiento

El modelo combina un codificador visual DeepEncoder (SAM-ViT-B seguido de CLIP-L con compresion de tokens 16x) que transforma la pagina en 273 tokens para una vista global de 1024x1024, mas aproximadamente 100 tokens por cada tile de 640x640 (hasta 32 tiles). Estos tokens entran en un decodificador MoE de estilo DeepSeek-V2 con 12 capas, 72 expertos enrutados (64 del modelo base mas 8 anadidos) y 2 expertos compartidos por capa, activando 6 expertos por token. El total ronda los 3,6B de parametros.

Una innovacion destacable es el mecanismo de atencion durante la escritura: cada token generado atiende a la imagen completa, al prompt y solo a los ultimos 128 tokens generados, de modo que la memoria no crece con la longitud de la salida (hasta 16384 tokens). El modelo es un fine-tune de Schift sobre Unlimited-OCR (primera version) de Baidu, entrenado sobre formularios, presentaciones y reportes coreanos. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Extraccion de texto de documentos coreanos en orden de lectura.
- Deteccion y etiquetado de bloques de layout (title, text, table, footer, image, etc.) con cajas en coordenadas 0-1000.
- Conversion de tablas a HTML, incluyendo celdas combinadas mediante rowspan y colspan.
- Salida en multiples formatos: crudo con bloques det, Markdown (por defecto) y JSON con etiqueta, caja en pixeles y texto.
- Decodificacion greedy tal como la ejecuta la model card.
- Servidor HTTP propio en el puerto 20000 con endpoints /ocr y /v1/chat/completions compatible con OpenAI para envio de imagenes como data URL base64.
- Soporte de streaming de deltas de texto via SSE.
- Procesamiento de imagenes en PNG, JPEG, WebP, BMP, TIFF y GIF (primer fotograma); las paginas PDF deben rasterizarse previamente.
- No se documentan capacidades de tool calling, agentes, vision general, audio ni modo de razonamiento extendido.

## Casos de uso

- Digitalizacion de formularios coreanos: el modelo lee una pagina impresa y devuelve los campos y su contenido en orden de lectura con cajas de layout, adecuado para pipelines de captura de datos administrativos.
- Extraccion de tablas de reportes: convierte tablas complejas con celdas combinadas a HTML, lo que facilita su posterior procesamiento estructurado en sistemas de analisis.
- Conversion de presentaciones a texto: procesa diapositivas de clase o conferencias y extrae titulos, cuerpo y pies de pagina respetando la jerarquia visual.
- Procesamiento offline por lotes: al ejecutarse en un unico p150 con un servidor local, encaja en flujos de digitalizacion masiva sin dependencia de APIs externas.
- Investigacion en OCR y layout parsing: sirve como base para experimentar con modelos MoE de vision-lenguaje y con el esquema de atencion limitada a 128 tokens.
- Prototipado de asistentes documentales: la salida JSON con cajas en pixeles permite superponer resultados sobre la imagen original en visores o herramientas de revision.
- Evaluacion de hardware Tenstorrent: el paquete incluye perfiles bfp8 y bf16, util para comparar precision y latencia en el acelerador p150.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: una tarjeta Tenstorrent p150 (mesh P150).
- Espacio en disco: aproximadamente 7,3 GB para el checkpoint, mas la imagen del contenedor y unos 2,8 GB para los kernels compilados en la cache persistente.
- Primer arranque: aproximadamente 17 minutos desde cache vacia (16 min 47 s medidos; hasta unos 32 minutos en un host muy cargado), ya que compila kernels para hasta 32 tiles y 11 buckets de longitud de prompt. Arranques posteriores reutilizan la cache y tardan unos 2 minutos.
- El perfil bf16 compila sus propios kernels de decodificador en el primer arranque (unos minutos mas) y presenta aproximadamente un 10 por ciento mas de tiempo hasta el primer token.
- Despliegue: tt serve (Tenstorrent CLI) o tt-model serve; servidor HTTP propio en el puerto 20000.
- No se documenta soporte para GPU convencionales (A100, H100, RTX 4090) ni para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles mas alla de las cifras de tiempo hasta el primer token mencionadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| schift-ocr-1-beta (este port) | ~3,6B (MoE) | 16384 tokens de salida | OCR de documentos coreanos con layout y tablas HTML | Apache 2.0 | Pesos abiertos (beta) via Tenstorrent p150 |
| schift-io/schift-ocr-1-beta (original) | ~3,6B (MoE) | 16384 tokens de salida | Igual, pesos sin modificar | Apache 2.0 | Pesos abiertos en Hugging Face |
| baidu/Unlimited-OCR | no disponible | no disponible | OCR base sobre el que se fine-tunea | no disponible | Pesos abiertos en Hugging Face |
| deepseek-ai/DeepSeek-OCR | no disponible | no disponible | Arquitectura base de encoder y decodificador | no disponible | Pesos abiertos en Hugging Face |

## Limitaciones y advertencias

- Version beta: el autor original indica que existe una version mejor servida solo a traves de la API de Schift, por lo que los pesos abiertos pueden presentar menor calidad que el servicio comercial.
- Especializado en coreano: no se documentan capacidades para otros idiomas, lo que limita su uso en documentos multilingues.
- Port de terceros no afiliado ni respaldado por Schift, Baidu o DeepSeek; la responsabilidad sobre la calidad del resultado recae en el port.
- El servidor expone la API propia del modelo, no una API de chat OpenAI completa; el endpoint /v1/chat/completions es compatible pero el formato esperado es especifico.
- Requiere rasterizar previamente las paginas PDF a imagen.
- Riesgo de alucinacion y de errores en tablas complejas o documentos con layout atipico; no se han publicado metricas de fidelidad en la informacion disponible.
- Dependencia de hardware Tenstorrent p150: no hay ruta documentada para GPU convencionales ni para frameworks de inferencia habituales.
- Licencia Apache 2.0 permite uso comercial, pero al ser una beta conviene validar la calidad en el dominio concreto antes de desplegar en produccion.
- No se detallan sesgos conocidos en la informacion disponible.

## Enlaces

- Repositorio del port: https://huggingface.co/changh95/schift-ocr-1-beta
- Modelo original: https://huggingface.co/schift-io/schift-ocr-1-beta
- Modelo base de Baidu: https://huggingface.co/baidu/Unlimited-OCR
- Modelo DeepSeek-OCR: https://huggingface.co/deepseek-ai/DeepSeek-OCR
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Tenstorrent CLI (prerrequisitos): https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
- Muestra de ejemplo: https://huggingface.co/changh95/schift-ocr-1-beta/resolve/main/code/tt_dsocr/samples/ko_table/sample.png
