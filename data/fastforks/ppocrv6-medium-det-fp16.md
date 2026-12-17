# fastforks/ppocrv6-medium-det-fp16

## Resumen

`fastforks/ppocrv6-medium-det-fp16` es una conversión a precisión mixta (FP16) del detector de texto `PaddlePaddle/PP-OCRv6_medium_det`, componente de la familia PP-OCRv6 de PaddlePaddle y la comunidad PaddleOCR. No es un modelo de lenguaje: es un detector de regiones de texto pensado para alimentar un pipeline OCR completo (detección de cajas de texto y, después, reconocimiento). El autor, fastforks, ha convertido 124 matrices de parámetros sin reentrenamiento, reduciendo el peso del componente de 61,96 MB a 31,04 MB.

La relevancia de esta ficha es acotada: se trata de un artefacto de cuantización derivado, con licencia Apache-2.0, publicado el 17 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta, y con un repositorio de tamaño 0,0 GB (los pesos se distribuyen presumiblemente como archivos individuales, no empaquetados en el repo). Su interés técnico está en la validación de equivalencia numérica reportada por el autor frente al modelo original en CUDA FP16, no en capacidades nuevas.

Al no existir información sobre arquitectura interna, número de parámetros, contexto o idiomas en la información proporcionada, esta ficha documenta únicamente lo verificable y marca el resto como no disponible.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (detector de texto del pipeline PP-OCRv6; estructura interna no detallada) |
| Parametros totales | no disponible (124 matrices convertidas; tamaño de pesos 31,04 MB en FP16 frente a 61,96 MB en el original) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | FP16 (precisión mixta, conversión sin reentrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pdiparams` (formato nativo de PaddlePaddle; el program se distribuye como `inference.json`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del detector en la documentación proporcionada: no se especifica si emplea un backbone CNN, una FPN, mecanismos de atención o un diseño híbrido. Lo único documentado es que forma parte del pipeline PP-OCRv6 y que el componente corresponde a la variante `medium` del detector.

El proceso de obtención sí está descrito con precisión: fastforks convirtió 124 matrices de parámetros a FP16 el 17 de diciembre de 2026 sin reentrenamiento, partiendo de los archivos originales `inference.json` e `inference.pdiparams` del modelo base. La conversión se reproduce con el script `convert_paddle_fp16.py` incluido en el repositorio, y el autor publica el SHA-256 esperado del archivo resultante (`f71e08d8518b255f39dda8bf8d9bd0b85eeb787ce475003bd7c8de82d4d83bc3`). La validación reportada compara el estado del runner CUDA FP16 del original y del convertido antes y después de las llamadas de referencia: 428 tensores en modo portable y 436 en modo kernels, con 1 llamada de referencia en cada modo, y resultados idénticos en texto, cajas y puntuaciones del pipeline OCR completo, incluso convirtiendo solo el detector o solo el reconocedor.

## Capacidades

- Detección de regiones de texto en imágenes, como etapa previa al reconocimiento en un pipeline OCR.
- Producción de cajas delimitadoras y puntuaciones de confianza asociadas a cada región detectada.
- Integración en el pipeline PP-OCRv6 completo junto con el componente de reconocimiento.
- Ejecución en CUDA en FP16 con estado de runner equivalente al modelo original.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües documentadas: es un componente especializado de visión para OCR.
- No se documenta modo de pensamiento, audio ni ninguna capacidad adicional.

## Casos de uso

- Digitalización de documentos escaneados: el detector localiza las líneas y bloques de texto en la página antes de pasarlos al reconocedor, lo que permite reconstruir el orden de lectura en facturas, contratos y formularios.
- Extracción de texto en capturas de pantalla: al ser un componente de 31,04 MB en FP16, puede desplegarse en servicios ligeros que procesan capturas de aplicaciones o interfaces para extraer etiquetas y valores.
- Preprocesado en pipelines de OCR de alto volumen: la reducción de 61,96 MB a 31,04 MB disminuye el uso de memoria y el ancho de banda de carga del modelo, lo que resulta adecuado en servicios con muchas instancias replicadas.
- Procesamiento de imágenes de archivo histórico o prensa: la detección de cajas permite segmentar columnas y titulares antes del reconocimiento, facilitando la indexación posterior.
- Verificación de calidad en digitalización masiva: las puntuaciones de confianza por caja permiten marcar páginas o regiones dudosas para revisión humana.
- Despliegue en GPU de gama consumer: la validación del autor se realizó en una RTX 5060 Ti, de modo que el componente es viable en equipos de escritorio con CUDA para prototipos y pruebas locales.
- Integración en aplicaciones de accesibilidad: detección de texto en imágenes capturadas por cámara para lectura en voz alta, siempre que se combine con un reconocedor y un sintetizador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de validación es cualitativo y de equivalencia numérica: en una RTX 5060 Ti, el original y el convertido produjeron estado de runner CUDA FP16 idéntico (428 tensores en modo portable, 436 en modo kernels) y el pipeline OCR completo devolvió texto, cajas y puntuaciones coincidentes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el peso del componente es de 31,04 MB en FP16, por lo que el consumo dominante será el de las activaciones y el resto del pipeline OCR.
- GPU recomendadas: no se especifican requisitos mínimos; la validación del autor se ejecutó en una RTX 5060 Ti con CUDA en FP16.
- Cabe en GPU consumer: sí, según la validación reportada en RTX 5060 Ti; no hay datos para otras tarjetas.
- Opciones de despliegue: inferencia nativa con PaddlePaddle y el runner de FastForks en el commit probado (`32540c94ea544710d720b26d27b5ef3c126debaa`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que además no aplican a este tipo de componente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño de pesos | Precisión | Licencia | Estado |
|---|---|---|---|---|---|
| fastforks/ppocrv6-medium-det-fp16 | Detector OCR (conversión) | 31,04 MB | FP16 | Apache-2.0 | Publicado, 0 descargas |
| PaddlePaddle/PP-OCRv6_medium_det | Detector OCR (original) | 61,96 MB | Precisión completa nativa | Apache-2.0 | Modelo base de referencia |
| Otros detectores de la familia PP-OCRv6 | Detector OCR | no disponible | no disponible | no disponible | No documentados en la información disponible |

La comparación relevante es frente al modelo base: misma arquitectura y mismos resultados reportados en la validación, con la mitad de tamaño de pesos. No se dispone de datos de otros detectores comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un componente de detección, no un OCR completo: por sí solo no produce texto reconocido, solo cajas y puntuaciones.
- No hay información sobre sesgos, dominios de entrenamiento ni cobertura de idiomas o alfabetos.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de falsos positivos y falsos negativos en la detección de regiones de texto, sin métricas publicadas que lo cuantifiquen.
- La validación de equivalencia se limita a una RTX 5060 Ti y a un conjunto de llamadas de referencia; no se documenta una evaluación exhaustiva en otros GPUs, versiones de CUDA o entornos de producción.
- El autor recomienda usar los pesos originales para precisión completa e inferencia nativa en Paddle, lo que implica que esta conversión está pensada para el runner de FastForks en CUDA FP16.
- La licencia Apache-2.0 permite uso comercial, pero deben conservarse el NOTICE y las atribuciones a PaddlePaddle y a los contribuidores de PaddleOCR.
- El repositorio figura con tamaño 0,0 GB y 0 descargas: conviene verificar la integridad de los archivos descargados contra los SHA-256 publicados antes de usarlos en producción.
- No se documenta compatibilidad con ecosistemas de inferencia distintos de PaddlePaddle y FastForks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/ppocrv6-medium-det-fp16
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_det
- README del modelo base (commit referenciado): https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_det/blob/8e0f56fb2ef86b461d99cfc7ac5c137738985f61/README.md
- Program de inferencia original: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_det/resolve/8e0f56fb2ef86b461d99cfc7ac5c137738985f61/inference.json
- Parámetros originales: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_det/resolve/8e0f56fb2ef86b461d99cfc7ac5c137738985f61/inference.pdiparams
- Repositorio FastForks (commit probado): https://github.com/kleinicke/fastforks/tree/32540c94ea544710d720b26d27b5ef3c126debaa
