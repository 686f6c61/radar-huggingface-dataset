# Lucasgitguy-co/Ultimate-OCR-v3

## Resumen

Ultimate-OCR-v3 es un modelo especializado en reconocimiento óptico de caracteres (OCR) sobre campos de formularios escaneados en inglés. Lo desarrolla Lucasgitguy-co como una evolución de su propio Ultimate-OCR-v2, sobre el que aplica un ajuste fino adicional con 3.541 campos recortados del dataset FUNSD, usando PaddleOCR-VL-1.8 como profesor de etiquetado. El objetivo es transcribir con precisión campos individuales de formularios (nombres, direcciones, importes, casillas) con una tasa de error de caracteres muy baja.

El modelo se construye sobre la arquitectura qwen3_5 (etiqueta declarada en el repositorio), con 852.985.920 parámetros totales y un tamaño de repositorio de 1,7 GB en formato safetensors. Se distribuye con licencia Apache 2.0 y pipeline image-text-to-text, lo que permite alimentarlo con una imagen recortada de un campo y obtener su transcripción textual.

La relevancia de esta versión radica en su metodología de destilación parcial: solo se acepta la transcripción del profesor cuando coincide con la anotación humana, y cuando discrepan se entrena con la etiqueta humana vista dos veces. El resultado es un modelo que iguala a v2 en métricas globales (CER del 3,22 % frente al 3,23 % en el conjunto de 797 campos) pero con un patrón de errores distinto, lo que lo convierte en una alternativa práctica para pipelines de digitalización de formularios con requisitos estrictos de fidelidad de caracteres.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer multimodal image-text-to-text) |
| Parámetros totales | 852.985.920 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en la model card; existen repositorios GGUF, MLX y OpenVINO |
| Idiomas soportados | no disponible (entrenado con formularios escaneados en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (original); GGUF, MLX y OpenVINO en repositorios derivados |

## Arquitectura y entrenamiento

El modelo parte de Ultimate-OCR-v2, que a su vez se apoya en la familia qwen3_5, una arquitectura transformer multimodal orientada a tareas image-text-to-text. Sobre esa base se aplicó un ajuste fino con LoRA de rango 8 en las capas de lenguaje, posteriormente fusionado en los pesos finales. El entrenamiento se ejecutó en una única GPU Modal A10G, lo que da una idea del reducido coste computacional del ajuste.

El conjunto de entrenamiento se compone de 3.541 campos recortados de páginas de entrenamiento de FUNSD (24 campos por página, frente a los 894 de v2). El etiquetado combina anotación humana y transcripción automática de PaddleOCR-VL-1.8 mediante su prompt de OCR: cuando el texto del profesor coincide con la anotación humana tras normalizar espacios, el modelo aprende la transcripción de Paddle, incluidos los saltos de línea; cuando discrepan, aprende la anotación humana y ve ese campo dos veces. La innovación principal no es arquitectónica sino de destilación selectiva: el profesor nunca modifica un carácter objetivo, ya que su salida solo se usa cuando coincide con la etiqueta humana.

## Capacidades

- Transcripción de texto en imágenes: reconocimiento de caracteres sobre recortes de campos de formularios escaneados.
- Salida conversacional image-text-to-text: acepta una imagen y devuelve la transcripción como texto.
- Detección de cajas delimitadoras (bounding boxes) en modo Mirage, disponible mediante el script `mirage_ocr.py` con la opción `--json`.
- Procesamiento de campos individuales con preservación de saltos de línea en las transcripciones aprendidas del profesor.
- Soporte de inferencia con Transformers 5.25.0 y decodificación greedy.
- Compatibilidad con backends alternativos mediante repositorios derivados: GGUF (llama.cpp), MLX (Apple Silicon) y OpenVINO (Intel).
- Capacidades multilingües: no disponible; el entrenamiento se limita a formularios en inglés.
- Tool calling, agentes y razonamiento multi-paso: no disponible; el modelo está especializado en OCR de un solo campo.

## Casos de uso

- Digitalización de formularios administrativos: el modelo transcribe campos individuales recortados de formularios escaneados en inglés con un CER del 3,22 %, adecuado para digitalizar solicitudes, altas y registros con revisión humana posterior.
- Extracción de datos estructurados en pipelines ETL: integrado tras un detector de campos (por ejemplo, un modelo de layout), cada recorte se envía a Ultimate-OCR-v3 para obtener el texto y alimentar una base de datos o un sistema de gestión documental.
- Procesamiento de formularios bancarios y financieros: la baja tasa de error en letras y dígitos (mejor que v2 en 28 de los 39 campos donde discrepan) lo hace apto para transcribir números de cuenta, importes y referencias, siempre con validación cruzada.
- Automatización de archivos históricos escaneados: al preservar saltos de línea aprendidos del profesor, resulta útil para transcribir direcciones y bloques de texto multilínea de documentos digitalizados.
- Preprocesado para sistemas RAG documentales: la transcripción fiable de campos permite indexar metadatos de formularios (nombres, fechas, códigos) que luego se consultan semánticamente.
- Despliegue en entornos con hardware limitado: con 853 millones de parámetros y variantes GGUF, MLX y OpenVINO, puede ejecutarse en portátiles y equipos de borde para OCR local sin enviar documentos a la nube.
- Anotación asistida de datasets OCR: el modelo puede preetiquetar recortes de formularios y reducir el esfuerzo de anotación humana, dado su bajo CER en texto impreso.

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan cuatro modelos en el mismo entorno (Transformers 5.25.0, decodificación greedy) sobre dos conjuntos de prueba de FUNSD. El CER distingue mayúsculas y minúsculas; el exact match se mide tras normalizar espacios.

| Modelo | CER, 200 campos | Exact match, 200 | CER, 797 campos | Exact match, 797 |
|---|---:|---:|---:|---:|
| Xiaomi-OCR-0-Mirage | 5,77 % | 64,5 % | 5,03 % | 69,4 % |
| Ultimate-OCR-v2 | 3,79 % | 74,5 % | 3,23 % | 78,7 % |
| PaddleOCR-VL-1.8 | 4,19 % | 73,0 % | 3,46 % | 77,5 % |
| Ultimate-OCR-v3 | 3,71 % | 74,0 % | 3,22 % | 78,8 % |

El autor advierte que la mejora frente a v2 en el conjunto de 200 campos es de solo 2 errores de carácter sobre 2.721, por lo que en la práctica ambos modelos están empatados. En el desglose por tipo de error: en letras y dígitos, entre los 797 campos donde ambos difieren, v3 es mejor en 28 y peor en 11; en puntuación, es mejor en 14 y peor en 43, principalmente por omitir dos puntos, comas o puntos finales que v2 conservaba. No se evaluaron orden de lectura de página completa, tablas, fórmulas ni otros idiomas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 852.985.920 parámetros, en FP16 rondaría los 1,7 GB de pesos, y en cuantizaciones de 8 o 4 bits bajaría aproximadamente a 0,9 GB y 0,5 GB respectivamente (estimación a partir del tamaño del repositorio, no publicada por el autor).
- GPU recomendadas: el autor entrenó en una NVIDIA A10G (24 GB); para inferencia basta con GPUs de gama media o consumer.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM en cuantización, y en FP16 en GPUs de 8 GB o superiores.
- Opciones de despliegue: Transformers 5.25.0 con el script `mirage_ocr.py`; variantes GGUF para llama.cpp, MLX para Apple Silicon y OpenVINO para CPU/Intel.
- Latencia y throughput estimados: no disponibles.
- Dependencias del script oficial: torch 2.14.0, torchvision 0.29.0, transformers 5.25.0 y pillow; para el modo Mirage con cajas, además rapidfuzz, huggingface_hub y cactus-compute 4.2.0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER (797 campos) | Exact match (797) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ultimate-OCR-v3 | 852.985.920 | no disponible | 3,22 % | 78,8 % | Apache 2.0 | HF, GGUF, MLX, OpenVINO |
| Ultimate-OCR-v2 | no disponible | no disponible | 3,23 % | 78,7 % | no disponible | HF |
| PaddleOCR-VL-1.8 | no disponible | no disponible | 3,46 % | 77,5 % | no disponible | HF |
| Xiaomi-OCR-0-Mirage | no disponible | no disponible | 5,03 % | 69,4 % | no disponible | HF |

Los cuatro modelos se evaluaron en el mismo entorno y sobre los mismos 797 campos de FUNSD. Ultimate-OCR-v3 lidera ligeramente en CER y exact match, aunque la diferencia con v2 es marginal. PaddleOCR-VL-1.8 queda algo por detrás pese a actuar como profesor de etiquetado, y Xiaomi-OCR-0-Mirage es el más alejado en ambas métricas.

## Limitaciones y advertencias

- El modelo solo se ha evaluado en transcripción de campos individuales; no se probaron orden de lectura de página completa, tablas, fórmulas ni otros idiomas.
- El entrenamiento se limita a formularios escaneados en inglés, por lo que el rendimiento en otros idiomas o alfabetos es desconocido.
- Regresión en puntuación: v3 omite con más frecuencia dos puntos, comas y puntos finales que v2 (peor en 43 de los 57 campos donde difieren por puntuación), lo que puede afectar a transcripciones que requieran fidelidad tipográfica.
- La mejora frente a v2 es estadísticamente marginal (2 errores de carácter sobre 2.721 en el conjunto de 200 campos); no debe asumirse una superioridad clara.
- Riesgo de alucinación inherente a los modelos generativos: aunque el ajuste se centra en transcripción fiel, no se han publicado evaluaciones específicas de alucinación en campos fuera de distribución.
- Sesgos conocidos: no disponibles; el dataset FUNSD está compuesto por formularios administrativos escaneados, lo que puede introducir sesgo hacia ese dominio y formato concreto.
- Licencia Apache 2.0 permite uso comercial, pero el script `mirage_ocr.py`, la LICENSE y el NOTICE provienen de Xiaomi-OCR-0-Mirage, y el NOTICE adicional lista v2, PaddleOCR-VL-1.8 y FUNSD; conviene revisar las obligaciones de atribución.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación independiente de la comunidad.
- Dependencias muy específicas (torch 2.14.0, transformers 5.25.0, cactus-compute 4.2.0) que pueden complicar la integración en entornos existentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v3
- Repositorio GGUF: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v3-GGUF
- Repositorio MLX: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v3-MLX
- Repositorio OpenVINO: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v3-OpenVINO
- Código, scripts de entrenamiento y evaluación: https://github.com/Gitguy268/ultimate-ocr-v3
- Modelo base Ultimate-OCR-v2: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v2
- Profesor de etiquetado PaddleOCR-VL-1.8: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Dataset FUNSD (Jaume, Ekenel y Thiran, 2019): https://guillaumejaume.github.io/FUNSD/
