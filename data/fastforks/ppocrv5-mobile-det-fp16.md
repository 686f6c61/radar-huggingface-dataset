# fastforks/ppocrv5-mobile-det-fp16

## Resumen

`fastforks/ppocrv5-mobile-det-fp16` es una conversion a precision mixta FP16 del detector de texto `PaddlePaddle/PP-OCRv5_mobile_det`, componente de la familia PP-OCRv5 de PaddleOCR. Lo publica el usuario `fastforks` como artefacto derivado, sin reentrenamiento: se han convertido 64 matrices del modelo original a FP16 el 17 de diciembre de 2026.

El proposito no es mejorar la precision, sino reducir el peso del detector de 4,69 MB a 2,36 MB manteniendo el comportamiento numerico. Segun la model card, en una RTX 5060 Ti los archivos originales y los convertidos produjeron el mismo estado del runner CUDA FP16 y la misma salida de pipeline OCR (texto, cajas y puntuaciones).

Su relevancia es de nicho: sirve a quien quiera desplegar el detector PP-OCRv5 mobile en inferencia CUDA FP16 con un binario de pesos mas pequeno, pero depende del runtime FastForks y de los ficheros de programa y metadatos del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (detector de texto de PP-OCRv5 mobile; la model card no detalla la topologia) |
| Parametros totales | No disponible en numero de parametros; el fichero de pesos pesa 4,69 MB en el original y 2,36 MB en FP16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision para deteccion de texto, no generativo) |
| Tipos de cuantizacion | FP16 (precision mixta: 64 matrices convertidas) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pdiparams` de PaddlePaddle convertido a FP16 (stream de parametros para FastForks); el programa se mantiene en `inference.json` |

## Arquitectura y entrenamiento

El modelo es una conversion de precision de `PaddlePaddle/PP-OCRv5_mobile_det`, el detector de la suite PP-OCRv5 mobile de PaddleOCR. No se ha realizado ningun entrenamiento ni ajuste fino: la model card indica explicitamente que FastForks convirtio 64 matrices el 2026-12-17 "without retraining". La arquitectura concreta (backbone, cabezas de deteccion, postprocesado) no se describe en la informacion disponible y debe consultarse en la model card del modelo base.

El proceso de conversion mantiene el programa original (`inference.json`) y los metadatos, sustituyendo unicamente el flujo de parametros por la version FP16. La validacion reportada compara el estado del runner CUDA FP16 antes y despues de las llamadas de referencia en dos modos: "portable" (477 tensores antes y despues, 1 llamada de referencia) y "kernels" (281 tensores antes y despues, 2 llamadas de referencia). El pipeline OCR completo paso con el detector o el reconocedor convertidos por separado, con coincidencia en texto, cajas y puntuaciones.

## Capacidades

- Deteccion de regiones de texto en imagenes, como componente del pipeline OCR de PP-OCRv5.
- Integracion en el pipeline completo PP-OCRv5 mobile junto con el reconocedor correspondiente.
- Inferencia en CUDA FP16 con el runtime FastForks, usando el programa y los metadatos originales.
- Verificacion de integridad mediante SHA-256 de los ficheros de programa y parametros (valores en `config.json`).
- No dispone de generacion de texto, razonamiento, codigo, tool calling, capacidades de agente ni soporte multilingue documentado en la informacion disponible.

## Casos de uso

- Digitalizacion de documentos en produccion: el detector localiza lineas y bloques de texto antes de pasarlos al reconocedor; al pesar 2,36 MB en FP16 reduce el coste de carga y de memoria en despliegues CUDA.
- Pipeline OCR en servidores con GPU compartida: al ser un componente pequeno, puede convivir con el reconocedor y otros modelos en la misma GPU sin agotar VRAM.
- Procesado por lotes de imagenes escaneadas: el detector se ejecuta sobre cada pagina y devuelve cajas que alimentan la etapa de reconocimiento, con la misma salida que el modelo original segun la validacion del autor.
- Despliegue en edge con CUDA: en tarjetas consumer como la RTX 5060 Ti usada en la validacion, el detector cabe holgadamente y permite ejecutar OCR en tiempo casi real.
- Verificacion de regresiones en CI: los SHA-256 publicados y la reproduccion con `convert_paddle_fp16.py` permiten comprobar que un despliegue usa exactamente los pesos esperados.
- Evaluacion comparativa de precision FP16 frente a FP32: el modelo sirve para medir si la conversion introduce diferencias en texto, cajas y puntuaciones antes de adoptarla en un sistema OCR mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion reportada es cualitativa y de estado del runner:

| Modo | Tensores antes | Tensores despues | Llamadas de referencia |
|---|---:|---:|---:|
| portable | 477 | 477 | 1 |
| kernels | 281 | 281 | 2 |

Segun la model card, en una RTX 5060 Ti las salidas (texto, cajas y puntuaciones) coincidieron entre los archivos originales y los convertidos.

## Requisitos de hardware

- VRAM estimada: muy baja; el fichero de pesos ocupa 2,36 MB en FP16, por lo que el modelo cabe en cualquier GPU con CUDA, incluidas las de gama de entrada.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA FP16; la validacion se realizo en una RTX 5060 Ti.
- Cabe en GPU consumer: si, sin restricciones practicas por tamano de pesos.
- Opciones de despliegue: runtime FastForks con CUDA FP16 (commit probado `32540c94ea544710d720b26d27b5ef3c126debaa`) y el programa `inference.json` del modelo base; para precision completa y inferencia nativa Paddle, la model card recomienda usar los pesos originales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fastforks/ppocrv5-mobile-det-fp16` | 2,36 MB de pesos FP16 | No aplica | Salida identica al original en la validacion del autor | Apache-2.0 | Hugging Face (fastforks) |
| `PaddlePaddle/PP-OCRv5_mobile_det` | 4,69 MB de pesos | No aplica | Referencia original | Apache-2.0 | Hugging Face (PaddlePaddle) |
| Otros detectores de PP-OCRv5 | No disponible | No aplica | No disponible | Apache-2.0 (segun el proyecto PaddleOCR) | Hugging Face / PaddleOCR |

La unica diferencia documentada frente al modelo base es el tamano del fichero de pesos y el formato de ejecucion (FastForks CUDA FP16 frente a Paddle nativo).

## Limitaciones y advertencias

- Es un artefacto derivado sin reentrenamiento: no aporta mejoras de precision, solo reduccion de tamano en FP16.
- Depende del runtime FastForks y de un commit concreto; no es un checkpoint autonomo de PaddlePaddle ni de un formato estandar como safetensors o GGUF.
- La model card advierte de que para precision completa y inferencia nativa Paddle deben usarse los pesos originales.
- La validacion se limita a una RTX 5060 Ti y a dos modos de ejecucion; no hay datos de latencia, throughput ni precision en otros idiomas o dominios.
- No se documentan sesgos, tasas de alucinacion ni cobertura linguistica; al ser un detector de texto, el riesgo principal es la calidad de deteccion en imagenes degradadas, no verificada aqui.
- Uso comercial permitido por la licencia Apache-2.0, pero deben respetarse el NOTICE y la atribucion a PaddlePaddle y a los contribuidores de PaddleOCR.
- El repositorio figura con 0 descargas y 0 likes, y un tamano reportado de 0.0 GB; no hay evidencia de adopcion ni mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/ppocrv5-mobile-det-fp16
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv5_mobile_det
- README del modelo base (commit referenciado): https://huggingface.co/PaddlePaddle/PP-OCRv5_mobile_det/blob/0d63e78e2b680928f6b1747d76a08db6e645efb7/README.md
- Programa de inferencia original: https://huggingface.co/PaddlePaddle/PP-OCRv5_mobile_det/resolve/0d63e78e2b680928f6b1747d76a08db6e645efb7/inference.json
- Parametros originales: https://huggingface.co/PaddlePaddle/PP-OCRv5_mobile_det/resolve/0d63e78e2b680928f6b1747d76a08db6e645efb7/inference.pdiparams
- Runtime FastForks (commit probado): https://github.com/kleinicke/fastforks/tree/32540c94ea544710d720b26d27b5ef3c126debaa
