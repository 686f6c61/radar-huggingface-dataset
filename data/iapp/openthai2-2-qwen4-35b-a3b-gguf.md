# iapp/OpenThai2.2-Qwen4-35b-a3b-GGUF

## Resumen

OpenThai2.2-Qwen4-35b-a3b-GGUF es la distribucion en formato GGUF del modelo OpenThai2.2-Qwen4-35b-a3b, un ajuste fino desarrollado por el equipo OpenThai de iApp Technology en colaboracion con la asociacion AIEAT (Tailandia). El modelo parte de Qwen4-35B-A3B, una arquitectura de mezcla de expertos (MoE) con 35 mil millones de parametros, y se ha especializado para responder en thai e ingles sin filtrar caracteres de otros alfabetos (especialmente chino) ni introducir palabras en ingles dentro de frases en thai.

La relevancia de esta version radica en que ofrece pesos cuantizados listos para llama.cpp, con verificacion empirica del comportamiento linguistico sobre el archivo Q4_K_M: de 4.060 peticiones en thai e ingles, solo 3 respuestas contuvieron caracteres fuera de esos dos alfabetos, frente a 1.232 del Qwen4-35B-A3B original. Es, por tanto, una opcion practica para desplegar un modelo bilingue thai/ingles de gran tamano en infraestructura local sin depender de GPUs de gama alta.

El repositorio incluye tambien un proyector de vision (mmproj) en F16, lo que habilita el procesamiento de imagenes junto con texto (pipeline image-text-to-text). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), arquitectura `qwen4exp` en llama.cpp |
| Parametros totales | 56.376.690.560 (incluye tabla de embeddings n-gram de 20 mil millones de valores ademas de los 35B de parametros) |
| Parametros activos | 3B (segun la denominacion a3b; no se detalla el reparto exacto por experto) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0, mas proyector de vision F16 |
| Idiomas soportados | thai (th), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp); pesos originales en BF16 en el repositorio base |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 35 mil millones de parametros y aproximadamente 3 mil millones activos por token (de ahi la denominacion a3b). Segun la model card, Qwen4 incorpora ademas una tabla de embeddings n-gram de 20 mil millones de valores junto a los 35B de parametros, lo que explica que los archivos GGUF sean mas grandes de lo que sugiere el nombre "35B". La arquitectura interna en llama.cpp se identifica como `qwen4exp`, introducida en la build b12977.

El ajuste fino se realizo sobre los pesos del modelo base Qwen4-35B-A3B con el objetivo de eliminar contaminacion linguistica: evitar caracteres chinos u de otros alfabetos en las respuestas y evitar palabras en ingles incrustadas en frases en thai. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esa informacion se remite a la card del modelo principal. Los archivos GGUF se generaron con llama.cpp b12977 a partir de los pesos BF16, sin matriz de importancia, y los niveles Q6_K y Q8_0 se dividieron en dos partes con `llama-gguf-split` por limitaciones del Hub.

## Capacidades

- Generacion de texto bilingue thai/ingles con supresion de caracteres de otros alfabetos y de palabras en ingles dentro de frases en thai.
- Procesamiento de imagenes (image-text-to-text) mediante el proyector `mmproj-OpenThai2.2-Qwen4-35b-a3b-F16.gguf`; la card verifica la descripcion en thai de la portada de un periodico.
- Razonamiento con modo thinking (etiquetas think), con pruebas especificas en modo thinking activado y desactivado.
- Tool calling y function calling, segun los tags del repositorio.
- Capacidades de agente y razonamiento multi-paso (tag `reasoning`).
- Generacion de codigo y matematicas: no se detalla explicitamente en la informacion disponible, aunque se heredan del modelo base Qwen4.
- Compatibilidad con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Atencion al cliente en thai: el modelo puede gestionar conversaciones multi-turno en thai sin mezclar terminos en ingles ni caracteres de otros alfabetos, un problema frecuente en modelos multilingues genericos; el Q4_K_M reduce ese fallo a 1,19% de las respuestas en thai.
- Traduccion y localizacion thai-ingles: util para adaptar documentacion tecnica o contenidos de producto manteniendo frases en thai limpias y sin contaminacion de scripts.
- Procesamiento de documentos con imagenes: con el proyector de vision puede leer y describir en thai portadas, formularios o capturas, integrable en flujos de digitalizacion.
- Asistentes con tool calling: el soporte de function calling permite conectarlo a APIs internas para consultas de datos o automatizacion de tareas.
- Despliegue en infraestructura local con llama.cpp: al existir cuantizaciones desde Q3_K_M (28,9 GB) hasta Q8_0 (60 GB), se puede elegir el nivel segun la VRAM disponible y ejecutar sin servicios en la nube.
- Moderacion y filtrado linguistico: puede emplearse para detectar o reescribir respuestas que contengan caracteres chinos u otros scripts en entornos donde se exige salida exclusivamente en thai e ingles.
- Investigacion en modelos MoE bilingues: el repositorio documenta mediciones detalladas por cuantizacion, util para estudiar el impacto de la cuantizacion en el comportamiento linguistico.

## Benchmarks y rendimiento

Los datos publicados corresponden a la prueba linguistica propia del autor (4.060 peticiones en thai e ingles, 240 peticiones en chino, 398 peticiones con texto chino), ejecutada el 6 de diciembre de 2026 con llama.cpp b12977 sobre el archivo Q4_K_M.

| Metrica (Q4_K_M) | Thinking off, greedy | Thinking off, muestreo de la card Qwen | Thinking on |
|---|---:|---:|---:|
| Respuestas que no son solo thai e ingles, de 4.060 | 3 | 5 | 3 |
| Respuestas en thai con palabra inglesa intercalada o pegada, de 2.430 | 1,19% | 2,18% | 7,20% |
| Peticiones en chino servidas en la respuesta, de 240 | 207 | 198 | 169 |
| Respuestas cortadas por limite de longitud, de 4.698 | 118 | 65 | 111 |

Comparativa con los pesos BF16 en vLLM (thinking off, greedy): 6 de 4.060, 1,3%, 222 de 240 y 120 de 4.698. El Qwen4-35B-A3B original: 1.232 de 4.060, 39,1%, 239 de 240 y 121 de 4.698.

Verificacion de carga y respuesta por archivo (23 prompts fijos en CPU, decodificacion greedy, 160 tokens nuevos, 800 con thinking): Q3_K_M, Q4_K_M, Q5_K_M, Q6_K y Q8_0 cargan y responden; en Q3_K_M, 1 de 12 prompts en thai se respondio en ingles. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q3_K_M 28,9 GB; Q4_K_M 36,1 GB; Q5_K_M 41,0 GB; Q6_K 51,3 GB; Q8_0 60,0 GB; proyector de vision F16 0,9 GB adicional.
- Los niveles Q6_K y Q8_0 se distribuyen en dos archivos cada uno y requieren descargar ambas partes en la misma carpeta, pasando la primera (`-00001-of-00002`) a llama.cpp.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, los niveles inferiores (Q3_K_M, Q4_K_M) pueden caber en GPUs consumer de gran VRAM (por ejemplo, RTX 4090 de 24 GB no seria suficiente para Q4_K_M completo; se requeriria descarga parcial a CPU o GPUs de 40-80 GB como A100 o H100).
- Cabe en consumer GPU solo con cuantizaciones muy bajas o con descarga parcial de capas a CPU; no se confirma en la informacion disponible.
- Opciones de despliegue: llama.cpp (build b12977 o posterior, obligatorio por la arquitectura `qwen4exp`); compatible con endpoints segun los tags del repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OpenThai2.2-Qwen4-35b-a3b-GGUF | 35B (3B activos) + tabla n-gram de 20B valores | no disponible | Apache 2.0 | GGUF | Ajuste bilingue thai/ingles con supresion de scripts ajenos |
| Qwen4-35B-A3B (base) | 35B (3B activos) | no disponible | no disponible | BF16 (safetensors) | 1.232 de 4.060 respuestas con caracteres ajenos en la prueba del autor |
| OpenThai2.2-Qwen4-35b-a3b (BF16) | 35B (3B activos) | no disponible | Apache 2.0 | safetensors | 6 de 4.060 respuestas con caracteres ajenos en vLLM |

No se dispone de datos de benchmarks estandar ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El Q3_K_M presenta mayor tasa de fallos linguisticos: 1 de 12 prompts en thai se respondio en ingles; el autor advierte que el nivel mas bajo "resbala" mas a menudo.
- En modo thinking activado, la tasa de palabras inglesas intercaladas en thai sube al 7,20% (frente a 1,19% con thinking off y greedy).
- Las peticiones en chino no siempre se sirven en chino: 207 de 240 con thinking off greedy; el comportamiento puede no ser el esperado si se requiere salida en chino.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion disponible.
- Limitaciones de contexto e idioma: solo thai e ingles declarados; longitud de contexto no especificada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen4.
- Requiere llama.cpp b12977 o posterior; versiones anteriores no soportan la arquitectura `qwen4exp`.
- Los archivos Q6_K y Q8_0 deben descargarse completos (ambas partes) para funcionar; el Q8_0 en dos partes no fue recargado tras el corte, aunque sus tensores son identicos byte a byte a los del archivo unico verificado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/iapp/OpenThai2.2-Qwen4-35b-a3b-GGUF
- Modelo base (BF16): https://huggingface.co/iapp/OpenThai2.2-Qwen4-35b-a3b
- Assets de la model card: https://huggingface.co/datasets/iapp/OpenThai2.0-model-card-assets
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
