# Lucasgitguy-co/Ultimate-OCR-4-OpenVINO

## Resumen

Ultimate-OCR-4-OpenVINO es la exportación a formato OpenVINO IR del modelo Ultimate-OCR-4, un sistema de reconocimiento óptico de caracteres (OCR) multimodal desarrollado por Lucasgitguy-co. El modelo original es un modelo de imagen-a-texto basado en la arquitectura Qwen3.5, especializado en la transcripción de texto impreso y manuscrito. Esta versión concreta ha sido exportada con optimum-intel y comprimida con NNCF para ejecutarse de forma eficiente en CPUs, GPUs y NPUs de Intel, así como en CPUs de Apple Silicon.

El modelo resuelve el problema de la digitalización de documentos con un único modelo que cubre tanto texto manuscrito como campos de formularios impresos, sin necesidad de pipelines separados de detección y reconocimiento. La relevancia de esta variante OpenVINO radica en que permite desplegar OCR de calidad en hardware de consumo sin GPU dedicada, con cuantizaciones int8 e int4 que mantienen una tasa de error de caracteres (CER) muy baja: 2,99% en int8 y 3,31% en int4 sobre líneas manuscritas de IAM.

El repositorio ocupa 1,7 GB e incluye los directorios int4 (868 MiB) e int8 (1.096 MiB), además de scripts de calibración y entrenamiento. La licencia es Apache 2.0, lo que facilita su uso comercial. No se dispone de información sobre el número de parámetros, la longitud de contexto ni los idiomas soportados en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal imagen-a-texto basada en Qwen3.5 (según tags del repositorio) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (asimétrica, group size 128, data-free), int8, BF16 (original) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (exportado con optimum-intel); el modelo original en safetensors y variantes GGUF y MLX en repos separados |

## Arquitectura y entrenamiento

La información disponible indica que el modelo base sigue la arquitectura Qwen3.5, un transformer multimodal para tareas de imagen-a-texto. El checkpoint original declara en su configuración una capa de predicción multi-token (MTP), pero los pesos entrenados no la contienen; para la exportación OpenVINO se utilizó una copia de la configuración con `mtp_num_hidden_layers: 0` para evitar exportar esa cabeza con pesos aleatorios. El resto de pesos y ajustes permanecen sin cambios.

El modelo fue entrenado con al menos tres conjuntos de datos: Teklia/IAM-line (texto manuscrito a nivel de línea), radhakrishnadeshpande/gnhk-pagelevel (manuscrito a nivel de página) y nielsr/funsd (campos de formularios impresos). No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La compresión NNCF se realizó con calibración data-free para int4 e int8, y el repositorio incluye un conjunto de calibración y otro de validación junto con los comandos empleados.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea y de página.
- Extracción de campos de formularios impresos (dataset FUNSD).
- Generación de texto condicionada por imagen mediante pipeline image-text-to-text.
- Ejecución en CPU, GPU y NPU de Intel a través de OpenVINO, y en CPU de Apple Silicon.
- Cuantización int8 con precisión prácticamente idéntica al modelo original (CER 2,99% frente a 2,98% en IAM).
- Cuantización int4 con un incremento moderado de errores en manuscrito (CER 3,31%, un 11% más de errores de carácter) y sin degradación en campos impresos.
- Soporte de decodificación greedy determinista para resultados reproducibles.
- No se documentan capacidades de tool calling, agentes, visión general, audio ni modo de razonamiento extendido.

## Casos de uso

- Digitalización masiva de documentos manuscritos: el modelo transcribe líneas y páginas completas con un CER en torno al 3%, adecuado para archivos históricos y correspondencia escaneada que se procesan por lotes en servidores con CPU Intel.
- Extracción de datos de formularios: sobre el dataset FUNSD mantiene un CER del 3,31% en int8, lo que permite automatizar la captura de campos en facturas, solicitudes y formularios administrativos impresos.
- Despliegue en equipos sin GPU: al ejecutarse en OpenVINO sobre CPU, GPU integrada o NPU Intel, encaja en estaciones de trabajo de oficina y portátiles donde no hay acelerador dedicado.
- Procesamiento en el borde (edge): la variante int4 de 868 MiB cabe en dispositivos con poca memoria y permite OCR local en kioscos, escáneres conectados o equipos industriales sin conexión a la nube.
- Aplicaciones en macOS: la exportación funciona en CPUs de Apple Silicon, lo que habilita herramientas de OCR nativas para Mac sin depender de CUDA.
- Preprocesado de pipelines RAG documental: la transcripción de manuscritos y formularios alimenta índices de búsqueda o bases de conocimiento sin intervención manual.
- Automatización de archivos administrativos: la licencia Apache 2.0 permite integrar el modelo en productos comerciales de gestión documental sin obligaciones de apertura de código.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados en CPU con decodificación greedy:

| Formato | Tamano | CER IAM (200 lineas) | CER FUNSD (200 campos) |
|---|---:|---:|---:|
| int4 | 868 MiB | 3,31% | 3,42% |
| int8 | 1.096 MiB | 2,99% | 3,31% |
| BF16 original | no disponible | 2,98% | 3,49% |

El conjunto de 200 líneas IAM es un subconjunto con semilla de las 1.000 del modelo principal; los 200 campos FUNSD son los mismos que en la model card original. int8 iguala al original, mientras que int4 añade un 11% más de errores de carácter en manuscrito (274 frente a 247) y ninguno más en campos impresos. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 868 MiB para la variante int4 y 1.096 MiB para int8, según los tamaños de repositorio publicados.
- GPU recomendadas: no se especifican modelos concretos; el modelo está pensado para GPUs Intel integradas o dedicadas mediante OpenVINO. No se documenta soporte CUDA.
- GPU de consumo: cabe en cualquier GPU Intel con soporte OpenVINO y en CPUs modernas; también se ejecuta en CPU de Apple Silicon.
- Opciones de despliegue: OpenVINO Runtime a través de optimum-intel (`OVModelForVisualCausalLM`), con subcarpetas `int4` e `int8`. El modelo original dispone de variantes GGUF y MLX en repositorios separados.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER manuscrito | Licencia | Formatos |
|---|---|---|---|---|---|
| Ultimate-OCR-4-OpenVINO (int8) | no disponible | no disponible | 2,99% (IAM) | Apache 2.0 | OpenVINO IR |
| Ultimate-OCR-4 (original) | no disponible | no disponible | 2,98% (IAM) | Apache 2.0 | safetensors |
| Ultimate-OCR-4-GGUF | no disponible | no disponible | no disponible | Apache 2.0 | GGUF |
| Ultimate-OCR-4-MLX | no disponible | no disponible | no disponible | Apache 2.0 | MLX |

No se dispone de datos sobre otros modelos OCR comparables (como TrOCR, Donut o GOT-OCR) en la información proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo.

## Limitaciones y advertencias

- La cuantización int4 incrementa los errores en manuscrito en torno a un 11% respecto al original; para máxima fidelidad conviene usar int8.
- No se documentan los idiomas soportados; los datasets de entrenamiento (IAM, FUNSD) son mayoritariamente en inglés, por lo que el rendimiento en castellano u otros idiomas no está garantizado.
- No hay información sobre sesgos, tasas de alucinación ni comportamiento en documentos con ruido, rotaciones o baja resolución.
- El modelo está orientado a OCR; no se documentan capacidades generales de razonamiento, código o matemáticas, y su uso fuera de la transcripción no está validado.
- La exportación depende de OpenVINO y optimum-intel; no se ejecuta directamente en CUDA sin conversión adicional.
- La configuración original declara una capa MTP que no existe en los pesos entrenados; la exportación la omite, pero herramientas que lean la configuración original podrían comportarse de forma inesperada.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene verificar las licencias de los datasets de entrenamiento antes de desplegar en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-OpenVINO
- Modelo original: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-GGUF
- Variante MLX: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-MLX
- Variante Autocorrect: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect
- Código, scripts de entrenamiento y evaluación: https://github.com/Gitguy268/ultimate-ocr-v4
- Herramienta de calibración: https://github.com/Gitguy268/lvw-calibrate
