# Chen-Chi-An/PP-OCRv6-TW30K-Rec

## Resumen

PP-OCRv6-TW30K-Rec es un modelo de reconocimiento de texto (OCR, tarea image-to-text) orientado a chino tradicional, publicado por el usuario Chen-Chi-An en Hugging Face. Se trata de un ajuste fino (finetune) del modelo base PaddlePaddle/PP-OCRv6_medium_rec, lo que lo vincula a la familia PP-OCRv6 de PaddleOCR, una de las suites de OCR más utilizadas en producción para escenas naturales y documentos.

El modelo se distribuye en formato ONNX (el repositorio ocupa 0,2 GB) y está etiquetado explícitamente con las etiquetas `ocr`, `text-recognition`, `traditional-chinese` y `paddleocr`. Su relevancia radica en que cubre un nicho concreto: el reconocimiento de caracteres tradicionales en un ecosistema (PP-OCRv6) donde la mayoría de variantes finas se orientan a chino simplificado. El nombre "TW30K" sugiere un conjunto de datos de entrenamiento de aproximadamente 30.000 muestras procedentes de Taiwán, aunque este punto no está confirmado en la información disponible.

La ficha se redacta con la información publicada en Hugging Face, que es escasa: no hay model card detallada con arquitectura, número de parámetros, contexto, benchmarks ni requisitos de hardware. Todos los campos no confirmados se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base PaddlePaddle/PP-OCRv6_medium_rec; no se detalla en la información disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de texto en imagen; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (distribución en ONNX; cuantizaciones concretas no especificadas) |
| Idiomas soportados | zh (chino; el nombre y las etiquetas indican chino tradicional) |
| Licencia | other — all-rights-reserved-for-original-contributions; acceso restringido (gated) |
| Formato de pesos | ONNX |
| Modelo base | PaddlePaddle/PP-OCRv6_medium_rec (finetune) |
| Pipeline | image-to-text |
| Tamano del repositorio | 0,2 GB |
| Acceso | restringido (gated): requiere aceptar condiciones en Hugging Face |
| Fecha de creacion | 2026-12-28 |
| Ultima actualizacion | 2026-12-29 |

## Arquitectura y entrenamiento

No se dispone de la arquitectura interna del modelo en la información proporcionada. Se sabe que es un finetune de PaddlePaddle/PP-OCRv6_medium_rec, un reconocedor de texto de la familia PP-OCRv6, que typically emplea una red de extracción de características y un decodificador de secuencia (típicamente CTC o atención) para mapear la imagen de una línea de texto a una secuencia de caracteres. No se confirma el mecanismo concreto ni el tamaño de la red.

Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO (poco habituales en OCR). El sufijo "TW30K" en el nombre del modelo apunta a un corpus de alrededor de 30.000 instancias etiquetadas de Taiwán, pero es una interpretación y no un dato confirmado. No se describe ninguna innovación técnica adicional.

## Capacidades

- Reconocimiento de texto a partir de imágenes (image-to-text): convierte recortes de líneas de texto en cadenas de caracteres.
- Especialización en chino tradicional (etiquetas `traditional-chinese` y `zh`), con soporte probable de caracteres propios de Taiwán y Hong Kong.
- Integración en pipelines de PaddleOCR (etiquetas `pp-ocrv6` y `paddleocr`).
- Ejecución en formato ONNX, compatible con runtimes de inferencia ONNX (ONNX Runtime, etc.).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general más allá del OCR ni modo "thinking".
- No se documenta soporte multilingüe fuera del chino tradicional.

## Casos de uso

- Digitalización de documentos administrativos taiwaneses: el modelo convierte recortes de líneas de texto en chino tradicional en texto editable, adecuado para formularios, certificados y correspondencia por su especialización en esa variante.
- Extracción de texto en archivística y bibliotecas: reconocimiento de libros y diarios antiguos en escritura tradicional, integrándolo en un pipeline PP-OCR para separar detección y reconocimiento.
- Procesamiento de matrículas y cartelería en escenas naturales de Taiwán y Hong Kong: reconocimiento de rótulos y placas con caracteres tradicionales.
- Automatización de facturas y recibos: extracción de campos de texto desde imágenes de comprobantes, combinando el reconocedor con un detector de líneas para ensamblar la salida.
- Digitalización de expedientes judiciales y registrales: transcripción asistida de documentos con tipografía tradicional, con revisión humana posterior.
- OCR embebido en aplicaciones de escritorio o móvil: al distribuirse en ONNX, puede integrarse en runtimes ligeros fuera de entornos con GPU, siempre que la licencia de acceso restringido lo permita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No hay métricas de precisión (CER/WER), accuracy ni comparativas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0,2 GB en ONNX, por lo que el modelo es presumiblemente pequeño y apto para inferencia en CPU; no se confirma.
- GPU recomendadas: no disponible. Por tamaño del artefacto, probablemente funcione en GPUs consumer (RTX 4090, RTX 3060, etc.) e incluso en CPU, pero no está documentado.
- Cabe en GPU consumer: presumiblemente sí, dado el tamaño de 0,2 GB; no confirmado.
- Opciones de despliegue: ONNX Runtime (formato nativo), y presumiblemente PaddleOCR / Paddle Inference por herencia del modelo base; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI (son modelos de lenguaje, no OCR).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Idiomas | Formato | Licencia | Contexto | Notas |
|---|---|---|---|---|---|---|
| PP-OCRv6-TW30K-Rec | OCR (reconocimiento) | zh (tradicional) | ONNX | other, all-rights-reserved, acceso gated | no aplica | Finetune de PP-OCRv6_medium_rec; 0,2 GB; repo con 0 descargas y 0 likes |
| PaddlePaddle/PP-OCRv6_medium_rec | OCR (reconocimiento) | no disponible | no disponible | no disponible | no aplica | Modelo base del anterior |
| Otras variantes PP-OCRv6 | OCR | mayoritariamente chino simplificado | varios | según variante | no aplica | Referencia de la familia; no se dispone de datos concretos en la información proporcionada |

No se dispone de comparativas cuantitativas ni de modelos alternativos concretos con datos verificables en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face para descargar el modelo.
- Licencia "all-rights-reserved-for-original-contributions" con etiqueta `other`: la reutilización comercial no está garantizada y debe revisarse antes de usar en producción.
- Repositorio con 0 descargas y 0 likes: sin evidencia pública de uso ni validación comunitaria.
- Sin benchmarks publicados: no hay garantía cuantitativa de precisión (CER/WER) en dominios concretos.
- Sin model card detallada: faltan arquitectura, número de parámetros, tamaño del dataset y procedimiento de entrenamiento.
- Idioma limitado al chino; no se documenta soporte para otros idiomas ni para chino simplificado.
- Riesgo de alucinación y errores de reconocimiento: como todo OCR, puede producir caracteres incorrectos, especialmente en imágenes borrosas, con baja resolución o tipografías atípicas; se recomienda validación humana.
- Posibles sesgos derivados del corpus de entrenamiento (presumiblemente taiwanés por el sufijo "TW30K"), no evaluados.
- No apto como modelo de lenguaje: no genera texto libre ni soporta chat, tool calling ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/Chen-Chi-An/PP-OCRv6-TW30K-Rec
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_rec
- PaddleOCR (proyecto de referencia): no se proporciona enlace en la información disponible.
