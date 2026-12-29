# maxhuangmax/Qwen4-35B-A3B-ApexRL-Max-Strata

## Resumen

Qwen4-35B-A3B-ApexRL-Max-Strata es un empaquetado cuantizado en formato propietario "Strata v3" del modelo Qwen4-35B-A3B-ApexRL-Max, un ajuste post-entrenamiento con refuerzo (RLVR) publicado por el usuario maxhuangmax sobre la base oficial Qwen/Qwen4-35B-A3B. El modelo combina una arquitectura MoE de 35.000 millones de parametros totales con 3.000 millones activos, una ventana de contexto de 1 millon de tokens y capacidades multimodales (vision y video), orientado a razonamiento, generacion de codigo y agentes.

La variante Strata redistribuye los pesos en tres paquetes (`Compact-v3` de 15,26 GB, `Balanced-v3` de 24,87 GB y `Ultra` de 28,08 GB) pensados para GPUs de consumo de 12 a 32 GB, acompanandose de ficheros auxiliares separados para vision (`Vision.strata`), decodificacion especulativa (`MTP.strata`) y embeddings por capa (`PLE-Q4`/`PLE-Q8_0`).

Su relevancia radica en que permite ejecutar un MoE de 35B con contexto de 1M y multimodalidad en hardware de gama consumidor, algo fuera del alcance de los formatos GGUF tradicionales de ese tamano; el autor reporta una retencion de paridad del 96,8 % (Balanced) y 97,6 % (Ultra) respecto al BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con MTP y Per-Layer Embeddings (PLE) |
| Parametros totales | 35.000 millones (20.480.395.008 en pesos empaquetados segun metadatos del Hub) |
| Parametros activos | 3.000 millones |
| Longitud de contexto | 1.000.000 tokens (128K de salida nativa) |
| Tipos de cuantizacion | Strata v3 propietario: S2_E8P/S3_K/S4_K (Compact), S4_K-S8_K (Balanced), S6_K-S8_K (Ultra); PLE en Q4 y Q8_0 |
| Idiomas soportados | Ingles y chino |
| Licencia | Apache-2.0 |
| Formato de pesos | `.strata` (strata_v1.2) + companion files GGUF (`PLE-Q4.gguf`, `PLE-Q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 35B totales y 3B activos, con contexto de 1M tokens y salida nativa de 128K. Sobre esa base se aplica un post-entrenamiento con RLVR (refuerzo con recompensa verificable) que, segun el autor, actualiza exclusivamente los pesos de atencion y MLP/MoE, dejando intactos los pesos de vision, MTP y Per-Layer Embeddings respecto al modelo oficial. El ajuste incorpora un modo de razonamiento de cuatro niveles (`reasoning_effort`: off / low / high / xhigh).

La innovacion del repositorio Strata es el empaquetado `strata_v1.2`, que permite comprimir los pesos MoE en tres niveles de calidad manteniendo cobertura multimodal (via fichero `Vision.strata`) y decodificacion especulativa (via `MTP.strata`). El autor declara evaluaciones en un entorno identico con vLLM 0.36.0 sobre GPU Blackwell. No se detalla el numero de tokens de entrenamiento, la composicion del dataset RLVR ni si se emplearon tecnicas adicionales como DPO o RLHF clasico; estos datos no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto, razonamiento de cuatro niveles (`reasoning_effort`: off, low, high, xhigh).
- Generacion y depuracion de codigo en Python, Rust, SQL, WebGL2/GLSL, OpenSCAD y XML/SVG con restricciones estrictas.
- Razonamiento matematico y cientifico (nivel competitivo y PhD STEM segun benchmarks declarados).
- Capacidades multimodales de imagen y video (pipeline `image-text-to-text`).
- Soporte de tool calling y function calling, orientado a agentes multi-paso.
- Contexto muy largo (1M tokens) para tareas de retrieval documental y conversaciones de muchas vueltas.
- Decodificacion especulativa via MTP (multi-token prediction) para acelerar inferencia.
- Modo de razonamiento con etiquetas think activables por nivel.
- Multilingue limitado a ingles y chino.

## Casos de uso

- Asistentes de codigo en produccion: la ventana de 1M tokens permite suministrar repositorios enteros como contexto, y el modelo mantiene soporte de tool calling para ejecutar tests y aplicar parches en pipelines CI/CD.
- Agentes autonomos de desarrollo (SWE-bench style): el autor reporta 100 % en SWE-bench Pro y Terminal-Bench Pro en su sonda privada; encaja en tareas de resolucion de incidencias con acceso a shell y edicion de ficheros.
- Automatizacion de tareas de escritorio y navegacion (OSWorld/BrowseComp): el modelo puede operar agentes que interactuan con interfaces o el navegador gracias a sus capacidades multimodales y de razonamiento multi-paso.
- Atencion al cliente multilingue en ingles y chino: la ventana larga permite arrastrar historial extenso y documentos de producto; el modo `reasoning_effort` permite bajar latencia en consultas simples.
- Analisis de documentos con imagenes y video: el fichero `Vision.strata` habilita la ingestion de capturas, escaneos y clips, util en flujos de extraccion y resumen de contenido audiovisual.
- Razonamiento cientifico y matematico asistido: los benchmarks declarados (AIME 2025 92,5 %, GPQA-Diamond 86,87 %) lo situan en el rango de asistentes de investigacion para derivaciones y resolucion guiada de problemas, con la salvedad de que estos numeros no estan verificados de forma independiente.
- Despliegue en entornos de borde con GPU de 12 a 24 GB: la variante `Compact-v3` (15,26 GB) y `Balanced-v3` (24,87 GB) permiten ejecutar el modelo en GPUs consumer y Macs de 16 a 32 GB con perdida controlada de paridad.

## Benchmarks y rendimiento

El autor publica los siguientes resultados medidos, segun declara, con vLLM 0.36.0 sobre GPU Blackwell. Las cifras no proceden de evaluacion independiente.

| Modelo / precision | Tamano en disco | Velocidad | AIME 2025 (30Q) | GPQA-Diamond | ApexRL-Eval-Bench (42Q) | LiveCodeBench v6 | Media 4 suites |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B Base oficial (FP8) | 60,16 GB | 158,0 tok/s | 88,33 % | 85,86 % | 74,15 % | 62,50 % | 77,71 % |
| ApexRL-1228 BF16 (gen. previa) | 69,10 GB | 159,0 tok/s | 88,33 % | 84,34 % | 80,83 % | 48,75 % | 75,56 % |
| ApexRL-Max v3 BF16 | 113,65 GB | 160,0 tok/s | 92,50 % | 86,87 % | 82,90 % | 58,75 % | 80,25 % |

Datos adicionales declarados en la model card y no reproducidos en tabla: AIME 2025 a 4 intentos (avg@4) 92,50 % con cons@4 93,33 % y pass@4 96,67 %; 12/12 en codigo generalizado no visto; 10/12 en una sonda privada de cinco ejes (Terminal-Bench, SWE-bench Pro, OSWorld, BrowseComp, ARC-AGI).

No hay mediciones publicadas para las variantes Strata (Compact, Balanced, Ultra) aparte de las cifras de paridad declaradas (96,8 % para Balanced y 97,6 % para Ultra frente al BF16).

## Requisitos de hardware

- `Compact-v3`: 15,26 GB en disco; pensado para GPU de 12 GB o Mac de 16 GB+. Anade los ficheros auxiliares `PLE-Q4`/`PLE-Q8_0`, `Vision.strata` y `MTP.strata`.
- `Balanced-v3` (recomendado): 24,87 GB; objetivo GPU de 24 GB (p. ej. RTX 4090, RTX 3090) o Mac de 32 GB.
- `Ultra`: 28,08 GB; objetivo GPU de 32 GB o Mac de 48 GB+.
- BF16 completo: 113,65 GB total (69,1 GB activos en GPU + PLE), requiere A100 80 GB x2 o H100 80 GB para investigacion o vLLM a produccion.
- Opciones de despliegue: el autor documenta vLLM 0.36.0 para BF16 y FP8; para Strata v3 no se indica runtime de inferencia en la informacion disponible. Existe tambien una variante GGUF en construccion (`Qwen4-35B-A3B-ApexRL-Max-GGUF`) con 6 niveles (Q8_0 a UD-IQ2_XXS) y `mmproj` BF16, aparentemente compatible con llama.cpp/Ollama pero aun sin publicar.
- Velocidad declarada en BF16: 160 tok/s en configuracion `1x` Blackwell, frente a 158 tok/s del base FP8.
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros (total/activo) | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ApexRL-Max-Strata | 35B / 3B | 1M | No medido en Strata; paridad 96,8-97,6 % con BF16 | Apache-2.0 | Repo publico, 0 descargas al capturar datos |
| Qwen4-35B-A3B (base oficial, FP8) | 35B / 3B | 1M | 77,71 % media 4 suites | Apache-2.0 | Publico oficial |
| ApexRL-1228 BF16 | 35B / 3B | 1M | 75,56 % media 4 suites | Apache-2.0 | Publico |
| ApexRL-Max v3 BF16 | 35B / 3B | 1M | 80,25 % media 4 suites | Apache-2.0 | Publico |

Los cuatro se derivan del mismo modelo base y comparten arquitectura MoE y licencia. La principal diferencia de la variante Strata es el formato de cuantizacion y el objetivo de memoria (12-32 GB). No se dispone de modelos comparables externos al ecosistema ApexRL medidos en las mismas condiciones.

## Limitaciones y advertencias

- Sesgos: no hay evaluacion publicada de sesgos o toxicidad; al ser un ajuste RLVR sobre un base bilingue en/zh, los sesgos del modelo base se heredan sin mitigacion documentada.
- Alucinacion: los benchmarks presentados son de razonamiento con recompensa verificable; no miden tasa de alucinacion en generacion abierta, por lo que la fiabilidad en tareas factuales no es verificable.
- Cobertura linguistica: solo ingles y chino. El castellano no esta soportado de forma declarada.
- Contexto: aunque el modelo anuncia 1M tokens, no se publican evaluaciones de recuperacion (needle-in-haystack) a longitudes extremas; en produccion conviene validar el rendimiento real a longitudes > 128K.
- Licencia Apache-2.0 permite uso comercial siempre que se cumplan condiciones de atribucion; sin embargo, no puede verificarse el cumplimiento de licencias intermedias de los pesos base ni de terceros.
- Verificacion: los datos de benchmarks son autoinformados por el autor del repositorio, no corroborados por terceros; los requerimientos de hardware y compatibilidad del runtime Strata v3 no estan documentados de forma detallada.
- Disponibilidad: el repositorio registra 0 descargas y 0 likes al momento de los datos de Hub, lo que contrasta con las metricas positivas; a la variante GGUF aun no esta publicada.
- Formato propietario: Strata v3 (`strata_v1.2`) no es un formato estandar; requiere tooling especifico no descrito. Sin esa herramienta, el modelo no es directamente usable en llama.cpp, vLLM u Ollama.

## Enlaces

- Repositorio Strata: https://huggingface.co/maxhuangmax/Qwen4-35B-A3B-ApexRL-Max-Strata
- Modelo base ApexRL-Max BF16: https://huggingface.co/maxhuangmax/Qwen4-35B-A3B-ApexRL-Max
- Variante FP8: https://huggingface.co/maxhuangmax/Qwen4-35B-A3B-ApexRL-Max-FP8
- Variante GGUF: https://huggingface.co/maxhuangmax/Qwen4-35B-A3B-ApexRL-Max-GGUF
- Dataset / bench y recetas: https://huggingface.co/datasets/maxhuangmax/ApexRL-Eval-Bench
- Modelo base oficial: Qwen/Qwen4-35B-A3B (no se aporta URL directa en la informacion)
