# excpt/GLM-OCR-FP8

## Resumen

GLM-OCR-FP8 es una cuantización en FP8 del modelo zai-org/GLM-OCR, un modelo multimodal de tipo image-text-to-text especializado en reconocimiento óptico de caracteres (OCR). Lo publica el usuario excpt en Hugging Face y se distribuye bajo licencia MIT. El modelo original ha sido desarrollado por zai-org (Zhipu AI) y esta versión cuantizada reduce el peso en memoria de 2,21 GiB a 1,39 GiB aplicando FP8 a todas las capas lineales de las partes de texto e imagen.

La relevancia de esta variante reside en que mantiene la precisión del original (99,69 % de coincidencia con el texto fuente frente a 99,71 % del modelo en 16 bits) mientras mejora el rendimiento en inferencia: 8.890 páginas por hora frente a 7.510 del original, medido en una RTX PRO 4000 Blackwell de 24 GB con vLLM 0.24.0. La conversión se realizó con llm-compressor 0.15 usando el esquema `FP8_DYNAMIC` sin datos de calibración.

El modelo está pensado para un caso de uso muy concreto: recibir una imagen de página y devolver el texto reconocido. No se trata de un modelo de propósito general, sino de una herramienta especializada en OCR de documentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | glm_ocr (image-text-to-text, multimodal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (esquema FP8_DYNAMIC en capas lineales de texto e imagen, escalas de activación dinámicas) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors) |
| Tamaño del repo | 1,7 GB |
| Peso en memoria | 1,39 GiB (frente a 2,21 GiB del original en 16 bits) |
| Modelo base | zai-org/GLM-OCR |
| Librería | transformers |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base GLM-OCR más allá de su etiqueta `glm_ocr` y su naturaleza multimodal image-text-to-text. El modelo procesa una imagen de página como entrada y genera el texto reconocido como salida. No se dispone de datos sobre el número de parámetros, la composición del dataset de entrenamiento ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica de esta versión concreta es la cuantización: se aplicó el esquema `FP8_DYNAMIC` de llm-compressor 0.15 a todas las capas lineales de las partes de texto e imagen, sin datos de calibración y sin modificar ningún otro aspecto del modelo. El autor señala que el formato de pesos apenas influye en la velocidad de este modelo, ya que la atención sobre los tokens de imagen domina el coste computacional; la palanca efectiva es el tamaño de página, configurable mediante `--mm-processor-kwargs` con `shortest_edge` y `longest_edge`.

## Capacidades

- Reconocimiento óptico de caracteres (OCR): recibe una imagen de página y devuelve el texto reconocido.
- Procesamiento multimodal image-text-to-text (pipeline declarado).
- Uso conversacional (etiqueta `conversational`).
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- Compatible con vLLM para despliegue de alto rendimiento.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües específicas.

## Casos de uso

- Digitalización masiva de archivos: el modelo procesa páginas escaneadas una a una y devuelve el texto, con un rendimiento medido de 8.890 páginas por hora en una RTX PRO 4000 Blackwell, lo que lo hace adecuado para pipelines de digitalización de grandes volúmenes documentales.
- Extracción de texto en pipelines de gestión documental: integrado vía vLLM, puede alimentar sistemas de indexación o búsqueda sobre documentos escaneados, manteniendo una coincidencia del 99,69 % con el texto fuente.
- Procesamiento de facturas y formularios: al ser un modelo especializado en OCR de página completa, puede extraer el contenido textual de documentos administrativos para su posterior procesamiento estructurado.
- Digitalización de libros y publicaciones: el ajuste del tamaño de página mediante `--mm-processor-kwargs` permite optimizar el rendimiento (hasta 2,1 veces a 2.130.000 píxeles en páginas a 150 dpi) según la calidad de los escaneos.
- Servicio de OCR como API: al ser compatible con endpoints y con vLLM, puede desplegarse como servicio HTTP que recibe imágenes y devuelve texto reconocido.
- Digitalización de documentación histórica o archivística: el modelo puede procesar páginas de archivos con texto impreso, aunque el autor recomienda verificar la precisión sobre los propios escaneos al modificar la resolución.

## Benchmarks y rendimiento

El autor publica una comparativa medida con 64 páginas renderizadas enviadas tres veces, 24 en paralelo, en una RTX PRO 4000 Blackwell (24 GB) con vLLM 0.24.0. Las páginas se repiten en la prueba, por lo que el rendimiento absoluto es superior al de páginas únicas, pero la comparación entre versiones es válida.

| Versión | Pesos en memoria | Páginas/h | Coincidencia con el texto fuente |
|---|---|---|---|
| Original, 16 bits | 2,21 GiB | 7.510 | 99,71 % |
| FP8 convertido por vLLM al cargar (`--quantization fp8`) | 1,40 GiB | 8.740 | 99,72 % |
| Esta build | 1,39 GiB | 8.890 | 99,69 % |
| NVFP4 (4 bits), no publicado | 0,97 GiB | 8.270 | 99,43 % |

El autor indica que esta build iguala al original en precisión y a la conversión FP8 propia de vLLM en velocidad y memoria. La versión de 4 bits cometía errores en caracteres acentuados y era más lenta, por lo que no se ofrece.

## Requisitos de hardware

- Peso en memoria de los pesos: 1,39 GiB en FP8 (frente a 2,21 GiB del original en 16 bits).
- GPU de referencia en las mediciones: RTX PRO 4000 Blackwell con 24 GB de VRAM.
- El modelo cabe holgadamente en GPUs de consumo con 8 GB o más de VRAM, aunque no se han publicado mediciones específicas en esas tarjetas.
- Despliegue recomendado: vLLM, con el comando `vllm serve excpt/GLM-OCR-FP8 --kv-cache-dtype fp8 --limit-mm-per-prompt '{"image":1,"video":0}'`.
- Rendimiento medido: 8.890 páginas por hora en la configuración de prueba descrita (24 peticiones en paralelo, RTX PRO 4000 Blackwell).
- La velocidad está dominada por la atención sobre los tokens de imagen; el ajuste del tamaño de página (`shortest_edge` y `longest_edge`) es la palanca principal de rendimiento.

## Comparativa con modelos similares

| Modelo | Pesos en memoria | Páginas/h | Coincidencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-OCR original (16 bits) | 2,21 GiB | 7.510 | 99,71 % | MIT | Hugging Face (zai-org/GLM-OCR) |
| GLM-OCR-FP8 (esta build) | 1,39 GiB | 8.890 | 99,69 % | MIT | Hugging Face (excpt/GLM-OCR-FP8) |
| GLM-OCR FP8 vía vLLM al cargar | 1,40 GiB | 8.740 | 99,72 % | MIT | Conversión en tiempo de carga, no publicada |
| GLM-OCR NVFP4 (4 bits) | 0,97 GiB | 8.270 | 99,43 % | MIT | No publicado |

No se dispone de información sobre otros modelos OCR comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en OCR de página completa: no es un modelo de propósito general ni soporta otras tareas multimodales.
- La versión de 4 bits (NVFP4) cometía errores en caracteres acentuados; esta build FP8 no presenta ese problema según las mediciones del autor, pero conviene verificar la precisión sobre escaneos propios.
- El rendimiento medido corresponde a páginas repetidas en la prueba, por lo que el throughput absoluto con páginas únicas será inferior.
- El autor recomienda comprobar la precisión sobre los propios escaneos al modificar la resolución de página mediante `--mm-processor-kwargs`.
- No se dispone de información sobre sesgos, idiomas soportados ni comportamiento con documentos manuscritos o de baja calidad.
- La licencia MIT permite uso comercial, pero no se dispone de información sobre posibles restricciones adicionales del modelo base.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 14 de diciembre de 2026; se trata de una publicación reciente sin validación comunitaria.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/excpt/GLM-OCR-FP8
- Modelo base: https://huggingface.co/zai-org/GLM-OCR
