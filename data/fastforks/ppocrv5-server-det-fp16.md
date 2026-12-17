# fastforks/ppocrv5-server-det-fp16

## Resumen

`fastforks/ppocrv5-server-det-fp16` es una conversion a precision mixta FP16 del detector de texto `PaddlePaddle/PP-OCRv5_server_det`, el componente de deteccion de la suite OCR PP-OCRv5 de PaddlePaddle. No es un modelo de lenguaje, sino un modelo de vision por computador especializado en localizar regiones de texto en imagenes (deteccion de cajas, no reconocimiento de caracteres).

El autor, `fastforks`, ha convertido 139 matrices a FP16 sin reentrenamiento, reduciendo el peso del componente de 87,93 MB a 46,36 MB. La validacion se realizo en una RTX 5060 Ti comparando el estado del runner CUDA FP16 antes y despues de llamadas de referencia en dos modos (portable y kernels), con resultados identicos en texto, cajas y puntuaciones segun la model card.

Su relevancia practica es acotada pero concreta: permite desplegar el detector de PP-OCRv5 en pipelines CUDA FP16 con aproximadamente la mitad de huella de memoria, manteniendo el comportamiento numerico del original. El repositorio es muy reciente y no presenta descargas ni likes, por lo que debe tratarse como un artefacto de conversion experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de deteccion de texto de PP-OCRv5 (arquitectura exacta no disponible en la informacion proporcionada) |
| Parametros totales | no disponible (la model card indica 139 matrices convertidas; no se especifica el numero de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP16 (precision mixta, 139 matrices convertidas) |
| Idiomas soportados | no disponible (el detector es independiente del idioma del texto detectado) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pdiparams` (formato nativo de PaddlePaddle), junto con `inference.json` |
| Tamano del componente | 46,36 MB en FP16 (frente a 87,93 MB del original) |
| Modelo base | PaddlePaddle/PP-OCRv5_server_det |
| Libreria | fastforks |

## Arquitectura y entrenamiento

No se han publicado detalles de arquitectura en la informacion disponible. El modelo hereda la arquitectura de `PaddlePaddle/PP-OCRv5_server_det`, que es la variante "server" (mayor capacidad) del detector de PP-OCRv5. La conversion realizada por fastforks no implica reentrenamiento: se han convertido 139 matrices a FP16 manteniendo el programa (`inference.json`) y los metadatos originales, y se han preservado sin convertir cinco matrices concretas (`conv2d_140.w_0`, `conv2d_81.w_0`, `conv2d_84.w_0`, `conv2d_88.w_0`, `conv2d_92.w_0`), presumiblemente por sensibilidad numerica en capas convolucionales.

La model card documenta el procedimiento de reproduccion: descargar `inference.json` e `inference.pdiparams` del modelo base, verificar sus SHA-256 contra `config.json`, instalar NumPy y FastForks en el commit indicado, y ejecutar `convert_paddle_fp16.py` con la lista de matrices a preservar. El SHA-256 esperado del fichero resultante es `b4b00daf8c09cd3ea96b952a3210749132a20c82fc045000a3628e8aa4c32f83`. No se documentan datos de entrenamiento, numero de tokens ni tecnicas de alineacion, al no ser aplicables a un detector de texto.

## Capacidades

- Deteccion de regiones de texto en imagenes: localiza cajas delimitadoras de texto, no reconoce caracteres (esa tarea corresponde al componente recognizer de PP-OCRv5).
- Inferencia en CUDA FP16: la model card indica que el modelo esta pensado para descargas CUDA FP16 con el programa y metadatos originales.
- Compatibilidad con el pipeline OCR completo de PP-OCRv5: la validacion confirma que el pipeline completo pasa con el detector o el recognizer convertidos por separado, con texto, cajas y puntuaciones coincidentes.
- Dos modos de ejecucion documentados: "portable" (1166 tensores antes y despues, 1 llamada de referencia) y "kernels" (438 tensores antes y despues, 2 llamadas de referencia).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues propias, al no ser un modelo de lenguaje.
- No dispone de modo thinking, vision generativa, audio ni generacion de texto.

## Casos de uso

- Digitalizacion de documentos en produccion: el detector localiza lineas y bloques de texto en escaneos antes de pasarlos al recognizer; la version FP16 reduce la huella de memoria del componente a 46,36 MB, lo que facilita co-ubicarlo con el resto del pipeline en una sola GPU.
- Pipelines OCR de alto volumen en CUDA: al mantener el comportamiento numerico del original en FP16, puede sustituir al detector original en servicios que ya ejecutan en FP16 sin recalibrar umbrales de cajas ni puntuaciones.
- Procesamiento de facturas y formularios: la deteccion de cajas es el primer paso para extraer campos estructurados; el modelo base "server" esta orientado a escenarios de mayor exigencia que las variantes ligeras.
- Extraccion de texto en imagenes de camara o movil en servidor: el detector se ejecuta en el backend y devuelve cajas que el reconocedor convierte en texto, util en apps de escaneo con procesamiento remoto.
- Moderacion y busqueda de texto en imagenes: deteccion previa de regiones textuales para indexar o filtrar contenido visual en repositorios de imagenes.
- Integracion en el pipeline PaddleOCR completo: la model card confirma que el pipeline pasa con el detector convertido, por lo que es adecuado para despliegues que ya usan PaddleOCR y quieren reducir el peso del detector sin cambiar el programa de inferencia.
- Reproduccion y auditoria de conversiones FP16: el repositorio incluye herramientas de conversion Apache-2.0 y hashes verificables, lo que lo hace util como referencia para validar conversiones de precision mixta en modelos Paddle.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion documentada es cualitativa y de equivalencia numerica: en una RTX 5060 Ti, los ficheros originales y los convertidos dieron estado identico del runner CUDA FP16 antes y despues de las llamadas de referencia, y el pipeline OCR completo paso con texto, cajas y puntuaciones coincidentes. No se reportan latencias, throughput ni metricas de precision (mAP, F1) del detector.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el peso del componente es de 46,36 MB en FP16, por lo que la VRAM necesaria sera del orden de cientos de MB incluyendo activaciones y el resto del pipeline OCR.
- GPU recomendadas: la unica GPU mencionada en la validacion es una RTX 5060 Ti; no se documentan requisitos minimos ni pruebas en A100, H100 u otras.
- Cabe en GPU consumer: si, segun la validacion en RTX 5060 Ti; no se especifican otras consumer GPU probadas.
- Opciones de despliegue: inferencia nativa con PaddlePaddle y el runner de FastForks en CUDA FP16; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano del componente | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/ppocrv5-server-det-fp16 | Detector de texto (PP-OCRv5 server) | 46,36 MB | FP16 (precision mixta) | Apache-2.0 | Hugging Face, 0 descargas |
| PaddlePaddle/PP-OCRv5_server_det | Detector de texto (PP-OCRv5 server) | 87,93 MB | Original (Paddle) | Apache-2.0 | Hugging Face, modelo base |
| Otras variantes de PP-OCRv5 (mobile, etc.) | Detector de texto | no disponible | no disponible | Apache-2.0 (segun PP-OCRv5) | no disponible en la informacion proporcionada |

La comparativa directa es con su modelo base: misma arquitectura y programa, aproximadamente la mitad de tamano en FP16 y comportamiento numerico equivalente segun la validacion del autor. No se dispone de datos de rendimiento para comparar con detectores alternativos como DBNet o EAST.

## Limitaciones y advertencias

- Es un detector de texto, no un OCR completo: no reconoce caracteres ni devuelve texto, solo cajas delimitadoras.
- Artefacto de conversion experimental: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 2026-12-17; no hay evidencia de uso en produccion por terceros.
- Validacion limitada: solo se documenta una prueba en RTX 5060 Ti en dos modos; no hay pruebas en otras GPU, otros lotes ni otras resoluciones de imagen.
- Riesgo de divergencia numerica en FP16: aunque la model card reporta equivalencia, la conversion a FP16 puede introducir diferencias en entradas fuera de la distribucion validada; se recomienda verificar con datos propios antes de sustituir el original.
- Dependencia de una version concreta de FastForks (commit `32540c94ea544710d720b26d27b5ef3c126debaa`) y de los ficheros originales con SHA-256 concretos para reproducir la conversion.
- Licencia Apache-2.0: permite uso comercial con atribucion y cumplimiento de las condiciones de la licencia; deben conservarse NOTICE y LICENSE del modelo base y de las herramientas de conversion.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un detector de texto, su comportamiento dependera de la distribucion de imagenes del modelo base.
- Idiomas soportados: no disponibles; el detector no depende del idioma del texto, pero no se documenta su cobertura.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/ppocrv5-server-det-fp16
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv5_server_det
- README del modelo base (referenciado en la model card): https://huggingface.co/PaddlePaddle/PP-OCRv5_server_det/blob/ca867c897ecbca8873081573a802ad70d499cb94/README.md
- Programa de inferencia original: https://huggingface.co/PaddlePaddle/PP-OCRv5_server_det/resolve/ca867c897ecbca8873081573a802ad70d499cb94/inference.json
- Parametros originales: https://huggingface.co/PaddlePaddle/PP-OCRv5_server_det/resolve/ca867c897ecbca8873081573a802ad70d499cb94/inference.pdiparams
- Repositorio FastForks (commit probado): https://github.com/kleinicke/fastforks/tree/32540c94ea544710d720b26d27b5ef3c126debaa
- Ficheros del repositorio citados en la model card: `config.json`, `NOTICE`, `LICENSE`, `LICENSE-conversion` (en la raiz del repo de Hugging Face)
