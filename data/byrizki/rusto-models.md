# byrizki/rusto-models

## Resumen

Rusto Models es una coleccion de repositorio de modelos preentrenados de OCR (reconocimiento optico de caracteres) publicada por el usuario independiente byrizki. Reune en un unico repositorio pesos derivados de PP-OCR (versiones 4, 5 y 6) en sus variantes mobile, server, tiny, small y medium, junto con los modelos de Indra OCR de Datalab (deteccion, reconocimiento, orden de lectura, orientacion, clasificacion de escritura, deteccion de formulas matematicas) y una serie de modulos auxiliares de inteligencia documental (desentorchado de documentos, analisis de layout CDLA y PubLayNet, clasificador de direccion de linea).

El valor diferencial del repositorio no esta en arquitecturas novedosas, sino en el empaquetado: cada peso se ofrece en tres formatos (`.mnn` para Alibaba MNN mediante el runtime puro en Rust `rusto-nn`, `.rten` para RTen mediante `rusto-rten`, y `.onnx` para ONNX Runtime o inspeccion) de modo que el mismo pipeline de OCR pueda ejecutarse en nativo (Linux, macOS, Windows, Android, iOS), WebAssembly, Node.js, Python, C# .NET, Go y Flutter sin dependencias de C. Ademas se habilitan cabeceras CORS para descarga directa via URL.

Con 3,1 GB de tamano de repositorio, cero descargas y cero likes en el momento de la consulta, se trata de un proyecto de infraestructura reciente (creado en noviembre de 2026) dirigido a desarrolladores que quieren integrar OCR ligero en aplicaciones Rust o multiplataforma sin arrastrar el ecosistema Python de PaddleOCR. Al ser modelos de OCR y no modelos de lenguaje, no existen parametros en el sentido habitual de LLM ni ventana de contexto: el equivalente funcional son los diccionarios de vocabulario y los tamanos de imagen de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes de deteccion de texto y reconocimiento de texto tipo PP-OCR (CNN + CRNN/recognition head); no disponible el detalle exacto de capas por peso |
| Parametros totales | No disponible (los pesos se documentan por tamano de fichero, no por numero de parametros). Ejemplos: `indraocr/det` 384 KB, `indraocr/rec` 4,9 MB, `indraocr/rec_cjk` 9,8 MB, `indraocr/math_enc` 9,5 MB, `modules/uvdoc` 31 MB |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision OCR sin ventana de contexto; el limite practico es la resolucion de imagen, no especificada) |
| Tipos de cuantizacion | FP32 por defecto, FP16 (`ppocrv6-tiny-fp16`), INT8 (`ppocrv6-tiny-int8`, `ppocrv6-small-int8`, `ppocrv6-medium-int8`) |
| Idiomas soportados | Multilingue: latin (diccionarios `dict.txt`), CJK (chino, japones, coreano) via `indraocr/rec_cjk`, RTL (arabe, persa, urdu) via `indraocr/rec_rtl`, idiomas de escritura cirilica (via `multilingual/`) y lenguas del mundo extendidas via `indraocr/rec_world`; la lista completa de idiomas de `multilingual/` no esta disponible |
| Licencia | MIT para el empaquetado RustO; los pesos de `indraocr/` proceden de `datalab-to/indra-ocr` bajo una licencia OpenRAIL-M modificada (uso gratuito para investigacion, uso personal y organizaciones por debajo de 20 M USD de financiacion o ingresos, no competitiva contra la API de Datalab). PP-OCR y modulos auxiliares: no disponible el detalle de licencia en la informacion proporcionada |
| Formato de pesos | MNN (`.mnn`), RTen (`.rten`), ONNX (`.onnx`); diccionarios en `.txt` y metadatos en `.json` |

## Arquitectura y entrenamiento

Todos los pesos son modelos de vision para foto a texto, no transformers autoregresivos ni modelos MoE. El pipeline tipico es el de PP-OCR: un detector (`det`) que localiza cajas de texto en la imagen y un reconocedor (`rec`) que transcribe cada recorte contra un diccionario de vocabulario (`dict.txt` o `meta.json`). Sobre esa base, el repositorio suma clasificadores auxiliares (orientacion de pagina, direccion de linea de 180 grados, script y sistema de escritura, deteccion de formulas) y un modulo de ordenacion neural de lectura (`indraocr/order`, 2,9 MB) para documentos con multiples columnas.

En la seccion Indra OCR se documenta un encoder y decoder de formulas matematicas separados (`math_enc` 9,5 MB, `math_dec_init` 1,3 MB, `math_dec_step` 7,6-8,1 MB, con vocabulario LaTeX `math_meta.json`), lo que indica un reconocimiento de formulas en dos fases (codificacion de la imagen y decodificacion autorregresiva hacia LaTeX). Los modulos `modules/uvdoc` (31 MB) implementan desentorchado 3D de documentos y `modules/layout_cdla` / `modules/layout_publaynet` (6,9 MB) analisis de layout de 10 y 5 clases respectivamente.

No se dispone de informacion sobre el numero de tokens, composicion del dataset, procedencia exacta del entrenamiento ni si hubo tecnicas de ajuste tipo RLHF/DPO (no aplicables en este tipo de modelos). No se declaran innovaciones tecnicas mas alla del empaquetado multiplataforma y de la conversion a los runtimes MNN, RTen y ONNX.

## Capacidades

- Deteccion de texto en imagen (`det`) y reconocimiento de texto (`rec`) en pipeline completo para PP-OCRv4, v5 y v6 en distintos tamanos.
- Reconocimiento multilingue: CJK (`rec_cjk`), RTL (`rec_rtl`), lenguas extendidas (`rec_world`), arabe y cirilico en `multilingual/`.
- Clasificacion de orientacion de pagina (`orient`, `modules/orient`) y de direccion de linea (`modules/cls`).
- Clasificacion de script o sistema de escritura (`indraocr/script`) y de formulas matematicas (`indraocr/mathcls`).
- Reconocimiento de formulas matematicas a LaTeX mediante encoder y decoder autorregresivo.
- Ordenacion neural de lectura y ordenacion de columnas (`indraocr/order`).
- Analisis de layout documental con dos esquemas: CDLA (10 clases) y PubLayNet (5 clases).
- Desentorchado 3D de documentos fotografiados (`modules/uvdoc`).
- Inferencia sin dependencias C en Rust, Python, Node.js, WebAssembly, Android, iOS, React Native, C# .NET, Go y Flutter.
- Acceso directo a los pesos por URL con CORS habilitado.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto libre: es una libreria de vision OCR.

## Casos de uso

- Digitalizacion de documentos escaneados en aplicaciones de escritorio: usar `ppocrv6-medium` (o `ppocrv6-server` en v5) para extraer texto con alta exactitud, con `modules/orient` para corregir paginas giradas y `modules/uvdoc` para enderezar fotos de documentos.
- Ticket y factura en aplicaciones moviles android/iOS: los pesos `ppocrv6-tiny` (en INT8 o FP16) y `ppocrv5-mobile` ocupan pocos megas y se ejecutan con `rusto-nn` en el dispositivo sin conexion a red.
- OCR en navegador con WebAssembly: usar los pesos `.rten` via `rusto-rten` para procesar imagenes localmente en el cliente, evitando enviar documentos a un servidor.
- Extraccion de layout en pipelines de ingesta documental: combinar `modules/layout_publaynet` o `modules/layout_cdla` con `indraocr/order` para segmentar titulos, parrafos y tablas y establecer el orden de lectura en documentos de dos columnas.
- Conversion de formulas matematicas de articulos cientificos a LaTeX: usar `indraocr/mathcls` para localizar formulas, `math_enc` y los dos pasos del decoder para generar el codigo LaTeX con el vocabulario `math_meta.json`.
- Reconocimiento de texto en idiomas no latinos: `indraocr/rec_cjk` para corpus chino, japones y coreano; `indraocr/rec_rtl` para arabe, persa y urdu; y los pesos de `multilingual/` para cirilico.
- Procesamiento por lotes de alto rendimiento en servidor: servir `ppocrv5-server` o `ppocrv6-medium` a traves de ONNX Runtime con `modules/cls` para el filtro de lineas invertidas, reduciendo el coste de un pipeline PaddleOCR completo en Python.
- Integracion en backends Go o C# .NET: usar los `.onnx` con un runtime ONNX del lenguaje correspondiente para digitalizar formularios sin levantar un servicio Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye tablas de precision (CER/WER), latencia ni comparativas cuantitativas entre los distintos tamanos de PP-OCR ni con Indra OCR.

## Requisitos de hardware

- VRAM estimada: los pesos van desde unas pocas centenas de KB (`indraocr/det` 384 KB) hasta 31 MB (`modules/uvdoc`), por lo que el consumo de memoria es de decenas o pocos cientos de MB segun la resolucion de imagen de entrada, incluso en FP32. No hay datos de consumo medido en la informacion proporcionada.
- GPU: no son necesarios para los modelos pequenos; `ppocrv5-server`, `ppocrv6-medium` y `modules/uvdoc` se benefician de aceleracion GPU mediante ONNX Runtime (por ejemplo CUDA) pero no se especifican requisitos minimos.
- GPU de consumo: cabe holgadamente en cualquier GPU de consumo (RTX 3060 en adelante) e incluso en CPU; los modelos tiny y mobile estan disenados para ejecutarse en movil y WASM en CPU.
- Opciones de despliegue: `rusto-nn` (MNN) como opcion nativa por defecto, `rusto-rten` para WebAssembly y entornos sin toolchain C, ONNX Runtime, y acceso directo a los `.onnx` para inspeccion o entrenamiento. No hay integracion documentada con vLLM, llama.cpp u Ollama porque no son modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato / runtime | Tamanos disponibles | Idiomas | Licencia | Observaciones |
|---|---|---|---|---|---|
| Rusto Models (este repo) | MNN, RTen, ONNX; runtimes en Rust | tiny/small/medium, mobile/server, v4-v6, Indra OCR | Multilingue (latin, CJK, RTL, cirilico, escrituras extendidas) | MIT en empaquetado; OpenRAIL-M modificada en pesos Indra OCR | Soporte multiplataforma sin C; 3,1 GB de repo |
| PaddleOCR (oficial) | PaddlePaddle | v4, v5, v6 en mobile y server | Multilingue amplio | Apache 2.0 (no confirmado en la informacion del repo) | Requiere ecosistema Python/Paddle |
| Datalab Indra OCR (`datalab-to/indra-ocr`) | Pesos originales | Equivalente a la carpeta `indraocr/` | Multilingue y formulas | OpenRAIL-M modificada | Origen de los pesos `indraocr/`; no es un empaquetado en Rust |
| Tesseract OCR | Binario y library | Modelos por idioma | Muy amplio | Apache 2.0 | No neuronal de la misma familia; no comparable en arquitectura |

No se dispone de datos de rendimiento para establecer comparativas numericas con alternativas.

## Limitaciones y advertencias

- La licencia OpenRAIL-M modificada de los pesos `indraocr/` excluye su uso por organizaciones con mas de 20 M USD de financiacion o ingresos y prohibe competir con la API de Datalab; para uso comercial permisivo el propio autor recomienda `ppocrv6-tiny/` en FP32 dentro del catalogo PP-OCR.
- El detalle de licencia de los pesos PP-OCR y de los modulos auxiliares no se especifica en la informacion proporcionada; conviene verificar antes de uso comercial.
- El repositorio tiene cero descargas y cero likes en la fecha de consulta, por lo que no existe validacion publica de la calidad de las conversiones a MNN, RTen y ONNX.
- No se publican benchmarks de precision (CER/WER) ni de latencia; no hay garantia documentada de paridad de resultados frente a PaddleOCR oficial.
- El limite de resolucion de imagen y el comportamiento en documentos muy densos no estan documentados.
- Riesgo de alucinacion en reconocimiento de texto: los modelos CRNN pueden producir caracteres plausibles en zonas de baja legibilidad; no hay umbral de confianza documentado en la informacion disponible.
- La lista completa de idiomas de `multilingual/` esta truncada en la model card (solo se muestran arabe y cirilico).
- La licencia y el uso de los modelos no implican soporte; el repositorio parece mantenido por un autor individual.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/byrizki/rusto-models
- Proyecto RustO! (`rusto-rs`): https://github.com/byrizki/rusto-rs
- Pesos y licencia originales de Indra OCR: https://huggingface.co/datalab-to/indra-ocr
- Licencia de Indra OCR: https://huggingface.co/datalab-to/indra-ocr/blob/main/LICENSE
- Patron de acceso directo a pesos: `https://huggingface.co/byrizki/rusto-models/resolve/main/<folder>/<filename>`
