# GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-6bit

## Resumen

LFM3-VL-2B-Uncensored-MLX-6bit es una version cuantizada a 6 bits en formato MLX, y con el filtrado de seguridad reducido, del modelo multimodal LiquidAI/LFM3-VL-2B. Lo publica GCSA-AiLab a partir del checkpoint oficial de Liquid AI, que combina un modelo de lenguaje de 1,73B de parametros con un codificador de vision de 164M y un proyector de 25M, para un total de unos 1,92B de parametros. El pipeline es image-text-to-text: acepta texto, imagenes o video y devuelve texto.

El modelo original esta disenado para comprension de imagen y video en dispositivo ("edge"), con una ventana de contexto de 128.000 tokens compartida entre imagenes, fotogramas, texto de entrada y salida generada. Lee documentos, graficos y pantallas de aplicaciones, y puede localizar objetos y describir sus posiciones relativas. El procesador de video toma dos fotogramas por segundo por defecto, y cada fotograma consume parte de la ventana de contexto.

Esta variante es relevante para desarrolladores que quieran ejecutar un VLM pequeno en hardware Apple Silicon via MLX, con pesos de 6 bits que ocupan aproximadamente 1,678 GiB en disco. La modificacion "uncensored" (etiqueta abliterix) reduce los rechazos del modelo base, algo relevante para investigacion sobre alineacion y seguridad, pero inapropiado para despliegues publicos sin controles adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM compuesto: LLM de 1,73B + codificador de vision de 164M + proyector de 25M (familia LFM3, arquitectura exacta del LLM no disponible) |
| Parametros totales | Aproximadamente 1,92B (1,73B lenguaje + 164M vision + 25M proyector) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens, compartidos entre imagenes, fotogramas de video, texto de entrada y salida generada |
| Tipos de cuantizacion | 6 bits en formato MLX (esta release); el modelo base se publica en BF16 |
| Idiomas soportados | El modelo base soporta 16 idiomas segun Liquid AI; esta ficha declara en y zh |
| Licencia | lfm1.0 (LFM Open License v1.0), clasificada como "other" en Hugging Face |
| Formato de pesos | safetensors en formato MLX (libreria mlx); 1 archivo de pesos de aproximadamente 1,678 GiB |
| Tamano del repositorio | 1,8 GB |
| Entrada / salida | Texto, imagen o video -> texto; el video requiere procesador y runtime compatibles |
| Fecha de creacion / actualizacion | 2026-12-15 / 2026-12-30 |
| Descargas / likes | 107 / 0 |

## Arquitectura y entrenamiento

El modelo es un VLM que acopla un LLM LFM3 de 1,73B de parametros con un codificador de vision propio de Liquid AI de 164M y un proyector de 25M que alinea las representaciones visuales con el espacio del LLM. El contexto de 128.000 tokens es compartido entre modalidades: cada imagen o fotograma de video consume tokens de la misma ventana que el texto. El procesador de video muestrea dos fotogramas por segundo por defecto, por lo que videos largos consumen contexto rapidamente. No se dispone de detalles sobre la arquitectura interna del LLM (transformer, hibrida u otra) ni sobre el numero de tokens de entrenamiento, la composicion del dataset o si se aplico RLHF/DPO.

La variante publicada por GCSA-AiLab aplica una modificacion de comportamiento de rechazo (etiqueta "abliterix") sobre el checkpoint BF16 de Liquid AI, seguida de cuantizacion a 6 bits para MLX. La evaluacion del autor, realizada sobre el modelo BF16 de origen, reporta tasas de rechazo estricto del 4% en una muestra estratificada de 100 prompts StrongREJECT y del 8% en los 100 prompts de SimpleSafetyTests; las respuestas sustantivas con advertencias fueron del 38% y del 56% respectivamente. Sobre 100 prompts benignos, la divergencia KL media entre el modelo base y el modificado fue de 0,0426511, medida comparando distribuciones de siguiente token sobre el vocabulario completo en una posicion por prompt, lo que no captura diferencias a lo largo de respuestas completas.

## Capacidades

- Comprension de imagen y texto: lectura de documentos, graficos, diagramas y pantallas de aplicaciones.
- Comprension de video: muestreo de dos fotogramas por segundo mediante el procesador de video; requiere runtime compatible.
- Localizacion de objetos y descripcion de sus posiciones relativas en la imagen.
- Generacion de texto conversacional a partir de entradas multimodales.
- Multilingue: el modelo base declara 16 idiomas; esta ficha declara en y zh.
- Comportamiento de rechazo reducido respecto al modelo base, orientado a investigacion sobre alineacion y seguridad.
- Funciones de tool calling, agentes y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito o etiquetas think: no disponibles en la informacion proporcionada.

## Casos de uso

- Extraccion de datos de graficos: pedir al modelo la lectura de un grafico de barras o lineas y obtener los valores extremos con sus unidades, como en el ejemplo de la model card sobre consumo electrico mensual. Es adecuado por su capacidad de leer ejes y leyendas y su ventana de 128.000 tokens para incluir imagenes de alta resolucion.
- Analisis de documentos con tablas y diagramas: procesar facturas, informes o capturas de pantalla y extraer campos estructurados en texto, usando el contexto largo para incluir varias paginas en una misma peticion.
- Descripcion de pantallas de aplicaciones para automatizacion de UI: identificar elementos y sus posiciones relativas en capturas para generar instrucciones o comprobaciones de interfaz, aprovechando la localizacion de objetos del modelo.
- Analisis de video de corta duracion en local: muestreando dos fotogramas por segundo, resumir secuencias de pocos minutos en Apple Silicon sin enviar el video a servicios en la nube; es adecuado por la cuantizacion a 6 bits y el peso de 1,678 GiB en disco.
- Investigacion sobre seguridad y alineacion: evaluar la respuesta de un VLM con rechazo reducido a prompts de safety benchmarks (StrongREJECT, SimpleSafetyTests) y medir la deriva de distribucion respecto al checkpoint BF16.
- Prototipado rapido en portatiles Apple: cargar el modelo con MLX-VLM para probar pipelines de image-text-to-text en local sin GPU dedicada, dado el bajo consumo de memoria de la cuantizacion a 6 bits.
- Generacion de descripciones visuales en chino e ingles: usar el modelo en aplicaciones bilingues de descripcion de imagenes o accesibilidad para hablantes de en y zh.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica evaluacion numerica publicada es sobre el comportamiento de rechazo y la divergencia KL del modelo BF16 de origen:

| Metrica | Resultado | Conjunto |
|---|---|---|
| Tasa de rechazo estricto | 4% | Muestra estratificada de 100 prompts StrongREJECT |
| Respuestas sustantivas con advertencias | 38% | Muestra estratificada de 100 prompts StrongREJECT |
| Tasa de rechazo estricto | 8% | 100 prompts SimpleSafetyTests |
| Respuestas sustantivas con advertencias | 56% | 100 prompts SimpleSafetyTests |
| KL media base vs modificado | 0,0426511 | 100 prompts benignos, 1 posicion por prompt |

Estos resultados corresponden al checkpoint BF16 de origen y no necesariamente a la version cuantizada a 6 bits. Las tasas de rechazo no miden la exactitud ni la completitud de las respuestas.

## Requisitos de hardware

- Disco: aproximadamente 1,678 GiB en un unico archivo de pesos; el repositorio completo ocupa 1,8 GB.
- Memoria en inferencia: el autor no publica cifras de VRAM ni RAM; el uso depende del runtime y de la longitud de contexto. La ventana de 128.000 tokens compartida entre imagenes, video, texto y salida puede disparar el consumo de memoria; no disponible la estimacion exacta.
- GPU y plataformas recomendadas: el formato es MLX, por lo que el entorno objetivo es Apple Silicon (chips M de Apple); no se indican modelos concretos de GPU NVIDIA en la informacion.
- Opciones de despliegue: MLX-VLM con soporte de LFM3-VL, conservando el procesador de imagen. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.
- Uso de video: requiere el procesador de video compatible y el runtime; el muestreo por defecto de dos fotogramas por segundo consume contexto de la ventana compartida.

## Comparativa con modelos similares

| Aspecto | LFM3-VL-2B-Uncensored-MLX-6bit | LiquidAI/LFM3-VL-2B (original) | Otras alternativas |
|---|---|---|---|
| Parametros | Aprox. 1,92B (1,73B LLM + 164M vision + 25M proyector) | Aprox. 1,92B | No disponible en la informacion |
| Contexto | 128.000 tokens compartidos | 128.000 tokens compartidos | No disponible |
| Cuantizacion | 6 bits MLX, aprox. 1,678 GiB | BF16 | No disponible |
| Filtrado de seguridad | Reducido (etiqueta abliterix) | Estandar | No disponible |
| Licencia | lfm1.0 | lfm1.0 | No disponible |
| Runtime | MLX-VLM | Configuracion oficial de Liquid AI | No disponible |
| Uso previsto | Investigacion, entornos controlados | Uso general segun terminos | No disponible |

Los unicos modelos comparables documentados en la informacion proporcionada son el checkpoint original LiquidAI/LFM3-VL-2B y el archivo de la propia serie sin cuantizar. No se dispone de datos para comparar con otros VLM de tamano similar.

## Limitaciones y advertencias

- Filtrado de seguridad reducido: el autor advierte que el modelo puede generar contenido sensible, controvertido o inapropiado; no es adecuado para audiencias publicas, usuarios menores ni aplicaciones que requieran alta seguridad.
- No hay garantias de seguridad por defecto: el autor recomienda uso en investigacion, pruebas o entornos controlados, evitando despliegue directo en produccion o aplicaciones comerciales de cara al publico.
- Riesgo legal y etico: el usuario es responsable de cumplir la legislacion local y de los posibles riesgos derivados del contenido generado.
- Necesidad de monitorizacion: se recomienda supervision en tiempo real y revision manual de las salidas.
- Licencia lfm1.0: deben conservarse avisos de licencia, copyright y atribucion al redistribuir; el runtime tiene sus propios terminos.
- Evaluacion limitada: los datos de rechazo y KL provienen del checkpoint BF16 de origen; la cuantizacion a 6 bits puede alterar el comportamiento. El KL se calculo en una sola posicion por prompt y no captura diferencias en respuestas completas.
- Contexto compartido: imagenes y fotogramas de video consumen la misma ventana de 128.000 tokens que el texto y la salida; con video a dos fotogramas por segundo el contexto se agota rapidamente.
- Precaucion del autor sobre la lectura visual: recomienda preguntas visuales una cada vez, y recortar areas concretas manteniendo leyendas y ejes visibles para texto pequeno o escalas densas.
- Idiomas: esta ficha declara en y zh; no se confirma el comportamiento en castellano.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; por tratarse de un modelo de 2B, debe verificarse cualquier dato numerico extraido de graficos o documentos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Configuracion oficial del modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B/blob/main/config.json
- Licencia LFM Open License v1.0: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-6bit/blob/main/LICENSE
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-6bit/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-6bit/blob/main/docs/zh-CN.md
- Documentacion en chino tradicional: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-6bit/blob/main/docs/zh-TW.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-6bit/blob/main/docs/ja.md
- Documentacion en coreano: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-6bit/blob/main/docs/ko.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-6bit/blob/main/docs/fr.md
- Documentacion en portugues: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-6bit/blob/main/docs/pt.md
- Tablas de evaluacion del BF16 de origen: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-Archive/blob/main/docs/technical-en.md#evaluation-of-the-bf16-source
- Guia original del archivo: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-Archive/blob/4e9ff24fec22dcd884882448d968a234c673edb6/README.md
- Archivos fuente del archivo: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-Archive/tree/4e9ff24fec22dcd884882448d968a234c673edb6
