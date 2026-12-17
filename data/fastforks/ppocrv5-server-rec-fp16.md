# fastforks/ppocrv5-server-rec-fp16

## Resumen

`fastforks/ppocrv5-server-rec-fp16` es una conversion a precision mixta FP16 del reconocedor de texto `PaddlePaddle/PP-OCRv5_server_rec`, el componente de reconocimiento de la familia PP-OCRv5 de PaddleOCR. El autor, fastforks, ha convertido 95 matrices sin reentrenamiento alguno, reduciendo el tamano del componente de 84,39 MB a 42,45 MB, aproximadamente la mitad.

El modelo resuelve el reconocimiento optico de caracteres (OCR) sobre recortes de imagen que contienen lineas de texto, devolviendo la transcripcion junto con puntuaciones de confianza. Se distribuye como un artefacto complementario para el runtime FastForks, orientado a ejecuciones CUDA en FP16, y mantiene el programa y los metadatos originales de Paddle junto con un flujo de parametros reducido.

Su relevancia practica es acotada pero clara: permite desplegar el reconocedor de PP-OCRv5 en entornos CUDA con la mitad de huella de pesos y sin cambios en las salidas. La validacion del autor en una RTX 5060 Ti reporta estado identico del runner CUDA FP16 antes y despues de las llamadas de referencia, y coincidencia en texto, cajas y puntuaciones en el pipeline OCR completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (reconocedor de texto PP-OCRv5 server; arquitectura interna no detallada en la informacion proporcionada) |
| Parametros totales | no disponible (el componente pesa 42,45 MB en FP16, frente a 84,39 MB en el original) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision para reconocimiento de lineas de texto, no un modelo de lenguaje) |
| Tipos de cuantizacion | FP16 (precision mixta, 95 matrices convertidas) |
| Idiomas soportados | no disponibles en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pdiparams` (formato de PaddlePaddle, con programa `inference.json` y metadatos de FastForks) |

## Arquitectura y entrenamiento

No se dispone de detalles de la arquitectura interna en la informacion proporcionada. El modelo base es `PaddlePaddle/PP-OCRv5_server_rec`, el reconocedor de la variante "server" de PP-OCRv5, que opera sobre recortes de linea de texto producidos por un detector y emite la secuencia de caracteres reconocida. El artefacto aqui descrito no altera el programa de inferencia ni los metadatos: sustituye unicamente el flujo de parametros por uno en FP16.

No hubo reentrenamiento. La conversion, realizada el 2026-12-17, transforma 95 matrices a precision mixta y produce un fichero `ppocrv5-server-rec-fp16.pdiparams` con SHA-256 esperado `92ae7621b5c6cf50d8e71eb956b7f0b200621d6d0912df93f12e589676dcec13`. La reproducibilidad esta documentada: se parte de `inference.json` e `inference.pdiparams` del repositorio original (commit `b26c3587fda8da3c8ec0ce357214b4d661ff1558`), verificando sus SHA-256 contra `config.json`, y se ejecuta `convert_paddle_fp16.py` con las herramientas de conversion incluidas bajo Apache-2.0 y FastForks en el commit `32540c94ea544710d720b26d27b5ef3c126debaa`.

## Capacidades

- Reconocimiento optico de caracteres sobre recortes de linea de texto: devuelve la transcripcion y puntuaciones de confianza.
- Integracion en pipelines OCR completos junto con el detector de PP-OCRv5: la validacion del autor confirma que el pipeline pasa con el detector o el reconocedor convertidos por separado, con texto, cajas y puntuaciones coincidentes.
- Ejecucion en CUDA en FP16 con el runner de FastForks, en dos modos documentados: `portable` (1166 tensores, 1 llamada de referencia) y `kernels` (438 tensores, 2 llamadas de referencia).
- Compatibilidad con el programa y los metadatos originales de Paddle, por lo que puede usarse como sustituto directo del componente de reconocimiento.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multimodalidad mas alla del reconocimiento de texto en imagen.

## Casos de uso

- Digitalizacion de documentos escaneados: el reconocedor procesa cada linea recortada por el detector y devuelve el texto con su puntuacion de confianza, lo que permite filtrar lineas de baja confianza para revision manual.
- Extraccion de datos de facturas y formularios: encadenado tras un detector de regiones, transcribe los campos de texto identificados; la mitad de huella de pesos frente al original facilita desplegar varias instancias en la misma GPU.
- Lectura de matricula o rotulacion en imagenes de camara: el modelo reconoce lineas cortas de texto en recortes, adecuado para pipelines de vision en tiempo casi real sobre GPU de gama media.
- Indexacion y busqueda de archivos escaneados: se usa como etapa de transcripcion en un flujo de ingesta que alimenta un indice de texto completo, aprovechando la reduccion de memoria del artefacto FP16.
- Digitalizacion de libros y prensa historica: el reconocedor transcribe lineas de pagina completa una vez segmentadas; el formato FP16 reduce el coste por pagina en despliegues por lotes.
- Validacion de pipelines OCR en produccion: al ser un sustituto directo del componente original con salidas identicas verificadas, sirve para comparar rendimiento y consumo de memoria entre FP32 y FP16 sin cambiar el codigo de integracion.
- Despliegue en entornos con VRAM limitada: la reduccion de 84,39 MB a 42,45 MB permite alojar el reconocedor junto al detector en GPUs consumer como la RTX 5060 Ti empleada en la validacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion reportada es de equivalencia funcional en una RTX 5060 Ti: estado identico del runner CUDA FP16 antes y despues de las llamadas de referencia, y coincidencia de texto, cajas y puntuaciones en el pipeline OCR completo.

| Modo | Tensores antes | Tensores despues | Llamadas de referencia |
|---|---:|---:|---:|
| portable | 1166 | 1166 | 1 |
| kernels | 438 | 438 | 2 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el componente de pesos ocupa 42,45 MB en FP16, por lo que el consumo dominante sera el del detector y el del runtime, no el reconocedor.
- GPU recomendadas: no se especifican; la validacion se realizo en una RTX 5060 Ti con CUDA FP16.
- Cabe en GPU consumer: si, el artefacto esta pensado para ejecucion CUDA FP16 en GPUs de gama consumer como la RTX 5060 Ti.
- Opciones de despliegue: runtime FastForks (modos `portable` y `kernels`) sobre CUDA FP16; para inferencia nativa en Paddle debe usarse el modelo original `PaddlePaddle/PP-OCRv5_server_rec`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros / tamano de pesos | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/ppocrv5-server-rec-fp16 | 42,45 MB en FP16 | no aplica (OCR) | Equivalencia funcional verificada frente al original en RTX 5060 Ti | Apache-2.0 | Hugging Face (fastforks) |
| PaddlePaddle/PP-OCRv5_server_rec | 84,39 MB (precision original) | no aplica (OCR) | Referencia de la conversion; inferencia nativa en Paddle | Apache-2.0 | Hugging Face (PaddlePaddle) |
| Otros reconocedores OCR | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un artefacto de conversion, no un modelo nuevo: no aporta mejoras de precision ni de cobertura de idiomas respecto a `PaddlePaddle/PP-OCRv5_server_rec`.
- La reduccion a FP16 puede introducir diferencias numericas en casos limite; la validacion reportada es de coincidencia en un conjunto de pruebas concreto en RTX 5060 Ti, no una garantia universal.
- Para precision completa o inferencia nativa en Paddle debe usarse el modelo original; el autor lo indica explicitamente.
- El repositorio figura con 0 descargas y 0 likes y un tamano reportado de 0.0 GB, lo que sugiere un artefacto recien publicado y sin adopcion contrastada.
- No se documentan sesgos, riesgo de alucinacion ni limitaciones de idioma en la informacion proporcionada; al tratarse de OCR, los errores tipicos serian de transcripcion en imagenes degradadas, no alucinacion generativa.
- La licencia Apache-2.0 permite uso comercial, pero deben respetarse el NOTICE y las condiciones de redistribucion del proyecto original y de las herramientas de conversion.
- Depende de un runtime especifico (FastForks en un commit concreto y NumPy), lo que limita la portabilidad frente al formato Paddle estandar.
- No dispone de pipeline declarado en Hugging Face ni de idiomas declarados, por lo que la integracion debe hacerse a traves del codigo de PaddleOCR o de FastForks.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/ppocrv5-server-rec-fp16
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv5_server_rec
- README del modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv5_server_rec/blob/b26c3587fda8da3c8ec0ce357214b4d661ff1558/README.md
- Programa de inferencia original: https://huggingface.co/PaddlePaddle/PP-OCRv5_server_rec/resolve/b26c3587fda8da3c8ec0ce357214b4d661ff1558/inference.json
- Parametros originales: https://huggingface.co/PaddlePaddle/PP-OCRv5_server_rec/resolve/b26c3587fda8da3c8ec0ce357214b4d661ff1558/inference.pdiparams
- Repositorio FastForks (commit probado): https://github.com/kleinicke/fastforks/tree/32540c94ea544710d720b26d27b5ef3c126debaa
