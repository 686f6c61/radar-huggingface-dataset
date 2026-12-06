# Lucasgitguy-co/Ultimate-OCR-v2

## Resumen

Ultimate-OCR-v2 es un modelo de reconocimiento óptico de caracteres (OCR) especializado en la transcripción de campos de formularios escaneados en inglés. Se trata de un ajuste fino (fine-tune) del modelo Lucasgitguy-co/Xiaomi-OCR-0-Mirage, desarrollado por el usuario Lucasgitguy-co, que parte a su vez de la familia arquitectónica Qwen 3.5 (etiqueta qwen3_5 en el repositorio). El modelo resuelve el problema concreto de leer texto manuscrito e impreso en recortes de campos de documentos estructurados, una tarea donde los OCR genéricos suelen fallar por la variabilidad de la escritura y la presencia de líneas, casillas y ruido de escaneo.

El modelo tiene 852.985.920 parámetros (unos 853 millones) y un tamaño de repositorio de 1,7 GB en formato safetensors. Se distribuye bajo licencia Apache 2.0 y se ofrece también en variantes GGUF y MLX, lo que facilita su despliegue en CPU, GPU de consumo y hardware Apple Silicon. La relevancia actual del modelo radica en su enfoque de destilación selectiva: usa MiniCPM-OCR-1.0 como profesor para transcribir recortes de entrenamiento y combina esa señal con la anotación humana cuando coinciden, lo que permite mejorar la precisión en una tarea muy específica con un coste computacional reducido.

El entrenamiento se realizó sobre el conjunto de datos FUNSD (Form Understanding in Noisy Scanned Documents), un benchmark clásico de comprensión de formularios escaneados. El modelo está pensado para transcripción de campos, no para lectura de página completa, detección de cajas, tablas, fórmulas ni OCR multilingüe, que según el autor requieren benchmarks separados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (familia Qwen 3.5, etiqueta qwen3_5) |
| Parámetros totales | 852.985.920 (~853 M) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en la información proporcionada; existe variante GGUF publicada |
| Idiomas soportados | no disponible (el entrenamiento se realiza sobre formularios en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (original), GGUF, MLX |

## Arquitectura y entrenamiento

El modelo es un fine-tune del reconocedor Xiaomi-OCR-0-Mirage, que a su vez pertenece a la familia Qwen 3.5 según las etiquetas del repositorio. La arquitectura es de tipo image-text-to-text, es decir, un transformer multimodal que recibe una imagen (recorte de campo de formulario) y genera texto. El ajuste fino se aplica mediante LoRA de rango 8 sobre las capas de lenguaje del modelo Xiaomi, según detalla la model card. No se especifica el número total de tokens de entrenamiento ni la composición completa del dataset más allá del uso de FUNSD.

La innovación técnica principal es el esquema de destilación con verificación: MiniCPM-OCR-1.0 transcribe cada recorte de entrenamiento y, cuando su transcripción coincide carácter a carácter con la anotación humana tras eliminar espacios en blanco, el modelo alumno aprende esa transcripción (incluidos los saltos de línea). Cuando discrepan, el alumno aprende la referencia humana y revisa ese campo una vez más. El profesor coincidió con la anotación humana en 768 de 894 campos de entrenamiento. El entrenamiento se ejecuta en Modal sobre una única GPU A10G con un tiempo de función de dos horas, y el script de inferencia original (mirage_ocr.py) aporta el prompt, la preparación de imagen y las cajas delimitadoras opcionales.

## Capacidades

- Reconocimiento óptico de caracteres sobre recortes de campos de formularios escaneados en inglés.
- Transcripción de texto manuscrito e impreso, incluyendo saltos de línea cuando el profesor los reproduce.
- Inferencia con cajas delimitadoras opcionales (modo `--json` con rapidfuzz, huggingface_hub y cactus-compute 4.2.0).
- Modo de parseo de página completa (`--task doc`), aunque el autor advierte que requiere benchmarks separados.
- Salida de texto plano mediante decodificación greedy.
- Integración con Transformers 5.22.1, Torch 2.14.0, torchvision 0.29.0 y Pillow.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo thinking.

## Casos de uso

- Digitalización de formularios administrativos escaneados: el modelo transcribe cada campo recortado (nombre, dirección, fecha, importe) y permite volcar los datos a una base de datos estructurada. Es adecuado porque está entrenado específicamente sobre recortes de campos de FUNSD, un dataset de formularios ruidosos.
- Procesamiento de reclamaciones y seguros: extracción de texto manuscrito de campos de pólizas y partes de siniestro, donde el OCR genérico falla por la caligrafía. El ajuste con destilación verificada mejora la tasa de coincidencia exacta frente al modelo base.
- Automatización de entrada de datos en back-office: integración del script `mirage_ocr.py` en pipelines por lotes que reciben imágenes de campos y devuelven transcripciones normalizadas, con métricas de error a nivel de carácter.
- Validación de digitalizaciones existentes: uso del modelo como segundo lector para comparar con transcripciones humanas y detectar discrepancias, gracias a su bajo coste (853 M de parámetros) y a la disponibilidad de variantes GGUF y MLX.
- Despliegue en hardware de consumo: al caber en formato GGUF o MLX, puede ejecutarse en portátiles o estaciones sin GPU dedicada para tareas de OCR puntuales o prototipado.
- Investigación en destilación de OCR: el repositorio incluye scripts de entrenamiento y evaluación reproducibles en Modal, útil para estudiar esquemas de destilación con verificación sobre datasets de formularios.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 200 campos reservados de 50 páginas de test de FUNSD:

| Modelo | Tasa de error de carácter (CER) | Coincidencia exacta |
|---|---:|---:|
| Xiaomi-OCR-0-Mirage (base) | 5,77 % | 64,5 % |
| Ultimate-OCR-v2 | 3,79 % | 74,5 % |

La coincidencia exacta se calcula tras normalizar espacios en blanco y la CER es sensible a mayúsculas y minúsculas. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 853 M de parámetros, en fp16 ocuparía aproximadamente 1,7 GB de pesos, más el overhead del procesador de imagen y activaciones.
- GPU recomendadas: el entrenamiento se ejecutó en una única NVIDIA A10G; para inferencia es suficiente una GPU con al menos 4-6 GB de VRAM en fp16.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060 o superiores, y en formato GGUF cuantizado en CPU.
- Opciones de despliegue: script propio `mirage_ocr.py` con backend Transformers; variantes GGUF (compatible con llama.cpp y Ollama, aunque no se confirma explícitamente) y MLX para Apple Silicon.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER en FUNSD (campos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ultimate-OCR-v2 | ~853 M | no disponible | 3,79 % | Apache 2.0 | HF (safetensors, GGUF, MLX) |
| Xiaomi-OCR-0-Mirage (base) | no disponible | no disponible | 5,77 % | no disponible | HF |
| MiniCPM-OCR-1.0 (profesor) | no disponible | no disponible | no disponible | no disponible | HF |

No se dispone de datos suficientes para comparar con otros modelos OCR de la misma categoría (por ejemplo, Donut, TrOCR o PaddleOCR) en términos de parámetros, contexto o rendimiento sobre FUNSD en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente sobre formularios escaneados en inglés; no se documenta soporte multilingüe.
- El benchmark mide transcripción de campos, no lectura de página completa, orden de lectura, detección de cajas, tablas ni fórmulas; estas tareas requieren evaluaciones separadas.
- El conjunto de evaluación es pequeño (200 campos de 50 páginas de test de FUNSD), por lo que las métricas tienen un margen de error considerable.
- La coincidencia exacta se calcula tras normalizar espacios en blanco, lo que puede ocultar diferencias de formato relevantes en producción.
- Riesgo de alucinación y de propagación de errores del profesor MiniCPM-OCR-1.0 en los casos en que este coincidió con la anotación humana.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay validación comunitaria independiente.
- Aunque la licencia es Apache 2.0, el script de inferencia, LICENSE y NOTICE provienen del repositorio Xiaomi-OCR-0-Mirage, cuyos términos conviene revisar antes de uso comercial.
- El entrenamiento depende de versiones muy concretas de librerías (Transformers 5.22.1, Torch 2.14.0), lo que puede complicar la reproducibilidad en entornos con versiones distintas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v2
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v2-GGUF
- Variante MLX: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v2-MLX
- Modelo base Xiaomi-OCR-0-Mirage: https://huggingface.co/Lucasgitguy-co/Xiaomi-OCR-0-Mirage
- Profesor MiniCPM-OCR-1.0: https://huggingface.co/openbmb/MiniCPM-OCR-1.0
- Dataset FUNSD: https://guillaumejaume.github.io/FUNSD/
- Código, scripts de entrenamiento y evaluación: https://github.com/Gitguy268/ultimate-ocr-v2
