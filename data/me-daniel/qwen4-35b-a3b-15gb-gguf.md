# Me-Daniel/Qwen4-35B-A3B-15GB-GGUF

## Resumen

Repositorio de cuantizaciones GGUF del modelo Qwen4-35B-A3B, publicado por el usuario Me-Daniel bajo licencia Apache 2.0. Se trata de un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales con 3.000 millones activos, orientado a conversacion e inferencia de imagen-texto, adaptado para ejecutarse en GPU de consumo y Apple Silicon mediante llama.cpp. La cuantizacion propia del autor, denominada DMix, se construye a partir de los tensores ya ajustados de Unsloth y redistribuye los bits alli donde se midio mayor impacto.

La relevancia actual de este repositorio radica en su enfoque de memoria: la tabla de n-gramas de 20.000 millones de parametros (11,5 GB) se lee desde el SSD y no ocupa VRAM, de modo que las cuatro variantes (9,7, 12,9, 15 y 20 GB) consumen la misma memoria de GPU que sus equivalentes de Unsloth pero quedan entre un 2,7 % y un 3,6 % mas cerca del modelo original en texto de validacion. Ademas se ha anadido soporte de lectura de imagenes mediante el proyector `mmproj`.

El metadato del Hub declara 56.376.690.560 parametros y un tamano de repositorio de 145,2 GB, con 33.006 descargas y 4 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atencion hibrida: 40 capas, 1 de cada 4 con atencion dispersa y las otras 30 con atencion lineal |
| Parametros totales | 56.376.690.560 segun metadatos del Hub; el autor describe el modelo como 35B de MoE mas una tabla de n-gramas de 20B |
| Parametros activos | 3.000 millones |
| Longitud de contexto | Hasta 64.000 tokens (las tablas del autor llegan a 64K; los comandos de ejemplo usan 32.768) |
| Tipos de cuantizacion | DMix-IQ1_S (9,7 GB), DMix-IQ2_XS (12,9 GB), DMix-IQ2_M (15 GB), DMix-IQ4_XS (20 GB); archivo de tabla de n-gramas de 11,5 GB; proyector `mmproj-Qwen4-35B-A3B-Q8_0.gguf` (0,6 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de tipo mezcla de expertos con 40 capas y atencion hibrida: una de cada cuatro capas emplea atencion dispersa y las 30 restantes atencion lineal, lo que reduce el coste del contexto largo. Se describe como un MoE con 3.000 millones de parametros activos por token, al que se anade una tabla de n-gramas de 20.000 millones de parametros (11,5 GB) que llama.cpp lee desde el SSD en lugar de residente en memoria de video. El token embedding (0,5 GB) permanece en memoria de CPU.

Las cuantizaciones DMix se generan a partir de los tensores ajustados publicados por Unsloth y reorganizan la precision de los bits segun mediciones propias de impacto por tensor. No se dispone de datos sobre el procedimiento de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la informacion proporcionada. Si se documenta soporte de decodificacion especulativa mediante `--spec-type draft-mtp` en llama.cpp, y la presencia de un modo de razonamiento (thinking mode) activado por defecto, con muestreo recomendado `--temp 1.0 --top-p 0.95 --top-k 20`.

## Capacidades

- Generacion de texto y conversacion multi-turno con modo de razonamiento (thinking mode) activo por defecto.
- Inferencia de imagen-texto: lectura de fotografias, capturas de pantalla y graficos mediante el proyector `mmproj`, cargado automaticamente con `-hf` o desactivado con `--no-mmproj`.
- Capacidades textuales de razonamiento y programacion, verificadas indirectamente por los resultados reportados en LiveCodeBench (problemas de dificultad media).
- Soporte de decodificacion especulativa con `draft-mtp` en llama.cpp.
- Compatible con endpoints (`endpoints_compatible`) y con plantillas Jinja (`--jinja`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y de agentes: no documentado en la informacion proporcionada.

## Casos de uso

- Asistente local en portatiles Apple Silicon de 16 GB a 24 GB: el archivo DMix-IQ1_S o DMix-IQ2_XS se ejecuta con llama-server usando el backend Metal, ocupando entre 9,4 y 12,4 GiB de los 10,7 a 16 GiB disponibles, lo que permite un asistente conversacional privado sin conexion.
- Generacion y revision de codigo en estaciones de trabajo con GPU de 16 GB a 24 GB: el modelo resuelve aproximadamente el 67 % de los problemas de dificultad media de LiveCodeBench con la cuantizacion de 15 GB, frente al 64 % del original, integrándose en editores o pipelines locales.
- Analisis de capturas de pantalla y graficos en soporte tecnico: el proyector mmproj permite adjuntar una imagen y formular preguntas sobre ella desde la interfaz web de llama-server, con un sobrecoste de unos 0,9 GiB de VRAM.
- Procesamiento de documentos largos en GPU de 16 GB: con el archivo DMix-IQ2_XS y --no-mmproj se alcanzan 64.000 tokens de contexto, adecuado para resumenes o preguntas sobre informes extensos.
- Ejecucion con desbordamiento a CPU en GPU de 10 GB: el archivo de 9,7 GB con las cuatro ultimas capas de expertos en CPU (`-ot "blk\.(36|37|38|39)\.ffn_(gate|up|down)_exps\.=CPU"`) permite 16.000 tokens de contexto en una RTX 3080.
- Decodificacion acelerada en produccion local: el uso de `--spec-type draft-mtp` reduce la latencia de generacion sin necesidad de un modelo borrador independiente.
- Servicio privado en entornos con Flash Storage limitado: la tabla de n-gramas compartida entre los cuatro tamanos evita descargas repetidas y permite cambiar de cuantizacion sin volver a bajar los 11,5 GB de la tabla.

## Benchmarks y rendimiento

| Prueba | Original | 15 GB (DMix-IQ2_M) | 9,7 GB (DMix-IQ1_S) | Unsloth equivalente |
|---|---|---|---|---|
| LiveCodeBench (problemas medios) | 64 % | 67 % | 51 % | No disponible |
| Deriva frente al original en texto de validacion | Referencia | 3,6 % mas cerca que UD-IQ2_M | 2,6 veces la deriva del archivo de 15 GB | Referencia de comparacion |

El autor reporta tambien las mejoras relativas frente a cada archivo de Unsloth al mismo consumo de memoria de GPU: 3,2 % en el archivo de 9,7 GB frente a UD-IQ1_S, 3,2 % en el de 12,9 GB frente a UD-IQ2_XS, 3,6 % en el de 15 GB frente a UD-IQ2_M y 2,7 % en el de 20 GB frente a UD-IQ4_XS. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada a 32K de contexto, solo texto: 9,9 GiB (archivo de 9,7 GB), 13,1 GiB (12,9 GB), 15,1 GiB (15 GB) y 20,0 GiB (20 GB). El archivo de 12,9 GB llega a 13,9 GiB a 64K.
- Proyector de imagen: unos 0,9 GiB adicionales con cualquiera de los archivos; el archivo de 15 GB sobre un Mac de 24 GB queda justo (unos 15,3 de 16 GiB).
- GPU recomendadas: RTX 3080 de 10 GB (solo texto, 9,7 GB con cuatro capas de expertos en CPU y 16K), GPU NVIDIA de 16 GB (12,9 GB con pantalla o 15 GB sin pantalla), GPU NVIDIA de 24 GB (20 GB, DMix-IQ4_XS).
- Apple Silicon: Mac de 16 GB (9,7 GB), Mac de 24 GB (15 GB; 12,9 GB para contexto largo) y Mac de 32 GB (20 GB, unos 19,3 de 21,3 GiB).
- Caben en GPU de consumo; el autor advierte que en 10 GB o en un Mac de 16 GB conviene valorar modelos mas pequenos a mas bits por peso, como MiniCPM5-15B-A2.5B (8,1 GB) o Inkling 2 Mini (8,9 GB).
- Despliegue: llama.cpp con soporte de Qwen4 (build b12973 o posterior) mediante `llama-server -hf`; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles; si se documenta la opcion de decodificacion especulativa MTP para reducir latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Me-Daniel Qwen4-35B-A3B-15GB-GGUF | 35B MoE (3B activos) + tabla de n-gramas de 20B | Hasta 64K | Apache 2.0 | Hugging Face, llama.cpp | DMix propia; 67 % en LiveCodeBench medio con 15 GB |
| Unsloth Qwen4-35B-A3B-GGUF | 35B MoE (3B activos) | No disponible | Apache 2.0 | Hugging Face | UD-IQ1_S, UD-IQ2_XS, UD-IQ2_M, UD-IQ4_XS; mismas necesidades de VRAM, entre 2,7 % y 3,6 % menos fieles al original segun el autor |
| Me-Daniel MiniCPM5-15B-A2.5B-8GB-GGUF | 15B MoE (2,5B activos) | No disponible | No disponible | Hugging Face | Archivo de 8,1 GB, unos 8,6 GiB de buffers a 32K; alternativa para GPU de 10 GB |
| Me-Daniel Inkling-2-Mini-Metal-GGUF | No disponible | No disponible | No disponible | Hugging Face | Archivo de 8,9 GB; alternativa para Mac de 16 GB |

## Limitaciones y advertencias

- Las cuantizaciones de 1 a 2 bits del archivo de 9,7 GB degradan de forma notable la calidad: deriva unas 2,6 veces mas que el archivo de 15 GB y cae al 51 % en LiveCodeBench medio frente al 64 % del original.
- Los pesos de expertos en cuantizaciones IQ tan bajas pueden producir alucinaciones y errores de razonamiento mas frecuentes; el modo thinking activado por defecto no los elimina.
- Sesgos conocidos del modelo base no documentados en la informacion disponible.
- Idiomas soportados no disponibles; el rendimiento fuera de los idiomas previstos por Qwen no esta verificado.
- Aunque la licencia es Apache 2.0, el modelo base debe cumplir tambien sus propios terminos; no se detallan restricciones adicionales.
- La tabla de n-gramas se lee desde el SSD: el rendimiento depende de la velocidad del almacenamiento y del espacio libre (11,5 GB por copia).
- Requiere llama.cpp b12973 o posterior, y el muestreo recomendado es `--temp 1.0 --top-p 0.95 --top-k 20`; otros valores pueden degradar la calidad.
- En Mac, el GPU solo recibe por defecto parte de la memoria unificada; con unos 1,1 GB mas de memoria de GPU conviene usar el siguiente tamano de Unsloth.
- El archivo de 15 GB en GPU de 16 GB y el de 9,7 GB en GPU de 10 GB o Mac de 16 GB estan pensados solo para texto: deben ejecutarse con `--no-mmproj`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Me-Daniel/Qwen4-35B-A3B-15GB-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones de referencia Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Alternativa MiniCPM5-15B-A2.5B: https://huggingface.co/Me-Daniel/MiniCPM5-15B-A2.5B-8GB-GGUF
- Alternativa Inkling 2 Mini: https://huggingface.co/Me-Daniel/Inkling-2-Mini-Metal-GGUF
