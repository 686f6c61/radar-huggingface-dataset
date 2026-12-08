# hikkian/Qwen4-35B-A3B-UD-IQ4_XS-Shura-Tartib-GGUF

## Resumen

Qwen4-35B-A3B-UD-IQ4_XS-Shura-Tartib-GGUF es una cuantizacion GGUF del modelo Qwen4-35B-A3B (Qwen, arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos) reempaquetada por el usuario hikkian mediante una tecnica propia denominada Shura Tartib (S2-PACK). No se trata de un modelo nuevo ni de un reentrenamiento: los pesos se copian byte a byte desde la cuantizacion UD-IQ4_XS de Unsloth, sin re-cuantizacion ni poda, de modo que la calidad se mantiene identica (paridad KL verificada).

El aporte del reempaquetado es de infraestructura: permuta los 256 expertos enrutados de cada una de las 40 capas MoE en orden [hot | cold] segun su frecuencia de activacion (distribucion Zipf), de forma que los expertos mas usados residen en VRAM y la cola fria queda respaldada por mmap en disco. Combinado con el runtime propietario shura.cpp, permite ejecutar los 20,52 GB del modelo en un PC de consumo con 16 GB de VRAM y 32 GB de RAM a 59,5-67,6 tok/s de decodificacion, con solo 1,1-1,5 GiB de RAM no reclamable.

Es relevante ahora porque demuestra una via alternativa al offloading clasico por capas para modelos MoE grandes: en lugar de partir la red horizontalmente (mitad en GPU, mitad en CPU), mantiene todas las capas en GPU con sus expertos calientes y delega solo la cola fria a almacenamiento. El coste es la dependencia de un runtime no estandar (shura.cpp) y de ficheros complementarios (tabla n-gram engram y proyector de vision) que no se incluyen en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 40 capas MoE, 256 expertos enrutados por capa, top-8 activos |
| Parametros totales | 35.000 millones (aproximado, segun nombre del modelo) |
| Parametros activos | 3.000 millones (aproximado, segun nombre del modelo) |
| Longitud de contexto | 128k tokens (verificado en pruebas a 128k/28k y 128k/100k) |
| Tipos de cuantizacion | UD-IQ4_XS (4 bits, cuantizacion Unsloth Dynamic); KV cache q5_0; MTP en f16; tabla engram en Q8_0 |
| Idiomas soportados | No disponible en la informacion (las pruebas cubren ingles, ruso y codigo) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (2 shards: 00001-of-00002), 911 tensores (881 core + 30 MTP) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: 40 capas MoE con 256 expertos enrutados por capa y top-8 activos, lo que da una relacion de parametros totales a activos de aproximadamente 35B a 3B. Incluye soporte de prediccion multi-token (MTP) con tensores blk.40.*, una tabla n-gram externa tipo engram (Qwen4-35B-A3B-engram-Q8_0.gguf, en Q8_0) y un proyector de vision (mmproj-F16.gguf), lo que indica capacidades multimodales en el modelo original. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

La innovacion de este repositorio no esta en el entrenamiento sino en el layout de pesos. Shura Tartib permuta los expertos de cada capa en orden [hot | cold] segun su frecuencia global de activacion: un conjunto estatico del 50% superior (128 de 256 expertos por capa) concentra el 92,61% de las llamadas en ruso, el 89,88% en ingles y el 90,36% en codigo (medido sobre 8.192 tokens por slice en las 40 capas); el 25% superior cubre entre el 68,8% y el 74,5%. Esa permutacion se combina con la colocacion horizontal sin duplicados del runtime shura.cpp (D-1 + FADV_DONTNEED): los expertos calientes viven solo en VRAM en las 40 capas y los frios quedan en mmap de solo lectura sobre SSD, en PageCache reclamable de Linux, con cero escrituras a disco. La copia es byte a byte, sin re-cuantizacion, y la paridad KL frente a UD-IQ4_XS se mantiene dentro del ruido de medida (diferencia <= 0,2 errores estandar).

## Capacidades

- Generacion de texto y razonamiento multi-turno: verificado con 24 de 24 turnos estables (2,75-4,37 s por turno, sin cuelgues).
- Generacion de codigo: evaluado con prompts de codigo en las pruebas de velocidad y KL.
- Capacidades agenticas: prueba inicial de 17 tareas agenticas con 14 de 16 prechecks no-judge superados (87,5%) y cero cuelgues del motor; la ejecucion completa de 121 tareas quedo en cola.
- Vision: soportada a traves del proyector mmproj-F16.gguf, que no se incluye en este repositorio y debe obtenerse del modelo base o de Unsloth.
- Prediccion multi-token (MTP): tensores MTP incluidos (actualizacion oficial del 7 de diciembre), con decodificacion especulativa configurable (n=1 o n=3).
- Multilingue: las pruebas cubren ruso, ingles y codigo; la lista completa de idiomas no esta disponible.
- Tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Modo thinking: no se menciona en la model card; no disponible.

## Casos de uso

- Inferencia local de un MoE de 35B en GPU de consumo: el layout permite ejecutar el modelo completo en una Radeon RX 7800 XT de 16 GB con 32 GB de RAM a 59,5-67,6 tok/s, un escenario inviable con offloading por capas clasico (que rinde 38,7 tok/s y consume 6,66 GiB de RAM no reclamable). Adecuado para desarrolladores que quieren probar un MoE grande en hardware de gama media.
- Estaciones de trabajo con presupuesto de memoria ajustado: con solo 1,1-1,3 GiB de RAM no reclamable, deja margen para el escritorio y otras aplicaciones; util para entornos de desarrollo donde el modelo convive con IDE, navegador y contenedores.
- Procesamiento de documentos largos: la ventana de 128k tokens verificada permite resumir o extraer informacion de contratos, informes o bases de codigo extensas en una sola pasada.
- Asistencia de codigo en local: los 67,6 tok/s en prompt de codigo a contexto de 16k lo hacen usable para autocompletado y generacion de funciones en un flujo de trabajo offline, sin enviar codigo a servicios externos.
- Evaluacion de agentes y pipelines multi-paso: con soporte MTP y contexto largo, sirve para prototipar agentes que encadenan llamadas y razonamiento sobre repositorios o conjuntos de datos grandes.
- Despliegue en servidores sin GPU de datacenter: en una maquina Linux con SSD rapido y cgroup de memoria limitado, el modelo mantiene 57,4 tok/s (ruso) y 53,6 tok/s (codigo) bajo presion de memoria forzada (7G, 9,83 GiB de page steals), sin pausas superiores a 250 ms; valido para servicios de inferencia de baja concurrencia.
- Investigacion sobre tecnicas de offloading MoE: el repositorio y shura.cpp sirven como banco de pruebas reproducible para estudiar el impacto del ordenamiento de expertos en latencia y uso de memoria.

## Benchmarks y rendimiento

Calidad frente a logits de referencia Q8_0, medida con llama-perplexity --kl-divergence (-c 1024, 32 chunks, ub 1024, top-64, ruta de atencion exacta, tabla engram Q8_0):

| Configuracion | KL en (Top-1) | KL ru (Top-1) | KL code (Top-1) |
|---|---|---|---|
| Unsloth UD-IQ4_XS (baseline) | 0,06398 ± 0,00104 (88,74%) | 0,07285 ± 0,00094 (85,33%) | 0,04249 ± 0,00111 (96,12%) |
| Shura Tartib (S2-PACK) | 0,06399 ± 0,00103 (88,57%) | 0,07264 ± 0,00095 (85,41%) | 0,04239 ± 0,00112 (96,25%) |

Velocidad y huella de memoria en PC de consumo (Ryzen 5 5600, RX 7800 XT 16 GB, 32 GB DDR4, Linux con zram, KV q5_0, MTP f16, gobernador de VRAM con 1,5 GiB de reserva):

| Modo | Contexto / profundidad | Decodificacion | Prefill | RAM no reclamable | VRAM libre minima |
|---|---|---:|---:|---:|---:|
| Layer-split baseline (IQ3_XXS, mmproj) | 128k / 28k | 38,7 tok/s | 1127 tok/s | 6,66 GiB | 1,84 GiB |
| S2 sin ordenar (UD-IQ4_XS, MTP n=1, mmproj) | 128k / 28k (ub 2048) | 43,36 tok/s | 874,6 tok/s | 1,26 GiB | ~2,4 GiB |
| Shura Tartib (S2-PACK, MTP n=3, mmproj) | 128k / 28k (ub 2048) | 59,46 tok/s (96,9% acc) | 993,4 tok/s (999,7 a n=1) | ~1,3 GiB | 1,96 GiB |
| Shura Tartib (solo texto, 16k, MTP n=3) | 16k | 67,60 tok/s (80,0% acc) | — | ~1,1 GiB | >= 2,0 GiB |
| Shura Tartib (MTP_WINDOW=32k, MTP n=1, mmproj) | 128k / 100k | 37,77 tok/s (hasta 49,1) | 808,5 tok/s | ~1,3 GiB | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: 16 GB es suficiente para el fichero UD-IQ4_XS de 20,52 GB con el layout Shura Tartib y shura.cpp; el runtime reserva 1,5 GiB para el escritorio y mantiene al menos 1,96 GiB libres en las pruebas con vision.
- RAM del sistema: 32 GB recomendados; el modelo solo retiene 1,1-1,3 GiB de RAM no reclamable, pero la PageCache necesita espacio para los expertos frios.
- GPU verificada: Radeon RX 7800 XT 16 GB (gfx1101). El rendimiento en GPU NVIDIA (RTX 4090, A100, H100) no esta documentado en la informacion disponible.
- Almacenamiento: SSD con lectura aleatoria rapida; los expertos frios se leen via mmap de solo lectura, sin escrituras.
- Sistema operativo: Linux (las pruebas usan zram, cgroups y FADV_DONTNEED); no se documenta soporte en Windows ni macOS.
- Opciones de despliegue: exclusivamente shura.cpp (v1.1.1 verificado), con flags --tartib, SHURA_QSA_ROWS=1, SHURA_QSA_COMPACT=1 y SHURA_MTP_WINDOW=32768. No se indica compatibilidad con llama.cpp estandar, vLLM, TGI ni Ollama, aunque el formato es GGUF.
- Ficheros adicionales necesarios: tabla engram Qwen4-35B-A3B-engram-Q8_0.gguf (--ple) y proyector mmproj-F16.gguf para vision, ambos obtenidos del modelo base o de Unsloth, no incluidos aqui.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shura Tartib (este repo) | 35B totales / 3B activos | 128k | 59,5-67,6 tok/s en RX 7800 XT; KL identico a UD-IQ4_XS | Apache-2.0 | GGUF para shura.cpp |
| Unsloth Qwen4-35B-A3B UD-IQ4_XS | 35B totales / 3B activos | 128k | 43,36 tok/s en el mismo hardware con S2 sin ordenar | Apache-2.0 | GGUF para llama.cpp |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 128k | No disponible | Apache-2.0 | Pesos originales en safetensors |
| Layer-split con IQ3_XXS | 35B totales / 3B activos | 128k | 38,7 tok/s; 6,66 GiB de RAM no reclamable | Apache-2.0 | GGUF para llama.cpp |

La comparativa se limita al ecosistema Qwen4-35B-A3B porque la informacion proporcionada no incluye datos de otros modelos de la misma categoria.

## Limitaciones y advertencias

- Dependencia de runtime: solo funciona con shura.cpp; no hay evidencia de que el layout permutado sea compatible con llama.cpp estandar, vLLM u Ollama, aunque el fichero sea GGUF.
- Ficheros incompletos: la tabla engram y el proyector de vision no se incluyen; sin ellos se pierden el modo --ple y las capacidades multimodales.
- Plataforma: las mediciones son en Linux con zram y cgroups; el comportamiento en Windows, macOS o con GPU NVIDIA no esta verificado.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, creado el 7 de diciembre de 2026; no hay validacion independiente de terceros.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplica el riesgo habitual de los modelos de lenguaje, sin datos de evaluacion especificos.
- Sesgos: no documentados; las pruebas cubren solo ruso, ingles y codigo, por lo que el comportamiento en castellano no esta verificado.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base y las dependencias (Unsloth, shura.cpp) deben revisarse por separado.
- Rendimiento bajo presion de memoria: en el test de cgroup a 7G la decodificacion cae a 53,6-57,4 tok/s; en contextos de 100k baja a 37,77 tok/s. El throughput con concurrencia multiple no esta medido.
- La evaluacion agentica es parcial: 17 tareas iniciales, con la ejecucion completa de 121 tareas pendiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hikkian/Qwen4-35B-A3B-UD-IQ4_XS-Shura-Tartib-GGUF
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones Unsloth del modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Runtime shura.cpp: https://github.com/hikkian/shura.cpp
