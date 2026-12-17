# fastforks/ppocrv6-medium-rec-fp16

## Resumen

`fastforks/ppocrv6-medium-rec-fp16` es una conversión a precisión mixta (FP16) del modelo de reconocimiento de texto `PaddlePaddle/PP-OCRv6_medium_rec`, desarrollado por PaddlePaddle y la comunidad de PaddleOCR. No es un modelo de lenguaje generativo, sino un componente especializado de OCR: el reconocedor de la pipeline `ppocrv6-medium`, que convierte imágenes de líneas de texto en cadenas de caracteres. El autor, fastforks, ha convertido 71 matrices a FP16 sin reentrenamiento, reduciendo el tamaño del componente de 76,47 MB a 38,35 MB.

La relevancia de esta ficha es acotada: se trata de un artefacto de redistribución de pesos en formato Paddle, no de un modelo nuevo. Su interés práctico está en el ahorro de memoria y ancho de banda en inferencia CUDA en FP16, manteniendo supuestamente idénticos los resultados de texto, cajas y puntuaciones según la validación del autor en una RTX 5060 Ti. La arquitectura subyacente es la del reconocedor de PP-OCRv6 (red neuronal convolucional/recurrente orientada a reconocimiento de secuencias), aunque la model card no detalla capas, parámetros totales ni longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (reconocedor de texto de la pipeline PP-OCRv6; la model card no detalla la topología) |
| Parametros totales | No disponible en número; tamaño del componente: 38,35 MB en FP16 (original: 76,47 MB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto; procesa líneas de texto) |
| Tipos de cuantizacion | FP16 (conversión de precisión mixta de 71 matrices) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pdiparams` (formato nativo de PaddlePaddle) |

## Arquitectura y entrenamiento

El modelo base `PaddlePaddle/PP-OCRv6_medium_rec` es el reconocedor de texto de la pipeline PP-OCRv6 de PaddleOCR, pensado para transcribir recortes de líneas de texto detectadas previamente por el detector. La model card de esta conversión no aporta detalles sobre la arquitectura interna (número de capas, tipo de backbone, mecanismo de decodificación), los datos de entrenamiento ni si hubo fases de ajuste fino o RLHF. Tampoco se especifica el número de tokens de entrenamiento ni la composición del dataset.

La innovación técnica de esta versión concreta es únicamente la conversión a FP16: fastforks convirtió 71 matrices el 2026-12-17 sin reentrenamiento, manteniendo el programa original (`inference.json`) y los metadatos, y sustituyendo el flujo de parámetros por uno más pequeño. El autor reporta que, en una RTX 5060 Ti, los archivos originales y los convertidos produjeron un estado idéntico del runner CUDA FP16 antes y después de las llamadas de referencia, y que la pipeline OCR completa pasó con el detector o el reconocedor convertidos por separado, con texto, cajas y puntuaciones coincidentes.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre recortes de líneas de texto: devuelve texto transcrito junto con cajas y puntuaciones de confianza.
- Integración en pipeline OCR de dos etapas junto al detector de PP-OCRv6.
- Inferencia en CUDA en precisión FP16 con el runner de FastForks.
- Validación de equivalencia numérica frente a los pesos originales en FP16 (428 tensores en modo portable, 436 en modo kernels).
- No dispone de generación de texto libre, razonamiento, código, matemáticas, visión general, tool calling, agentes ni modo de razonamiento extendido.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Digitalización de documentos administrativos: el reconocedor transcribe líneas de texto detectadas en escaneos de facturas, formularios o expedientes, integrándose en una pipeline OCR junto al detector de PP-OCRv6 para extraer campos estructurados.
- Lectura de matrículas y rótulos en sistemas de visión industrial: al ser un componente ligero (38,35 MB en FP16), puede desplegarse en equipos con GPU modesta para reconocer texto en imágenes de cámara en tiempo real.
- Procesamiento de archivo histórico y prensa: transcripción de recortes de líneas de texto en digitalizaciones de periódicos o libros, donde la reducción de memoria facilita procesar lotes grandes en una sola GPU.
- Extracción de texto en aplicaciones móviles o de borde con GPU: la versión FP16 reduce el ancho de banda de carga de pesos, útil en despliegues con memoria limitada que usen el runner CUDA de FastForks.
- Verificación de pipelines OCR en CI: el autor valida que texto, cajas y puntuaciones coinciden con los pesos originales, por lo que este artefacto sirve como referencia de regresión en pruebas automatizadas de pipelines PaddleOCR.
- Sustitución directa de pesos en despliegues existentes de PP-OCRv6: al conservar el programa `inference.json` y los metadatos originales, se puede cambiar el flujo de parámetros por el FP16 para ahorrar memoria sin modificar el código de inferencia.
- Reproducción y auditoría de conversiones: la model card incluye SHA-256 esperados y herramientas de conversión Apache-2.0, lo que permite verificar la integridad del artefacto en entornos de cumplimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única validación reportada es cualitativa y de equivalencia: en una RTX 5060 Ti, los archivos originales y los convertidos dieron un estado idéntico del runner CUDA FP16, y la pipeline OCR completa produjo texto, cajas y puntuaciones coincidentes con el detector o el reconocedor convertidos por separado.

| Modo | Tensores antes | Tensores después | Llamadas de referencia |
|---|---:|---:|---:|
| portable | 428 | 428 | 1 |
| kernels | 436 | 436 | 1 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el componente pesa 38,35 MB en FP16, por lo que la huella de pesos es mínima y el consumo real dependerá del detector y del resto de la pipeline.
- GPU recomendadas: el autor valida en una RTX 5060 Ti con CUDA FP16; no se especifican otras GPU.
- Cabe en GPU de consumo: sí, por el tamaño reducido del componente, aunque no se detallan modelos concretos más allá de la RTX 5060 Ti.
- Opciones de despliegue: runner CUDA FP16 de FastForks (commit probado `32540c94ea544710d720b26d27b5ef3c126debaa`); para precisión completa y inferencia nativa se recomienda usar los pesos originales de PaddlePaddle. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros / tamaño | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/ppocrv6-medium-rec-fp16 | 38,35 MB (FP16) | No aplica | Equivalencia verificada con el original en RTX 5060 Ti | Apache-2.0 | Hugging Face |
| PaddlePaddle/PP-OCRv6_medium_rec | 76,47 MB (original) | No aplica | Referencia original | Apache-2.0 | Hugging Face |
| Otros reconocedores OCR de la familia PP-OCR | No disponible | No aplica | No disponible | Apache-2.0 (según familia) | Hugging Face / PaddleOCR |

No se dispone de datos de benchmarks ni de comparativas cuantitativas con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un componente de reconocimiento, no un modelo completo: requiere un detector previo y el programa `inference.json` para funcionar.
- La conversión FP16 puede introducir diferencias numéricas no detectadas en la validación del autor; para máxima fidelidad se recomienda usar los pesos originales en precisión completa.
- No se documentan sesgos, cobertura de idiomas ni comportamiento ante dominios fuera de distribución.
- Riesgo de alucinación en el sentido de transcripciones erróneas: no hay métricas publicadas de precisión (CER/WER) en esta ficha.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben conservarse el NOTICE y la licencia; el artefacto redistribuye pesos derivados de PaddlePaddle.
- El repositorio figura con tamaño 0.0 GB y 0 descargas, lo que sugiere un artefacto recién publicado y sin validación comunitaria independiente.
- La fecha de creación indicada (2026-12-17) y la ausencia de pipeline declarada deben tenerse en cuenta al evaluar su madurez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/ppocrv6-medium-rec-fp16
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_rec
- Programa de inferencia original: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_rec/resolve/e5a92bcbc5cc1b494628e458d267778f0704fd7c/inference.json
- Parámetros originales: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_rec/resolve/e5a92bcbc5cc1b494628e458d267778f0704fd7c/inference.pdiparams
- Repositorio FastForks (commit probado): https://github.com/kleinicke/fastforks/tree/32540c94ea544710d720b26d27b5ef3c126debaa
