# fastforks/ppocrv6-tiny-rec-fp16

## Resumen

`fastforks/ppocrv6-tiny-rec-fp16` es una conversión a precisión mixta (FP16) del reconocedor de texto `PaddlePaddle/PP-OCRv6_tiny_rec`, el componente de reconocimiento del pipeline OCR PP-OCRv6 de PaddlePaddle. Lo publica el usuario `fastforks` como parte de su proyecto homónimo, una librería de inferencia enfocada en ejecución CUDA en FP16.

No es un modelo de lenguaje generativo: es un reconocedor óptico de caracteres (OCR) compacto que toma una imagen de texto recortada y devuelve la transcripción. Su relevancia reside en el tamaño reducido del artefacto: el flujo de parámetros pasa de 4,42 MB a 2,24 MB tras convertir 39 matrices a FP16, sin reentrenamiento, lo que facilita su despliegue en entornos con memoria limitada.

La conversión se realizó el 17 de diciembre de 2026 y mantiene el programa y los metadatos originales, sustituyendo únicamente el flujo de parámetros por la versión reducida para descargas CUDA FP16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de reconocimiento OCR de PaddleOCR (PP-OCRv6 tiny rec); detalles internos no disponibles |
| Parámetros totales | No disponible en número exacto; el flujo de parámetros ocupa 4,42 MB en el original y 2,24 MB en FP16 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo OCR basado en imagen, no en secuencia de texto) |
| Tipos de cuantización | FP16 (conversión de 39 matrices sin reentrenamiento) |
| Idiomas soportados | No disponibles en la información proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | `inference.pdiparams` (formato Paddle, con flujo de parámetros convertido a FP16); metadatos en `inference.json` |

## Arquitectura y entrenamiento

El modelo procede de `PaddlePaddle/PP-OCRv6_tiny_rec`, el reconocedor "tiny" del pipeline PP-OCRv6 de PaddleOCR, orientado a transcripción de líneas de texto a partir de recortes de imagen. La información disponible no detalla la arquitectura interna (tipo de backbone, mecanismo de decodificación ni datos de entrenamiento), por lo que esos datos se consideran no disponibles.

La innovación de esta ficha concreta es la conversión de precisión: `fastforks` transformó 39 matrices a FP16 mediante la herramienta `convert_paddle_fp16.py` incluida en el repositorio, sin reentrenamiento. La validación se realizó en una RTX 5060 Ti comparando el estado del runner CUDA FP16 antes y después de las llamadas de referencia: los tensores coinciden (252 en modo portable y 257 en modo kernels) y el pipeline OCR completo produjo texto, cajas y puntuaciones idénticos con el detector o el reconocedor convertido por separado.

## Capacidades

- Reconocimiento de texto en imágenes (OCR de líneas o recortes de texto).
- Integración en pipelines OCR completos junto al detector de PP-OCRv6.
- Ejecución en CUDA en precisión FP16 con el runner de FastForks.
- Inferencia tanto en modo "portable" como en modo "kernels".
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling ni capacidades de agente.

## Casos de uso

- Digitalización de documentos escaneados: el modelo transcribe líneas de texto extraídas por un detector OCR, permitiendo convertir facturas, contratos o formularios en texto estructurado con un artefacto de apenas 2,24 MB.
- Lectura de matrículas y señalización en sistemas embebidos: su tamaño reducido y su ejecución en FP16 lo hacen adecuado para dispositivos con memoria limitada donde se necesita OCR en tiempo real.
- Extracción de texto en aplicaciones móviles o de escritorio: al ocupar pocos megabytes, puede empaquetarse dentro de una aplicación local sin depender de servicios en la nube.
- Procesamiento por lotes de archivo histórico: combinado con el detector de PP-OCRv6, permite indexar grandes volúmenes de imágenes escaneadas en servidores con GPU modesta.
- Automatización de entrada de datos en back office: transcripción de formularios y comprobantes para alimentar bases de datos o ERP, con validación posterior mediante las puntuaciones de confianza del pipeline.
- Pipelines de accesibilidad: conversión de texto presente en imágenes (carteles, etiquetas, capturas) a texto legible por lectores de pantalla o sistemas de búsqueda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única validación reportada es de equivalencia funcional: en una RTX 5060 Ti, los archivos originales y los convertidos produjeron estado del runner CUDA FP16 idéntico y resultados OCR coincidentes (texto, cajas y puntuaciones) en las llamadas de referencia.

## Requisitos de hardware

- VRAM estimada: muy baja; el flujo de parámetros ocupa 2,24 MB en FP16, por lo que el modelo cabe holgadamente en cualquier GPU con soporte CUDA.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA y soporte FP16; la validación se realizó en una RTX 5060 Ti.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer NVIDIA moderna.
- Opciones de despliegue: runner CUDA FP16 de FastForks (modos portable y kernels); para inferencia nativa en precisión completa se recomienda usar los pesos originales con Paddle.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros / tamaño | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fastforks/ppocrv6-tiny-rec-fp16` | 2,24 MB en FP16 (original 4,42 MB) | No aplica (OCR) | Equivalente al original según validación del autor | Apache-2.0 | Hugging Face |
| `PaddlePaddle/PP-OCRv6_tiny_rec` | 4,42 MB | No aplica (OCR) | Referencia original | Apache-2.0 | Hugging Face |
| Otros reconocedores OCR de PaddleOCR (familias PP-OCR) | No disponible | No aplica (OCR) | No disponible | Apache-2.0 | Hugging Face / PaddleOCR |

La comparativa se limita al modelo base y a la familia PP-OCR; no se dispone de datos de benchmarks frente a alternativas como Tesseract o TrOCR en la información proporcionada.

## Limitaciones y advertencias

- Es un componente de reconocimiento: requiere un detector OCR previo para funcionar sobre imágenes completas.
- La conversión a FP16 puede introducir diferencias numéricas mínimas; el autor recomienda usar los pesos originales para precisión completa e inferencia nativa en Paddle.
- No se dispone de información sobre idiomas soportados, sesgos ni tasas de alucinación o error.
- El repositorio figura con 0 descargas y 0 likes y un tamaño de 0,0 GB, lo que sugiere que los artefactos pueden no estar completamente subidos o verificados; conviene comprobar la integridad (SHA-256 esperado del `.pdiparams`: `897181eeef77c9ed67f3c1ca118fe2f05edb40f745b1668123a7e216d4145cf9`).
- La licencia Apache-2.0 permite uso comercial, pero debe conservarse el aviso NOTICE y la atribución a PaddlePaddle y los contribuidores de PaddleOCR.
- La librería `fastforks` es poco conocida y la validación se limita a una única GPU y a llamadas de referencia; para producción conviene reproducir la verificación en el hardware objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/ppocrv6-tiny-rec-fp16
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv6_tiny_rec
- README del modelo base (commit referenciado): https://huggingface.co/PaddlePaddle/PP-OCRv6_tiny_rec/blob/0736086f72f666350ebcdc0c3a504eeac89cdfad/README.md
- Programa de inferencia original: https://huggingface.co/PaddlePaddle/PP-OCRv6_tiny_rec/resolve/0736086f72f666350ebcdc0c3a504eeac89cdfad/inference.json
- Parámetros originales: https://huggingface.co/PaddlePaddle/PP-OCRv6_tiny_rec/resolve/0736086f72f666350ebcdc0c3a504eeac89cdfad/inference.pdiparams
- Repositorio FastForks (commit probado): https://github.com/kleinicke/fastforks/tree/32540c94ea544710d720b26d27b5ef3c126debaa
