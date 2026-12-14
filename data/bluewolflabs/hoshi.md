# BlueWolfLabs/hoshi

## Resumen
Hoshi es un modelo de reconocimiento óptico de caracteres (OCR) y análisis de documentos desarrollado por Blue Wolf Labs. Convierte imágenes de páginas y PDF en Markdown limpio, preservando el orden de lectura, encabezados, listas, tablas en HTML y fórmulas en LaTeX. Está construido como un ajuste fino de TeleOCR (StarDoc-AI) y cuenta con 1,47 mil millones de parámetros, lo que le permite ejecutarse en una única GPU de 24 GB.

El modelo destaca por su capacidad para procesar tanto documentos digitales y escaneados como fotografías tomadas con cámara, enderezando páginas giradas o inclinadas antes de leerlas. En el leaderboard oficial PureDocBench (60 modelos, a 13 de diciembre de 2026) ocupa el segundo puesto con una puntuación de 79,93, a la par de modelos mucho más grandes como GLM-5.3-Flash (321B totales, 18B activos). Su relevancia actual radica en ofrecer un rendimiento de primer nivel en extracción de documentos con un tamaño reducido y una licencia que permite uso gratuito a particulares, investigadores y empresas pequeñas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de visión-lenguaje, ajuste fino de TeleOCR) |
| Parámetros totales | 1,47 mil millones |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Hoshi License 1.0 (gratuita hasta 30.000 USD de ingresos mensuales; restricciones para uso comercial y como servicio alojado) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
Hoshi es un ajuste fino de TeleOCR (StarDoc-AI), un modelo de visión-lenguaje orientado a la lectura de documentos. El repositorio distribuye dos conjuntos de pesos: `base/`, que contiene los pesos originales de TeleOCR sin modificar (Apache-2.0) para escaneos y documentos digitales, y `photo/`, con los pesos adaptados por Blue Wolf Labs para fotografías de cámara. Un pequeño enrutador de páginas (`page_router.npz`) decide automáticamente qué conjunto de pesos usar para cada página.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El modelo incluye un paso de enderezado de páginas giradas o inclinadas antes de la lectura. La model card indica que no se utilizó ninguna página del benchmark para el entrenamiento.

## Capacidades
- Extracción de texto en orden de lectura desde imágenes de páginas y PDF.
- Detección y preservación de encabezados y listas.
- Conversión de tablas a bloques HTML `<table>`.
- Conversión de fórmulas a LaTeX (display entre `$$ ... $$` e inline entre `$ ... $`).
- Procesamiento de documentos digitales, escaneos y fotografías de cámara.
- Enderezado automático de páginas giradas o inclinadas.
- Enrutamiento automático entre pesos `base/` y `photo/` según el tipo de página.
- Salida en Markdown por página.
- Lectura de PDF multipágina (un string Markdown por página).
- Modo de detalles que informa qué pesos leyeron cada página.

## Casos de uso
- Digitalización de facturas y recibos: el modelo convierte fotografías de facturas en Markdown estructurado, extrayendo tablas de conceptos e importes como HTML, lo que facilita su posterior parseo y carga en sistemas de contabilidad.
- Procesamiento de informes PDF: mediante `read_pdf`, se obtiene un Markdown por página que preserva encabezados y listas, adecuado para indexar documentación corporativa en sistemas de búsqueda o RAG.
- Extracción de fórmulas científicas: la conversión a LaTeX permite recuperar ecuaciones de artículos y apuntes para su uso en editores matemáticos o pipelines de publicación.
- Automatización de archivo documental: el enrutador integrado selecciona automáticamente los pesos adecuados para escaneos o fotos, lo que simplifica el procesamiento masivo de lotes heterogéneos de documentos.
- Digitalización de tablas financieras: la salida HTML de tablas permite integrar datos tabulares de balances o estados de cuenta en hojas de cálculo o bases de datos.
- Lectura de documentos fotografiados en movilidad: gracias al ajuste `photo/` y al enderezado de páginas, es viable capturar documentos con el móvil y obtener Markdown legible sin escáner.
- Integración en pipelines con vLLM: el modelo se puede desplegar en vLLM 0.11 registrando la clase `HoshiForConditionalGeneration`, lo que permite servir la extracción documental como servicio interno.

## Benchmarks y rendimiento

Resultados en PureDocBench (1.475 páginas, cada una como archivo limpio, escaneo y foto; puntuación media de las tres):

| Puesto | Modelo | Parámetros | Clean | Scanned | Photo | Score |
|---|---|---|---|---|---|---|
| 1 | Tsuki (Blue Wolf Labs, solo alojado) | 7,58B | 89,01 | 82,01 | 72,56 | 81,19 |
| 2 | Hoshi (este repositorio) | 1,47B | 88,49 | 80,44 | 70,86 | 79,93 |
| 3 | GLM-5.3-Flash | 321B total, 18B activos | 83,04 | 81,03 | 74,99 | 79,69 |
| 4 | TeleOCR (base de Hoshi) | No disponible | 87,16 | 79,40 | 69,08 | 78,55 |

Las dos entradas de Blue Wolf Labs están marcadas como reportadas por el autor en el leaderboard. La model card señala que Hoshi y GLM-5.3-Flash están dentro del margen de ruido, por lo que se consideran a la par.

## Requisitos de hardware
- VRAM estimada: se requiere una GPU NVIDIA con al menos 24 GB de memoria para la inferencia con los pesos del paquete `hoshi-ocr`.
- GPU recomendadas: L4, A10 o RTX 4090 (24 GB).
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB).
- Sistema operativo: Linux, Python 3.10 o superior.
- Opciones de despliegue: paquete `hoshi-ocr` (con extra `[gpu]`) o vLLM 0.11 registrando la clase `HoshiForConditionalGeneration` mediante `--hf-overrides '{"architectures": ["HoshiForConditionalGeneration"]}'`. El enrutador de páginas y los pasos de lectura (tablas, fórmulas, diseño) solo están disponibles en el paquete.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | PureDocBench Score | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hoshi | 1,47B | 79,93 | Hoshi License 1.0 (gratuita hasta 30.000 USD/mes) | Pesos abiertos en Hugging Face y API alojada |
| Tsuki | 7,58B | 81,19 | No disponible | Solo alojado (API) |
| GLM-5.3-Flash | 321B total, 18B activos | 79,69 | No disponible | No disponible |
| TeleOCR | No disponible | 78,55 | Apache-2.0 | Pesos abiertos en Hugging Face |

Hoshi ofrece un rendimiento cercano a Tsuki (7,58B) y a GLM-5.3-Flash (321B totales) con solo 1,47B de parámetros, lo que reduce drásticamente los requisitos de hardware. Frente a su base TeleOCR, mejora la puntuación global de 78,55 a 79,93, especialmente en la categoría de fotografías (70,86 frente a 69,08).

## Limitaciones y advertencias
- Procesa una página cada vez: no realiza fusión de tablas entre páginas ni resúmenes a nivel de documento.
- La escritura manual, las fotografías de muy baja resolución y los diseños muy estilizados producen resultados más débiles.
- Como todo modelo, puede cometer errores de lectura; conviene verificar números importantes antes de confiar en ellos.
- Licencia restrictiva: gratuita solo si la organización (con todas sus filiales) no ha superado los 30.000 USD de ingresos en ningún mes de los últimos 12 meses; por encima, se requiere licencia comercial.
- Prohibido ofrecer Hoshi a terceros como servicio alojado o API, y prohibido vender Hoshi o derivados.
- Al compartir Hoshi o un derivado, es obligatorio incluir la licencia, el archivo NOTICE y la línea "Built with Hoshi".
- Solo soporta inglés.
- Los pesos `photo/` están adaptados por Blue Wolf Labs bajo la Hoshi License 1.0, mientras que los pesos `base/` de TeleOCR permanecen bajo Apache-2.0.
- Al usar vLLM sin el paquete `hoshi-ocr`, el motor no arranca porque construye el modelo de lenguaje incorrecto.

## Enlaces
- Hugging Face: https://huggingface.co/BlueWolfLabs/hoshi
- Repositorio GitHub del paquete: https://github.com/BlueWolfLabs/hoshi
- Sitio de Blue Wolf Labs (API alojada y licencias comerciales): https://bluewolflabs.ai
- Leaderboard PureDocBench: https://huggingface.co/spaces/zhihengli-casia/PureDocBench-Leaderboard
- Modelo base TeleOCR: https://huggingface.co/StarDoc-AI/TeleOCR
