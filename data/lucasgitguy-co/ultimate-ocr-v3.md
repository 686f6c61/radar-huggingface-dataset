# Lucasgitguy-co/Ultimate-OCR-v3

## Resumen

Ultimate-OCR-v3 es un modelo de vision-lenguaje especializado en OCR de formularios, desarrollado por Lucasgitguy-co como ajuste fino de Ultimate-OCR-v2 sobre la arquitectura Qwen 3.5. Resuelve la transcripcion de campos recortados de formularios escaneados en ingles, un caso de uso donde los OCR genericos suelen fallar por line breaks, puntuacion y confusiones entre caracteres similares. El modelo tiene 852.985.920 parametros (aproximadamente 853 millones) y un repositorio de 1,7 GB en formato safetensors.

Su relevancia actual radica en que combina un backbone multimodal moderno con un entrenamiento cuidadoso sobre 3.541 campos etiquetados de FUNSD, usando PaddleOCR-VL-1.8 como profesor de etiquetado solo cuando su transcripcion coincidia con la anotacion humana. Con una licencia Apache 2.0 y variantes publicadas en GGUF, MLX y OpenVINO, es un modelo pequeno y desplegable en hardware modesto para pipelines de digitalizacion documental. El autor ya ha publicado una version posterior, Ultimate-OCR-4, que mejora el rendimiento en escritura manual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen 3.5 (image-text-to-text) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (incluye cuantizaciones dinamicas calibradas), MLX, OpenVINO |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (original), GGUF, MLX, OpenVINO |

## Arquitectura y entrenamiento

El modelo parte de Ultimate-OCR-v2, que a su vez se basa en la arquitectura Qwen 3.5 para tareas de image-text-to-text. Sobre esa base se aplico un ajuste fino con LoRA de rango 8 en las capas de lenguaje, posteriormente fusionado en los pesos finales. El entrenamiento se realizo sobre 3.541 campos recortados de formularios escaneados en ingles, procedentes de FUNSD (24 campos por pagina de entrenamiento, frente a los 894 campos usados en v2), y se ejecuto en una unica GPU Modal A10G.

La innovacion principal del proceso de entrenamiento es el uso de PaddleOCR-VL-1.8 como profesor de etiquetado con el prompt `OCR:`. Cuando la transcripcion de Paddle coincidia con la anotacion humana de FUNSD tras eliminar espacios en blanco, el modelo aprendia la transcripcion de Paddle, incluidos los saltos de linea; cuando discrepaban, aprendia la anotacion humana y veia ese campo dos veces. Paddle nunca modifico un caracter objetivo, ya que su texto solo se usaba en caso de coincidencia. La mayor parte de la mejora respecto a v2 proviene de entrenar con aproximadamente cuatro veces mas campos etiquetados por humanos.

## Capacidades

- Transcripcion OCR de campos recortados de formularios escaneados en ingles.
- Generacion de texto condicionada a imagen (pipeline image-text-to-text) con decodificacion greedy.
- Modo conversacional segun los tags del modelo.
- Salida de bounding boxes estilo Mirage mediante el script `mirage_ocr.py` con la opcion `--json` (requiere rapidfuzz, huggingface_hub y cactus-compute 4.2.0).
- Soporte de inferencia via Transformers 5.25.0 con torch 2.14.0 y torchvision 0.29.0.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision general, audio ni modo thinking.

## Casos de uso

- Digitalizacion de formularios administrativos en ingles: el modelo transcribe campos recortados con un CER del 3,22 % y un exact match del 78,8 % en FUNSD, adecuado para pipelines de extraccion de datos estructurados donde se procesan campos individuales en lugar de paginas completas.
- Automatizacion de entrada de datos en back office: integrado en un pipeline que detecta y recorta campos de un formulario escaneado y llama al modelo campo a campo, reduciendo la revision manual en formularios con campos tipograficos.
- Extraccion de datos de formularios medicos o legales en ingles: al ser un modelo de 853 millones de parametros con licencia Apache 2.0, puede desplegarse en infraestructura propia para documentos sensibles sin depender de APIs externas.
- Procesamiento por lotes en CPU o GPU de gama media: las variantes GGUF y OpenVINO permiten ejecutar la transcripcion en servidores sin GPU dedicada, util para volumenes moderados de digitalizacion.
- Integracion en aplicaciones de escritorio o moviles con MLX: la variante MLX facilita el despliegue en Apple Silicon para herramientas locales de escaneo de documentos.
- Evaluacion comparativa de motores OCR: el repositorio incluye `predictions.json` con las salidas de cuatro modelos sobre 797 campos de test, util como referencia para seleccionar motor OCR en proyectos nuevos.
- Base para ajuste fino adicional: el autor documenta scripts de entrenamiento y calibracion, por lo que equipos con formularios de dominio especifico pueden reentrenar el modelo con sus propios datos.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente). Todos los modelos se evaluaron en el mismo entorno (Transformers 5.25.0, decodificacion greedy). El CER distingue mayusculas y minusculas; el exact match se mide tras normalizar espacios en blanco.

| Modelo | CER, 200 campos | Exact match, 200 | CER, 797 campos | Exact match, 797 |
|---|---:|---:|---:|---:|
| Xiaomi-OCR-0-Mirage | 5,77 % | 64,5 % | 5,03 % | 69,4 % |
| Ultimate-OCR-v2 | 3,79 % | 74,5 % | 3,23 % | 78,7 % |
| PaddleOCR-VL-1.8 | 4,19 % | 73,0 % | 3,46 % | 77,5 % |
| Ultimate-OCR-v3 | 3,71 % | 74,0 % | 3,22 % | 78,8 % |

El autor senala que v3 supero el criterio de publicacion (CER inferior a v2 en los 200 campos) pero solo por 2 errores de caracter de 2.721, por lo que en la practica esta empatado con v2 con errores distintos: en letras y digitos, entre los 797 campos donde ambos difieren, v3 es mejor en 28 y peor en 11; en puntuacion, mejor en 14 y peor en 43, principalmente por omitir puntuacion final (dos puntos, coma o punto) que v2 conservaba. Estas metricas miden solo transcripcion de campos individuales; no se probaron orden de lectura de pagina completa, tablas, formulas ni otros idiomas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 853 millones de parametros en fp16 el peso ronda 1,7 GB, y las cuantizaciones GGUF reducen el consumo por debajo de 1 GB.
- GPU recomendadas: el autor entreno en una Modal A10G; cualquier GPU con al menos 2-3 GB de VRAM libre deberia bastar para inferencia en fp16.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060 o superiores; tambien en Apple Silicon mediante MLX.
- Opciones de despliegue: Transformers 5.25.0 con torch 2.14.0, GGUF (con cuantizaciones dinamicas calibradas), MLX, OpenVINO y el script `mirage_ocr.py` del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER FUNSD (797 campos) | Exact match (797) | Licencia |
|---|---|---|---|---|---|
| Ultimate-OCR-v3 | 852.985.920 | no disponible | 3,22 % | 78,8 % | Apache 2.0 |
| Ultimate-OCR-v2 | no disponible | no disponible | 3,23 % | 78,7 % | no disponible |
| PaddleOCR-VL-1.8 | no disponible | no disponible | 3,46 % | 77,5 % | no disponible |
| Xiaomi-OCR-0-Mirage | no disponible | no disponible | 5,03 % | 69,4 % | no disponible |

Ultimate-OCR-v3 y v2 estan practicamente empatados en rendimiento; la diferencia real es que v3 dispone de variantes GGUF, MLX y OpenVINO publicadas. Frente a PaddleOCR-VL-1.8 y Xiaomi-OCR-0-Mirage, v3 obtiene el mejor CER y exact match en el conjunto de 797 campos, segun los datos del propio autor.

## Limitaciones y advertencias

- Solo soporta ingles; no se han probado otros idiomas.
- Las metricas cubren unicamente transcripcion de campos recortados; no se evaluaron orden de lectura de pagina completa, tablas, formulas ni documentos complejos.
- Tendencia a omitir puntuacion final (dos puntos, coma, punto) que v2 conservaba, probablemente por el sesgo introducido en el entrenamiento con etiquetas sin puntuacion.
- Riesgo de confusion entre caracteres similares en letras y digitos (por ejemplo "12/" en lugar de "127" o "YOU" en lugar de "YOG").
- El modelo ya tiene una version posterior (Ultimate-OCR-4) que mejora el CER en escritura manual (IAM de 3,89 % a 2,63 %, GNHK de 7,69 % a 6,07 %, FUNSD de 3,71 % a 3,49 %); para proyectos nuevos conviene evaluar esa version.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente.
- El script de inferencia `mirage_ocr.py`, LICENSE y NOTICE provienen de Xiaomi-OCR-0-Mirage; revisar las condiciones de NOTICE antes de redistribuir.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las obligaciones de atribucion derivadas de los modelos base (Qwen 3.5, PaddleOCR-VL-1.8 y FUNSD).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v3
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v3-GGUF
- Variante MLX: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v3-MLX
- Variante OpenVINO: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v3-OpenVINO
- Modelo base (v2): https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v2
- Version posterior: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4
- Version posterior con autocorreccion: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect
- Profesor de etiquetado: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Codigo, scripts de entrenamiento y evaluacion: https://github.com/Gitguy268/ultimate-ocr-v3
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
- Dataset FUNSD: https://guillaumejaume.github.io/FUNSD/
