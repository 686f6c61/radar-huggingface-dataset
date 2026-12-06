# localdeel/ko-hand-ocr-vl

## Resumen

ko-hand-ocr-vl es un modelo de visión-lenguaje especializado en reconocimiento óptico de caracteres (OCR) de escritura manual en hangul (coreano), desarrollado por el usuario localdeel. Se trata de un ajuste fino (finetune) del modelo base Qwen3.5-0.8B, sobre el que se ha aplicado entrenamiento específico con pares imagen-texto de caligrafía coreana. El modelo resuelve el problema de transcribir texto manuscrito coreano directamente a partir de una fotografía completa, sin necesidad de segmentar previamente las líneas, una tarea en la que los OCR convencionales rinden de forma deficiente.

La arquitectura subyacente es la de Qwen3.5-0.8B, un transformer multimodal de tipo image-text-to-text, y el ajuste no modifica la estructura del modelo base, por lo que es compatible con los mismos entornos de despliegue (transformers, llama.cpp, Ollama, LM Studio, vLLM). El modelo declara 680.038.976 parámetros en sus pesos safetensors, aunque la model card menciona que tras el recorte de vocabulario el recuento bajó de 853M a 660M. El contexto de imagen se limita a 4.096 tokens.

Su relevancia actual radica en que ofrece un rendimiento muy superior al modelo base sin ajustar y competitivo frente a OCR especializados mucho más pequeños, manteniendo una licencia permisiva Apache 2.0 y un tamaño que cabe en GPUs de consumo. Es un ejemplo de especialización eficiente de un modelo pequeño para una tarea vertical concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (Qwen3.5-0.8B) |
| Parametros totales | 680.038.976 (safetensors); 660M tras recorte de vocabulario |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Contexto de imagen limitado a 4.096 tokens; longitud de contexto textual no disponible |
| Tipos de cuantizacion | safetensors (bf16), GGUF (Q8_0, Q4_K_M, F16) |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, un transformer multimodal que procesa imágenes y texto. El ajuste fino se realizó sobre caligrafía coreana sin alterar la arquitectura del modelo base, lo que garantiza compatibilidad directa con los runners estándar. El vocabulario original de Qwen3.5 (248.077 tokens) se recortó a 59.453 tokens, conservando hangul, jamo, dígitos, símbolos y fragmentos cortos de inglés, lo que redujo el tamaño de 853M a 660M parámetros sin reentrenamiento adicional y manteniendo respuestas idénticas en las pruebas realizadas.

El entrenamiento se apoya en un conjunto de datos sintético generado con 450 fuentes de caligrafía, a las que se aplicaron perturbaciones de textura de papel, inclinación y marcas de borrado. Las pruebas de evaluación excluyeron las fuentes de entrenamiento y las visualmente similares (similitud ≥ 0,7). No se detalla en la información disponible el número de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO. La model card menciona que el modelo aprende con imágenes de entre 64 y 4.096 tokens, valor embebido en el archivo mmproj para que llama.cpp y LM Studio lo respeten.

## Capacidades

- Reconocimiento de escritura manual coreana (hangul) a partir de imágenes, tanto de líneas recortadas como de fotografías completas de formularios.
- Transcripción de texto impreso y manuscrito combinado en coreano e inglés.
- Procesamiento de imágenes completas sin segmentación previa, con reducción automática a un máximo de 4.096 tokens de imagen.
- Manejo de contenido heterogéneo: nombres, direcciones, fechas, números, abreviaturas en inglés y símbolos.
- Salida de texto plano con el contenido leído de la imagen.
- Compatibilidad con tool calling y function calling heredada del modelo base Qwen3.5 (no verificada específicamente para esta tarea).
- Capacidades multilingües limitadas a coreano e inglés.
- No se documentan modos de razonamiento extendido (thinking mode), visión general, audio ni otras capacidades especiales más allá del OCR.

## Casos de uso

- Digitalización de formularios manuscritos: el modelo puede procesar una fotografía completa de un documento coreano (solicitudes, partes, registros) y extraer el texto sin necesidad de recortar líneas, gracias a su capacidad de leer la imagen entera en una sola pasada.
- Automatización de archivo administrativo: digitalización masiva de documentos históricos o expedientes manuscritos en hangul, con salida de texto que puede indexarse en sistemas de búsqueda.
- Procesamiento de correspondencia y notas personales: transcripción de cartas o notas escritas a mano para su inclusión en bases de datos o sistemas de gestión documental.
- Extracción de datos en entornos de atención al cliente: lectura de formularios rellenados a mano por usuarios coreanos para alimentar sistemas CRM o de tramitación.
- Verificación de identidad y firma: aunque la model card indica que la firma no es el objetivo principal, el modelo puede transcribir los campos manuscritos de documentos de identificación o contratos para su validación posterior.
- Integración en pipelines de OCR híbridos: combinación con el modelo ko-hand-ocr (41M) para líneas recortadas y con este modelo para imágenes completas, optimizando velocidad y precisión según el caso.
- Investigación en reconocimiento de escritura: base para experimentos de ajuste fino en otras escrituras o para evaluar técnicas de cuantización en modelos multimodales pequeños.

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan diez modelos sobre el mismo conjunto de pruebas, medidos en una RTX 5060 Laptop 8GB. La similitud de jamo (mayor es mejor) y el CER (menor es mejor) son las métricas principales.

| Modelo | Tamaño | Fuente de prueba 6 estilos (jamo / CER) | Estilos no vistos 24 (jamo) | 11 fotos, líneas (jamo / CER) | Líneas/s GPU |
|---|---:|---:|---:|---:|---:|
| ko-hand-ocr-vl (este, 660M) | 1,27 GB | 97,0 / 5,8 | 97,4 | 93,4 / 15,8 | 10,8 |
| Qwen3.5-0.8B (base sin ajustar) | 1,63 GB | 53,0 / 161,8 | 51,4 | 54,2 / 115,3 | 9,6 |
| ko-hand-ocr (41M, solo líneas) | 78 MB | 96,8 / 7,2 | 97,3 | 94,2 / 13,4 | 42,0 |
| ko-hand-ocr ensemble (3 modelos) | 225 MB | 97,1 / 6,7 | 97,7 | 96,5 / 8,6 | 8,3 |
| Qwen3-VL-2B-Instruct | 3,96 GB | 66,6 / 79,1 | 68,0 | 69,9 / 38,3 | 7,3 |
| PaddleOCR-VL-1.6 | 1,79 GB | 63,6 / 62,9 | 66,5 | 61,7 / 44,0 | 1,2 |
| ko-trocr | 408 MB | 78,2 / 42,3 | 80,4 | 78,5 / 39,2 | 6,1 |
| PaddleOCR PP-OCRv5 (korean) | 13 MB | 72,7 / 40,5 | 75,3 | 71,8 / 39,7 | 397,4 |
| EasyOCR (korean) | 15 MB | 56,6 / 64,3 | 64,6 | 66,9 / 55,0 | 81,3 |
| Tesseract 5 (kor+eng) | 6 MB | 17,7 / 97,3 | 19,7 | 13,2 / 98,6 | — |

Resultados sobre fotografía completa (imagen sin recortar):

| Modelo | Similitud jamo por página | CER por página | Peor foto (página) | Similitud jamo por línea emparejada |
|---|---:|---:|---:|---:|
| ko-hand-ocr-vl (este) | 94,3 | 15,3 | 78,3 | 95,6 |
| Qwen3.5-0.8B (base) | 72,7 | 42,1 | 55,3 | 62,1 |
| Qwen3-VL-2B-Instruct | 76,9 | 41,1 | 47,6 | 72,5 |
| PaddleOCR-VL-1.6 | 79,9 | 37,3 | 54,5 | 57,3 |

Resultados según el entorno de ejecución (100 líneas por estilo):

| Entorno | Fuente de prueba 6 estilos | 11 fotos, líneas | 11 fotos, completas |
|---|---:|---:|---:|
| transformers (bf16, safetensors) | 96,9 | 93,3 | 94,3 |
| llama.cpp llama-server (Q8_0) | 96,7 | 92,0 | 91,8 |
| LM Studio (Q8_0) | 96,4 | 92,5 | 91,8 |
| Ollama (Q8_0) | 96,2 | 90,9 | 91,8 |

## Requisitos de hardware

- VRAM estimada: en bf16 con safetensors, aproximadamente 1,3-1,6 GB de pesos; con cuantización Q8_0, unos 570 MB; con Q4_K_M, unos 345 MB. El espacio total en disco del repositorio es de 6,6 GB.
- GPU recomendadas: el modelo cabe en GPUs de consumo como RTX 5060 Laptop 8GB (usada en los benchmarks), RTX 3060, RTX 4060, RTX 4090. Para mayor throughput, A100 o H100 no son necesarias pero acelerarían el procesamiento por lotes.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2 GB de VRAM para cuantizaciones bajas, y con 4 GB o más para bf16.
- Opciones de despliegue: transformers, llama.cpp (llama-server), LM Studio, Ollama, vLLM. La model card indica compatibilidad directa sin código adicional.
- Latencia y throughput: 10,8 líneas/s en GPU con el modelo de 660M (RTX 5060 Laptop). En comparación, el modelo ko-hand-ocr de 41M alcanza 42,0 líneas/s. La versión recortada de vocabulario mejora la velocidad de generación entre un 26% y un 36% en llama.cpp según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de imagen | Rendimiento (jamo prueba) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| ko-hand-ocr-vl | 660M | 4.096 tokens | 97,0 / 5,8 CER | Apache 2.0 | Hugging Face, GGUF |
| ko-hand-ocr (41M) | 41M | No aplica (solo líneas) | 96,8 / 7,2 CER | No disponible | Hugging Face, GitHub |
| Qwen3-VL-2B-Instruct | 2B | No disponible | 66,6 / 79,1 CER | No disponible | Hugging Face |
| PaddleOCR-VL-1.6 | 1,6B | No disponible | 63,6 / 62,9 CER | No disponible | Hugging Face, PaddlePaddle |
| ko-trocr | 408M | No disponible | 78,2 / 42,3 CER | No disponible | Hugging Face |

El modelo se posiciona como la opción de mayor precisión entre los modelos evaluados para OCR de escritura manual coreana en imagen completa, con un tamaño intermedio y una licencia permisiva. Frente a ko-hand-ocr (41M), pierde en velocidad y tamaño pero gana en la capacidad de procesar fotografías completas sin recorte.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en coreano (hangul) e inglés; no se ha evaluado su rendimiento en otros idiomas y probablemente sea deficiente.
- La lectura de imágenes completas está limitada a 4.096 tokens de imagen, lo que puede degradar la precisión en documentos muy densos o de alta resolución.
- El rendimiento en llama.cpp y Ollama es ligeramente inferior al de transformers (91,8 frente a 94,3 en similitud jamo por página) debido a diferencias en el preprocesamiento de imágenes; Ollama 0.34.4 no lee los valores de tamaño mínimo/máximo del archivo mmproj.
- La duodécima fotografía de prueba (formulario impreso de baja resolución con firma) queda fuera de la evaluación principal; el modelo obtiene un 61,3% en ella, lo que indica dificultades con texto impreso de baja calidad.
- Riesgo de alucinación inherente a los modelos de lenguaje: puede generar texto plausible pero incorrecto en imágenes ambiguas o de baja calidad.
- El recorte de vocabulario puede afectar a palabras largas en inglés: en 200 líneas compuestas solo por palabras inglesas largas, 173 fueron idénticas y la similitud de jamo bajó de 98,34 a 98,01.
- Sesgos: no se documentan sesgos específicos, pero al entrenarse con caligrafías sintéticas y un conjunto limitado de fotografías reales, puede tener dificultades con estilos de escritura muy alejados de los vistos en entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B puede tener sus propias condiciones que conviene verificar.
- La información sobre el conjunto de datos de entrenamiento es parcial: no se especifica el número de tokens ni la composición exacta del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/localdeel/ko-hand-ocr-vl
- Versión GGUF: https://huggingface.co/localdeel/ko-hand-ocr-vl-GGUF
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo ko-hand-ocr (41M): https://huggingface.co/localdeel/ko-hand-ocr
- Repositorio GitHub de ko-hand-ocr: https://github.com/jysvai/ko-hand-ocr
- Versión con vocabulario completo (tag full-vocab): https://huggingface.co/localdeel/ko-hand-ocr-vl/tree/full-vocab
