# Lucasgitguy-co/Ultimate-OCR-v3-MLX

## Resumen

Ultimate-OCR-v3-MLX es la conversión al framework MLX de Apple del modelo Ultimate-OCR-v3, un modelo de visión-lenguaje especializado en reconocimiento óptico de caracteres (OCR) tanto de texto impreso como manuscrito. Lo desarrolla el autor independiente Lucasgitguy-co y se distribuye con licencia Apache 2.0. El modelo parte de una arquitectura de la familia Qwen 3.5 (etiqueta `qwen3_5`) y cuenta con aproximadamente 853 millones de parámetros, lo que lo sitúa en la gama de modelos compactos desplegables en hardware de consumo.

La relevancia de esta variante concreta reside en su formato: al estar convertida a MLX y publicada en safetensors BF16, puede ejecutarse de forma nativa en chips Apple Silicon mediante la librería mlx-vlm, sin necesidad de CUDA ni de capas de compatibilidad. El autor publica además variantes en GGUF, OpenVINO y el modelo original en PyTorch, de modo que cubre los principales ecosistemas de inferencia.

El modelo está afinado sobre el conjunto de datos FUNSD (formularios escaneados) y orientado a la tarea image-text-to-text, es decir, recibe una imagen y devuelve el texto reconocido. Su caso de uso central es la digitalización de documentos, formularios y escritura manuscrita con tasas de error de carácter (CER) en torno al 3-4 % según los benchmarks publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje de la familia Qwen 3.5 (`qwen3_5`), con torre visual y decoder de lenguaje |
| Parametros totales | 852.985.920 (~853 M) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en este repo; el autor publica variantes GGUF (incluidas cuantizaciones dinamicas calibradas) y OpenVINO en repos separados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), BF16 |

## Arquitectura y entrenamiento

El modelo es un sistema image-text-to-text construido sobre la arquitectura Qwen 3.5, que combina un codificador visual con un decoder de lenguaje autorregresivo. Con 853 millones de parámetros totales, se trata de un modelo compacto pensado para tareas de extracción de texto más que para razonamiento general. La model card no detalla la composición exacta de la torre visual ni la configuración de capas y dimensiones ocultas.

En cuanto al entrenamiento, el autor indica que el modelo se afinó sobre el dataset `nielsr/funsd` (formularios escaneados con anotaciones de campos) y que la metodología completa, junto con los scripts de entrenamiento y evaluación, se documenta en el repositorio principal de Ultimate-OCR-v3 en GitHub. La model card de esta variante MLX remite explícitamente a la model card del modelo base para los detalles del método de entrenamiento y las puntuaciones. No se especifican en la información disponible el número de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron fases de RLHF o DPO. El autor sí publica un conjunto de calibración y un conjunto de validación (held-out) para las cuantizaciones GGUF dinámicas, junto con las herramientas de calibración (`lvw-calibrate`).

## Capacidades

- Reconocimiento de texto impreso en documentos y formularios escaneados.
- Reconocimiento de escritura manuscrita (evaluado sobre el conjunto IAM).
- Extracción de campos estructurados en formularios (evaluado sobre FUNSD).
- Procesamiento image-text-to-text: entrada de imagen, salida de texto.
- Ejecución conversacional (etiqueta `conversational` en Hugging Face).
- Ejecución nativa en Apple Silicon mediante MLX y mlx-vlm.
- Soporte de tareas de escaneo mediante el script `mirage_ocr.py` con backend MLX.
- No se documentan en la información disponible capacidades de tool calling, agentes, audio o modo de razonamiento extendido.

## Casos de uso

- Digitalización de formularios administrativos: el modelo extrae los campos de formularios escaneados con un CER del 3,82 % y un 73 % de coincidencia exacta en FUNSD, lo que lo hace adecuado para pipelines de captura de datos en papel.
- Reconocimiento de manuscritos en archivos históricos o notas: con un CER del 4,20 % en líneas IAM, permite transcribir documentos manuscritos con revisión humana posterior en lugar de transcripción manual completa.
- Digitalización de facturas y albaranes: al estar especializado en campos de formulario, puede integrarse en flujos de extracción de datos estructurados de documentos comerciales.
- Procesamiento local en Mac: gracias a la conversión MLX, permite ejecutar OCR en un Apple M4 con 16 GB de RAM sin enviar documentos a servicios en la nube, lo que resulta relevante para datos sensibles.
- Preprocesado para sistemas RAG: la transcripción de documentos escaneados alimenta índices de recuperación de información sin depender de APIs externas.
- Automatización de archivo documental: el modelo puede procesar lotes de imágenes escaneadas en local y generar texto indexable, con un rendimiento medido de unos 41 segundos para 200 campos FUNSD en un M4.
- Aplicaciones de accesibilidad: conversión de material impreso a texto para lectores de pantalla o sistemas de lectura asistida.

## Benchmarks y rendimiento

El autor publica resultados de CER (menor es mejor) y coincidencia exacta, medidos el 2026-12-08 con mlx-vlm en un Apple M4 de 16 GB, decodificación greedy, sobre 200 líneas de test IAM y 200 campos de test FUNSD.

| Conjunto de prueba | Este repo (MLX) | PyTorch BF16 | Coincidencia exacta (MLX) | Segundos en M4 |
|---|---:|---:|---:|---:|
| IAM, 200 líneas | 4,20 % | 4,15 % | 43,0 % | 77 |
| FUNSD, 200 campos | 3,82 % | 3,71 % | 73,0 % | 41 |

La diferencia entre la versión MLX y la BF16 original es de apenas 0,05 y 0,11 puntos porcentuales de CER, lo que indica que la conversión a MLX preserva prácticamente el rendimiento del modelo original. El autor menciona además que la versión posterior Ultimate-OCR-4 mejora estas cifras (IAM 3,89 % → 2,63 % CER, GNHK 7,69 % → 6,07 %, FUNSD 3,71 % → 3,49 %).

## Requisitos de hardware

- VRAM/RAM estimada: el repo ocupa 1,7 GB en BF16; en un Apple M4 con 16 GB de memoria unificada el modelo se ejecuta sin problema.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4) por ser la plataforma objetivo de MLX; para la variante PyTorch original, cualquier GPU con al menos 4 GB de VRAM.
- Cabe en GPU de consumo: sí, tanto en Macs con memoria unificada como en GPUs NVIDIA de gama media con la variante GGUF o PyTorch.
- Opciones de despliegue: mlx-vlm (esta variante), llama.cpp/Ollama (variante GGUF), OpenVINO (variante OpenVINO), PyTorch (modelo original).
- Latencia y throughput medidos: 77 segundos para 200 líneas IAM y 41 segundos para 200 campos FUNSD en un M4 de 16 GB con decodificación greedy, es decir, aproximadamente 0,2-0,4 segundos por elemento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER FUNSD | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ultimate-OCR-v3-MLX | ~853 M | no disponible | 3,82 % | Apache 2.0 | Hugging Face (MLX) |
| Ultimate-OCR-v3 (original) | ~853 M | no disponible | 3,71 % | Apache 2.0 | Hugging Face (PyTorch) |
| Ultimate-OCR-4 | no disponible | no disponible | 3,49 % | no disponible | Hugging Face |
| Ultimate-OCR-4-Autocorrect | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparación más directa es con el propio modelo base y con su evolución posterior del mismo autor. No se dispone en la información proporcionada de datos de benchmarks frente a modelos OCR de otros desarrolladores (por ejemplo, TrOCR o Donut), por lo que no se incluye esa comparación.

## Limitaciones y advertencias

- El modelo está especializado en OCR; no es un modelo de propósito general y su uso para otras tareas no está respaldado por los benchmarks publicados.
- El CER del 3,82 % en FUNSD y del 4,20 % en IAM implica que sigue habiendo errores de reconocimiento; en producción conviene prever revisión humana o umbrales de confianza.
- La coincidencia exacta en IAM es solo del 43 %, lo que indica que más de la mitad de las líneas manuscritas contienen algún error de carácter.
- No se documentan los idiomas soportados; los conjuntos de evaluación son en inglés, por lo que el rendimiento en castellano no está verificado.
- No se especifica la longitud de contexto del modelo, lo que limita la planificación para documentos de gran tamaño.
- Riesgo de alucinación inherente a los modelos generativos: puede producir texto que no aparece en la imagen, especialmente en zonas de baja calidad o con ruido.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el modelo.
- La variante MLX solo es ejecutable en plataformas Apple; para otros entornos debe usarse la variante GGUF, OpenVINO o PyTorch.
- El autor recomienda migrar a Ultimate-OCR-4, que mejora las métricas de CER en todos los conjuntos evaluados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v3-MLX
- Modelo base: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v3
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v3-GGUF
- Variante OpenVINO: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v3-OpenVINO
- Versión posterior Ultimate-OCR-4: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4
- Versión con autocorrección: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect
- Repositorio de código y entrenamiento: https://github.com/Gitguy268/ultimate-ocr-v3
- Script de evaluación MLX: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
- Herramienta de calibración: https://github.com/Gitguy268/lvw-calibrate
- Repositorio Ultimate-OCR-v4 (referencia de evaluación): https://github.com/Gitguy268/ultimate-ocr-v4
