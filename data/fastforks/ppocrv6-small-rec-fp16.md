# fastforks/ppocrv6-small-rec-fp16

## Resumen

`fastforks/ppocrv6-small-rec-fp16` es una conversión a precisión mixta FP16 del modelo de reconocimiento de texto `PaddlePaddle/PP-OCRv6_small_rec`, publicado por el usuario `fastforks` el 17 de diciembre de 2026. No es un modelo entrenado desde cero, sino una reempaquetado de los pesos originales de PaddleOCR: se convirtieron 66 matrices a FP16 sin reentrenamiento, reduciendo el tamaño del componente de 21,07 MB a 10,61 MB.

El modelo base pertenece a la familia PP-OCRv6 de PaddlePaddle, un sistema de OCR en dos etapas (detector de cajas de texto y reconocedor de líneas). Este repositorio contiene únicamente el componente reconocedor (`rec`), que transforma recortes de imagen de líneas de texto en cadenas de caracteres. La relevancia práctica de la conversión es de despliegue: permite cargar el reconocedor en FP16 sobre CUDA con el runtime FastForks, manteniendo supuestamente resultados idénticos al original.

La ficha se limita a lo documentado en la model card y los metadatos de Hugging Face; la información sobre arquitectura interna, idiomas o benchmarks no está publicada en la fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (componente reconocedor de PP-OCRv6; arquitectura interna no documentada en la model card) |
| Parametros totales | No disponible en número de parámetros; el fichero de pesos ocupa 10,61 MB en FP16 (21,07 MB en el original) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión para reconocimiento de líneas de texto, no un modelo de lenguaje) |
| Tipos de cuantizacion | FP16 (conversión de precisión mixta de 66 matrices) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `inference.pdiparams` de PaddlePaddle (stream de parámetros convertido a FP16, con `inference.json` como programa) |

## Arquitectura y entrenamiento

El modelo base `PaddlePaddle/PP-OCRv6_small_rec` es el reconocedor de la familia PP-OCRv6 de PaddlePaddle, un pipeline OCR de dos etapas donde el reconocedor procesa recortes de líneas de texto producidos por un detector. La model card del repositorio convertido no describe la arquitectura interna (tipo de red, capas, mecanismo de atención o CTC), los datos de entrenamiento, el número de tokens ni si hubo fases de ajuste como RLHF o DPO; toda esa información corresponde al repositorio original de PaddlePaddle y no está reproducida aquí.

La innovación técnica documentada es la conversión de precisión: FastForks convirtió 66 matrices a FP16 sin reentrenamiento el 17 de diciembre de 2026, reutilizando el programa original (`inference.json`) y sus metadatos junto con el stream de parámetros reducido. La validación se realizó en una RTX 5060 Ti comparando el estado del runner CUDA FP16 antes y después de las llamadas de referencia: 323 tensores en modo `portable` y 327 en modo `kernels`, idénticos en ambos casos, con texto, cajas y puntuaciones coincidentes. El pipeline OCR completo también pasó convirtiendo solo el detector o solo el reconocedor.

## Capacidades

- Reconocimiento de texto en imágenes: convierte recortes de líneas de texto en cadenas de caracteres, como componente `rec` del pipeline PP-OCRv6.
- Integración en pipeline OCR de dos etapas junto al detector de PP-OCRv6 (la model card indica que el pipeline completo pasa con cualquiera de los dos componentes convertido).
- Inferencia en FP16 sobre CUDA con el runtime FastForks.
- Reproducibilidad verificable: se publican hashes SHA-256 esperados para los ficheros de entrada y salida.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, multilingüismo ni modos de pensamiento; se trata de un modelo de visión especializado en OCR.

## Casos de uso

- Digitalización de documentos escaneados: el reconocedor convierte cada línea detectada en texto editable; al ser un componente pequeño (10,61 MB en FP16), puede ejecutarse en la misma GPU que el detector sin penalización de memoria apreciable.
- Extracción de texto en pipelines de facturación y formularios: se usa como etapa final tras el detector para obtener los campos de texto que después se parsean con reglas o modelos posteriores.
- OCR en producción con requisitos de latencia: la versión FP16 reduce el ancho de banda de memoria a la mitad respecto al original, lo que es adecuado para cargas de alta concurrencia en GPU.
- Procesamiento de archivo histórico en lote: el tamaño reducido permite desplegar el reconocedor en GPUs de gama media (la validación se hizo en una RTX 5060 Ti) para digitalizar grandes volúmenes de imágenes.
- Integración en aplicaciones de lectura asistida: el pipeline PP-OCRv6 con este reconocedor puede alimentar lectores de pantalla o herramientas de accesibilidad que extraen texto de capturas e imágenes.
- Verificación de conversiones en entornos de I+D: el repositorio incluye herramientas de conversión Apache-2.0 y hashes de verificación, útil como referencia para replicar el proceso de cuantización FP16 de modelos Paddle en FastForks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única validación documentada es de equivalencia funcional en una RTX 5060 Ti: estado del runner CUDA FP16 idéntico antes y después de las llamadas de referencia (323 tensores en modo `portable`, 327 en modo `kernels`), y texto, cajas y puntuaciones coincidentes en el pipeline OCR completo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el fichero de pesos en FP16 ocupa 10,61 MB, por lo que el modelo cabe holgadamente en cualquier GPU moderna.
- GPU recomendadas: la validación se realizó en una RTX 5060 Ti; no se documentan otras GPU.
- Cabe en GPU de consumo: sí, con margen amplio, dado el tamaño de 10,61 MB en FP16.
- Opciones de despliegue: runtime FastForks sobre CUDA FP16 (probado en el commit `32540c94ea544710d720b26d27b5ef3c126debaa`); para inferencia nativa en PaddlePaddle la model card recomienda usar los pesos originales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/ppocrv6-small-rec-fp16 | 10,61 MB en FP16 | No disponible | Equivalencia funcional con el original en RTX 5060 Ti | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| PaddlePaddle/PP-OCRv6_small_rec | 21,07 MB (precisión original) | No disponible | Referencia original del pipeline PP-OCRv6 | Apache-2.0 | Hugging Face (modelo base) |
| Otros reconocedores OCR de la familia PP-OCR | No disponible | No disponible | No disponible | Apache-2.0 (familia PaddleOCR) | Hugging Face / PaddleOCR |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de otras familias (por ejemplo, reconocedores basados en TrOCR o modelos OCR de visión-lenguaje); no disponible.

## Limitaciones y advertencias

- Es un componente parcial: solo contiene el reconocedor, no el detector; requiere el pipeline completo de PP-OCRv6 para funcionar de extremo a extremo.
- La conversión FP16 no fue reentrenada; cualquier degradación numérica en dominios distintos a los validados no está documentada.
- La validación se limitó a una RTX 5060 Ti y a las llamadas de referencia indicadas; no hay pruebas publicadas en otras GPU ni con otros conjuntos de datos.
- Para inferencia nativa en PaddlePaddle la model card recomienda usar los pesos originales, no esta conversión.
- No se documentan idiomas soportados, sesgos ni tasas de error; no disponible.
- El repositorio tiene 0 descargas y 0 likes y el tamaño del repo figura como 0.0 GB en los metadatos, lo que sugiere que los ficheros pueden no estar completamente subidos o indexados; conviene verificar antes de usarlo en producción.
- Licencia Apache-2.0: permite uso comercial con atribución y aviso de cambios, pero deben conservarse el NOTICE y la licencia del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/ppocrv6-small-rec-fp16
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec
- README del modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec/blob/bd619643acac4b9650c040234da8d944476ee3f1/README.md
- Programa de inferencia original: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec/resolve/bd619643acac4b9650c040234da8d944476ee3f1/inference.json
- Parámetros originales: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec/resolve/bd619643acac4b9650c040234da8d944476ee3f1/inference.pdiparams
- FastForks (commit probado): https://github.com/kleinicke/fastforks/tree/32540c94ea544710d720b26d27b5ef3c126debaa
