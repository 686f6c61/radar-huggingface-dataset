# fastforks/ppocrv5

## Resumen

PP-OCRv5 es un pipeline de reconocimiento optico de caracteres (OCR) desarrollado por Baidu dentro del ecosistema PaddleOCR 3 (version de 2025). Este repositorio concreto, `fastforks/ppocrv5`, es una tarjeta de modelo de la libreria `fastforks` que no aloja pesos propios: descarga los archivos de los autores (PaddlePaddle) y los valida mediante SHA-256. El pipeline combina un detector de texto basado en DB con un reconocedor CTC y devuelve, por cada linea de texto detectada, su cuadrilatero `[N, 4, 2]`, la cadena reconocida y una puntuacion de confianza.

Se ofrece en dos variantes: `mobile` (detector PP-LCNetV3 + RSE-FPN y reconocedor PP-LCNetV3 con cuello SVTR) y `server` (detector PP-HGNetV2 + LKPAN y reconocedor PP-HGNetV2). El reconocedor cubre un vocabulario de 18.383 caracteres que incluye chino simplificado y tradicional, ingles, japones y pinyin. La relevancia inmediata de esta integracion es de rendimiento: los kernels propios de `fastforks` aceleran la inferencia hasta 17x respecto a la implementacion original en fp32 y reducen el pico de memoria asignada a 231 MiB en la variante mobile con imagenes de 1080x1920.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline OCR en dos etapas: detector de texto DB (PP-HGNetV2 + LKPAN en server; PP-LCNetV3 + RSE-FPN en mobile) y reconocedor CTC (PP-HGNetV2 / PP-LCNetV3 con cuello SVTR) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica; cualquier imagen H x W >= 32, rellenada a multiplo de 32 |
| Tipos de cuantizacion | fp32 y fp16 (experimentos con TensorRT en fp16); no se detallan otras cuantizaciones |
| Idiomas soportados | chino simplificado, chino tradicional, ingles, japones y pinyin (18.383 caracteres) |
| Licencia | Apache-2.0 (codigo y pesos de los autores) |
| Formato de pesos | archivos Paddle `inference.json` + `inference.pdiparams` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El componente de deteccion segmenta las regiones de texto con un modelo de tipo differentiable binarization (DB); cada linea se recorta mediante una transformacion de perspectiva y se pasa a un reconocedor CTC que opera sobre el vocabulario de 18.383 caracteres. La inferencia replica el pipeline OCR de PaddleX pero omite dos etapas: el enderezado de documentos (document unwarping) y el clasificador de orientacion de lineas de texto. El modulo portable expone el detector con su normalizacion incluida. Los backends disponibles son `portable` y `kernels`.

No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre la composicion exacta del dataset: la tarjeta indica que el informe tecnico de PP-OCRv5 describe datos publicos y sinteticos junto con datos propios de Baidu, sin listar los conjuntos. La tarjeta tampoco menciona RLHF, DPO ni otras tecnicas de alineacion, lo cual es coherente con un modelo discriminativo de OCR. La innovacion principal de esta integracion es el backend de kernels precompilados, que segun las mediciones acelera 17,0x frente a la implementacion original en fp32 y 4,1x frente al backend portable en `ppocrv5-mobile` sobre entradas de 1080x1920.

## Capacidades

- Deteccion de lineas de texto en cualquier orientacion, devueltas como cuadrilateros.
- Reconocimiento de texto por linea con puntuacion de confianza por linea.
- Salida en orden de lectura con los campos `boxes`, `texts` y `scores`.
- Cobertura de 18.383 caracteres: chino simplificado y tradicional, ingles, japones y pinyin.
- Entrada de una sola imagen RGB; los reconocedores aislados leen la imagen entera como una unica linea.
- Ejecucion en GPU con CUDA y PyTorch.
- No soporta tool calling, agentes, vision generativa, audio ni modo de razonamiento: es un modelo de OCR, no un modelo de lenguaje.

## Casos de uso

- Digitalizacion masiva de archivado: el pipeline detecta y transcribe lineas en documentos escaneados, y con `ppocrv5-server` procesa imagenes de hasta 3000x4000 con 7,1 GiB de pico asignado en fp16, adecuado para lotes de gran resolucion.
- Extraccion de texto en carga de documentos empresariales: devolver `boxes`, `texts` y `scores` permite filtrar por confianza las lineas dudosas y llevar esas regiones a revision humana.
- OCR de contenido en chino, japones y pinyin: el vocabulario de 18.383 caracteres evita modelos separados por idioma en mercados asiaticos.
- Procesado en tiempo real con la variante `mobile`: con 24,6 ms por imagen de 1080x1920 y 231 MiB de pico usando los kernels, cabe en flujos interactivos o en equipos con poca VRAM.
- Despliegue en servidores modestos: `ppocrv5-mobile` consume 303 MiB de pico asignado con el backend portable en 1080x1920, lo que permite servir varios procesos por GPU.
- Integracion en pipelines de digitalizacion con GPU de consumo: las pruebas en una RTX 5060 Ti de 16 GB cubren entradas de hasta 3000x4000 en ambas variantes.
- Deteccion y recorte de regiones de texto previa a modelos posteriores: los cuadrilateros `[N, 4, 2]` sirven para recortar lineas y pasarlas a un reconocedor o modelo de lenguaje propio.

## Benchmarks y rendimiento

La tarjeta no incluye benchmarks de precision tipo MMLU, HumanEval o GSM8K, dado que es un modelo de OCR. El unico dato de calidad citado es una comparacion del autor: `ppocrv6-small` comete un 0,95 % de errores de caracter sobre 255 imagenes de documentos, frente al 3,5 % de `ppocrv5-mobile`.

Rendimiento medido (OCR sobre entrada sintetica de 1080x1920):

| Modelo | Original fp32 (ms) | Original fp16 (ms) | Portable (ms) | Kernels (ms) | Aceleracion vs fp32 | Aceleracion vs portable | Pico asignado (MiB): original / portable / kernels |
|---|---|---|---|---|---|---|---|
| `ppocrv5-mobile` | 619 | 418 | 101 | 24,6 | 17,0x | 4,1x | 393 / 303 / 231 |
| `ppocrv5-server` | no disponible | 762 | 241 | 71,8 | 10,6x | 3,4x | 2355 / 615 / 475 |

Arranque y primera llamada:

| Modelo | Carga (s): original / portable / kernels | Primera llamada (s): original / portable / kernels |
|---|---|---|
| `ppocrv5-mobile` | 1,51 / 0,16 / 0,61 | 1,82 / 2,67 / 0,24 |
| `ppocrv5-server` | 2,07 / 0,39 / 0,63 | 2,03 / 1,48 / 0,19 |

## Requisitos de hardware

- `ppocrv5-mobile`: pico asignado de 231 MiB con kernels y 303 MiB con portable en 1080x1920; probado con entrada de 3000x4000 en fp16 sobre RTX 5060 Ti 16 GB con 1,4 GiB de pico asignado y 2,3 GiB reservados.
- `ppocrv5-server`: pico asignado de 475 MiB con kernels y 615 MiB con portable en 1080x1920; probado con entrada de 3000x4000 en fp16 sobre RTX 5060 Ti 16 GB con 7,1 GiB de pico asignado y 9,8 GiB reservados.
- Cabe con holgura en cualquier GPU de consumo con al menos 8 GB de VRAM para entradas de tamaño tipico; para imagenes de 3000x4000 en server se recomienda al menos 10-12 GB reservados.
- GPU aptas: RTX 5060 Ti 16 GB (probada por el autor), RTX 4090, A100, H100; no se han publicado mediciones especificas para estas ultimas.
- Backends de despliegue: `portable` y `kernels` de fastforks, ademas de TensorRT (fp16) y `torch.compile`, cuyos resultados completos no aparecen en la informacion disponible; existe tambien soporte en el codigo original de PaddleOCR y PaddleX.
- Latencia por imagen de 1080x1920: 24,6 ms en mobile con kernels y 71,8 ms en server con kernels (entrada sintetica).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ppocrv5-mobile` (esta integracion) | no disponible | imagenes >= 32 px, multiples de 32 | 3,5 % de errores de caracter (datos del autor) | Apache-2.0 | pesos en PaddlePaddle/PP-OCRv5_mobile_det y _rec |
| `ppocrv5-server` (esta integracion) | no disponible | imagenes >= 32 px, multiples de 32 | no disponible | Apache-2.0 | pesos en PaddlePaddle/PP-OCRv5_server_det y _rec |
| `ppocrv6-small` | no disponible | no disponible | 0,95 % de errores de caracter (datos del autor) | no disponible | referenciado en la tarjeta, sin enlaces |
| PaddleOCR original (referencia de rapidez) | no disponible | no disponible | mismo modelo sin kernels | Apache-2.0 | github.com/PaddlePaddle/PaddleOCR |

## Limitaciones y advertencias

- Este repositorio no contiene pesos: es solo una tarjeta; la libreria fastforks descarga los archivos de los repositorios de PaddlePaddle y los verifica con SHA-256.
- La tarjeta se etiqueta como nivel "experimental"; debe validarse antes de usarlo en produccion.
- La inferencia omite el enderezado de documentos y el clasificador de orientacion de lineas: documentos muy curvados o girados pueden degradarse.
- Sensibilidad a la entrada: cualquier imagen se rellena a un multiplo de 32 y las imagenes grandes consumen mucha mas memoria (hasta 9,8 GiB reservados en server con 3000x4000).
- Se desconoce la composicion exacta de los datos de entrenamiento (publicos, sinteticos y propios de Baidu), por lo que no se puede acotar el riesgo de sesgos derivados del corpus.
- La seccion de licencia de la tarjeta indica que el paquete de investigacion registra cadenas literales del codigo original y recomienda revisarlas antes de cualquier otro uso; la licencia declarada del codigo y de los pesos es Apache-2.0, con uso comercial permitido segun la tabla de variantes.
- No hay datos sobre rendimiento en idiomas distintos de los listados ni sobre calidad por idioma.
- alucinacion: no aplica en el sentido de un modelo generativo, pero el reconocedor puede producir caracteres incorrectos con alta confianza en texto degradado.
- El reconocedor, usado sin detector, trata toda la imagen como una sola linea.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/ppocrv5
- Codigo de fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernel-libs
- Card de variantes (SHA-256 completos): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/ocr/models/ppocrv5/card.toml
- PaddleOCR original: https://github.com/PaddlePaddle/PaddleOCR (commit `dab3fe353790`)
- Pesos del detector mobile: https://huggingface.co/PaddlePaddle/PP-OCRv5_mobile_det
- Pesos del reconocedor mobile: https://huggingface.co/PaddlePaddle/PP-OCRv5_mobile_rec
- Pesos del detector server: https://huggingface.co/PaddlePaddle/PP-OCRv5_server_det
- Pesos del reconocedor server: https://huggingface.co/PaddlePaddle/PP-OCRv5_server_rec
