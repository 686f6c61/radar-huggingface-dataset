# hataphu/PaddleOCR-VL-1.6-vi-v7-gguf

## Resumen

PaddleOCR-VL-1.6-vi-v7-gguf es una conversión a formato GGUF del modelo PaddleOCR-VL-1.6 (PaddlePaddle) tras un ajuste fino con LoRA para reconocimiento óptico de caracteres (OCR) en vietnamita. Lo publica el usuario hataphu en Hugging Face y está pensado para ejecutarse con llama.cpp, lo que permite desplegar OCR de documentos vietnamitas en hardware modesto.

El modelo resuelve un problema concreto: la lectura fiable de texto vietnamita con diacríticos (vocales acentuadas y signos tonales) en imágenes degradadas, como fotocopias, escaneos borrosos o con poca luz. La versión v7 es la séptima iteración de un ajuste incremental que añade, respecto a la v5, correcciones para mayúsculas acentuadas y para terminología del dominio eléctrico (transformadores, ensayos y verificación de equipos).

Es relevante ahora porque demuestra que un modelo de visión-lenguaje de aproximadamente 1.000 millones de parámetros (466.654.208 parámetros en los pesos del repositorio según los metadatos del Hub) puede ajustarse con LoRA en una única GPU de consumo de 8 GB VRAM y distribuirse en dos ficheros GGUF de unos 933 MB y 882 MB, ejecutables con llama.cpp en equipos sin aceleradores de gama alta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language: decodificador de lenguaje ERNIE-4.5-0.3B + codificador visual tipo SigLIP + proyector `mlp_AR` |
| Parámetros totales | 466.654.208 (metadatos del Hub); la model card describe el modelo base como de aproximadamente 1.000 millones de parámetros |
| Parámetros activos | no disponible (no es un MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bf16 (única publicada en este repositorio) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros: modelo de lenguaje y `mmproj` del codificador visual) |

## Arquitectura y entrenamiento

El modelo base PaddleOCR-VL-1.6 combina un codificador visual tipo SigLIP con un proyector `mlp_AR` y un decodificador de lenguaje ERNIE-4.5-0.3B. El ajuste fino se realizó con LoRA (rank 16, alpha 32, dropout 0,05) aplicado únicamente a las capas de self-attention y MLP del decodificador de lenguaje y al proyector `mlp_AR`. El entrenamiento se llevó a cabo en una sola GPU de consumo de 8 GB VRAM (arquitectura Turing, sin tensor cores bf16), con tamaño de lote 1, acumulación de gradientes, gradient checkpointing y precisión bf16. Los pesos LoRA se fusionaron en el modelo antes de la conversión a GGUF.

El ajuste es acumulativo entre versiones. La v3 usó unas 40.000 muestras sintéticas de texto impreso en líneas sueltas; la v4 añadió unas 3.000 muestras de escritura manuscrita real; la v5 incorporó unas 8.000 muestras de párrafos sintéticos de varias frases. La v6 añadió unas 6.900 muestras de mayúsculas impresas para corregir la pérdida de diacríticos. La v7 suma unas 5.445 muestras de entrenamiento (dos épocas) del dominio eléctrico, generadas a partir de 2.065 líneas de texto extraídas de documentos eléctricos reales, re-renderizadas como imágenes sintéticas con degradaciones tipo fotocopia o poca iluminación (desenfoque fuerte, reducción de brillo y contraste, ruido granular y compresión JPEG severa). No se indica en la información disponible si hubo RLHF o DPO.

## Capacidades

- Reconocimiento de texto en imágenes (OCR) sobre documentos en vietnamita, tanto en mayúsculas como en minúsculas y con diacríticos.
- Lectura de líneas sueltas, párrafos largos y muestras de escritura manuscrita real.
- Robustez frente a degradaciones de imagen simuladas: desenfoque, poca luz, ruido y compresión JPEG.
- Especialización en vocabulario del dominio eléctrico (transformadores, ensayos y verificación de equipos).
- Interfaz mediante prompt de texto `OCR:` en llama.cpp con la herramienta `llama-mtmd-cli`.
- Soporte multimodálico (imagen + texto) a través del fichero `mmproj`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni otros idiomas distintos del vietnamita.

## Casos de uso

- Digitalización de documentos eléctricos escaneados: el modelo reconoce texto con diacríticos en informes y fichas técnicas de transformadores y equipos de ensayo, incluso cuando el escaneo presenta desenfoque o poca luz, gracias al ajuste específico de la v7 sobre el dominio eléctrico.
- Procesamiento por lotes de fotocopias: se puede integrar en un script que llame a `llama-mtmd-cli` con el prompt `OCR:` y temperatura 0 para extraer texto de cientos de páginas fotocopiadas y volcarlo a un sistema de gestión documental.
- OCR de etiquetas y formularios con mayúsculas: la v6 y la v7 corrigen la pérdida de diacríticos en mayúsculas (por ejemplo, "CỘNG" frente a "CÔNG"), lo que resulta útil en placas de identificación y rótulos de equipamiento.
- Archivo histórico de documentación técnica: el modelo puede leer párrafos largos y escritura manuscrita real (con precisión del 85,22% en escritura manuscrita en la versión v5), lo que permite recuperar texto de cuadernos de laboratorio y anotaciones de campo.
- Despliegue en equipos sin GPU de gama alta: al ejecutarse con llama.cpp sobre dos ficheros GGUF bf16 (unos 933 MB y 882 MB), el modelo cabe en una estación de trabajo con poca VRAM o incluso en CPU, lo que facilita la digitalización local sin enviar documentos a servicios externos.
- Validación y control de calidad en pipelines de digitalización: la combinación de CER bajo (0,0011 en el conjunto de prueba del dominio eléctrico) y coincidencia exacta del 99,0% permite usar el modelo como paso automático de verificación de calidad antes de revisiones humanas.

## Benchmarks y rendimiento

Los resultados publicados corresponden a evaluaciones del propio autor sobre conjuntos de prueba sintéticos. No hay comparaciones con otros modelos en la información disponible.

Conjunto de prueba del dominio eléctrico (200 muestras, incluida fotocopia con degradación severa):

| Versión | CER | Precisión por carácter | Coincidencia exacta |
|---|---|---|---|
| v6 (sin entrenamiento en dominio) | errores de confusión de vocales acentuadas en imágenes borrosas o con poca luz | no disponible | no disponible |
| v7 | 0,0011 | 99,89% | 99,0% |

Conjunto de regresión (200 muestras mixtas: minúsculas, párrafos largos y mayúsculas):

| Versión | CER | Precisión por carácter | Coincidencia exacta |
|---|---|---|---|
| v6 | 0,0004 | 99,96% | 98,5% |
| v7 | 0,0004 | 99,96% | 98,5% |

La versión v5 reportaba un 99,99% sobre texto impreso sintético y un 85,22% sobre escritura manuscrita real.

## Requisitos de hardware

- Tamaño del repositorio: 1,8 GB; dos ficheros GGUF bf16, uno de unos 933 MB (modelo de lenguaje) y otro de unos 882 MB (`mmproj`, codificador visual + proyector).
- El autor entrenó el ajuste con una sola GPU de consumo de 8 GB VRAM (arquitectura Turing, sin tensor cores bf16); la inferencia en bf16 requiere como mínimo una VRAM similar, aunque no se publican cifras exactas de consumo en inferencia.
- Validado para ejecutarse con llama.cpp, tanto en CPU como en GPU (compilación con `-DGGML_CUDA=ON`).
- No se proporcionan datos de latencia ni de throughput.
- No se documenta soporte con vLLM, TGI, Ollama u otros motores; el único motor referenciado es llama.cpp, con la herramienta `llama-mtmd-cli` y la bandera `--jinja` obligatoria.

## Comparativa con modelos similares

No se han publicado resultados de benchmarks en la información disponible para comparar con otros modelos, ni la model card menciona modelos alternativos. Como referencia interna de la misma familia:

| Modelo | Versión | CER (dominio eléctrico) | Precisión (regresión) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hataphu/PaddleOCR-VL-1.6-vi-v7-gguf | v7 | 0,0011 | 99,96% | Apache 2.0 | Hugging Face (GGUF bf16) |
| hataphu/PaddleOCR-VL-1.6-vi-gguf | v5 | no disponible | no disponible | Apache 2.0 | Hugging Face (GGUF bf16) |
| PaddlePaddle/PaddleOCR-VL-1.6 | base sin ajuste en vietnamita | no disponible | no disponible | no disponible en la información proporcionada | Hugging Face |

## Limitaciones y advertencias

- El vocabulario del dominio eléctrico se limita a 2.065 líneas reales extraídas de un grupo concreto de documentos (transformadores y ensayos o verificación de equipos eléctricos); otros términos o tipos de documento del sector podrían seguir fallando.
- Los resultados de 99,89% y 99,0% se midieron sobre datos sintéticos (renderizados con degradaciones simuladas), no sobre fotografías o escaneos reales al 100% de documentos eléctricos.
- En niveles de degradación muy severos (rotación fuerte y compresión JPEG doble, fuera del rango del conjunto de entrenamiento) el modelo puede seguir cometiendo errores; no todos los grados de desenfoque o ruido están cubiertos.
- No se ha documentado el rendimiento en idiomas distintos del vietnamita; los idiomas listados son únicamente `vi`.
- La longitud de contexto no está disponible, lo que dificulta estimar el límite de longitud de documentos procesables en una sola pasada.
- Es obligatorio usar la bandera `--jinja` en llama.cpp, ya que la plantilla de chat personalizada del modelo no funciona con el emparejador de plantillas integrado.
- Es necesario descargar los dos ficheros GGUF (`paddleocr-vl-1.6-vi-v7.bf16.gguf` y `mmproj-paddleocr-vl-1.6-vi-v7.bf16.gguf`); sin el fichero `mmproj` el modelo no puede procesar imágenes.
- El repo indica que v7 sustituye a v5; conviene no mezclar ficheros de ambas versiones.
- No se documentan sesgos específicos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hataphu/PaddleOCR-VL-1.6-vi-v7-gguf
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.6
- Repositorio de la versión anterior (v5): https://huggingface.co/hataphu/PaddleOCR-VL-1.6-vi-gguf
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- DOI: doi:10.57967/hf/11736
