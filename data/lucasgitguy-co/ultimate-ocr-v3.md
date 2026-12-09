# Lucasgitguy-co/Ultimate-OCR-v3

## Resumen

Ultimate-OCR-v3 es un modelo especializado en reconocimiento optico de caracteres (OCR) sobre campos recortados de formularios escaneados en ingles. Lo desarrolla Lucasgitguy-co como una evolucion de su propio Ultimate-OCR-v2, sobre el que aplica un ajuste fino adicional. Se distribuye como un modelo de imagen-a-texto conversacional con licencia Apache 2.0 y un total de 852.985.920 parametros (unos 853 millones), con un repositorio de 1,7 GB en formato safetensors.

El modelo parte de la familia Qwen 3.5 (tag `qwen3_5`) y resuelve un problema muy concreto: transcribir con alta fidelidad el texto contenido en un unico campo de un formulario escaneado, sin abordar la lectura de pagina completa ni el orden de lectura. Su relevancia actual radica en que mejora ligeramente a su predecesor y a PaddleOCR-VL-1.8 en tasa de error de caracteres (CER) sobre el conjunto de test de FUNSD, un benchmark de referencia para comprension de documentos.

La innovacion principal del entrenamiento no esta en la arquitectura sino en la destilacion de etiquetas: se uso PaddleOCR-VL-1.8 como profesor para transcribir recortes de campos, pero solo se acepto su salida cuando coincidia con la anotacion humana, de modo que el modelo nunca aprendio un caracter incorrecto del profesor. El resultado es un modelo pequeno, desplegable en hardware modesto, pensado para transcripcion de campos y no para OCR de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal imagen-a-texto (familia Qwen 3.5, tag `qwen3_5`) |
| Parametros totales | 852.985.920 (unos 853 M) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (incluye cuantizaciones dinamicas con calibracion), MLX, OpenVINO; niveles concretos no disponibles |
| Idiomas soportados | no disponible (entrenado sobre formularios escaneados en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (original), GGUF, MLX, OpenVINO |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de imagen-a-texto de la familia Qwen 3.5, con unos 853 millones de parametros. El ajuste fino se realizo mediante LoRA de rango 8 aplicado unicamente a las capas de lenguaje, posteriormente fusionado en los pesos finales. El entrenamiento se ejecuto en una sola GPU Modal A10G, lo que da una idea de la escala modesta del proceso.

El conjunto de entrenamiento esta formado por 3.541 campos recortados de formularios escaneados en ingles, a razon de 24 campos por pagina de entrenamiento de FUNSD (frente a los 894 campos de v2). El profesor fue PaddleOCR-VL-1.8, que leyo cada recorte con su prompt `OCR:`. La regla de destilacion fue estricta: cuando el texto del profesor coincidia con la anotacion humana de FUNSD tras eliminar espacios en blanco, el modelo aprendia la transcripcion del profesor, incluidos los saltos de linea; cuando discrepaban, aprendia la anotacion humana y veia ese campo dos veces. Esto garantiza que Paddle nunca introdujo un caracter erroneo en el objetivo. La mayor parte de la mejora frente a v2 proviene de entrenar con aproximadamente cuatro veces mas campos etiquetados por humanos.

## Capacidades

- Transcripcion OCR de campos individuales recortados de formularios escaneados en ingles.
- Generacion de texto conversacional a partir de imagen (pipeline `image-text-to-text`).
- Salida de texto plano para transcripcion directa.
- Modo JSON con cajas delimitadoras (bounding boxes) mediante la integracion Mirage, heredada de Xiaomi-OCR-0-Mirage.
- Conservacion de saltos de linea en la transcripcion cuando el profesor los producia.
- No se documentan capacidades de razonamiento, codigo, matematicas, tool calling, agentes ni audio.
- Cobertura multilingue: no disponible; el entrenamiento se limita a formularios en ingles.

## Casos de uso

- Digitalizacion de formularios administrativos escaneados: el modelo transcribe campo a campo (nombre, direccion, importe, fecha) y permite volcar los datos a un sistema estructurado; es adecuado porque su entrenamiento se centro precisamente en recortes de campos de FUNSD.
- Extraccion de datos de facturas y albaranes en papel: tras segmentar el documento en regiones, cada recorte se envia al modelo para obtener el texto del campo con una CER en torno al 3,2 %, suficiente para revision humana posterior.
- Procesamiento por lotes de archivos historicos: al ser un modelo de unos 853 M de parametros, puede ejecutarse en GPU de consumo y procesar grandes volumenes de recortes con coste bajo.
- Integracion en pipelines de captura documental: el script `mirage_ocr.py` con backend Transformers y salida JSON con bounding boxes permite alinear el texto reconocido con su posicion en la imagen.
- Preprocesado para sistemas RAG sobre documentos escaneados: la transcripcion de campos alimenta indices de busqueda o bases de datos sin necesidad de un OCR de proposito general.
- Despliegue en entornos con hardware limitado: las variantes GGUF, MLX y OpenVINO permiten ejecutar el modelo en CPU, Apple Silicon o dispositivos con aceleracion Intel, respectivamente.
- Validacion de calidad en digitalizacion masiva: comparar la salida del modelo con la de otro OCR y marcar discrepancias para revision manual, gracias a la disponibilidad de predicciones y metricas reproducibles.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en el mismo entorno (Transformers 5.25.0, decodificacion greedy). CER sensible a mayusculas; exact match tras normalizar espacios en blanco.

| Modelo | CER, 200 campos | Exact match, 200 | CER, 797 campos | Exact match, 797 |
|---|---:|---:|---:|---:|
| Xiaomi-OCR-0-Mirage | 5,77 % | 64,5 % | 5,03 % | 69,4 % |
| Ultimate-OCR-v2 | 3,79 % | 74,5 % | 3,23 % | 78,7 % |
| PaddleOCR-VL-1.8 | 4,19 % | 73,0 % | 3,46 % | 77,5 % |
| Ultimate-OCR-v3 | 3,71 % | 74,0 % | 3,22 % | 78,8 % |

El autor senala que la mejora frente a v2 en los 200 campos es de solo 2 errores de caracter sobre 2.721, por lo que en la practica esta empatado con v2 pero con un perfil de errores distinto: mejor en letras y digitos (28 casos mejor, 11 peor) y peor en puntuacion (14 mejor, 43 peor), sobre todo por perdida de dos puntos, comas o puntos finales. No se probaron orden de lectura de pagina completa, tablas, formulas ni otros idiomas.

## Requisitos de hardware

- VRAM estimada para inferencia: con 853 M de parametros, en fp16 rondaria 1,7 GB de pesos mas el codificador visual y el overhead de activaciones; en cuantizaciones GGUF de 4-8 bits cabria en torno a 0,5-1 GB.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; el autor entreno en una A10G (24 GB), pero la inferencia no requiere esa capacidad.
- GPU de consumo: si, cabe en RTX 3060, RTX 4060, RTX 4090 y similares; tambien en Apple Silicon via MLX y en CPU via GGUF u OpenVINO.
- Opciones de despliegue: Transformers (backend documentado), llama.cpp/GGUF, MLX, OpenVINO; vLLM y TGI no estan documentados para este modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER (797 campos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ultimate-OCR-v3 | 853 M | no disponible | 3,22 % | Apache 2.0 | HF: original, GGUF, MLX, OpenVINO |
| Ultimate-OCR-v2 | no disponible | no disponible | 3,23 % | Apache 2.0 (heredada) | HF |
| PaddleOCR-VL-1.8 | no disponible | no disponible | 3,46 % | no disponible | HF (PaddlePaddle) |
| Xiaomi-OCR-0-Mirage | no disponible | no disponible | 5,03 % | no disponible | HF |

## Limitaciones y advertencias

- El modelo solo se evaluo en transcripcion de campos individuales; no se probaron orden de lectura de pagina completa, tablas, formulas ni otros idiomas.
- Entrenado exclusivamente con formularios escaneados en ingles; el rendimiento en castellano u otros idiomas no esta documentado y previsiblemente sera deficiente.
- Tendencia a omitir puntuacion final (dos puntos, comas, puntos) que v2 conservaba, por un sesgo introducido en 101 campos de entrenamiento.
- Riesgo de alucinacion y de sustituciones de caracteres en recortes de baja calidad, como muestran los errores documentados ("12/" en lugar de "127", "YOU" en lugar de "YOG").
- La mejora frente a v2 es marginal (2 errores de caracter en 2.721), por lo que en muchos casos v2 puede ser igual de valido.
- No se documentan sesgos demograficos ni linguisticos especificos, pero al derivar de Qwen 3.5 y entrenarse solo con FUNSD, hereda las limitaciones del modelo base en dominios no vistos.
- Licencia Apache 2.0 permite uso comercial; el codigo `mirage_ocr.py`, LICENSE y NOTICE provienen de Xiaomi-OCR-0-Mirage, por lo que conviene revisar las atribuciones del NOTICE antes de redistribuir.
- El modelo se publico con fecha futura (diciembre de 2026) y solo 83 descargas, sin likes; la validacion por la comunidad es practicamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v3
- Version GGUF: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v3-GGUF
- Version MLX: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v3-MLX
- Version OpenVINO: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v3-OpenVINO
- Modelo base Ultimate-OCR-v2: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v2
- Version posterior Ultimate-OCR-4: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4
- Version posterior con autocorreccion: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect
- Profesor PaddleOCR-VL-1.8: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Codigo, scripts de entrenamiento y evaluacion: https://github.com/Gitguy268/ultimate-ocr-v3
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
- Dataset FUNSD: https://guillaumejaume.github.io/FUNSD/
