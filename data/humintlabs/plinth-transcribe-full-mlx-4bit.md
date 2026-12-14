# humintlabs/plinth-transcribe-full-mlx-4bit

## Resumen

Plinth Transcribe Full MLX 4-bit es una conversión cuantizada del modelo de reconocimiento automático del habla Cohere Transcribe 2.0, desarrollado originalmente por Cohere y Cohere Labs y adaptado a formato MLX por Humint Labs. El modelo resuelve la transcripción de audio a texto con soporte para marcas de tiempo a nivel de palabra, y su principal valor reside en que permite ejecutar un sistema ASR multilingüe en hardware de Apple Silicon mediante el framework MLX, sin necesidad de GPU dedicadas ni de infraestructura en la nube.

La conversión aplica cuantización de 4 bits con esquema affine y tamaño de grupo 64, generada con mlx-audio 0.6.10 a partir del commit `48365bd792a8542f8a833ee468c261106a9dc80d` del repositorio upstream. El repositorio ocupa 1,6 GB y contiene los pesos en safetensors junto con el tokenizer, el processor y un tokenizer de alineación específico para las marcas de tiempo. No se ha realizado ningún ajuste fino sobre los pesos originales: la única modificación es la cuantización, documentada en el archivo de configuración.

El modelo cubre 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino) y se distribuye bajo licencia Apache 2.0. Su relevancia actual radica en la combinación de un modelo ASR multilingüe con una ruta de despliegue local en macOS, lo que facilita prototipado y procesamiento de audio sin dependencia de servicios externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR; la model card no detalla la arquitectura interna) |
| Parametros totales | no disponible (la model card remite a la del modelo upstream) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, affine, group size 64 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con index de pesos |

## Arquitectura y entrenamiento

La model card de esta conversión no describe la arquitectura interna del modelo base ni los detalles de su entrenamiento; únicamente indica que se trata de Cohere Transcribe 2.0 y remite a la documentación upstream para esa información. Lo que sí está documentado es el proceso de conversión: los pesos originales se cuantizaron a 4 bits con esquema affine y grupo de 64 mediante mlx-audio 0.6.10, se omitió el archivo de escalas de calibración fp8 (`fp8_scales.safetensors`, que no contiene parámetros del modelo) y se añadieron el índice de pesos, la model card, el `NOTICE` y la `LICENSE`. No hubo ajuste fino ni modificación del tokenizer o del processor, que se mantienen tal como los suministra el autor original.

El repositorio incluye un tokenizer de alineación separado (`alignment_tokenizer/`) que da soporte a la funcionalidad de marcas de tiempo por palabra. La model card no aporta datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO, por lo que esos aspectos deben consultarse en la documentación del modelo upstream.

## Capacidades

- Transcripción de audio a texto (speech-to-text) en 14 idiomas.
- Generación de marcas de tiempo a nivel de palabra mediante el tokenizer de alineación incluido.
- Modos de transcripción configurables: la API de ejemplo acepta `transcript_mode="clean"`, lo que sugiere distintos formatos de salida.
- Selección explícita de idioma en la llamada de generación (`language="en"`).
- Ejecución local en Apple Silicon mediante MLX, sin dependencia de servicios en la nube.
- Procesamiento de archivos de audio (la API recibe una ruta a un `.wav`).
- No se documentan capacidades de tool calling, agentes, visión ni audio generativo.

## Casos de uso

- Transcripción de reuniones y notas de voz en local: el modelo puede procesar grabaciones en el dispositivo con MLX, lo que evita enviar audio confidencial a servicios externos y resulta adecuado para equipos que trabajan con material sensible.
- Subtitulado con sincronización: gracias a las marcas de tiempo por palabra, se pueden generar subtítulos alineados temporalmente para vídeo en cualquiera de los 14 idiomas soportados.
- Investigación cualitativa: transcripción de entrevistas en varios idiomas (por ejemplo, español, francés y alemán) para su posterior análisis, con la ventaja de mantener los datos en la máquina del investigador.
- Prototipado rápido en macOS: desarrolladores que quieran validar una idea de producto basada en ASR pueden cargar el modelo con `mlx_audio.stt.load` y obtener resultados sin configurar GPUs ni contenedores.
- Accesibilidad: generación de transcripciones de contenido audiovisual para personas con discapacidad auditiva, con marcas de tiempo que permiten navegar el texto sincronizado con el audio.
- Archivado y búsqueda de audio: transcripción por lotes de un archivo de grabaciones para indexarlas y hacerlas consultables por texto, aprovechando el soporte multilingüe para corpus mixtos.
- Preprocesamiento de datos para pipelines de NLP: conversión de corpus de audio a texto antes de tareas posteriores de análisis, resumen o clasificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la evaluación del modelo upstream y advierte de que la cuantización puede alterar salidas individuales respecto a los pesos originales.

## Requisitos de hardware

- El repositorio pesa 1,6 GB, lo que da una referencia del espacio en disco necesario; la model card no especifica VRAM ni memoria unificada requerida.
- Diseñado para Apple Silicon con MLX; no se documentan requisitos para GPU NVIDIA ni CUDA.
- No se indica si cabe en GPU de consumo; el formato MLX está orientado a memoria unificada de chips Apple (series M).
- Despliegue mediante la librería `mlx-audio` (versión 0.6.10 usada en la conversión); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- No se proporcionan datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Plinth Transcribe Full MLX 4-bit (este) | ASR, conversión MLX | 14 | 4 bits affine, group 64 | Apache 2.0 | Hugging Face, MLX |
| CohereLabs/cohere-transcribe-2.0 | ASR original | 14 | fp8 (escalas de calibración) | Apache 2.0 | Hugging Face |
| Whisper (variantes de OpenAI) | ASR | multilingüe | múltiples (incl. GGUF, MLX) | MIT / Apache 2.0 según variante | Hugging Face, múltiples runtimes |

La comparación con Whisper se ofrece como referencia de categoría; no se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 4 bits puede modificar salidas concretas respecto a los pesos originales; los resultados varían según idioma, acento y condiciones de grabación, tal como advierte la model card.
- No se documentan sesgos conocidos del modelo en la información disponible.
- Riesgo de alucinación en pasajes de audio con ruido o solapamientos no cuantificado en la model card.
- La licencia Apache 2.0 cubre el repositorio, pero los nombres y marcas de Cohere no están licenciados bajo dicha licencia; el `NOTICE` recoge la atribución.
- El uso previsto se limita a Apple Silicon con MLX; no es directamente portable a otros runtimes sin conversión adicional.
- No se especifican límites de duración de audio ni de contexto; conviene validar el comportamiento con grabaciones largas antes de usarlo en producción.
- La model card no detalla la arquitectura ni el entrenamiento, por lo que la evaluación técnica profunda requiere consultar el repositorio upstream.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/humintlabs/plinth-transcribe-full-mlx-4bit
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Contacto del autor: plinth@humintlabs.com.au
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
