# aalberrty/ehshoko-models-public

## Resumen

`aalberrty/ehshoko-models-public` es un repositorio de modelos convertidos a Core ML para su uso en dispositivo dentro de EhShoko, una aplicación iOS de lectura de galerías de manga, gratuita y no comercial, cuyo código fuente es público. No se trata de un único modelo, sino de una colección de cinco modelos independientes empaquetados en subcarpetas, cada uno con su propia licencia y su propio `CREDITS.md`.

Ninguno de los modelos es obra del autor del repositorio: todos fueron desarrollados por terceros y aquí únicamente se han reconvertido a un formato ejecutable en el teléfono (Core ML con precisión de 16 o 32 bits). La aplicación descarga los ficheros por sí misma y solo los acepta si el tamaño y el hash SHA-256 coinciden con la suma de comprobación que lleva incorporada.

La relevancia del repositorio es acotada pero clara: sirve como ejemplo de distribución de modelos de visión por computador para OCR, detección de bocadillos y texto, e inpainting en un pipeline de traducción de páginas de manga en iOS, con empaquetado versionado (`<modelo>/<versión>/<ficheros>`) y trazabilidad de licencias por carpeta. El tamaño total del repositorio es de 3,1 GB y acumula 374 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (colección de modelos: detectores de objetos tipo ONNX/RTMDet y modelos de inpainting tipo LaMa, entre otros) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Core ML con precisión de 16 bits (la mayoría de modelos) y 32 bits (`inp-big-lama`) |
| Idiomas soportados | No disponible |
| Licencia | Mixta por carpeta: Apache-2.0, CC BY-NC-SA 4.0 y MIT + Apache-2.0 (el repositorio no tiene una licencia única) |
| Formato de pesos | Core ML (`.mlpackage`) |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo. Cada carpeta contiene un modelo de terceros convertido a Core ML, con la versión original identificada y una descripción del cambio realizado:

- `det-v4s/1`: detector de texto y bocadillos de cómic `detector-v4-s` (ogkalu). El ONNX int8 publicado se reconstruyó en coma flotante y se convirtió a Core ML con 16 bits. Licencia Apache-2.0.
- `det-rtmdet2/1`: RTMDet para maquetación de manga a 1024 px (fumetodev). Conversión de ONNX a Core ML con 16 bits; se reescribió un bloque para que la conversión fuese posible. Licencia Apache-2.0.
- `ocr-cpt2/1`: `manga-ocr-base-CPT` v2 (muscgab), entrenado a partir de `kha-white/manga-ocr-base` (Apache-2.0). Convertido a Core ML como codificador y decodificador de un paso, con 16 bits. `vocab.txt` y `NOTICE.md` se conservan sin cambios. Licencia CC BY-NC-SA 4.0.
- `inp-lama-manga/1`: `lama_large_512px` (dreMaz), un ajuste fino de LaMa (Samsung Research) sobre manga y anime. Convertido a Core ML con 16 bits y entrada de 512 × 512. Licencia MIT para el ajuste fino y Apache-2.0 para la base.
- `inp-big-lama/1`: pesos `big-lama` de LaMa (Samsung Research), convertidos desde la exportación TorchScript que usa lama-cleaner y a Core ML con 32 bits y entrada de 512 × 512. Licencia Apache-2.0.

No se dispone de información sobre conjuntos de datos de entrenamiento, número de tokens, técnicas de alineación (RLHF/DPO) ni innovaciones de inferencia, ya que los modelos no son de generación de texto.

## Capacidades

- Detección de texto y bocadillos en páginas de cómic (`det-v4s`).
- Detección de maquetación de manga a resolución de 1024 px (`det-rtmdet2`).
- OCR de texto japonés en manga mediante codificador y decodificador de un paso (`ocr-cpt2`).
- Inpainting de regiones de imagen a 512 × 512 px, con variante ajustada a manga y anime (`inp-lama-manga`) y variante general (`inp-big-lama`).
- Ejecución en dispositivo en iOS mediante Core ML, sin dependencia de servidor.
- No disponible: generación de texto, razonamiento, código, matemáticas, tool calling, soporte de agentes, capacidades multilingües declaradas ni modos de razonamiento.

## Casos de uso

- Traducción de páginas de manga en iOS: el pipeline encadena `det-v4s` o `det-rtmdet2` para localizar bocadillos y texto, `ocr-cpt2` para extraer el texto y los modelos LaMa para borrar el texto original antes de superponer la traducción. Todo ocurre en el dispositivo, lo que evita enviar imágenes a un servidor.
- Lectura sin conexión: al ejecutarse con Core ML, los modelos permiten traducir páginas en modo avión una vez descargados los ficheros por la propia aplicación.
- Digitalización y extracción de texto de cómics: `ocr-cpt2` puede usarse para obtener transcripciones de páginas escaneadas, útil en proyectos de accesibilidad o de archivado.
- Limpieza de imágenes: `inp-lama-manga` y `inp-big-lama` permiten eliminar texto, marcas de agua o artefactos en ilustraciones a 512 × 512 px.
- Detección de maquetación para herramientas de edición: `det-rtmdet2` a 1024 px facilita segmentar viñetas y planificar recortes o reordenaciones de página.
- Verificación de integridad en distribución de modelos: el patrón de checksum SHA-256 y tamaño por fichero sirve de referencia para pipelines de descarga de modelos en aplicaciones móviles.
- Integración en pipelines de conversión: los scripts y decisiones de conversión documentadas (reconstrucción de int8 a float, reescritura de bloques para Core ML) son un caso práctico de portabilidad ONNX a Core ML.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio está orientado a ejecución en dispositivo (iOS, Core ML), no a GPU de servidor.
- GPU recomendadas: no aplica; el destino es el Neural Engine o la GPU integrada de un iPhone.
- Cabe en hardware de consumo: sí, por diseño, al estar convertido a Core ML para iOS.
- Opciones de despliegue: Core ML en iOS; los modelos originales pueden ejecutarse con ONNX Runtime (detectores), PyTorch (LaMa) o lama-cleaner (inpainting), según el modelo de origen.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| `det-v4s/1` (este repo) | Detector de texto y bocadillos | Core ML 16 bits | Apache-2.0 | Hugging Face |
| `ogkalu/comic-text-and-bubble-detector` | Detector de texto y bocadillos | ONNX int8 | Apache-2.0 | Hugging Face |
| `det-rtmdet2/1` (este repo) | Detección de maquetación 1024 px | Core ML 16 bits | Apache-2.0 | Hugging Face |
| `fumetodev/rtmdet-manga-layout-onnx` | Detección de maquetación 1024 px | ONNX | Apache-2.0 | Hugging Face |
| `ocr-cpt2/1` (este repo) | OCR de manga | Core ML 16 bits | CC BY-NC-SA 4.0 | Hugging Face |
| `muscgab/manga-ocr-base-CPT` | OCR de manga | PyTorch | CC BY-NC-SA 4.0 | Hugging Face |
| `kha-white/manga-ocr-base` | OCR de manga | PyTorch | Apache-2.0 | Hugging Face |
| `inp-lama-manga/1` (este repo) | Inpainting ajustado a manga | Core ML 16 bits | MIT + Apache-2.0 | Hugging Face |
| `dreMaz/AnimeMangaInpainting` | Inpainting ajustado a manga | Checkpoint PyTorch | MIT + Apache-2.0 | Hugging Face |
| `inp-big-lama/1` (este repo) | Inpainting general | Core ML 32 bits | Apache-2.0 | Hugging Face |

En todos los casos, la versión de este repositorio es una conversión de formato de la original, no un modelo distinto en calidad o entrenamiento.

## Limitaciones y advertencias

- Licencia mixta: el repositorio no tiene una licencia única; cada carpeta impone la suya. `ocr-cpt2/1` es CC BY-NC-SA 4.0 y prohíbe el uso comercial; el resto son Apache-2.0 o MIT + Apache-2.0.
- `ocr-cpt2/1` obliga a compartir cualquier obra derivada bajo CC BY-NC-SA 4.0, sin términos adicionales, y a acreditar al autor con enlace al original.
- Los autores originales no han revisado ni respaldado estas conversiones; no hay garantía de equivalencia numérica con los modelos de origen.
- La conversión de int8 a coma flotante en `det-v4s/1` puede alterar ligeramente los resultados respecto al ONNX original.
- No hay información sobre sesgos, tasas de alucinación ni cobertura lingüística más allá de lo indicado en las model cards de origen.
- La resolución de entrada de los modelos de inpainting está fijada en 512 × 512 px, lo que limita el detalle en páginas de gran tamaño.
- El repositorio está pensado para la aplicación EhShoko; su uso fuera de ese contexto requiere revisar cada `LICENSE` y `CREDITS.md`.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aalberrty/ehshoko-models-public
- Aplicación EhShoko: https://github.com/aalberrty/EhShoko
- Modelo original del detector de texto y bocadillos: https://huggingface.co/ogkalu/comic-text-and-bubble-detector
- Modelo original de maquetación RTMDet: https://huggingface.co/fumetodev/rtmdet-manga-layout-onnx
- Modelo original de OCR: https://huggingface.co/muscgab/manga-ocr-base-CPT
- Base del OCR: https://huggingface.co/kha-white/manga-ocr-base
- Modelo original de inpainting ajustado a manga: https://huggingface.co/dreMaz/AnimeMangaInpainting
- LaMa (repositorio original): https://github.com/advimman/lama
- Pesos big-lama usados por lama-cleaner: https://github.com/Sanster/models/releases/tag/add_big_lama
