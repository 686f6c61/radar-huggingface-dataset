# Lucasgitguy-co/Ultimate-OCR-4-Autocorrect-MLX

## Resumen

Ultimate-OCR-4-Autocorrect-MLX es la conversión al formato MLX (Apple Silicon) del modelo Ultimate-OCR-4-Autocorrect, desarrollado por el usuario Lucasgitguy-co. Se trata de un modelo de imagen-a-texto especializado en leer escritura manuscrita y devolver el texto con la ortografía y la gramática corregidas, combinando tareas de OCR y de corrección lingüística en un único paso. El modelo base se construye sobre la arquitectura Qwen3.5 (tag `qwen3_5`), con un total de 852.985.920 parámetros en BF16, y esta versión concreta ha sido convertida con la herramienta mlx-vlm para su ejecución en hardware Apple mediante la librería MLX.

La relevancia del modelo radica en su doble función: no solo transcribe texto manuscrito, sino que lo normaliza ortográfica y gramaticalmente, lo que lo hace útil para digitalización de documentos históricos, notas personales o formularios escaneados donde la calidad del texto de origen es baja. El repositorio incluye además variantes en GGUF, OpenVINO y un lector literal (Ultimate-OCR-4) sin corrección, lo que facilita su despliegue en distintos entornos.

La licencia es Apache 2.0, lo que permite uso comercial sin restricciones significativas. El modelo fue entrenado sobre los datasets gnhk-pagelevel, iam_paragraph y funsd, orientados a OCR de escritura manuscrita y documentos estructurados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Qwen3.5 (image-text-to-text) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en esta version MLX; existen variantes GGUF (cuantizacion dinamica) y OpenVINO en repositorios hermanos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3.5, un transformer multimodal disenado para tareas de imagen-a-texto. La version MLX conserva los pesos en BF16 y ha sido convertida mediante mlx-vlm, lo que permite su ejecucion nativa en Apple Silicon. El modelo base Ultimate-OCR-4-Autocorrect se entreno sobre los datasets radhakrishnadeshpande/gnhk-pagelevel, vklinhhh/iam_paragraph y nielsr/funsd, todos ellos centrados en OCR de escritura manuscrita y documentos con estructura (formularios, parrafos, etc.).

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card remite a la tarjeta del modelo principal y al repositorio de GitHub para obtener los detalles del metodo de entrenamiento y los scripts de evaluacion. La innovacion principal es la integracion de la correccion ortografica y gramatical directamente en la salida del OCR, evitando un postprocesado separado.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre escritura manuscrita e impresa.
- Correccion ortografica y gramatical integrada en la salida del texto reconocido.
- Procesamiento de documentos estructurados (formularios, parrafos) gracias al entrenamiento con FUNSD e IAM.
- Generacion de texto conversacional en el pipeline image-text-to-text.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se especifican idiomas).
- Modo thinking: no disponible.
- Vision: si, es la modalidad principal de entrada.

## Casos de uso

- Digitalizacion de notas manuscritas: el modelo lee una imagen de un cuaderno o nota y devuelve el texto ya corregido ortografica y gramaticalmente, lo que reduce el trabajo de postprocesado manual en archivos personales o academicos.
- Procesamiento de formularios escaneados: gracias al entrenamiento con FUNSD, puede extraer y normalizar el texto de formularios estructurados, util en digitalizacion de documentacion administrativa.
- Archivo de documentos historicos: la combinacion de OCR y correccion permite transcribir manuscritos antiguos con errores de escritura y obtener una version legible y normalizada para su catalogacion.
- Integracion en pipelines de accesibilidad: conversion de notas manuscritas a texto digital corregido para personas con dificultades de lectura o para generar audiolibros a partir de manuscritos.
- Preprocesado para sistemas de gestion documental: el texto corregido puede alimentar motores de busqueda o bases de datos sin necesidad de una etapa adicional de limpieza linguistica.
- Aplicaciones en macOS/iOS: al estar en formato MLX, puede ejecutarse localmente en dispositivos Apple Silicon dentro de apps de escaneo o productividad, sin depender de la nube.
- Analisis de correspondencia manuscrita: transcripcion y correccion de cartas o mensajes para su analisis posterior en estudios o archivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la tarjeta del modelo principal y al repositorio de GitHub para consultar las puntuaciones y el metodo de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~853 M de parametros en BF16, requiere aproximadamente 1,7 GB de memoria para los pesos, mas el overhead de activaciones y del procesador de vision.
- GPU recomendadas: al ser una version MLX, esta pensada para Apple Silicon (series M1, M2, M3, M4). Para la version original en BF16 se puede usar cualquier GPU con al menos 4-6 GB de VRAM (RTX 3060, RTX 4060, A100, H100).
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna y en cualquier Mac con chip Apple Silicon.
- Opciones de despliegue: mlx-vlm para MLX; llama.cpp u Ollama para la variante GGUF; OpenVINO para la variante OpenVINO; vLLM o TGI para la version original si se adapta.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ultimate-OCR-4-Autocorrect-MLX | 853 M | no disponible | Apache 2.0 | MLX (Apple Silicon) |
| Ultimate-OCR-4-Autocorrect (original) | 853 M | no disponible | Apache 2.0 | BF16, GGUF, OpenVINO |
| Ultimate-OCR-4 (lector literal) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Qwen3.5 base | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero al entrenarse con datasets de escritura manuscrita (IAM, GNHK) puede tener un rendimiento inferior en estilos de letra no representados.
- Riesgo de alucinacion: como modelo generativo, puede inventar texto o correcciones que no corresponden al contenido original de la imagen, especialmente en manuscritos ambiguos o de baja calidad.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados; el entrenamiento con IAM y FUNSD sugiere un sesgo hacia el ingles. La longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las licencias de los datasets de entrenamiento (IAM, GNHK, FUNSD) por si imponen restricciones adicionales.
- Caveat para produccion: al ser una conversion MLX, el rendimiento y la fidelidad pueden diferir ligeramente respecto al modelo original en BF16; se recomienda validar la salida en el entorno de destino.
- La correccion automatica puede alterar el texto original en casos donde el error sea intencionado (citas, nombres propios, jerga).

## Enlaces

- Hugging Face (MLX): https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect-MLX
- Modelo original: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect-GGUF
- Variante OpenVINO: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect-OpenVINO
- Lector literal: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4
- Repositorio GitHub: https://github.com/Gitguy268/ultimate-ocr-v4
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
