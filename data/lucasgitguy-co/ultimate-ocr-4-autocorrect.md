# Lucasgitguy-co/Ultimate-OCR-4-Autocorrect

## Resumen

Ultimate-OCR-4-Autocorrect es un modelo de vision-lenguaje especializado en el reconocimiento de escritura manuscrita (OCR) que, en una sola pasada, devuelve el texto corregido ortografica, gramatical y tipograficamente. Lo desarrolla el usuario independiente Lucasgitguy-co como un ajuste fino (fine-tuning) de su propio Ultimate-OCR-4, que a su vez parte de la familia Qwen3.5 (arquitectura qwen3_5 segun los tags de Hugging Face). El problema que resuelve es concreto: los transcriptores OCR de manuscritos devuelven el texto tal cual, con las faltas y frases torpes que el autor escribio a mano; este modelo entrega directamente una version legible sin alterar nombres, numeros ni el orden de las frases.

El modelo tiene 852.985.920 parametros (unos 853 millones) y un repositorio de 1,7 GB en formato safetensors. Se entreno mediante LoRA de rango 16 sobre las capas de lenguaje del modelo base, fusionada despues en los pesos, con un total de 4.850 ejemplos en una unica pasada. La licencia es Apache 2.0.

Es relevante ahora porque demuestra una alternativa practica a la cascada habitual (un OCR seguido de un LLM corrector): el modelo integrado supera a la cascada en chrF (90,5 frente a 88,6) y reduce la tasa de numeros alterados (7,4% frente a 9,1%), con un unico modelo y una unica inferencia. Su ventana de contexto y sus idiomas soportados no estan documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (tag qwen3_5; base Ultimate-OCR-4, derivado de Qwen3.5) |
| Parametros totales | 852.985.920 (unos 853 M) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; existen repositorios GGUF, MLX y OpenVINO |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (original); GGUF, MLX y OpenVINO en repositorios separados |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de tipo image-text-to-text (pipeline de Hugging Face) construido sobre Ultimate-OCR-4, que a su vez emplea la arquitectura etiquetada como qwen3_5. El ajuste fino se realizo sobre las capas de lenguaje con un LoRA de rango 16, fusionado posteriormente en los pesos, en una sola GPU Modal A10G. El conjunto de entrenamiento consta de 4.850 ejemplos: 1.329 bloques GNHK de 2 a 4 lineas manuscritas consecutivas (vistos dos veces cada uno), 980 parrafos manuscritos IAM, y 1.212 campos de formulario FUNSD con sus etiquetas intactas (una cuarta parte de la mezcla). Los objetivos de correccion los genero Qwen3.5-9B de forma greedy con un prompt fijo, aplicando filtros de rechazo: se descartaba una reescritura si cambiaba algun numero, si desaparecia una palabra capitalizada en medio de una linea o si la longitud se salia del rango 60-150% del original. De los 2.659 textos, 2.461 conservaron la reescritura completa, 34 solo la correccion ortografica y 164 quedaron sin cambios.

La innovacion principal es la integracion del OCR y la correccion en un unico pase, evitando la latencia y la perdida de informacion de una cascada de dos modelos. Los campos FUNSD se incluyen especificamente para que fechas, codigos y nombres de campo vuelvan tal cual, sin reescritura.

## Capacidades

- Reconocimiento de escritura manuscrita (handwriting OCR) sobre recortes de pocas lineas hasta parrafos completos.
- Correccion ortografica, gramatical y de puntuacion en la misma pasada que la transcripcion.
- Suavizado de frases torpes o rotas, manteniendo el significado y el orden de las frases.
- Preservacion de nombres, numeros, fechas y codigos (tasa de discrepancia numerica del 7,4% en el conjunto de test).
- Tratamiento de campos de formulario impresos sin reescritura (3,34% CER en 200 campos FUNSD).
- Mantenimiento de elementos de lista y encabezados en lineas propias.
- Interfaz conversacional (tag conversational) y pipeline image-text-to-text.
- Compatibilidad con el mismo prompt que Ultimate-OCR-4, por lo que los scripts existentes funcionan sin cambios.
- No se documentan capacidades de tool calling, agentes, audio, vision general ni modo thinking.

## Casos de uso

- Digitalizacion de notas manuscritas de campo: el modelo lee bloques de 2 a 4 lineas de cuadernos reales y devuelve texto corregido listo para archivar, evitando una revision manual de faltas.
- Procesamiento de formularios escaneados: gracias al entrenamiento con FUNSD, extrae fechas, codigos y nombres de campo sin alterarlos, adecuado para digitalizacion administrativa donde la exactitud de los identificadores es critica.
- Archivado de correspondencia y diarios personales: al corregir la puntuacion y suavizar frases rotas, el texto resultante es legible para busqueda y lectura posterior sin perder el contenido original.
- Preprocesado para pipelines de NLP: la salida corregida reduce el ruido antes de tareas posteriores como analisis de sentimiento o extraccion de entidades sobre documentos manuscritos.
- Transcripcion de apuntes academicos o de reunion: los parrafos IAM del entrenamiento cubren escritura continua, por lo que encaja en la conversion de apuntes a texto estructurado con listas y encabezados en lineas separadas.
- Despliegue en entornos con recursos limitados: con unos 853 M de parametros y variantes GGUF, MLX y OpenVINO, puede ejecutarse en portatiles y equipos sin GPU dedicada para digitalizacion personal.
- Sustitucion de la cascada OCR + LLM: reduce a una sola inferencia el flujo de dos modelos, con mejor chrF (90,5 frente a 88,6) y menor tasa de numeros alterados, lo que simplifica la infraestructura.

## Benchmarks y rendimiento

Conjunto de test: 200 bloques GNHK de test y 150 parrafos IAM con escritores no vistos en entrenamiento. La referencia es la version corregida por Qwen3.5-9B del transcrito humano. chrF va de 0 a 100, mas alto es mejor.

| Sistema | chrF vs referencia corregida | chrF vs transcrito original | Discrepancia numerica |
|---|---:|---:|---:|
| Ultimate-OCR-4, sin correccion | 85,6 | 87,7 | 9,1% |
| Cascada: Ultimate-OCR-4 + Qwen3.5-9B | 88,6 | 84,0 | 9,1% |
| Ultimate-OCR-4-Autocorrect | 90,5 | 88,6 | 7,4% |

| Subconjunto | Sin correccion | Cascada | Autocorrect |
|---|---:|---:|---:|
| GNHK (200 bloques), chrF vs referencia corregida | 80,3 | 84,6 | 85,5 |
| IAM (150 parrafos), chrF vs referencia corregida | 87,3 | 89,9 | 92,1 |

Datos adicionales: la cascada corrige el 86% de las palabras que Qwen3.5-9B cambio en los transcritos verdaderos, mientras que Autocorrect corrige el 62%; aun asi, Autocorrect queda mas cerca de las referencias porque lee mejor y cambia menos de lo que ya era correcto. En 200 campos FUNSD impresos, CER del 3,34% (Ultimate-OCR-4: 3,49%).

## Requisitos de hardware

- VRAM estimada para inferencia: con unos 853 M de parametros, en fp16 requiere aproximadamente 1,7 GB de pesos mas memoria para el procesador de vision y activaciones; en cuantizacion de 8 bits baja a cerca de 1 GB y en 4 bits a unos 0,5 GB (estimaciones a partir del tamano del repositorio, no publicadas por el autor).
- GPU recomendadas: el autor entreno en una Modal A10G (24 GB), suficiente de sobra; cualquier GPU con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090) puede ejecutar el modelo en fp16.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 4-8 GB de VRAM, especialmente con las variantes GGUF cuantizadas.
- Opciones de despliegue: transformers (torch 2.14.0, torchvision 0.29.0, transformers 5.25.0 segun la model card), llama.cpp/Ollama mediante el repositorio GGUF, MLX para Apple Silicon y OpenVINO para CPU Intel.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ultimate-OCR-4-Autocorrect | 853 M | no disponible | OCR manuscrito + correccion en un pase | Apache 2.0 | HF (safetensors, GGUF, MLX, OpenVINO) |
| Ultimate-OCR-4 | no disponible | no disponible | OCR manuscrito literal | Apache 2.0 | HF |
| Cascada Ultimate-OCR-4 + Qwen3.5-9B | 853 M + 9 B | no disponible | OCR seguido de correccion por LLM | Apache 2.0 | requiere dos modelos |
| Qwen3.5-9B | 9 B | no disponible | LLM general usado como corrector | Apache 2.0 | HF |

La comparativa se limita a los sistemas evaluados por el autor en la model card; no se dispone de datos de otros modelos OCR comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sigue leyendo mal la escritura dificil, y un error de lectura puede convertirse en una palabra erronea con aparente seguridad: en un bloque de test escribio "Took part in the show and told" por "Took part in show and tell", y en otro leyo "11/17" como "1/17".
- Tasa de discrepancia numerica del 7,4%: aunque menor que la cascada, sigue habiendo riesgo de alterar cifras, fechas o codigos en produccion.
- Corrige menos faltas individuales que la cascada (62% frente a 86% de las palabras cambiadas por Qwen3.5-9B en los transcritos verdaderos).
- Las referencias de evaluacion las genero Qwen3.5-9B, lo que favorece su propio estilo de redaccion; conviene comparar tambien contra el transcrito original (tercera columna de la tabla).
- El modelo esta pensado para recortes de pocas lineas hasta un parrafo; el rendimiento en documentos de pagina completa o en texto impreso denso no esta documentado.
- Los idiomas soportados no estan indicados; el entrenamiento se basa en GNHK e IAM, mayoritariamente en ingles, por lo que el comportamiento en castellano u otras lenguas no esta garantizado.
- El dataset IAM es solo para investigacion no comercial, aunque no se redistribuye en el repositorio; el resto de fuentes (GNHK, FUNSD) tienen sus propias condiciones recogidas en el NOTICE.
- La licencia del modelo es Apache 2.0, pero el uso comercial debe respetar las condiciones de los datos de entrenamiento y del modelo base.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect
- Modelo base Ultimate-OCR-4: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4
- Version GGUF: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect-GGUF
- Version MLX: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect-MLX
- Version OpenVINO: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect-OpenVINO
- Qwen3.5-9B (generador de los objetivos de correccion): https://huggingface.co/Qwen/Qwen3.5-9B
- Codigo, scripts de entrenamiento y evaluacion: https://github.com/Gitguy268/ultimate-ocr-v4
- Dataset GNHK page-level: https://huggingface.co/datasets/radhakrishnadeshpande/gnhk-pagelevel
- Dataset IAM paragraphs: https://huggingface.co/datasets/vklinhhh/iam_paragraph
- Dataset FUNSD: https://huggingface.co/datasets/nielsr/funsd
