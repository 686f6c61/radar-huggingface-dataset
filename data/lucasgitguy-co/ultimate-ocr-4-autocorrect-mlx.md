# Lucasgitguy-co/Ultimate-OCR-4-Autocorrect-MLX

## Resumen

Ultimate-OCR-4-Autocorrect-MLX es la conversión al formato MLX (Apple Silicon) del modelo Ultimate-OCR-4-Autocorrect, un modelo de visión-lenguaje especializado en reconocimiento óptico de caracteres (OCR) de escritura manual que, además de transcribir el texto, aplica corrección ortográfica y gramatical sobre la marcha. Lo desarrolla el usuario independiente Lucasgitguy-co y se distribuye con licencia Apache 2.0. Resuelve un problema concreto: los sistemas OCR tradicionales devuelven transcripciones literales que arrastran errores de escritura del manuscrito, mientras que este modelo entrega directamente una versión corregida del texto.

El modelo se construye sobre una arquitectura Qwen3.5 multimodal (image-text-to-text) con 852.985.920 parámetros totales, empaquetados en safetensors y convertidos con mlx-vlm desde los pesos BF16 originales. El repositorio ocupa 1,7 GB y está pensado para ejecutarse en hardware Apple mediante la librería MLX, lo que lo hace accesible en equipos de sobremesa y portátiles con chip M-series.

Su relevancia actual radica en la combinación de tres factores: es pequeño (menos de mil millones de parámetros), está especializado en un caso de uso muy concreto (manuscritos con errores) y ofrece múltiples formatos de despliegue (original, GGUF, MLX, OpenVINO). Esta ficha cubre específicamente la variante MLX, orientada a inferencia local en macOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (image-text-to-text) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (original); variantes GGUF dinamicas y OpenVINO int4 en repos separados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); GGUF y OpenVINO en repos hermanos |
| Libreria de inferencia | mlx (mlx-vlm) |
| Tamano del repositorio | 1,7 GB |
| Modelo base | Lucasgitguy-co/Ultimate-OCR-4-Autocorrect |

## Arquitectura y entrenamiento

El modelo parte de una base Qwen3.5 multimodal, es decir, un transformer que procesa conjuntamente imagen y texto (pipeline image-text-to-text). La variante MLX es una conversión de cuantización del modelo BF16 original realizada con mlx-vlm, por lo que conserva la arquitectura y los pesos del modelo base adaptados al formato y a las operaciones de MLX para Apple Silicon.

En cuanto al entrenamiento, la model card remite al repositorio principal para el método completo. Los datasets declarados son radhakrishnadeshpande/gnhk-pagelevel (manuscritos GNHK a nivel de página), vklinhhh/iam_paragraph (párrafos IAM) y nielsr/funsd (formularios FUNSD). El modelo está entrenado para una doble tarea: leer escritura manual y devolver el texto con ortografía y gramática corregidas. El repositorio incluye un directorio `calibration/` con el conjunto de calibración, conjunto de validación, resultados y comandos para las cuantizaciones GGUF dinámicas, y un directorio `training/` que documenta el entrenamiento y el ajuste fino. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Reconocimiento de escritura manual (handwriting OCR) a nivel de bloque, página y campo de formulario.
- Corrección ortográfica y gramatical integrada: devuelve el texto ya corregido, no solo la transcripción literal.
- Procesamiento de imagen y texto de forma conjunta (image-text-to-text).
- Lectura de formularios estructurados (entrenado con FUNSD).
- Modo de lectura literal disponible en el modelo hermano Ultimate-OCR-4, para quien necesite la transcripción sin correcciones.
- Ejecución local en Apple Silicon mediante MLX.
- No se documentan en la información disponible capacidades de tool calling, agentes, audio ni modo de razonamiento extendido.

## Casos de uso

- Digitalización de notas manuscritas: el modelo transcribe una fotografía de apuntes y entrega el texto con faltas corregidas, útil para estudiantes o investigadores que quieran pasar cuadernos a formato digital sin revisión manual posterior.
- Procesamiento de formularios escaneados: gracias al entrenamiento con FUNSD, puede extraer y normalizar campos de formularios, lo que encaja en flujos de digitalización administrativa.
- Archivística y patrimonio documental: lectura de documentos históricos o manuscritos donde la ortografía original es irregular, con la opción de usar la variante literal cuando se requiera fidelidad al original.
- Accesibilidad: conversión de notas manuscritas a texto legible y corregido para personas con dificultades de lectura o para alimentar lectores de pantalla.
- Preprocesado en pipelines de datos: limpieza de transcripciones manuscritas antes de introducirlas en sistemas de búsqueda o bases de datos, reduciendo el ruido ortográfico.
- Inferencia local en macOS: despliegue en un Mac con chip M-series para aplicaciones de escritorio que necesiten OCR sin enviar imágenes a la nube, con los requisitos de privacidad que ello implica.
- Prototipado rápido: al ser un modelo de menos de mil millones de parámetros y con múltiples formatos (MLX, GGUF, OpenVINO), sirve para validar ideas de producto OCR en distintos entornos antes de escalar.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados el 2026-12-08 con mlx-vlm en un Apple M4 (16 GB) con decodificación greedy. chrF sobre 100 bloques de test GNHK (mayor es mejor) y CER sobre 200 campos de test FUNSD (menor es mejor).

| Test | Este repo (MLX) | PyTorch BF16 | OpenVINO int4 | Segundos en M4 |
|---|---:|---:|---:|---:|
| GNHK, 100 bloques, chrF | 84,5 | 85,0 | 82,8 | 111 |
| FUNSD, 200 campos, CER | 3,20 % | 3,34 % | 3,53 % | 41 |

La variante MLX queda muy cerca del BF16 original (0,5 puntos de chrF por debajo) y mejora ligeramente el CER en FUNSD respecto a BF16 y OpenVINO int4. Los tiempos indicados corresponden al hardware de referencia (M4 con 16 GB).

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio pesa 1,7 GB en safetensors; en MLX sobre memoria unificada de Apple, el modelo cabe holgadamente en equipos con 8 GB o más. Los benchmarks se ejecutaron en un M4 con 16 GB.
- GPU recomendadas: cualquier chip Apple Silicon (M1 en adelante) es el objetivo de esta variante. Para las variantes BF16/GGUF/OpenVINO, GPU NVIDIA (RTX 4090, A100, H100) o Intel según el backend.
- Cabe en GPU de consumo: sí, en cualquier Mac con chip M-series; en el ecosistema NVIDIA, la variante GGUF permite ejecución en GPU de consumo.
- Opciones de despliegue: mlx-vlm (esta variante), llama.cpp/Ollama con la variante GGUF, OpenVINO con la variante int4, y PyTorch con los pesos BF16 originales. El repositorio incluye un script `mirage_ocr.py` para invocación directa.
- Latencia y throughput: según la tabla de benchmarks, 111 segundos para 100 bloques GNHK y 41 segundos para 200 campos FUNSD en un M4 de 16 GB, con decodificación greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formatos |
|---|---|---|---|---|---|
| Ultimate-OCR-4-Autocorrect-MLX (este) | 853 M | no disponible | OCR manuscrito + autocorrección | Apache 2.0 | MLX, GGUF, OpenVINO, BF16 |
| Ultimate-OCR-4 (literal) | no disponible | no disponible | OCR manuscrito sin corrección | Apache 2.0 (según repo hermano) | no disponible |
| Ultimate-OCR-4-Autocorrect (BF16) | 853 M | no disponible | OCR manuscrito + autocorrección | Apache 2.0 | safetensors BF16 |
| Ultimate-OCR-4-Autocorrect-GGUF | 853 M | no disponible | OCR manuscrito + autocorrección | Apache 2.0 | GGUF |

La comparativa más directa es con las otras variantes del mismo modelo base, ya que no se dispone en la información proporcionada de datos sobre modelos OCR de terceros comparables en parámetros y licencia.

## Limitaciones y advertencias

- No se documentan en la información disponible los sesgos conocidos del modelo ni los idiomas soportados; la ausencia de esta información impide garantizar un comportamiento multilingüe.
- Riesgo de alucinación inherente a los modelos generativos: la corrección ortográfica y gramatical puede alterar el significado original del texto manuscrito, especialmente en pasajes ambiguos. Para usos que exijan fidelidad literal, conviene emplear la variante Ultimate-OCR-4.
- La corrección automática es un cambio deliberado del contenido: en contextos forenses, legales o de archivo histórico puede ser inaceptable sin revisión humana.
- El modelo está entrenado sobre GNHK, IAM y FUNSD, por lo que su rendimiento fuera de esos dominios (otros idiomas, otras caligrafías, documentos impresos) no está garantizado.
- Esta variante MLX está orientada a Apple Silicon; en otros entornos conviene usar las variantes GGUF u OpenVINO.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos de los datasets de entrenamiento (GNHK, IAM, FUNSD) si se redistribuye el modelo o se usa en producción.
- Repositorio con muy pocas descargas (54) y sin likes en el momento de la consulta: ecosistema de validación reducido, lo que aumenta el riesgo de comportamiento no documentado en producción.

## Enlaces

- Repositorio MLX: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect-MLX
- Modelo base (BF16): https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect-GGUF
- Variante OpenVINO: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect-OpenVINO
- Variante literal: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4
- Código, scripts de entrenamiento y evaluación: https://github.com/Gitguy268/ultimate-ocr-v4
- Script de evaluación MLX: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
- Herramienta de calibración: https://github.com/Gitguy268/lvw-calibrate
- Dataset GNHK: https://huggingface.co/datasets/radhakrishnadeshpande/gnhk-pagelevel
- Dataset IAM paragraph: https://huggingface.co/datasets/vklinhhh/iam_paragraph
- Dataset FUNSD: https://huggingface.co/datasets/nielsr/funsd
