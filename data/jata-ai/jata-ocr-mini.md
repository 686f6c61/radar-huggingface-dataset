# Jata-AI/jata-ocr-mini

## Resumen

Jata OCR Mini es un modelo de reconocimiento óptico de caracteres (OCR) especializado en documentos árabes, desarrollado por Jata (jata.sa) y publicado en Hugging Face bajo el identificador `Jata-AI/jata-ocr-mini`. Se trata de un fine-tune de PaddleOCR-VL 1.8 orientado a la extracción de texto de PDF e imágenes, con salida en Markdown y tablas en HTML, respetando el orden de lectura de derecha a izquierda propio del árabe. El modelo lee páginas impresas, formularios, facturas, tablas, sellos, escritura manual moderna y manuscritos antiguos.

El componente principal es un lector de 905.601.648 parámetros en bfloat16, empaquetado junto con dos modelos de layout (PP-DocLayoutV4 de PaddleOCR y docling-layout-heron de Docling) que localizan los bloques de la página antes de que el lector los transcriba. El repositorio ocupa 2,1 GB y está pensado para ejecutarse en Linux o WSL2 con una única GPU NVIDIA de 12 GB o más, procesando aproximadamente una página cada dos segundos en una RTX 4070 Ti.

Su relevancia radica en cubrir un nicho poco atendido: el OCR de alta fidelidad para árabe con preservación de estructura tabular y orden de lectura correcto, algo crítico en facturación, contratos y documentación administrativa en países del Golfo. La versión publicada es `jata_t15_2` (primera release, fechada el 15 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lector de visión-lenguaje fine-tuneado desde PaddleOCR-VL 1.8, con pipeline de layout en dos etapas (PP-DocLayoutV4 + docling-layout-heron) |
| Parametros totales | 905.601.648 (lector principal, bfloat16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16, safetensors) |
| Idiomas soportados | Árabe (ar) e inglés (en) |
| Licencia | other (licencia personalizada del autor; consultar términos en el repositorio) |
| Formato de pesos | safetensors (lector de 1,8 GB; layout models de 137 MB y 172 MB) |
| Entrada | PDF, PNG, JPG |
| Salida | Markdown con tablas en HTML |
| Hardware minimo | Linux o WSL2, una GPU NVIDIA con 12 GB o mas |
| Velocidad | ~2 segundos por pagina en RTX 4070 Ti |
| Version | jata_t15_2 (2026-12-15) |
| SHA256 de `reader/model.safetensors` | `76604b5307ce04740e8320ae569f52f9b907463a0556b092db145143ea77a037` |

## Arquitectura y entrenamiento

El sistema combina tres modelos en un único paquete. Dos modelos de layout detectan los bloques de contenido en la página (PaddleOCR PP-DocLayoutV4, 137 MB, y Docling docling-layout-heron, 172 MB, ambos usados tal como se publicaron), y el lector principal —fine-tuneado desde PaddleOCR-VL 1.8 con 905.601.648 parámetros— transcribe cada bloque a Markdown. La innovación del pipeline reside en tres mecanismos añadidos por el autor: una "table catch" que recupera tablas detectadas por Docling pero omitidas por PaddleOCR, una relectura de página completa cuando toda la página es una única tabla, y una ordenación de lectura específica para árabe (derecha a izquierda, con la columna más a la derecha primero en cada fila de tabla).

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset de fine-tuning ni si se aplicaron técnicas de RLHF o DPO. El modelo base PaddleOCR-VL 1.8 aporta la arquitectura visión-lenguaje subyacente; el fine-tuning de Jata se orienta específicamente a documentos árabes con estructura tabular compleja.

## Capacidades

- Extracción de texto de PDF, PNG y JPG a Markdown, con tablas convertidas a HTML.
- Reconocimiento de páginas impresas, formularios, facturas, tablas, sellos, escritura manual moderna y manuscritos antiguos.
- Orden de lectura correcto para árabe (derecha a izquierda), incluyendo orden de columnas en tablas árabes.
- Detección de bloques mediante dos modelos de layout complementarios (PaddleOCR y Docling) con recuperación de tablas omitidas.
- Relectura de página completa cuando toda la página es una tabla.
- Soporte bilingüe árabe-inglés.
- Procesamiento por lotes de PDFs y carpetas de imágenes, con salida por página y por documento.
- Servidor de lectura persistente para evitar el arranque repetido del modelo en lotes grandes.
- No se indica soporte de tool calling, agentes, visión general fuera de OCR ni modo de razonamiento.

## Casos de uso

- Digitalización de facturas árabes: el modelo extrae encabezados, datos del cliente, líneas de detalle y totales como Markdown con tablas HTML, lo que permite alimentar sistemas de contabilidad o ERP sin transcripción manual.
- Procesamiento de contratos y documentos legales en árabe: la preservación del orden de lectura de derecha a izquierda y la separación por bloques facilitan la indexación posterior en motores de búsqueda o sistemas RAG.
- Extracción de formularios administrativos: la detección de bloques con dos modelos de layout permite capturar campos etiqueta-valor en documentos escaneados de organismos públicos.
- Archivo de manuscritos antiguos: el modelo declara capacidad de leer manuscritos antiguos, útil para proyectos de preservación documental y humanidades digitales.
- Automatización de back-office en países del Golfo: facturación con IVA (15 %), datos de IBAN y registros comerciales se extraen con estructura, reduciendo la introducción manual en procesos financieros.
- Pipeline de digitalización masiva por lotes: el script `ocr.sh` procesa carpetas completas de PDFs e imágenes generando un Markdown por documento y páginas individuales en `out/pages/`, adecuado para digitalizar archivos completos.
- Extracción de tablas para análisis de datos: la conversión a HTML tabular permite parsear directamente a DataFrames y alimentar cuadros de mando o procesos ETL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento proporcionado por el autor es la velocidad de inferencia: aproximadamente 2 segundos por página en una NVIDIA RTX 4070 Ti.

## Requisitos de hardware

- VRAM estimada: 12 GB o más según el autor (lector de 905 M de parámetros en bfloat16 más los dos modelos de layout).
- GPU recomendadas: NVIDIA RTX 4070 Ti (referencia del autor, ~2 s/página); cualquier GPU NVIDIA con 12 GB o más de VRAM.
- No cabe en GPUs de consumo con menos de 12 GB (por ejemplo, RTX 3060 de 12 GB es el mínimo teórico; tarjetas de 8 GB no son suficientes según los requisitos declarados).
- Sistema operativo: Linux o WSL2. El autor advierte que mantener el entorno en disco Linux (no en `/mnt/d` de Windows) es crítico: la instalación en disco Windows tardó 85 minutos en sus pruebas.
- Despliegue: scripts propios `setup.sh` y `ocr.sh`; servidor de lectura persistente vía `route/serve_reader.sh`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Entorno: dos entornos Python en `./envs` que ocupan unos 16 GB; requiere Python 3.10 o superior con venv.
- Latencia y throughput: ~2 segundos por página en RTX 4070 Ti; no se publican cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| Jata OCR Mini | 905,6 M (lector) | ar, en | No disponible | other | OCR de documentos árabes con tablas y orden RTL |
| PaddleOCR-VL 1.8 (base) | No disponible | Multilingüe | No disponible | No disponible | OCR visión-lenguaje general |
| PP-DocLayoutV4 | No disponible (137 MB) | No aplica (layout) | No disponible | No disponible | Detección de bloques de página |
| docling-layout-heron | No disponible (172 MB) | No aplica (layout) | No disponible | No disponible | Detección de bloques de página |

Jata OCR Mini se diferencia de su modelo base por el fine-tuning específico para árabe y por el pipeline de recuperación de tablas y orden de lectura RTL. No se dispone de datos de benchmarks que permitan comparar su precisión frente a PaddleOCR-VL 1.8 u otras soluciones de OCR árabe.

## Limitaciones y advertencias

- Licencia "other": es una licencia personalizada del autor; es imprescindible revisar los términos del repositorio antes de cualquier uso comercial.
- Solo soporta árabe e inglés; otros idiomas no están cubiertos.
- Requiere al menos 12 GB de VRAM en una GPU NVIDIA y sistema Linux o WSL2; no hay soporte declarado para macOS, CPU pura ni GPUs AMD.
- La instalación es pesada: dos entornos Python que ocupan ~16 GB, y el proceso de setup es lento en discos Windows montados en WSL2 (85 minutos en las pruebas del autor).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la versión es la primera release (jata_t15_2): no hay historial de estabilidad en producción.
- Riesgo de alucinación en OCR: como todo modelo visión-lenguaje, puede transcribir caracteres incorrectos o inventar texto en zonas de baja calidad; no se han publicado métricas de error (CER/WER) que permitan cuantificarlo.
- La descarga requiere autenticación con un token de lectura de la cuenta JataAI, lo que añade una dependencia de acceso.
- No se especifica la longitud de contexto del lector, por lo que el comportamiento con páginas extremadamente densas o tablas muy grandes no está documentado.
- El orden de lectura RTL está optimizado para árabe; documentos mixtos o con layouts atípicos pueden requerir revisión manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jata-AI/jata-ocr-mini
- Modelo base PaddleOCR-VL 1.8: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Sitio del autor (Jata): https://jata.sa
