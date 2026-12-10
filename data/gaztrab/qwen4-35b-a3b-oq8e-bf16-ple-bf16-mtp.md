# GazTrab/Qwen4-35B-A3B-oQ8e-BF16-PLE-BF16-MTP

## Resumen

Qwen4-35B-A3B-oQ8e-BF16-PLE-BF16-MTP es una compilacion en formato MLX del modelo Qwen4-35B-A3B de Qwen, preparada por el usuario GazTrab para ejecutarse en Apple Silicon mediante el motor oMLX. No se trata de un modelo entrenado desde cero, sino de un ensamblaje de pesos: toma la cuantizacion de 8 bits publicada por mlx-community y sustituye dos componentes (el embedding de n-gramas y la cabeza de prediccion multi-token) por los pesos originales en BF16 publicados por Qwen. El objetivo es preservar la precision original de esas dos partes sin disparar el consumo de memoria, apoyandose en la capacidad de oMLX de mantener el embedding de n-gramas en el SSD.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidades multimodales (image-text-to-text), orientado a generacion de texto, razonamiento y codigo. Segun los pesos reales del repositorio, el total de parametros asciende a 56.823.261.843, muy por encima de los 35B que sugiere el nombre, debido principalmente a la tabla de embedding de n-gramas de 20,48B de pesos que el modelo incorpora como mecanismo de recuperacion lexica.

La relevancia de esta ficha es practica: documenta una via concreta para ejecutar un modelo MoE multimodal de gran tamano en un Mac con 96 GB de memoria unificada, con velocidades medidas de generacion en torno a 46-57 tok/s y un pico de memoria de aproximadamente 38-39 GB cuando la descarga del embedding a SSD esta activada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), con embedding de n-gramas y cabeza MTP |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se han medido prompts de hasta 16.384 tokens) |
| Tipos de cuantizacion | Pesos principales en 8 bits (oQ8e); embedding de n-gramas y cabeza MTP en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con capacidades multimodales, que incluye un codificador de vision junto al modelo de lenguaje y la cabeza LM. Sobre esa arquitectura, Qwen incorpora dos componentes adicionales: un embedding de n-gramas (una tabla de consulta de 20,48B de pesos de la que cada token lee solo unas pocas filas) y una cabeza de prediccion multi-token (MTP) que genera borradores de los siguientes tokens para acelerar la decodificacion sin alterar la salida final.

Esta compilacion concreta no reentrena ni recuantiza nada: todos los tensores se copian byte a byte desde sus fuentes. Los pesos principales (modelo de lenguaje, cabeza LM y codificador de vision) provienen de la build de 8 bits de mlx-community; el embedding de n-gramas en BF16 procede de la build de mensaprodigy; y la cabeza MTP en BF16 es la version publicada por Qwen el 2026-12-07, que sustituyo a los primeros pesos MTP. El unico cambio en config.json consiste en eliminar las entradas que indicaban al cargador tratar esos dos componentes como de 8 bits, de modo que MLX los carga en BF16. El autor verifico la integridad mediante checksums sha256, tipos de dato y formas sobre una muestra de tensores y sobre el fichero completo model-00007-of-00013.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de gran tamano.
- Procesamiento de imagen y texto de entrada (pipeline image-text-to-text), gracias al codificador de vision incluido en los pesos principales.
- Generacion de codigo, evidenciada por el uso de prompts de codigo Python en las pruebas de rendimiento del autor.
- Decodificacion acelerada mediante la cabeza de prediccion multi-token (MTP), que no modifica la salida.
- Recuperacion lexica mediante embedding de n-gramas, que puede mantenerse en SSD para reducir el uso de memoria.
- Soporte de tool calling y de agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia de codigo en local sobre Apple Silicon: el modelo puede generar y completar codigo Python en un Mac con 96 GB, con velocidades de 46-57 tok/s y sin depender de servicios en la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Prototipado de aplicaciones multimodales: al aceptar imagen y texto de entrada, sirve para experimentar con descripcion de imagenes, respuesta a preguntas sobre documentos escaneados o analisis de capturas, todo en hardware de sobremesa.
- Evaluacion de modelos MoE de gran tamano sin GPU dedicada: investigadores que quieran estudiar el comportamiento de un MoE de ~57B parametros totales pueden desplegarlo en un unico equipo Apple en lugar de recurrir a clusters.
- Procesamiento de prompts largos en local: con prompts de hasta 16.384 tokens medidos y tiempos de primer token de 20,9 s, es viable para resumir documentos extensos o analizar ficheros de codigo grandes por lotes.
- Desarrollo de pipelines offline con oMLX: integrable en flujos de trabajo que requieran ejecucion determinista en local, aprovechando la carga desde disco en 37,9 s y el offload del embedding a SSD.
- Comparacion de precisiones en inferencia: util para medir el impacto real de mantener el embedding de n-gramas y la cabeza MTP en BF16 frente a su version de 8 bits, aunque el propio autor senala que esa mejora no se ha medido.
- Experimentacion con decodificacion MTP: permite estudiar en un equipo de consumo el efecto de la prediccion multi-token sobre el throughput sin alterar la salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor si aporta mediciones de velocidad y memoria en un Apple M3 Max con 96 GB, oMLX 0.8.6rc1 y SSD N-gram Offload activado, con generacion de 128 tokens tras el prompt indicado:

| Prompt (tokens) | Tiempo al primer token | Procesamiento de prompt | Generacion | Memoria MLX pico |
|---|---|---|---|---|
| 1.024 | 1,8 s | 580 tok/s | 46,0 tok/s | 38,4 GB |
| 4.096 | 5,7 s | 712 tok/s | 47,1 tok/s | 38,8 GB |
| 8.192 | 11,2 s | 733 tok/s | 57,3 tok/s | 39,1 GB |
| 16.384 | 20,9 s | 784 tok/s (dato truncado en la fuente) | no disponible | no disponible |

Tiempo de carga desde disco: 37,9 s (una sola ejecucion).

## Requisitos de hardware

- Memoria: con SSD N-gram Offload activado, los pesos en memoria son 37,1 GiB, frente a 36,3 GiB de la build de 8 bits; el pico medido de memoria MLX fue de 38,4-39,1 GB. Sin el offload, los pesos en memoria suben a 75,3 GiB.
- Almacenamiento: la descarga completa ocupa 80,8 GB (75,26 GiB); el embedding de n-gramas en BF16 ocupa 38,19 GiB en disco.
- GPU: el modelo esta disenado para Apple Silicon mediante MLX; el unico hardware probado es un Apple M3 Max con 96 GB. No hay datos de ejecucion en A100, H100 ni RTX 4090.
- GPU de consumo: no aplica en el sentido habitual (NVIDIA); en Apple Silicon requiere al menos 96 GB de memoria unificada segun la unica configuracion probada.
- Despliegue: unicamente oMLX (probado con 0.8.6rc1), con las opciones Trust Remote Code y SSD N-gram Offload activadas. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: tiempo al primer token de 1,8 s con prompt de 1.024 tokens y de 20,9 s con 16.384; generacion de 46,0 a 57,3 tok/s segun longitud de prompt.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Precision de pesos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GazTrab/Qwen4-35B-A3B-oQ8e-BF16-PLE-BF16-MTP | 56,82B | no disponible | 8 bits + BF16 parcial | apache-2.0 | Hugging Face, MLX/oMLX |
| mlx-community/Qwen4-35B-A3B-oQ8e-mtp | no disponible | no disponible | 8 bits (todo) | no disponible en la fuente | Hugging Face, MLX |
| mensaprodigy/Qwen4-35B-A3B-oQ5e-BF16-PLE-BF16-MTP | no disponible | no disponible | 5 bits + BF16 parcial | no disponible en la fuente | Hugging Face, MLX |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | BF16 original | no disponible en la fuente | Hugging Face |

## Limitaciones y advertencias

- Solo se ha ejecutado en oMLX y en un Mac con 96 GB; no hay validacion en otras configuraciones de hardware ni en otros motores de inferencia.
- El autor reconoce que no se ha medido si la mayor precision del embedding de n-gramas y de la cabeza MTP mejora la calidad de salida respecto a la build de 8 bits.
- Requiere activar Trust Remote Code, ya que el tokenizador y el formateo de chat ejecutan ficheros Python del repositorio; deben revisarse antes de habilitarlo.
- Si se desactiva el SSD N-gram Offload, el consumo de memoria se duplica aproximadamente (de 37,1 a 75,3 GiB), lo que puede impedir la ejecucion en equipos de 64 GB.
- Los pesos principales siguen cuantizados a 8 bits, por lo que persiste la perdida de precision inherente a esa cuantizacion en el modelo de lenguaje, la cabeza LM y el codificador de vision.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni comportamiento en contextos multilingues.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de las builds intermedias.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, por lo que no existe validacion comunitaria independiente.
- Los ficheros de pesos principales conservan la numeracion 05 a 12 de 13 de la build original, lo que puede confundir en la verificacion manual de descargas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GazTrab/Qwen4-35B-A3B-oQ8e-BF16-PLE-BF16-MTP
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build de 8 bits de mlx-community: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ8e-mtp
- Build de referencia de mensaprodigy: https://huggingface.co/mensaprodigy/Qwen4-35B-A3B-oQ5e-BF16-PLE-BF16-MTP
- Repositorio de oMLX: https://github.com/jundot/omlx
- Pull request del cuantizador oQe: https://github.com/jundot/omlx/pull/4930
