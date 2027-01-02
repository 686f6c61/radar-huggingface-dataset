# Me-Daniel/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales con 3.000 millones activos por token, publicado por el usuario Me-Daniel en Hugging Face. El problema que resuelve es el despliegue de este modelo en equipos de consumo: las cuantizaciones permiten ejecutarlo en GPUs NVIDIA de 10 a 24 GB VRAM y en Macs con Apple Silicon de 16 a 32 GB de memoria unificada, cuando en precision original requeriria bastante mas memoria.

La particularidad tecnica de esta publicacion es el esquema de cuantizacion propio del autor, denominado DMix ("mixed by measured drift"), construido a partir de los tensores ajustados de Unsloth y con asignacion de bits guiada por mediciones de deriva. El modelo es multimodal (pipeline image-text-to-text) y se sirve con llama.cpp, que lee una tabla de n-gramas de 20.000 millones de parametros desde el SSD mientras mantiene las 40 capas en la GPU.

Su relevancia actual radica en que, con solo 3.000 millones de parametros activos, ofrece rendimiento de un modelo de 35B en hardware modesto, y la actualizacion del 1 de enero de 2027 del archivo de 11,8 GB mejora la velocidad de lectura de prompts largos en tarjetas NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE); 40 capas, de las cuales cada cuarta usa atencion dispersa y las otras 30 atencion lineal |
| Parametros totales | 35B (56.376.690.560 parametros segun metadatos del Hub, incluyendo la tabla de n-gramas de 20B) |
| Parametros activos | 3B |
| Longitud de contexto | Hasta 64K documentos en configuracion medida (32K comun; 64K con `--no-mmproj` en 16 GB) |
| Tipos de cuantizacion | DMix-IQ1_S (9,7 GB), DMix-IQ2_XXS (11,8 GB), DMix-IQ2_XS (12,9 GB), DMix-IQ2_M (15 GB), DMix-IQ4_XS (20 GB); mmproj en Q8_0 (0,6 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos. Las 40 capas se reparten en atencion lineal en 30 de ellas y atencion dispersa en cada cuarta capa, lo que reduce el coste computacional. Junto al modelo se incluye una tabla de n-gramas de 20.000 millones de parametros que llama.cpp lee desde el almacenamiento SSD en lugar de mantenerla en memoria de GPU, manteniendo los embeddings de tokens (0,5 GB) en memoria de CPU. La parte del modelo que se ejecuta en GPU ocupa aproximadamente 14,3 GB (pesos de las capas).

La cuantizacion de Me-Daniel parte de los tensores ajustados publicados por Unsloth y aplica el metodo DMix, que coloca los bits segun mediciones de deriva sobre texto de validacion. Los archivos se dividen en dos partes: el archivo principal (9,7, 11,8, 12,9, 15,3 o 20,5 GB) con lo que se ejecuta en GPU, y un segundo archivo identico de 11,5 GB con la tabla de n-gramas. Para multimodalidad se requiere un tercer archivo `mmproj-Qwen4-35B-A3B-Q8_0.gguf` de 0,6 GB, compartido entre todas las tallas. El autor indica que cada cuantizacion queda entre un 2,7% y un 3,6% mas cerca del modelo original que su equivalente de Unsloth a igual memoria de GPU. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno con modo de razonamiento activado por defecto mediante etiquetas think.
- Procesamiento de imagenes: acepta fotos, capturas de pantalla y graficos, y responde preguntas sobre ellos (pipeline image-text-to-text).
- Razonamiento y resolucion de problemas en modo thinking.
- Ejecucion local con llama.cpp con soporte para Qwen4 a partir de la build b12973.
- Muestreo recomendado para modo thinking: temperatura 1.0, top-p 0.95, top-k 20.
- Compatibilidad de endpoints (`endpoints_compatible` en los tags del Hub).
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente conversacional local en portatiles con GPU de 10-16 GB: con las cuantizaciones IQ1_S o IQ2_XS el modelo cabe en una RTX 3080 o RTX 4060 manteniendo 32K de contexto, lo que permite conversaciones prolongadas sin enviar datos a la nube.
- Analisis de capturas de pantalla y documentacion visual en el escritorio: el lector de imagenes (`mmproj`) permite preguntar a un modelo local sobre capturas de error, graficos o esquemas con un coste adicional de aproximadamente 0,9 GiB de memoria.
- Resumen y preguntas sobre codigo en equipos Apple Silicon: en un Mac de 24 GB con el archivo de 15 GB (IQ2_M) se puede mantener un asistente de programacion con prompt extenso, datos y privacidad total al no salir del equipo.
- Generacion local en entornos sin conexion: en investigacion de campo o auditoria de seguridad, el modelo corre en una sola GPU de 24 GB con el archivo IQ4_XS (20 GB) y 32K de contexto, algo util para analizar registros o documentos largos.
- Servidor de inferencia de bajo coste con llama-server: el modo servidor expone una API compatible con endpoints y permite atender peticiones desde aplicaciones internas, con un rendimiento medido de hasta 135 tokens/s en una L40S.
- Prototipado de aplicaciones multimodales: dado que el componente visual es un unico archivo Q8_0 compartido entre todas las cuantizaciones, se puede desarrollar y probar aplicaciones de vision-lenguaje en un equipo de desarrollo modesto antes de desplegar el modelo completo en produccion.
- Educacion e investigacion con presupuesto limitado: permite a estudiantes e investigadores experimentar con un MoE de 35B/3B en una RTX 3060 de 12 GB (archivo IQ2_XXS, 16K de contexto, lector de imagenes en CPU).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de rendimiento proporcionados por el autor son:

| Metrica | Valor |
|---|---|
| Calidad DMix-IQ1_S (9,7 GB) frente a UD-IQ1_S de Unsloth | +3,2% mas cerca del original |
| Calidad DMix-IQ2_XXS (11,8 GB) frente a UD-IQ2_2_XXS | +2,8% mas cerca del original (en codigo y libros) |
| Calidad DMix-IQ2_XS (12,9 GB) frente a UD-IQ2_XS | +3,2% mas cerca del original |
| Calidad DMix-IQ2_M (15 GB) frente a UD-IQ2_M | +3,6% mas cerca del original |
| Calidad DMix-IQ4_XS (20 GB) frente a UD-IQ4_XS | +2,7% mas cerca del original |
| Velocidad en L40S (archivo 11,8 GB) | 135 tokens/s con todas las capas de expertos en GPU; 18 tokens/s con las ultimas cuatro en CPU |
| Mejora de lectura de prompts largos (archivo 11,8 GB, actualizacion 1 de enero) | 1,9 veces mas rapido en RTX 4090 con la version de llama.cpp probada |

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + KV cache + buffers, medidos con llama.cpp en CUDA y Mac):
  - GPU NVIDIA de 10 GB (RTX 3080): archivo IQ1_S, 9,9 GiB a 32K (demasiado ajustado con pantalla); 9,2 GiB a 16K con KV cache q8_0.
  - GPU NVIDIA de 12 GB (RTX 3060 12 GB, RTX 4070): archivo IQ2_XXS, 11,2 de 12 GiB a 16K con KV cache q8_0 y lector de imagenes en CPU; a 32K requiere 10,8 GiB con las ultimas cuatro capas de expertos en CPU (18 frente a 135 tokens/s en L40S).
  - GPU NVIDIA de 16 GB: archivo IQ2_XS con 13,1 de 16 GiB a 32K, 13,9 a 64K; archivo IQ2_M (15 GB) con 15,1 de 16 GiB sin pantalla, 13,9 con las ultimas cuatro capas de expertos en CPU.
  - GPU NVIDIA de 24 GB: archivo IQ4_XS, 20,0 de 24 GiB.
  - Mac con 16 GB: archivo IQ1_S, aproximadamente 9,4 de 10,7 GiB disponibles para GPU.
  - Mac con 24 GB: archivo IQ2_M, 14,4 de 16 GiB; para contexto mas largo, IQ2_XS con 12,4 de 16 GiB.
  - Mac con 32 GB: archivo IQ4_XS, 19,3 de 21,3 GiB.
- El lector de imagenes anade aproximadamente 0,9 GiB; encaja con IQ2_XS en GPU de 16 GB a 32K y con IQ4_XS en sus maquinas; IQ2_M en Mac de 24 GB queda ajustado (15,3 de 16 GiB); IQ2_XXS en GPU de 12 GB lo mantiene en CPU (`--no-mmproj-offload`); IQ2_M en GPU de 16 GB e IQ1_S en GPU de 10 GB o Mac de 16 GB son solo texto (`--no-mmproj`).
- En Mac la GPU solo recibe parte de la memoria del sistema por defecto, lo que explica las cifras "de 16 GiB" o "de 21,3 GiB".
- Opciones de despliegue: llama.cpp (build b12973 o posterior) con `llama-server`, modo `-hf` para descarga directa; los archivos son GGUF, por lo que pueden usarse con otros runners compatibles con GGUF, aunque el autor solo documenta llama.cpp.
- Seleccion de archivo segun maquina (descarga total en la tercera columna del README): GPU 10 GB / Mac 16 GB: 9,7 GB (21,9 GB); GPU 12 GB: 11,8 GB (24,0 GB); GPU 16 GB: 12,9 GB (25,1 GB); Mac 24 GB: 15 GB (27,5 GB); GPU 24 GB / Mac 32 GB: 20 GB (32,6 GB). Todos incluyen la parte de imagenes de 0,6 GB.
- Latencia y throughput: 135 tokens/s a 18 tokens/s en L40S segun el reparto de capas; mejora de 1,9 veces en lectura de prompts largos en RTX 4090 con la actualizacion del archivo de 11,8 GB. No hay mas datos de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|---|
| Me-Daniel/Qwen4-35B-A3B-GGUF (DMix) | 35B + 20B tabla n-gramas | 3B | 32K-64K | Apache 2.0 | Entre 2,7% y 3,6% mas cerca del original que Unsloth a igual memoria de GPU | Hugging Face, llama.cpp |
| unsloth/Qwen4-35B-A3B-GGUF (UD, referencia del autor) | 35B + 20B tabla n-gramas | 3B | 32K-64K | Apache 2.0 | Base de comparacion del autor (valores de deriva inferiores segun el autor) | Hugging Face |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B + 20B tabla n-gramas | 3B | no disponible | Apache 2.0 | Original; requiere mas memoria que las cuantizaciones | Hugging Face |

El autor afirma que el archivo de 11,5 GB con la tabla de n-gramas es identico entre las cinco tallas de Me-Daniel y los archivos de Unsloth, por lo que ambos proyectos comparten ese componente. No se dispone de comparativas con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Las cuantizaciones de baja precision (IQ1_S, IQ2_XXS) degradan la calidad respecto al modelo original; el autor solo reporta distancias de deriva, no benchmarks de tarea.
- No hay informacion sobre sesgos del modelo en la documentacion disponible.
- No se dispone de datos sobre idiomas soportados, por lo que el comportamiento multilingue no se puede garantizar a partir de esta ficha.
- Las configuraciones marcadas como "tight" (IQ1_S en GPU de 10 GB o Mac de 16 GB; IQ2_XXS en GPU de 12 GB; IQ2_M en Mac de 24 GB) exigen cerrar otras aplicaciones y pueden fallar al iniciar; el autor sugiere reducir el contexto o usar `-c 8192`.
- Algunas combinaciones de archivo y maquina son solo para texto: IQ1_S en GPU de 10 GB o Mac de 16 GB, e IQ2_M en GPU de 16 GB requieren `--no-mmproj`.
- El cuello de botella de la tabla de n-gramas leida desde SSD implica que el rendimiento depende del almacenamiento; con capas de expertos en CPU el throughput cae drasticamente (18 tokens/s frente a 135 tokens/s en el caso medido).
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar las condiciones de la licencia del modelo base Qwen4-35B-A3B, ya que la publicacion es una cuantizacion derivada.
- Se requiere llama.cpp b12973 o posterior con soporte de Qwen4; versiones anteriores no cargaran los archivos.
- El modo thinking esta activado por defecto, lo que incrementa el consumo de tokens de salida y la latencia si no se ajusta.
- No se dispone de informacion sobre el procedimiento de cuantizacion detallado (calibracion, dataset de deriva) ni sobre posibles diferencias entre cuantizaciones en tareas especificas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Me-Daniel/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones de Unsloth (referencia de comparacion): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio de llama.cpp (necesario build b12973 o posterior): https://github.com/ggml-org/llama.cpp
