# Luke6allo/Qwen4-35B-A3B-Unbound-EXL3-16GB

## Resumen

Qwen4-35B-A3B-Unbound-EXL3-16GB es una cuantizacion EXL3 de 16 GB del modelo Qwen4-35B-A3B-Unbound, una version "abliterated" (sin capa de rechazo) del modelo Qwen4-35B-A3B de Alibaba Cloud. El trabajo de cuantizacion lo firma Luke6allo y se apoya en el modelo base de nokeep (nokeep.ai), que a su vez deriva del modelo original de Qwen. El objetivo es claro: hacer que un modelo MoE de 35 000 millones de parametros totales, con vision y ventana de contexto de 128k-256k, quepa y funcione en una unica GPU de 16 GB de VRAM.

La arquitectura es un transformer de mezcla de expertos (MoE) con 35B parametros totales y 3B parametros activos por token (de ahi el sufijo A3B). Incorpora un cabezal MTP (multi-token prediction) de fecha 2026-12-07 ya integrado en los pesos, torre de vision y embeddings por capa en BF16. La cuantizacion EXL3 usa una media de 2,92 bits por peso (bpw) en el decodificador, 6 bpw en el cabezal LM y capas densas, y conserva la torre de vision en BF16.

Es relevante para quien quiera desplegar un modelo grande con capacidades multimodales y contexto largo en hardware de consumo, concretamente en una AMD Radeon RX 9070 XT de 16 GB mediante vLLM con el backend exl3rocm. El modelo esta publicado bajo licencia Apache-2.0, aunque hereda las advertencias de seguridad del modelo abliterated original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con MTP y torre de vision |
| Parametros totales | 35B (35 000 millones) |
| Parametros activos | 3B (3 000 millones por token) |
| Longitud de contexto | 128k-256k (131 072 y 262 144 tokens en los perfiles medidos) |
| Tipos de cuantizacion | EXL3 (2,92 bpw decodificador, 6 bpw cabezal LM y capas densas, 3/5/7 bpw cabezal MTP, BF16 en embeddings por capa y torre de vision) |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors EXL3 (shards cuantizados + `ngram_embedding.safetensors` BF16) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 35B parametros totales y 3B activos, lo que permite un coste computacional por token propio de un modelo de 3B pese a la capacidad de representacion de 35B. La cuantizacion EXL3 asigna bits de forma no uniforme: 27 capas de expertos MoE con tuplas (3,3,3) y 13 capas con (2,2,3), resultando en una media de 2,92 bpw. El cabezal LM y las capas densas se mantienen a 6 bpw, y el cabezal MTP integrado se cuantiza a 3/5/7 bpw. Los embeddings por capa (PLE) se conservan en BF16 crudo en un fichero de 38,15 GiB que se mapea en memoria via page cache del sistema.

El proceso de cuantizacion se realizo con ExLlamaV3 v1.7.1 usando codebook `mcg`, `out_scales: auto`, hessiano escalado (`--scaled_hessian`), `-mae 0.01` y calibracion de 250 x 2048 muestras. La innovacion tecnica principal es la integracion del cabezal MTP 2026-12-07 directamente en los pesos, sin necesidad de empalme separado, lo que habilita decodificacion especulativa MTP-2 (dos tokens por paso). La torre de vision se conserva en BF16 y se transmite desde RAM del host, mientras que las hiper-conexiones (`hc_up`/`hc_down`) se convierten a INT8 al cargar mediante `exl3rocm`. No se dispone de informacion sobre el numero de tokens de entrenamiento ni la composicion del dataset original en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (etiquetas think), con temperatura recomendada de 0,90 dentro del bloque de razonamiento y 0,6 para la respuesta final.
- Capacidades de vision: pipeline image-text-to-text con torre de vision en BF16, apto para tareas multimodal imagen-texto.
- Generacion de codigo: el perfil medido reporta 231,4 tok/s en tareas de codigo.
- Capacidades multilingues en ingles, chino y otros idiomas.
- Decodificacion especulativa MTP-2 con tasa de aceptacion medida del 76,15 % (83,6 % en posicion 0, 68,7 % en posicion 1), equivalente a 2,52 tokens por paso.
- Soporte de contexto largo con cache de prefijos: 92,6 % de acierto de cache en 66 turnos de agente, con 23 turnos entre 100k y 200k tokens.
- Compatibilidad con vLLM mediante `--tokenizer-mode hf` y con ExLlamaV3.
- No se menciona explicitamente soporte de tool calling o function calling en la informacion disponible.

## Casos de uso

- Asistencia en escritorio con GPU de consumo: el modelo cabe en una RX 9070 XT de 16 GB dejando ~950 MiB para aplicaciones de escritorio en el perfil de 256k, o ~1 GiB en el de 128k, lo que permite ejecutar un asistente local multimodal sin depender de la nube.
- Analisis de documentos largos con vision: gracias a la ventana de 128k-256k y a la torre de vision, se pueden procesar informes con imagenes y texto extenso en una sola pasada, manteniendo el contexto completo.
- Agentes multi-turno: el 92,6 % de acierto de cache de prefijos en 66 turnos y la decodificacion MTP-2 lo hacen adecuado para bucles de agente con prompts largos repetidos, reduciendo el coste de reprocesamiento.
- Generacion de codigo en local: con 231,4 tok/s en tareas de codigo y contexto largo, sirve para autocompletado y refactorizacion en entornos de desarrollo sin conexion.
- Investigacion sobre modelos sin censura: al ser una version abliterated, es util para estudiar el comportamiento de modelos sin capa de rechazo en entornos controlados de investigacion, siempre con moderacion propia.
- Prototipado multimodal en hardware AMD: el stack exl3rocm y los perfiles de servicio permiten validar aplicaciones imagen-texto en RDNA4 sin GPUs de datacenter.
- Despliegue de bajo coste con cuantizacion agresiva: la asignacion de 2,92 bpw en expertos demuestra un caso practico de servir un MoE de 35B en 16 GB, util para evaluar tecnicas de cuantizacion no uniforme.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de rendimiento en inferencia sobre AMD RX 9070 XT 16 GB con vLLM y exl3rocm, no benchmarks academicos estandar (MMLU, HumanEval, GSM8K).

| Perfil | Contexto | VRAM servidor | Velocidad | Calidad / notas |
|---|---:|---:|---|---|
| `vision-mtp2-128k-host` | 131 072 | 14 634 MiB (fdinfo) | 180,0 tok/s mediana (231,4 tok/s en codigo) | 5/5 en recuperacion de aguja a 128k, ~1,0 GiB de margen |
| `vision-mtp2-256k-host` | 262 144 | 14 795 MiB (KFD) | 160,6 tok/s sostenido (prompt medio de 75k) | 76,15 % aceptacion MTP-2, 2,52 tok/paso, 92,6 % acierto de cache de prefijos |

No se han publicado resultados de benchmarks academicos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 14 634 MiB (perfil 128k) a 14 795 MiB (perfil 256k) en el servidor, sobre una GPU de 16 GB.
- GPU recomendada y probada: AMD Radeon RX 9070 XT 16 GB (RDNA4) mediante vLLM con backend exl3rocm.
- Cabe en GPU de consumo de 16 GB; requiere ademas ~38,15 GiB de RAM del host para el mapeo del fichero BF16 de embeddings por capa, mas el espacio de los shards cuantizados (~14,8 GiB).
- Tamano total en disco: ~53,0 GiB (14,8 GiB de shards cuantizados + 38,15 GiB de PLE BF16 + metadatos y tokenizer).
- Opciones de despliegue: vLLM con exl3rocm (perfiles `vision-mtp2-128k-host` y `vision-mtp2-256k-host`) y ExLlamaV3. No se mencionan llama.cpp, Ollama ni TGI para este formato EXL3.
- Latencia y throughput: 180,0 tok/s mediana en 128k y 160,6 tok/s sostenido en 256k con prompt medio de 75k; 231,4 tok/s en tareas de codigo.
- Nota de VRAM: frente a cuantizaciones de 2,67 bpw, esta version usa 473 MiB adicionales en pesos no-HC, por lo que en el perfil 256k deja ~950 MiB para el escritorio bajo 15 900 MiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / VRAM | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-EXL3-16GB (este) | 35B totales / 3B activos | 128k-256k | EXL3 2,92 bpw, ~14,8 GiB VRAM | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-Unbound (base, nokeep) | 35B totales / 3B activos | no disponible | BF16 (sin cuantizar) | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | BF16 (sin cuantizar) | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks academicos para comparar el rendimiento frente a alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es una version abliterated sin capa de seguridad: sigue instrucciones que el Qwen4-35B-A3B original rechaza. No debe exponerse directamente a usuarios finales sin una capa de moderacion propia.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- La cuantizacion agresiva a 2,92 bpw en expertos puede degradar la calidad frente al modelo BF16 original; no se han publicado evaluaciones de calidad comparativas.
- El perfil de 256k deja solo ~950 MiB de VRAM para el escritorio; si el escritorio usa mas, hay que usar el perfil de 128k o reducir contexto.
- Requiere ~38 GiB de RAM del host para el mapeo de embeddings BF16; en btrfs se recomienda desactivar la compresion transparente para evitar penalizacion en lecturas aleatorias de 4 KiB.
- Idiomas documentados: ingles, chino y multilingue; el rendimiento en castellano no esta verificado.
- Aunque la licencia es Apache-2.0, conviene revisar las condiciones del modelo base y del modelo abliterated upstream para uso comercial.
- El soporte de tool calling no se menciona explicitamente; verificar antes de integrarlo en pipelines de agentes que dependan de function calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Luke6allo/Qwen4-35B-A3B-Unbound-EXL3-16GB
- Modelo base (nokeep): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio de nokeep: https://nokeep.ai
- Repositorio de despliegue RDNA4: https://github.com/Luke458/qwen4-35b-exl3-rdna4
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
