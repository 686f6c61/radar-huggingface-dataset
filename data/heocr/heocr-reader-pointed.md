# HeOCR/heocr-reader-pointed

## Resumen

heocr-reader-pointed v2.0 es un modelo OCR especializado en el reconocimiento de una sola línea de texto hebreo impreso con signos vocálicos (niqqud), desarrollado por el proyecto HeOCR. Se distribuye en formato ONNX y está diseñado para ejecutarse en CPU mediante ONNX Runtime, lo que lo hace adecuado para integrarse en flujos de procesamiento documental sin necesidad de GPU. El modelo cubre tres convenciones de escritura: hebreo moderno, bíblico y litúrgico.

La versión 2.0 sustituye a las versiones 1.0 y 1.1 y se reentrenó sobre listas de datos que excluyen textos con licencias no comerciales detectados en las versiones anteriores. Según el autor, el rendimiento en sus páginas de desarrollo es equivalente al de v1.1, sin ganancia neta. El modelo parte de heocr-reader-print v1.0 y se ajusta en tres fases (encoder, corrección por convención y corrección de marcas vocálicas).

El repositorio ocupa aproximadamente 0,1 GB y el archivo de pesos principal pesa 18.319.243 bytes. La relevancia actual reside en que cubre un nicho poco servido (hebreo con niqqud, incluyendo Biblia y libros de oración) con licencia Apache 2.0 y despliegue ligero en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de reconocimiento de líneas con salida CTC (CRNN; detalles internos de capas no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada: imagen de línea `[1, 1, 48, width]` + índice de convención `[1]`) |
| Tipos de cuantizacion | no disponible (pesos ONNX; cuantización no documentada) |
| Idiomas soportados | hebreo (he) con niqqud |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`heocr-reader-pointed-v2.0.onnx`) |

## Arquitectura y entrenamiento

El modelo es un reconocedor de líneas de texto con salida de logits CTC. La entrada es una imagen float32 de forma `[1, 1, 48, width]` junto con un índice int64 de convención (0 moderno, 1 bíblico, 2 litúrgico). La salida son logits CTC que deben decodificarse en orden visual y después convertirse al orden de lectura hebreo (de derecha a izquierda). La imagen debe escalarse a 48 píxeles de alto con filtro Lanczos, según los metadatos ONNX (`heocr.crnn.resample`); la versión 1.1 usaba filtro bilineal. Los metadatos incluyen además el alfabeto, los nombres de convención y el umbral de confianza.

El entrenamiento parte de heocr-reader-print v1.0 y consta de tres fases: (1) encoder con 2.560.000 imágenes de línea generadas aleatoriamente a partir de escaneos de líneas impresas y líneas sintéticas, con 588.216 líneas etiquetadas en total; (2) primera corrección por convención con 42.658 líneas y 969 pasos; (3) segunda corrección centrada solo en marcas vocálicas con 10.086 líneas recortadas de escaneos y fotografías, 211 pasos, sin modificar las letras. Las fuentes de las fases 2 y 3 incluyen Project Ben-Yehuda (dominio público), actas del Knesset, leyes del Estado de Israel, fotografías privadas de una Biblia hebrea impresa, libros de oración históricos (Farhi 1917, Torah Ohr 1896, HaAvodah 1911, Vilna Gaon 1895), la Biblia Salkinson–Ginsburg de 1886, el libro de oración Nachmuli (Corfú, 1885) y material de Internet Archive y Wikimedia Commons. En la fase 2, las líneas de Ben-Yehuda, Knesset y leyes se generaron con fuentes abiertas; la corrección resultante para impresión moderna está desactivada en este archivo porque no aportaba mejora.

## Capacidades

- Reconocimiento de texto (OCR) de una línea de hebreo impreso con niqqud en tres convenciones: moderna, bíblica y litúrgica.
- Salida CTC decodificable en orden visual, con conversión posterior a orden de lectura hebreo.
- Ejecución en CPU mediante ONNX Runtime, sin requerir GPU.
- Integración con el ecosistema HeOCR para procesamiento de páginas completas: HeOCR localiza las líneas y conserva el texto de Tesseract cuando el lector no alcanza suficiente confianza.
- Selección de convención mediante un índice entero en la entrada.
- Umbral de confianza expuesto en los metadatos ONNX.
- No soporta escritura manuscrita ni hebreo impreso sin puntos vocálicos (el autor recomienda otro lector para esos casos).
- No transcribe cantilación ni meteg.
- No distingue qamats qatan de qamats.

## Casos de uso

- Digitalización de libros de oración y biblias impresas: el modelo reconoce líneas con niqqud en convenciones bíblica y litúrgica, permitiendo extraer texto de ediciones históricas (por ejemplo, Farhi 1917 o Vilna Gaon 1895) que los OCR genéricos suelen degradar al ignorar o confundir las marcas vocálicas.
- Procesamiento de páginas completas con HeOCR: combinando el localizador de líneas de HeOCR con este lector, se puede convertir un PDF o un escaneo en texto hebreo puntuado línea a línea, con respaldo automático a Tesseract cuando la confianza del lector cae por debajo del umbral.
- Corpus lingüísticos y filológicos: investigadores que necesitan texto hebreo puntuado fiel para análisis morfológico o estudios de vocalización pueden usar el modelo para transcribir ediciones modernas y bíblicas, aunque deben validar manualmente las marcas pequeñas o dañadas.
- Digitalización de actas y legislación israelí: aunque la corrección de impresión moderna está desactivada, el encoder entrenado con líneas de Knesset y leyes del Estado de Israel permite reconocer texto administrativo impreso, útil para archivos parlamentarios o jurídicos.
- Automatización de bibliotecas digitales: el bajo peso (18 MB) y la ejecución en CPU facilitan el despliegue en servidores sin GPU para procesar lotes de escaneos de dominio público de Project Ben-Yehuda o Internet Archive.
- Integración en pipelines de preservación documental: al ser un archivo ONNX con metadatos de alfabeto y umbral, puede incrustarse en flujos de digitalización que necesiten un componente ligero y determinista para líneas hebreas puntuadas, con verificación posterior por confianza.
- Extracción de texto de fotografías de libros impresos: el modelo se evaluó con fotografías tomadas con Samsung A33 y Pixel 9a (inclinadas y con app de escaneo), por lo que es aplicable a capturas móviles de páginas, siempre que las marcas vocálicas sean legibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la información disponible. El autor proporciona una comprobación de desarrollo (no held-out) comparando v2.0 frente a v1.1 en 15 páginas impresas, medida como cambio en errores de marcas vocálicas por cada 100 marcas (valores negativos mejores):

| Fotografiado con | Cambio | Intervalo 95% |
|---|---:|---:|
| Samsung A33 | -0,32 | [-0,64, -0,12] |
| Pixel 9a, en ángulo | +0,10 | [-0,24, +0,41] |
| Pixel 9a, app de escaneo | -0,20 | [-0,53, +0,11] |
| Las tres condiciones | -0,14 | [-0,36, +0,03] |

En un escaneo de oficina de las mismas páginas, v2.0 comete ligeramente más errores de letra que v1.1 (+0,10 por 100 letras, intervalo [+0,01, +0,23]) y detecta ligeramente menos marcas vocálicas (0,3 puntos menos, intervalo [0,02, 0,7]).

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; el archivo ONNX pesa 18,3 MB y el repositorio 0,1 GB, por lo que la huella de memoria es mínima.
- GPU recomendadas: no disponibles ni necesarias; el modelo está pensado para ONNX Runtime en CPU.
- Cabe en cualquier GPU consumer y en CPU convencional; no se documentan requisitos mínimos de CPU.
- Opciones de despliegue: ONNX Runtime (vía directa o a través de la herramienta HeOCR, con `heocr --download-model pointed` y `heocr book.pdf --ocr-model pointed`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| heocr-reader-pointed v2.0 | OCR de línea CTC (ONNX) | Hebreo con niqqud | Imagen de línea `[1,1,48,width]` | Apache 2.0 | Hugging Face, 0 descargas |
| heocr-reader-print v1.0 | OCR de línea (ONNX) | Hebreo impreso sin puntos | Imagen de línea | no disponible en la información | Hugging Face (referenciado por el autor) |
| Tesseract | OCR de página completo | Multilingüe (incluye hebreo) | Imagen de página | Apache 2.0 | Ampliamente disponible |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada. El autor indica que HeOCR usa Tesseract como respaldo cuando este lector no alcanza confianza suficiente, lo que sugiere que Tesseract no cubre bien el hebreo puntuado.

## Limitaciones y advertencias

- No apto para escritura manuscrita ni para hebreo impreso sin puntos vocálicos; el autor recomienda otro lector para esos casos.
- Las marcas pequeñas o dañadas pueden perderse.
- No distingue qamats qatan de qamats.
- No transcribe cantilación ni meteg.
- La corrección para impresión moderna está desactivada en este archivo porque no aportaba mejora.
- Fallos conocidos en los datos de entrenamiento: 955 líneas de la fase 2 dibujadas con Open Sans tienen un punto holam fusionado con la letra (etiqueta con punto no visible; afecta solo a líneas modernas, cuya corrección está desactivada); se estima que unas 1.820 de las 2.560.000 imágenes de la fase 1 usan Tinos Regular, que dibuja las marcas debajo de la línea junto a sus letras.
- La lista de entrenamiento del lector base heocr-reader-print v1.0 (537.004 líneas) se perdió y no puede verificarse en cuanto a licencias ni a los dos fallos de fuente.
- En escaneos de oficina, v2.0 comete ligeramente más errores de letra y detecta algo menos de marcas vocálicas que v1.1.
- Las cifras de desarrollo no son un resultado held-out (las páginas se usaron para elegir el modelo).
- Licencia de los pesos: Apache 2.0; las fuentes de entrenamiento tienen sus propios términos, detallados en el archivo NOTICE del repositorio.
- El modelo solo procesa una línea; para páginas completas es necesario un localizador de líneas (HeOCR).

## Enlaces

- Hugging Face: https://huggingface.co/HeOCR/heocr-reader-pointed
- Repositorio HeOCR: https://github.com/HeOCR/heocr
- Modelo base heocr-reader-print v1.0: https://huggingface.co/HeOCR/heocr-reader-print
- Licencia Apache 2.0: https://huggingface.co/HeOCR/heocr-reader-pointed/blob/main/LICENSE
- Aviso de atribución y créditos: https://huggingface.co/HeOCR/heocr-reader-pointed/blob/main/NOTICE
