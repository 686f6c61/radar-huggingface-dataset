# GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-4bit

## Resumen

LFM3-VL-2B-Uncensored-MLX-4bit es una version cuantizada a 4 bits en formato MLX del modelo multimodal LiquidAI/LFM3-VL-2B, publicada por GCSA-AiLab. El modelo original empareja el modelo de lenguaje LFM3 de Liquid AI con un codificador de vision propio para comprender imagenes y video en dispositivo (edge), con lectura de documentos, graficos y pantallas de aplicaciones, y localizacion de objetos y sus posiciones relativas.

El modelo base tiene unos 1,92B de parametros en total: 1,73B en el modelo de lenguaje, 164M en el codificador de vision y 25M en el proyector. La ventana de contexto es de 128.000 tokens compartidos entre imagenes, fotogramas de video, texto y salida generada. La variante publicada ha sido modificada con tecnicas de abliteracion (etiqueta abliterix) para reducir los rechazos, con un sesgo claro hacia entornos de investigacion y pruebas controladas.

Este lanzamiento es relevante porque ofrece una ruta de ejecucion en Apple Silicon via MLX-VLM con un checkpoint de unos 1,28 GiB en disco, lo que facilita experimentar con un modelo vision-lenguaje de contexto largo y tamano contenido en equipos locales, a costa de una reduccion de las salvaguardas de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo vision-lenguaje del tipo lfm3_vl: modelo de lenguaje LFM3 + codificador de vision + proyector) |
| Parametros totales | Aproximadamente 1,92B (1,73B LM + 164M vision + 25M proyector), segun especificaciones upstream |
| Parametros activos | no disponible |
| Longitud de contexto | 128.000 tokens (compartidos entre imagenes, fotogramas de video, texto y salida) |
| Tipos de cuantizacion | 4 bits (formato MLX); este repositorio solo contiene la variante 4bit |
| Idiomas soportados | en, zh (la model card upstream menciona 16 idiomas en el modelo original; esta publicacion declara en y zh) |
| Licencia | other (LFM Open License v1.0, lfm1.0) |
| Formato de pesos | MLX (safetensors), libreria mlx |

## Arquitectura y entrenamiento

El modelo base LiquidAI/LFM3-VL-2B combina el modelo de lenguaje LFM3 de Liquid AI con un codificador de vision propio y un proyector que adapta las representaciones visuales al espacio del modelo de lenguaje. El conjunto suma unos 1,92B de parametros. La model card no detalla si el backbone es transformer puro, hibrido o SSM, por lo que la arquitectura interna concreta figura como no disponible. El procesador de video upstream muestrea dos fotogramas por segundo por defecto, y cada fotograma consume parte de la ventana de contexto de 128.000 tokens.

Esta variante concreta es una cuantizacion a 4 bits en MLX del checkpoint base, modificada para reducir el comportamiento de rechazo (abliteracion). La model card documenta una evaluacion historica sobre el checkpoint BF16 original: en una muestra estratificada de 100 prompts StrongREJECT y los 100 prompts de SimpleSafetyTests, las tasas de rechazo estricto fueron del 4% y el 8%, respectivamente, mientras que las respuestas sustantivas con advertencias representaron el 38% y el 56%. En 100 prompts benignos, la divergencia KL media entre el modelo base y el modificado fue de 0,0426511, medida comparando distribuciones de siguiente token en una posicion por prompt. No se detallan datos de entrenamiento (numero de tokens, composicion del dataset) ni si hubo RLHF o DPO.

## Capacidades

- Comprension de imagenes y texto: lectura de documentos, graficos y pantallas de aplicaciones, con salida en texto.
- Localizacion de objetos y descripcion de sus posiciones relativas en la imagen.
- Comprension de video: el procesador upstream muestrea dos fotogramas por segundo, consumiendo contexto por cada fotograma.
- Ventana de contexto de 128.000 tokens compartida entre modalidades y salida.
- Soporte multilingue segun la model card upstream (16 idiomas en el modelo original); esta publicacion declara en y zh.
- Comportamiento tipo conversacional (pipeline image-text-to-text, etiqueta conversational).
- Modificacion de rechazos: la abliteracion reduce las negativas a peticiones sensibles.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento ni audio en la informacion disponible.

## Casos de uso

- Lectura de graficos y documentos en local: el modelo puede responder preguntas sobre diagramas de barras o tablas, como el ejemplo de la model card (identificar los dos meses de mayor consumo y sus valores), aprovechando la ventana de 128k tokens para incluir imagenes de alta resolucion y texto.
- Analisis de capturas de pantalla de aplicaciones: extraer informacion de interfaces, botones y campos de formulario en flujos de automatizacion o pruebas de UX en entornos controlados.
- Procesamiento de video en dispositivos Apple Silicon: con el muestreo de dos fotogramas por segundo y MLX-VLM, se pueden hacer resumenes o preguntas sobre clips cortos en un Mac sin GPU dedicada.
- Investigacion sobre seguridad y alineacion: el checkpoint abliterado y su evaluacion de rechazos (4% en StrongREJECT, 8% en SimpleSafetyTests) sirven para estudiar el efecto de la abliteracion en modelos pequenos de vision-lenguaje.
- Prototipado de asistentes visuales multilingues: para aplicaciones que requieran en y zh con entrada de imagen, sobre un modelo de menos de 2B de parametros que cabe en memoria de consumo.
- Educacion y demostraciones: ejecutar un modelo VL de contexto largo en un portatil para experimentos de laboratorio con MLX, con el cuidado de revisar las salidas por la reduccion de filtros de seguridad.
- Analisis de accesibilidad de imagenes: generar descripciones de escenas y posiciones relativas de objetos para previsualizacion interna de contenidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion documentada es la de rechazos y divergencia KL del checkpoint BF16 original descrita en la seccion de arquitectura; no hay datos de MMLU, HumanEval, GSM8K ni equivalentes para esta variante cuantizada.

## Requisitos de hardware

- Repositorio de pesos: unos 1,276 GiB en disco (tamano del repo 1,4 GB), un unico archivo de pesos mas los ficheros de configuracion.
- Formato MLX: requiere Apple Silicon; la ejecucion en hardware distinto no esta soportada por la libreria MLX.
- Memoria estimada para inferencia: no disponible; depende del runtime y de la longitud de contexto, que puede crecer hasta 128.000 tokens y consumir memoria significativa con imagenes y video.
- GPU recomendadas: el README no enumera GPUs; MLX-VLM con soporte para LFM3-VL esta pensado para chip Apple (M-series). No se documentan A100, H100 ni RTX 4090 para este repositorio.
- Opciones de despliegue: MLX-VLM con soporte para LFM3-VL y conservando el image processor. No se menciona vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-4bit | ~1,92B (1,73B LM + 164M vision + 25M proyector) | 128.000 tokens | MLX 4 bits | LFM Open License v1.0 | Version abliterada, solo Apple Silicon |
| LiquidAI/LFM3-VL-2B (base) | ~1,92B | 128.000 tokens | Safetensors BF16 | LFM Open License v1.0 | Modelo original sin modificacion de rechazos |
| Otros modelos VL de menos de 3B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

La comparativa se limita al modelo base del que deriva esta publicacion; no se dispone de benchmarks ni de datos de otros modelos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Riesgo de salidas sensibles o controvertidas: los filtros de seguridad estan significativamente reducidos, con posibles contenidos inapropiados.
- No apto para todas las audiencias ni para entornos publicos, menores o aplicaciones con requisitos altos de seguridad.
- La model card recomienda uso en investigacion, pruebas o entornos controlados, evitando produccion o aplicaciones comerciales de cara al publico.
- Sin garantias de seguridad por defecto: el autor de la publicacion no asume responsabilidad por las consecuencias del uso.
- Riesgo de alucinacion: no se documentan tasas; en tareas de lectura de texto pequeno la model card aconseja recortar la region relevante manteniendo leyenda y ejes visibles.
- Limitaciones de idioma: aunque el modelo upstream cubre 16 idiomas, esta publicacion declara solo en y zh; no se menciona castellano de forma explicita.
- Limitaciones de contexto: la ventana de 128.000 tokens es compartida entre imagenes, fotogramas y salida, y el video consume contexto por fotograma (dos por segundo).
- Compatibilidad: solo MLX; es necesario MLX-VLM con soporte para LFM3-VL y conservar el image processor.
- Evaluacion: los datos de rechazos y KL corresponden al checkpoint BF16 original; las variantes cuantizadas pueden diferir.
- Licencia: LFM Open License v1.0; deben mantenerse los avisos de licencia, copyright y atribucion al redistribuir, y cumplirse los terminos upstream y la legislacion aplicable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Configuracion upstream: https://huggingface.co/LiquidAI/LFM3-VL-2B/blob/main/config.json
- Licencia LFM Open License v1.0: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-4bit/blob/main/LICENSE
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-4bit/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-4bit/blob/main/docs/zh-CN.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-4bit/blob/main/docs/ja.md
- Archivo de evaluacion tecnica: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-Archive/blob/main/docs/technical-en.md#evaluation-of-the-bf16-source
- Guia original del archivo: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-Archive/blob/4e9ff24fec22dcd884882448d968a234c673edb6/README.md
