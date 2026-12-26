# loay/pg-ocr-kannada-v1

## Resumen

PG-OCR Kannada v1 es un modelo de reconocimiento óptico de caracteres (OCR) para kannada desarrollado por el usuario loay como parte del proyecto personal PG-OCR (Pretty Good OCR). Se trata de un modelo CTC de aproximadamente 18 millones de parámetros, distribuido en formato ONNX y diseñado para ejecutarse íntegramente en CPU mediante `onnxruntime`, sin necesidad de PyTorch, CUDA ni GPU. Su objetivo es digitalizar libros impresos, páginas de archivo y tablas estructuradas en kannada con una huella de recursos mínima: el fichero cuantizado INT8 ocupa 21,53 MB.

El modelo funciona como un lector de líneas de texto (image-to-text) con altura de entrada fija de 80 píxeles y anchura dinámica de hasta 2048 píxeles. Para el procesamiento de página completa —detección de líneas, segmentación de layout, reconstrucción del orden de lectura y extracción de tablas en HTML— se apoya en el runtime compartido `loay/pg-ocr-shared-v1`. Incluye además un router de calidad de página (`page_flags`) que en unos 7 ms por página emite señales como `no_text`, `is_handwritten` o `hard_page_recommend_vlm` para derivar las páginas más difíciles a un VLM mayor.

Su relevancia actual radica en que cubre un nicho poco atendido —OCR de kannada en CPU— con una precisión declarada de 2,4 a 3,1 veces menor error relativo que las líneas base CPU abiertas comparadas, y con un modelo de lenguaje de caracteres de 6-gramas de 2,5 MB para reescorado de haz CTC. Es un proyecto independiente de un solo autor, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal CTC (image-to-text) con altura fija de 80 px y anchura dinamica hasta 2048 px; 330 clases de salida |
| Parametros totales | ~18 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo OCR por linea, sin contexto textual) |
| Tipos de cuantizacion | INT8 (`model_int8.onnx`), FP16 (`model_fp16.onnx`) |
| Idiomas soportados | Kannada (kn) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnxruntime`); vocabulario en `vocab.json`; LM de caracteres en `charlm6.npz` |
| Tamano del repositorio | ~0,1 GB |
| Entrada | Imagen RGB de linea o de pagina |
| Componente opcional | CharLM6 (LM de caracteres 6-gramas, 2,5 MB) para reescorado de haz CTC |

## Arquitectura y entrenamiento

PG-OCR Kannada v1 es un modelo de reconocimiento de texto basado en CTC que procesa imágenes de línea con altura normalizada de 80 píxeles y anchura variable hasta 2048 píxeles, produciendo secuencias sobre un vocabulario de 330 clases. La inferencia se ejecuta íntegramente con `onnxruntime` en CPU, y se acompaña de un fichero `config.json` con la arquitectura y la configuración de decodificación de solo inferencia. El repositorio ofrece dos variantes de precisión: INT8 (21,53 MB, recomendada para CPU y decodificación más rápida) y FP16 (34,24 MB, para flujos sensibles a precisión).

La decodificación puede reforzarse con el modelo de lenguaje de caracteres `charlm6.npz` (2,5 MB), un LM de 6-gramas opcional empleado para reescorado de haz CTC. Para páginas completas, el modelo se integra con `loay/pg-ocr-shared-v1`, que aporta detección de líneas, segmentación de layout, reconstrucción del orden de lectura, extracción de tablas en HTML y fórmulas LaTeX. El router `page_flags` produce, en aproximadamente 7 ms por página, indicadores de calidad (`no_text`, `is_handwritten`, `hard_page_recommend_vlm`) para saltar páginas en blanco o escalar páginas complejas a un VLM. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO, por lo que esos datos se consideran no disponibles.

## Capacidades

- Reconocimiento de texto impreso en kannada, orientado a libros, páginas de archivo y documentos estructurados.
- Decodificación de ligaduras `ottakshara` propias del kannada, con precisión destacada en la model card como principal ventaja frente a líneas base CPU.
- Extracción de tablas en HTML cuando se combina con `loay/pg-ocr-shared-v1` (recall de tablas del 100 % y TEDS medio del 74,2 % según la model card).
- Reconstrucción del orden de lectura y segmentación de layout en modo página.
- Extracción de fórmulas matemáticas en LaTeX (vía el runtime compartido).
- Router de calidad de página (`page_flags`) para clasificar páginas en blanco, manuscritas o candidatas a escalado a VLM en ~7 ms por página.
- Reescorado de haz CTC opcional mediante el LM de caracteres de 6-gramas.
- Ejecución sin GPU ni PyTorch, con `onnxruntime` en CPU.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso ni soporte multilingüe más allá de kannada.

## Casos de uso

- Digitalización de libros impresos en kannada: usar el modelo en modo línea o página con `onnxruntime` sobre un servidor CPU corporativo o un portátil, sin GPU, obteniendo texto y tablas en Markdown y HTML para corpus de investigación.
- Archivística y preservación documental: procesar grandes volúmenes de escaneos de archivo con el router `page_flags` para descartar páginas en blanco y derivar los manuscritos o páginas muy degradadas (estimado en la model card en ~5-10 % del total) a un VLM mayor.
- Extracción de tablas en documentos administrativos: el pipeline página + extracción HTML de tablas permite convertir boletines, registros y actas escaneadas con estructura tabular en formatos estructurados, con un TEDS medio del 74,2 % declarado.
- Pipelines de bajo coste en Raspberry Pi o servidores sin GPU: el fichero INT8 de 21,53 MB y la ausencia de PyTorch permiten integrar OCR en dispositivos con recursos limitados para escaneo de facturas o formularios kanadi.
- Preprocesado para búsqueda sobre colecciones históricas: generar texto OCR de corpus archivísticos para indexación y recuperación documental, con reescorado de haz mediante CharLM6 si se requiere mayor precisión.
- Validación y corrección asistida: combinar la salida CTC con `charlm6.npz` para reducir los errores de caracteres en renglones con ligaduras complejas antes de pasar a revisión humana.
- Enrutado automático de lotes mixtos: usar `page_flags` como primera etapa en sistemas de digitalización a escala para decidir qué páginas se quedan en CPU y cuáles se escalan, ahorrando coste de inferencia VLM.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card, con `n=80p` páginas de kannada y ejecución en CPU:

| Benchmark | Modelo / motor | Median Rel CER ↓ | Micro / Mean Rel CER ↓ | Strict CER ↓ | Notas |
|---|---|---:|---:|---:|---|
| Kannada (`n=80p`) | PG-OCR Kannada v1 (INT8 + CharLM6, CPU) | 3,58 % | 7,93 % | 8,18 % | 23,5 % WER · 74,2 % TEDS (100 % recall) |
| Kannada (`n=80p`) | `OCRia-nano-1.5.2` (CPU) | 8,85 % | 19,28 % | 20,09 % | 41,1 % WER · 78,9 % TEDS |
| Kannada (`n=80p`) | `Tesseract-5.5.0` (CPU) | 5,29 % | 25,05 % | 24,86 % | 49,4 % WER · 0,0 % TEDS |

La model card no publica datos de MMLU, HumanEval ni GSM8K; se trata de un modelo de OCR puro, por lo que esos benchmarks no son aplicables.

## Requisitos de hardware

- Inferencia íntegramente en CPU con `onnxruntime`; no requiere GPU, CUDA ni PyTorch.
- Huella de disco de 21,53 MB (INT8) o 34,24 MB (FP16), más 2,5 MB del LM de caracteres y ~0,003 MB de vocabulario.
- VRAM estimada: no aplica (no requiere GPU).
- Cabe en cualquier CPU moderna, incluyendo portátiles y dispositivos tipo Raspberry Pi; la model card la presenta explícitamente como opción para ejecución local en CPU estándar.
- El runtime compartido `loay/pg-ocr-shared-v1` se localiza vía `--shared-dir`, la variable de entorno `PG_OCR_SHARED_DIR`, un directorio hermano `../pg-ocr-shared-v1` o descarga automática con `huggingface_hub`.
- Opciones de despliegue: `onnxruntime` (API Python `OnnxLineReader` y CLI `infer.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI porque no son aplicables a un modelo OCR ONNX.
- Latencia: ~7 ms por página para el router `page_flags` en CPU; no se publican cifras de throughput por línea ni de latencia de OCR completa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (CER estricto, `n=80p`) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| PG-OCR Kannada v1 (INT8 + CharLM6) | ~18 M | No aplica (OCR por línea, hasta 2048 px de anchura) | 8,18 % (median 3,58 %) | Apache-2.0 | Hugging Face + runtime `pg-ocr-shared-v1` |
| OCRia-nano-1.5.2 | No disponible | No disponible | 20,09 % (WER 41,1 %) | No disponible | Usado como línea base en la model card |
| Tesseract-5.5.0 | No disponible (motor clásico, no neuronal) | No disponible | 24,86 % (WER 49,4 %, TEDS 0,0 %) | Apache-2.0 | Ampliamente disponible como binario |

El modelo también compite con VLMs de 1B-5B en GPU, que según la propia model card siguen obteniendo mejores resultados en páginas severamente degradadas donde el contexto semántico ayuda a resolver tinta ausente; sin embargo, estos VLMs no ofrecen la ventaja de ejecución en CPU a 21,5 MB. Datos de parámetros y licencia de `OCRia-nano-1.5.2`: no disponibles en la información proporcionada.

## Limitaciones y advertencias

- No está pensado para escritura manuscrita libre; la model card lo restringe a texto impreso, archivos y documentos estructurados.
- Para manuscritos, revistas ornamentadas o texto muy dañado se recomienda enrutar al VLM mediante los indicadores `is_handwritten` y `hard_page_recommend_vlm` del runtime compartido; los VLMs de 1B-5B en GPU siguen superando al modelo en páginas muy degradadas.
- Idiomas soportados: únicamente kannada (kn); no hay soporte multilingüe en esta variante (el autor mantiene un modelo separado `pg-ocr-multilingual-v1`).
- Riesgo de alucinación: al tratarse de un modelo CTC sin componente generativo, no inventa texto libre, aunque puede producir caracteres espurios en regiones de bajo contraste o ruido.
- Licencia Apache-2.0: permisiva para uso comercial, con las obligaciones de atribución y avisos habituales; no se han documentado restricciones adicionales en la información proporcionada.
- Caveats de producción: el modelo depende de `loay/pg-ocr-shared-v1` para página completa; sin él solo puede procesar líneas individuales. Es un proyecto personal de un único autor con 0 descargas en el momento de la consulta, lo que implica poca validación comunitaria y riesgo de mantenimiento.
- Los resultados de benchmarks provienen del autor y no se han contrastado con evaluaciones independientes; conviene validar en el corpus propio antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loay/pg-ocr-kannada-v1
- Runtime compartido: https://huggingface.co/loay/pg-ocr-shared-v1
- Modelo multilingüe: https://huggingface.co/loay/pg-ocr-multilingual-v1
- Colección completa de modelos OCR: https://huggingface.co/collections/loay/open-vision-layout-and-ocr-models-by-loay
- Perfil del autor: https://huggingface.co/loay
