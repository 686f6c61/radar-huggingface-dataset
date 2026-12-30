# Jata-AI/jata-ocr-mini

## Resumen

Jata OCR mini es un modelo de lectura de documentos (pipeline image-to-text) especializado en árabe, desarrollado por Jata (jata.sa) y publicado en Hugging Face bajo el identificador `Jata-AI/jata-ocr-mini`. Convierte PDFs e imágenes de páginas en Markdown, representando las tablas como HTML y respetando el orden de lectura de derecha a izquierda (RTL) propio del árabe. Está afinado a partir de PaddleOCR-VL 1.8 de PaddlePaddle.

El modelo combina un lector propio de 905.601.648 parámetros en bfloat16 (versión `jata_t15_2`) con dos modelos de layout de terceros (PP-DocLayoutV4 de PaddleOCR y docling-layout-heron de Docling) para localizar bloques y tablas en la página antes de leerlos. El repositorio ocupa 2,1 GB e incluye scripts de instalación y uso (`setup.sh`, `ocr.sh`) y una ruta de procesamiento propia (`route/jata_ocr.py`).

Es relevante porque cubre un nicho poco atendido: OCR de alta fidelidad para documentos árabes impresos, formularios, facturas, tablas, sellos, escritura manuscrita moderna y manuscritos antiguos, con salida estructurada lista para pipelines documentales. Corre en una única GPU NVIDIA con 12 GB o más y procesa aproximadamente una página cada 2 segundos en una RTX 4070 Ti.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (lector afinado sobre PaddleOCR-VL 1.8; pipeline de OCR con modelos de layout) |
| Parámetros totales | 905.601.648 (lector, en bfloat16) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en bfloat16; no se documentan cuantizaciones GGUF/INT8) |
| Idiomas soportados | Árabe (ar), inglés (en) |
| Licencia | other |
| Formato de pesos | safetensors |
| Versión | jata_t15_2 (2026-12-15) |
| Entrada | PDF, PNG, JPG |
| Salida | Markdown; tablas como HTML |
| Tamaño del repositorio | 2,1 GB |
| Modelo base | PaddlePaddle/PaddleOCR-VL-1.8 |

## Arquitectura y entrenamiento

El sistema no es un único modelo monolítico, sino un conjunto de tres modelos empaquetados. Dos modelos de layout localizan los bloques de la página: `layout/PP-DocLayoutV4/` (137 MB, de PaddlePaddle) y `layout/docling-layout-heron/` (172 MB, de Docling). El lector propio (`reader/`, 1,8 GB) lee cada bloque detectado. El lector de 905.601.648 parámetros está afinado a partir de PaddleOCR-VL 1.8, aunque la model card no detalla la arquitectura interna del backbone, el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas como RLHF o DPO.

La ruta de lectura incorpora heurísticas documentadas: recuperación de tablas que el modelo de layout de Docling detecta y el de PaddleOCR pasa por alto ("table catch"), relectura de páginas completas que consisten en una única tabla grande, y orden de lectura RTL en páginas árabes, con la columna más a la derecha leída primero en cada fila de las tablas árabes. El hash SHA256 de `reader/model.safetensors` es `76604b5307ce04740e8320ae569f52f9b907463a0556b092db145143ea77a037`.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) de documentos árabes e ingleses, con salida en Markdown.
- Extracción de tablas como HTML estructurado, incluyendo tablas de varias columnas y facturas con múltiples bloques tabulares.
- Orden de lectura de derecha a izquierda en texto y tablas árabes.
- Procesamiento de páginas impresas, formularios, facturas, sellos, escritura manuscrita moderna y manuscritos antiguos.
- Entrada directa de PDF, PNG y JPG; salida de un archivo `.md` por documento (páginas unidas) y de páginas individuales con sus bloques en `out/pages/`.
- Detección de bloques de layout mediante dos modelos complementarios (PP-DocLayoutV4 y docling-layout-heron).
- No se documentan capacidades de tool calling, razonamiento agente ni multimodalidad más allá de la lectura de imagen.

## Casos de uso

- Digitalización de facturas árabes (con formato de factura fiscal simplificada o similar): el modelo devuelve cada tabla de cliente, impuestos y líneas de detalle como HTML, manteniendo columnas y cifras alineadas, de modo que los importes pueden parsearse después sin reconstruir la rejilla manualmente.
- Automatización de cuentas a pagar y entrada contable: extracción de número de factura, fecha hijri, importes, IVA e IBAN directamente a Markdown/HTML para volcado a ERP, usando el orden RTL para no invertir columnas.
- Archivado y búsqueda de contratos y expedientes: la conversión de PDFs a Markdown permite indexación sobre texto con el orden de lectura correcto, priorizando la columna derecha en tablas árabes.
- Lectura de formularios y documentos administrativos: con soporte de manuscrito moderno, es adecuado para digitalizar formularios cumplimentados a mano a una velocidad de aproximadamente 2 segundos por página en una RTX 4070 Ti.
- Digitalización de manuscritos y documentos históricos: el modelo declara capacidad sobre manuscritos antiguos, útil en proyectos de patrimonio documental árabe.
- Procesamiento por lotes en servidor: el modo de lector persistente (`serve_reader.sh`) evita recargar el modelo entre lotes, adecuado para pipelines con miles de páginas.
- Extracción de datos de tablas multicontorno (por ejemplo, resúmenes de bases de datos o tablas técnicos cuando el léxico es inglés), aprovechando la salida HTML.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta una cifra operativa: aproximadamente 2 segundos por página en una RTX 4070 Ti.

## Requisitos de hardware

- GPU: una única tarjeta NVIDIA con 12 GB de VRAM o más.
- Entorno: Linux o WSL2 obligatorio; los pesos y los dos entornos Python (unos 16 GB) debe alojarse en disco Linux (un disco Windows montado en `/mnt/d` es mucho más lento; el autor reporta 85 minutos de instalación en ese caso).
- Consumo de VRAM estimado: no se detalla, pero se deriva de los pesos del lector en bfloat16 (~1,8 GB) más el lector, los dos modelos de layout y las activaciones; el requisito declarado es de 12 GB.
- Modelo de referencia del autor: NVIDIA RTX 4070 Ti, aproximadamente 2 segundos por página.
- Despliegue: scripts propios (`setup.sh`, `ocr.sh`), opción de memoria de lector (`serve_reader.sh`) para lotes repetidos; no se documentan adaptaciones a vLLM, llama.cpp, Ollama ni TGI.
- Python: 3.10 o superior, con `huggingface_hub` para la descarga.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Observaciones |
|---|---|---|---|---|---|---|
| Jata-AI/jata-ocr-mini | 905.601.648 (lector) | No disponible | ar, en | other | safetensors | Afinado sobre PaddleOCR-VL 1.8, con dos modelos de layout |
| PaddlePaddle/PaddleOCR-VL-1.8 | No disponible | No disponible | No disponible | No disponible | No disponible | Modelo base del lector |
| PaddlePaddle/PP-DocLayoutV4 | No disponible | No disponible | No disponible | No disponible | No disponible | Modelo de layout incluido en el repositorio |
| Docling docling-layout-heron | No disponible | No disponible | No disponible | No disponible | No disponible | Modelo de layout incluido, no publicado por Jata |

## Limitaciones y advertencias

- Solo cubre árabe e inglés; no se documenta soporte para otros idiomas.
- La licencia es `other`: no se detallan los términos concretos de uso comercial, por lo que debe revisarse el texto de licencia antes de emplearlo en producción.
- No se documentan la longitud de contexto ni el límite de tamaño de página/PDF; el uso con documentos muy largos requiere troceado externo.
- El modelo reside sobre PaddleOCR-VL 1.8 y los modelos de layout de terceros: cualquier limitación de esos modelos base (sesgos, alucinaciones en reconocimiento) se hereda.
- Riesgo de error en manuscrito antiguo, sellos y tablas complejas: la model card no aporta métricas de precisión (CER/WER) ni tasas de error de tablas.
- El orden RTL se aplica por heurística sobre páginas y tablas árabes; documentos mixtos árabe-inglés pueden requerir validación manual.
- Renderizado de tablas a HTML y extracción de cifras (por ejemplo, importes con separadores de miles) deben validarse en el pipeline downstream antes de volcar a un sistema contable.
- El pipeline requiere Linux/WSL2 con GPU NVIDIA de 12 GB o más; no apto para CPU ni para GPUs de consumo con menos memoria.
- Requiere instalar dos entornos Python (aproximadamente 16 GB) y seguir exactamente las versiones de librerías fijadas en `route/` para reproducir el comportamiento del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jata-AI/jata-ocr-mini
- Sitio del autor: https://jata.sa
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Modelo de layout (PaddlePaddle): https://huggingface.co/PaddlePaddle/PP-DocLayoutV4
- Modelo de layout (Docling): no disponible
- Paper: no disponible
- Repositorio de código: no disponible
- Demos: no disponible
