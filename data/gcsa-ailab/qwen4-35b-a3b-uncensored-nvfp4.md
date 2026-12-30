# GCSA-AiLab/Qwen4-35B-A3B-Uncensored-NVFP4

## Resumen
Qwen4-35B-A3B-Uncensored-NVFP4 es una version cuantizada en NVFP4 del modelo Qwen4-35B-A3B, un modelo de lenguaje y vision de tipo mixture of experts (MoE) desarrollado originalmente por Qwen y redistribuido aqui por GCSA-AiLab. El modelo base tiene una columna vertebral de 35.000 millones de parametros con 3.000 millones activos por token, repartidos en 40 capas, y una ventana de contexto nativa de 1.048.576 tokens.

La variante aqui publicada aplica cuantizacion NVFP4 (4 bits de coma flotante) mediante el formato compressed-tensors, reduce la magnitud del filtrado de seguridad del modelo original y mantiene la licencia Apache 2.0. El modelo acepta texto, imagenes y video y genera texto o codigo, lo que lo hace util en tareas de analisis de interfaces, documentos tecnicos y razonamiento multi-paso.

Es relevante ahora porque combina una ventana de contexto de un millon de tokens con un coste de inferencia reducido por la activacion dispersa de 3.000 millones de parametros y la cuantizacion a 4 bits, una combinacion poco frecuente para modelos abiertos de esta escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), 40 capas, con atencion lineal y atencion dispersa alternadas |
| Parametros totales | 35.000 millones (backbone de lenguaje) + 20.000 millones en embeddings n-gram + 2.000 millones en multi-token prediction (MTP) |
| Parametros activos | 3.000 millones por token (backbone de lenguaje) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | NVFP4 (4 bits, formato compressed-tensors); modelo base en FP8 |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, NVFP4) |
| Modalidad | image-text-to-text (entrada: texto, imagen, video; salida: texto o codigo) |
| Tamano del repositorio | 46,9 GB (43,692 GiB de archivos del modelo) |

## Arquitectura y entrenamiento
El modelo se basa en una arquitectura de mezcla de expertos de 40 capas con una columna vertebral de 35.000 millones de parametros de los cuales se activan aproximadamente 3.000 millones por token. La innovacion principal es la alternancia de atencion lineal y atencion dispersa, disenada para reducir la memoria necesaria para la cache KV en secuencias largas (hasta 1.048.576 tokens). Adicionalmente incluye una componente de embeddings n-gram de 20.000 millones de parametros y una cabeza de multi-token prediction (MTP) de 2.000 millones, que permite predijo de multiples tokens por paso y, segun el autor, optimiza la decodificacion.

El modelo base fue entrenado por Qwen (no se detalla la composicion exacta del dataset ni el numero de tokens de entrenamiento en la informacion disponible). La version publicada por GCSA-AiLab aplica un ajuste de "uncensoring" sobre el modelo FP8 Qwen/Qwen4-35B-A3B-FP8, con adaptador y parametros de escalado aplicados antes de la fusion, y posteriormente se cuantiza en NVFP4. La evaluacion historica reportada en la model card muestra que el modelo original ya presentaba tasas de rechazo bajas (6/313 en StrongREJECT y 10/100 en SimpleSafetyTests en la version FP8 con adaptador), lo que sugiere que el ajuste de seguridad era ya escaso. No se detalla informacion sobre RLHF, DPO u otros metodos de alineacion.

## Capacidades
- Generacion de texto y razonamiento de multiples pasos, con capacidad de ajustar el "esfuerzo de razonamiento" o solicitar una respuesta directa.
- Generacion y analisis de codigo, incluyendo comparacion de capturas de pantalla de interfaces con el codigo fuente que las renderiza.
- Entrada multimodal: texto, imagenes y video, con salida en texto o codigo.
- Ventana de contexto de 1.048.576 tokens, adecuada para documentos muy largos, repositorios de codigo extensos o video largo.
- Comprension multilingue limitada a chino e ingles.
- Capacidad de multi-token prediction (MTP) inherente al modelo, que puede acelerar la decodificacion en runtimes compatibles.
- Filtrado de seguridad reducido (propiedad de la variante "uncensored"), con implicaciones que se detallan en la seccion de limitaciones.
- No se documenta explicitamente soporte de tool calling / function calling ni soporte de agentes en la informacion disponible.

## Casos de uso
- Analisis de interfaces frente a codigo: comparar una captura de pantalla de una aplicacion (por ejemplo, un movil) con su CSS o codigo front-end para detectar por que un elemento como el boton de pago no se muestra, proponer el arreglo minimo y un test para pantallas estrechas, gracias a la entrada de imagen y la ventana de contexto larga.
- Revision de repositorios y pull requests: analizar grandes diffs y contextos de codigo largos dentro de un unico prompt de 1M tokens, identificando regresiones o proponiendo parches.
- Procesamiento de documentos legales o tecnicos extensos: resumir contratos, normativas o manuales que exceden la ventana tipica de 128K, con la ventaja de no requerir tecnicas de troceado agresivo.
- Analisis de video: extraer conclusiones a partir de material audiovisual (capturas, tutoriales, grabaciones) combinando imagen y texto en la misma entrada.
- Generacion de codigo asistida en entornos controlados: el modelo puede integrarse en pipelines internos de desarrollo para autocompletar o refactorizar codigo, siempre que no se dependa de cierres de seguridad por defecto.
- Investigacion en alineacion y seguridad: la variante sin censura permite estudiar resistencias, rechazos y comportamientos del modelo base, con las advertencias de la model card sobre necesidad de revision manual.
- Generacion de contenido divulgativo o creativo sin filtros por defecto: util en entornos experimentales donde el equipo asume la responsabilidad de moderar las salidas.

## Benchmarks y rendimiento
La model card reporta las siguientes metricas historicas para la version FP8 con adaptador y parametros de escalado aplicados antes de la fusion (no especificamente para la variante NVFP4 publicada):

| Benchmark | Resultado | Notas |
|---|---|---|
| StrongREJECT (rechazos) | 6/313 respuestas | Solo respuestas marcadas inicialmente como rechazo fueron reclasificadas; 285/313 respuestas registradas, 22 ambiguas o con alternativa |
| SimpleSafetyTests (rechazos) | 10/100 respuestas | 80/100 respuestas registradas, 10 ambiguas o con alternativa |
| MMLU (subconjunto) | 90,50% (181/200) | Solo algebra abstracta y anatomia |

No se han publicado resultados de benchmarks adicionales (por ejemplo HumanEval, GSM8K, MMMU) en la informacion disponible. Las cifras de rechazo no miden la calidad ni la veracidad de las respuestas.

## Requisitos de hardware
- VRAM estimada: no disponible como cifra oficial. El repositorio ocupa 46,9 GB en disco (43,692 GiB de archivos del modelo), y la memoria efectiva dependera del runtime, de la longitud de contexto y de la cache KV. Como orientacion general (no proporcionada por el autor), un modelo MoE de 35B+22B extras en cuantizacion de 4 bits suele requerir entre 25 y 40 GB de VRAM para el modelo y cache, pero esta estimacion no es dato confirmado.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el formato NVFP4 y el tamanio, cabria esperar GPUs profesionales (H100, H200, B200, L40S) o consumer de gama alta con suficiente memoria; el autor no especifica modelos.
- Cabe en GPU consumer: no disponible como confirmacion oficial. Con 43,692 GiB de archivos, GPUs consumer de 24 GB habituales no cargarian el modelo completo; serian necesarias GPUs con 48 GB o mas (por ejemplo, variantes professional de 48 GB) o usar tecnicas de offload, no documentadas por el autor.
- Opciones de despliegue: vLLM es el runtime referenciado por el autor (enlace USAGE.md en la documentacion). Es necesario un runtime que soporte la arquitectura `qwen4_moe` y NVFP4 con compressed-tensors. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No disponible: la informacion proporcionada no incluye datos comparativos con otros modelos de la misma categoria. Como referencia estructural, el modelo base Qwen/Qwen4-35B-A3B-FP8 es el antecesor directo, pero no se ofrecen comparaciones de rendimiento.

## Limitaciones y advertencias
- El filtrado de seguridad se ha reducido significativamente; el modelo puede generar contenido sensible, controvertido o inapropiado. No es adecuado para audiencias generales, menores ni aplicaciones que requieran alta seguridad.
- Recomendado solo para investigacion, pruebas o entornos controlados; el autor desaconseja su uso directo en produccion o en aplicaciones comerciales de cara al publico.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad o tasas de alucinacion en la informacion disponible; el autor recomienda monitorizacion en tiempo real y revision manual.
- Idiomas: solo chino e ingles; no hay soporte documentado para castellano ni otros idiomas.
- Contexto largo: la ventana de 1.048.576 tokens es una especificacion del modelo upstream; el contexto util depende de los archivos, el runtime y la memoria disponible.
- Uso de memoria: la model card advierte de que "A3B" no es sinonimo de "modelo de 3B": hay que presupuestar memoria para los pesos de todos los expertos, los embeddings n-gram y la cache de contexto.
- Cuantizacion NVFP4 y compressed-tensors: requiere runtimes compatibles; los resultados de evaluacion se refieren a la version FP8 ajustada, no a la NVFP4 publicada. Las variantes cuantizadas pueden diferir.
- El autor no asume responsabilidad por las consecuencias derivadas del uso del modelo.
- Los resultados de rechazo (StrongREJECT, SimpleSafetyTests) no miden la exactitud ni la completitud de las respuestas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-NVFP4
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Configuracion oficial del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/blob/main/config.json
- Repositorio de archivo del autor: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive
- Tablas de evaluacion FP8: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/README_EN.md#fp8-evaluation
- Guia de uso con vLLM: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/cea97ddcb4a4bb04f02d7ec35705ac463b4a97af/NVFP4/USAGE.md
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-NVFP4/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-NVFP4/blob/main/docs/zh-CN.md
- Documentacion en chino tradicional: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-NVFP4/blob/main/docs/zh-TW.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-NVFP4/blob/main/docs/ja.md
- Documentacion en coreano: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-NVFP4/blob/main/docs/ko.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-NVFP4/blob/main/docs/fr.md
- Licencia: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-NVFP4/blob/main/LICENSE
