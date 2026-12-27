# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ6e-mtp

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ6e-mtp es un checkpoint derivado por CreeJee sobre la familia Qwen4-35B-A3B, un modelo MoE de 35B con aproximadamente 3B de parametros activos. El modelo fusiona mediante proyeccion ortogonal en FP64 varias lineas de trabajo: la base Swift de razonamiento conciso con Gated DeltaNet congelado, la variante Heretic sin censura direccional, dos fine-tunes de ciberseguridad (Cyber-Frost y rezraf Cyber v2/v3) orientados a red-team y blue-team, y correcciones multilingues anti-fuga para coreano y CJK. El resultado es un modelo sin filtros direccionales de rechazo, especializado en tareas de seguridad ofensiva y defensiva, con soporte de vision y pipeline image-text-to-text.

La relevancia actual del checkpoint reside en su enfoque de merge controlado: las 30 capas recurrentes de Gated DeltaNet se mantienen congeladas frente a las ediciones de ciberseguridad, mientras que los 160 modulos no recurrentes (QSA y shared experts) absorben las actualizaciones con envolventes de norma acotadas para evitar bucles. Se distribuye en formato MLX safetensors cuantizado a 6 bits en expertos (oQ6e-mtp), pensado para ejecucion en Apple Silicon, con un tamano de repositorio de 48,7 GB y aproximadamente 28,7 GiB residentes con offload PLE a SSD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida Qwen4 (QSA + Gated DeltaNet recurrente + shared experts) |
| Parametros totales | 35B (segun nomenclatura del modelo; recuento sin verificar) |
| Parametros activos | A3B (~3B, segun nomenclatura) |
| Longitud de contexto | 1M tokens (mencionado en la model card como "1M-context recurrence") |
| Tipos de cuantizacion | 6-bit en expertos (oQ6e-mtp); lm_head 8-bit; pesos BF16 en origen |
| Idiomas soportados | Multilingue con correccion especifica para coreano/CJK; lista completa no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (10 shards, 48.716.665.466 bytes) |
| Libreria | mlx |
| Pipeline | image-text-to-text |
| Tamano del repo | 48,7 GB |
| Descargas | 1.723 |
| Likes | 1 |

## Arquitectura y entrenamiento

El modelo parte de una arquitectura MoE hibrida de la familia Qwen4: combina modulos QSA (atención con proyecciones compartidas) con capas recurrentes Gated DeltaNet (GDN) y shared experts. El checkpoint se construye por merge de siete modelos base: la base Swift-Qwen4-35B-A3B, la variante Heretic sin censura, Cyber-Frost-35B, rezraf Qwen4-35B-A3B-Cyber, el skeleton MLX oQ6e-mtp de mlx-community, y dos LoRA de correccion multilingue (Baguvics langleak-fix y LPFchan Multilingual-Fix). El merge emplea proyeccion ortogonal de doble subespacio en FP64 con residual maximo de 1,53e-16, y protege las 150 capas linear_attn recurrentes (100% congeladas frente a ediciones de ciberseguridad) ademas de los 44 writers BF16 de Heretic mediante (I - Q Q^T).

Las actualizaciones de ciberseguridad se aplican solo sobre los 160 modulos no recurrentes (QSA y shared_expert) con SVD de rango 32 tras sustraccion Arm-1, con pesos relativos de 0,35 para QSA y 0,25 para shared_expert en Cyber-Frost, y escala 0,80 para rezraf Cyber como ancla principal de GRPO anti-bucle. La envolvente de norma combinada rel_L2 queda entre 0,091% y 0,721%, dentro del umbral de cero bucles de rezraf v3 (<0,341%). La correccion multilingue afecta a 190 modulos de atencion (peso 1,0), lm_head 8-bit (0,80) y una proyeccion u_lang en FP64 sobre 50 writers no recurrentes. Segun la model card, el modelo upstream rezraf v3 reporta SecBench EN 83,0% en Q4 y 78,0% en BF16, Rook-SecOps 96,1% y SecLog-Bench 36,1%, con 0 bucles.

## Capacidades

- Generacion de texto y razonamiento conciso con trazas think mas cortas que la base.
- Codigo y tool calling (herencia de Fable-5 Coding/Tool-Use segun la model card).
- Ciberseguridad ofensiva y defensiva: reversing, bug-hunting, red-team, blue-team, purple-team, AppSec y generacion de reglas YARA.
- Capacidades de vision (pipeline image-text-to-text y tag vision).
- Multilingue con correccion especifica anti-fuga para coreano y contenido CJK/Han.
- Sin censura direccional (Heretic): reduccion de rechazos en dominios sensibles.
- Soporte de contexto largo hasta 1M tokens con recurrencia GDN congelada.
- Soporte de decodificacion especulativa MTP (tags mtp, oq6e-mtp, dflash2).
- Conversacional multi-turno.

## Casos de uso

- Analisis de vulnerabilidades en laboratorio autorizado: el modelo puede realizar razonamiento multi-paso sobre codigo fuente y binarios, apoyandose en el fine-tune de reversing de Cyber-Frost y en la ventana de 1M tokens para revisar repositorios completos.
- Generacion de reglas YARA y deteccion blue-team: la linea rezraf Cyber, entrenada con GRPO anti-bucle y evaluada en SecLog-Bench, permite redactar firmas de deteccion y reglas de correlacion sin entrar en bucles de repeticion.
- Red-team y CTF: el checkpoint sin censura direccional puede asistir en ejercicios de explotacion y analisis de payloads dentro de entornos controlados, evitando los rechazos que bloquearian tareas legitimas de seguridad.
- AppSec en pipelines de CI/CD: con soporte de tool calling, puede integrarse como paso de revision estatica que invoca herramientas (semgrep, bandit) y resume hallazgos en lenguaje natural.
- Asistente de investigacion multilingue: la correccion anti-fuga CJK/coreano permite usar el modelo en documentacion tecnica en coreano sin contaminacion de tokens Han, algo relevante para equipos con documentacion mixta.
- Analisis de imagenes tecnicas: el pipeline image-text-to-text permite interpretar capturas de paneles de administracion, diagramas de red o trazas de error en imagen junto a contexto textual.
- Despliegue local en Apple Silicon: al estar en MLX con cuantizacion 6-bit en expertos y offload PLE, es adecuado para estaciones de trabajo Mac con memoria unificada alta en entornos air-gapped.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del checkpoint final en la informacion disponible. La model card cita metricas del modelo upstream rezraf/Qwen4-35B-A3B-Cyber v3, no del merge:

| Benchmark | rezraf v3 (Q4) | rezraf v3 (BF16) |
|---|---|---|
| SecBench EN | 83,0% | 78,0% |
| Rook-SecOps | 96,1% | no disponible |
| SecLog-Bench | 36,1% | no disponible |
| Bucles detectados | 0 | 0 |

## Requisitos de hardware

- VRAM/memoria estimada: el repo ocupa 48,7 GB en disco; la model card indica ~45,4 GiB en disco y ~28,7 GiB residentes con PLE SSD Offload en Apple Silicon.
- GPU recomendadas: Apple Silicon con memoria unificada (M-series Pro/Max/Ultra) por el formato MLX; no se documenta soporte CUDA nativo en la informacion disponible.
- Cabe en consumer GPU: no en GPUs de 24 GB en el formato actual; el offload PLE reduce el residente a ~28,7 GiB, lo que encaja en Mac con 32 GB o mas.
- Opciones de despliegue: MLX (libreria declarada, version Splash 1.7.6 en la verificacion del autor); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (CreeJee) | 35B / A3B | 1M | Merge Heretic + ciberseguridad + multilingue, MLX 6-bit | Apache 2.0 | HF, MLX |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B / A3B | no disponible | Uncensored Heretic puro | no disponible | HF |
| rezraf/Qwen4-35B-A3B-Cyber | 35B / A3B | no disponible | Ciberseguridad blue-team con GRPO | no disponible | HF |
| Blackfrost-AI/Cyber-Frost-35B | 35B / A3B | no disponible | Red-team / reversing | no disponible | HF |
| mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp | 35B / A3B | no disponible | Skeleton MLX cuantizado | no disponible | HF |

## Limitaciones y advertencias

- Modelo sin censura direccional (Heretic): puede generar contenido ofensivo o peligroso. La model card advierte explicitamente de no exponerlo sin filtrar a usuarios finales no confiables.
- Riesgo de alucinacion no cuantificado en la informacion disponible; los benchmarks citados corresponden al upstream rezraf v3, no al merge.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los modelos base fusionados tienen licencias no especificadas en la informacion disponible; conviene verificar cada upstream antes de produccion.
- El recuento de parametros no esta verificado (nota explicita de Hugging Face); no inferir VRAM a partir de el.
- Formato MLX: no hay pesos GGUF ni safetensors estandar documentados para despliegue en CUDA.
- La correccion multilingue se centra en coreano/CJK; el resto de idiomas no tiene evaluacion publicada.
- El merge ortogonal garantiza metricas de norma acotadas, pero no sustituye una evaluacion de seguridad ni de calidad en produccion.
- Contexto de 1M tokens anunciado en la model card sin benchmark de aguja en pajar publicado.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ6e-mtp
- Checkpoint previo del autor: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp
- Base Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Cyber-Frost: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- rezraf Cyber: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Skeleton MLX: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
