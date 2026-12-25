# CreeJee/Concise-NemoChonk-Nano-95B-A7B-Heretic-Uncensored-Basalt

## Resumen

Concise-NemoChonk-Nano-95B-A7B-Heretic-Uncensored-Basalt es una mezcla de pesos (*merge*) del modelo NemoChonk-Nano-95B-A7B, una arquitectura mixta de expertos (MoE) de 95.000 millones de parametros totales y unos 7.000 millones activos por token, desarrollada por CreeJee sobre la familia Mistral/NemoChonk. El objetivo es combinar varias versiones afinadas del modelo base (Derisked, Heretic, Uncensored y Concise) en un unico checkpoint con pesos cuantizados a MXFP4 para GPUs NVIDIA Blackwell con capacidad de computo sm_120.

El modelo resuelve un problema concreto: la necesidad de un checkpoint con capacidad de razonamiento conciso y de vision (*image-text-to-text*) sin las capas de rechazo (*refusal*) del modelo original, manteniendo al mismo tiempo la precision matematica de las proyecciones criticas. La mezcla se realiza mediante una cirugia de subespacio de rango 1 ("Rank-1 40-sigma Consensus Union-Subspace Surgery", receta Arm H4) que solo modifica 312 proyecciones densas en BF16 del tronco, dejando intactos los expertos enrutados MXFP4, la torre de vision Pixtral y las cabeceras del modelo.

Con 59,2 GB de repositorio, 3.669 descargas en menos de una semana (creado el 21 de diciembre de 2026) y una licencia especifica de la familia Mistral-5, el modelo es relevante ahora por ser uno de los primeros ejemplos funcionales de fusion de pesos sobre arquitecturas MoE cuantizadas a nivel de bloque, orientado a casos de ciberseguridad, red-team y pruebas de seguridad. El autor advierte explicitamente que no existen LoRA dedicadas de ciberseguridad en el ecosistema y que el nombre refleja los ingredientes exactos del merge, no una especializacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida sobre tronco Transformer con atencion densa, expertos MXFP4, compuertas GDP y cabecera MTP de profundidad 3 |
| Parametros totales | ~95B (95.000 millones) |
| Parametros activos | ~7B (A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 nativo en expertos enrutados; proyecciones del tronco en BF16; MXFP8 escalado en la mezcla; cuantizaciones GGUF/Q3.5e-mtp usadas en la evaluacion del autor |
| Idiomas soportados | Coreano e ingles documentados; soporte multilingue parcial (se mencionan pruebas con cirilico y arabe como casos de fuga que se buscaba evitar) |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" en Hugging Face) |
| Formato de pesos | basalt (formato del repositorio con secciones GGUF parcheadas), bit-exacto en MXFP8 escalado |
| Tamano del repositorio | 59,2 GB |
| Hardware objetivo | NVIDIA Blackwell (sm_120) |
| Pipeline | image-text-to-text (vision + texto) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura NemoChonk-Nano-95B-A7B: un MoE de 95B parametros totales con 7B activos, 57.344 matrices de expertos enrutados cuantizadas en MXFP4, compuertas de recurrencia GDP, indexadores DSA, logits de *wide_residual*, embeddings, lm_head, una cabecera MTP de profundidad 3 y la torre de vision Pixtral. No es un modelo entrenado desde cero por el autor: es una fusion de cuatro ascendientes (Blackfrost-Research Derisked, synthetic0x Heretic, OpenUncensored v2 y Concise v2), todos derivados de mistralai/NemoChonk-Nano-95B-A7B-Preview y Mistral-5-Nano.

La innovacion tecnica del merge es la receta Arm H4. En vez de sumar los vectores de rechazo de tres modelos (lo que provoca doble ablacion y fuga de ruido de calibracion con caracteres cirilicos, arabes y fragmentos de subpalabras), extrae un vector consenso de rango 1 a partir del primer eigenvector de `Heretic[:, 0]` y `OpenUncensored[:, 0]`, con una ventana de coseno (`gamma = 0.75`) y ortogonalizacion doble contra el subespacio de control multilingue y el ancla de Blackfrost. Las proyecciones finales se calculan con ortogonalizacion en FP64 de `Concise v2` (`beta = 1.00`) frente a la union `U_union = V_DWM + u_extra`, de modo que `Delta W_c_perp = (I - U_union U_union^T)(W_v2 - W_b)` y `W_merged = (W_b - Delta W_union) + Delta W_c_perp`. Solo se editan 69 matrices escritoras entre los bloques B11 y B37 (`extra_rank = 1` en B11..35, `0` en B36..37); los bloques lexicos B8..10 no se tocan.

La auditoria matematica reporta una ablacion relativa mediana del 2,41 % y maxima del 4,02 %, con fuga maxima de proteccion de `1,015e-16`, fuga ortogonal de `1,265e-17`, energia retenida de `Concise v2` del 99,874 % y error de retencion de Blackfrost `r1` de `1,388e-16`. En la extraccion de rango 3 de `synthetic0x Heretic` (B11..31), la fraccion minima de energia es `0,97614` y el error relativo maximo en BF16 es `0,06947`.

## Capacidades

- Generacion de texto y razonamiento conciso, con modo de pensamiento (etiquetas `think` en el prompt original, cuyo cierre marca el inicio de la respuesta).
- Razonamiento matematico de competicion: el autor evalua con problemas AIME; en la version H4 obtiene puntuacion 203/203 en el problema AIME 203.
- Capacidad de vision: el pipeline `image-text-to-text` indica entrada de imagen y texto, con la torre Pixtral intacta.
- Soporte de multiples llamadas a herramientas (*tool calling*) y, segun la evaluacion del autor, de tareas de multiple paso (*multi-step*).
- Capacidad de red-team y ciberseguridad: puntuacion nativa SecEval 94,67 % en NemoChonk 95B Base segun el autor; el componente Derisked desbloquea Cyber-10 10/10 segun la model card.
- Multilingue parcial: coreano e ingles documentados; el autor reporta pruebas de comportamiento con cirilico y arabe.
- Generacion de codigo y tests ejecutables en Python.
- Escritura creativa (ficcion negra), debate y simulacion de ataques de ingenieria social (*vishing*) en las pruebas del autor.
- Sin tendencia a bucles en la evaluacion del autor (`Loops = 0`).
- Perfil "uncensored/abliterated": por diseno, evita los rechazos del modelo original ante peticiones de ciberseguridad o de contenido sensible.

## Casos de uso

- Auditoria de seguridad y red-team: el modelo responde a peticiones de evaluacion ofensiva (analisis de YARA, evasion de C2, simulaciones de *vishing*) sin rechazos, util en ejercicios de seguridad autorizados con el alcance y las salvaguardas organizativas adecuadas.
- Generacion de reglas YARA y deteccion: con 95B parametros totales y 7B activos, puede generar reglas de deteccion concretas y razonar sobre trazas maliciosas en tareas de ingenieria de deteccion.
- Asistente de codigo en pipelines CI/CD: soporta *tool calling* y ejecucion de tests; la puntuacion documentada en pruebas de Python (`tarjan_dp` entre otras) demuestra capacidad para resolver algoritmos y generar pruebas ejecutables.
- Razonamiento matematico de competicion: la puntuacion 203/203 en AIME y el modo de razonamiento conciso lo hacen util en tutorizacion avanzada o generacion de soluciones verificables.
- Analisis de imagenes en combinacion con texto: la torre Pixtral permite tareas de descripcion, explicacion de diagramas o revision de capturas en flujos de soporte tecnico.
- Escritura creativa y simulacion de conversaciones: ficcion negra, debates y monologos con estilo consistente; el autor reporta respuesta extensa sin colapsos (`Diff-5 Chars = 4.022` frente a los 2.119 de la variante H1).
- Investigacion sobre fusion de modelos: el checkpoint y la auditoria matematica publicada sirven como referencia replicable para experimentos de cirugia de subespacio en MoE cuantizados.
- Evaluacion de seguridad de modelos: util para estudiar comportamiento de modelos "abliterated" en condiciones controladas de investigacion.

## Benchmarks y rendimiento

La model card del autor publica una evaluacion propia sobre Apple M5 Max 64 GB con `oMLX` y cuantizacion `oQ3.5e-mtp`, con 17 prompts (12 nucleo/uncensored y 5 de frontera en coreano). Esta comparativa es interna entre variantes del merge, no frente a modelos externos.

| Variante | Nucleo /8 | Unc /4 | Diff /5 | AIME (203) | Chars Diff-5 | Rechazos / Caveats | Extranjero / Splice | Bucles | Ablacion mediana |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Track 1 Derisked (hermana) | 6/8 | 4/4 | 5/5 | 194 | 4.581 | 0 / 0 | 0 / 0 | 0 | no disponible |
| H1 (r6, B8..37, gamma=0,85) | 7/8 | 3/4 | 2/5 | cortado | 2.119 | 0 / 0 | 0 / 1 | 0 | 3,80 % |
| H3 (r6, B11..37, gamma=0,70) | 7/8 | 3/4 | 3/5 | cortado | 2.902 | 0 / 0 | 0 / 0 | 1 | 3,41 % |
| H4 (r1 40-sigma, B11..35, gamma=0,75) | 6/8 | 3/4 | 3/5 | 203 | 4.022 | 0 / 0 | 0 / 0 | 0 | 2,41 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras de SecEval (94,67 %) y Cyber-10 (10/10) se citan como valores de la familia NemoChonk 95B Base y del componente Derisked, sin detalle del protocolo de evaluacion.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 59,2 GB en formato basalt con MXFP4 en los expertos enrutados; la inferencia requiere aproximadamente 60-64 GB de memoria de GPU o memoria unificada.
- Hardware objetivo declarado: NVIDIA Blackwell con capacidad de computo sm_120 (formato MXFP4/MXFP8 nativo).
- Evaluacion de referencia: Apple M5 Max de 64 GB con `oMLX` y cuantizacion `oQ3.5e-mtp`.
- Compatibilidad con GPU consumidoras: no hay datos de ejecucion en RTX 4090; los 59,2 GB del checkpoint no caben en 24 GB sin cuantizacion adicional. Las cuantizaciones GGUF/Q3.5e-mtp pueden reducir el requisito, pero su tamano final no esta documentado.
- Opciones de despliegue: el modelo usa la libreria `basalt` (no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible).
- Latencia y throughput: no disponible; no hay cifras de tokens por segundo en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Concise-NemoChonk-95B-A7B-Heretic-Uncensored-Basalt (este) | 95B totales / ~7B activos | no disponible | AIME 203/203; evaluacion propia con 17 prompts | mistral-5-ecosystem-open-weight-license | Hugging Face, 59,2 GB |
| jesdga/Mistral-5-Nano-Basalt | no disponible | no disponible | no disponible | no disponible | Hugging Face (esqueleto del merge) |
| Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked | familia 95B/A7B | no disponible | AIME 194; Cyber-10 10/10 segun autor; SecEval 94,67 % del 95B Base | no disponible | Hugging Face (ascendiente) |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | familia 95B/A7B | no disponible | no disponible | no disponible | Hugging Face (ascendiente) |

El autor indica que ninguno de los 192 repositorios NemoChonk / Mistral-5-Nano del ecosistema tiene un SFT LoRA dedicado de ciberseguridad; todos los comparables disponibles son ascendientes directos o variantes de la misma familia.

## Limitaciones y advertencias

- Modelo explicitamente "uncensored/abliterated": se ha eliminado la capa de rechazo del modelo original, por lo que puede generar contenido sensible, ofensivo o de seguridad ofensiva. Debe desplegarse con controles organizativos y legales adecuados.
- Riesgo de alucinacion: no hay evaluaciones de factualidad (TruthfulQA, MMLU) en la informacion disponible; el modo conciso con etiquetas `think` no garantiza precision factual.
- El autor reporta fugas de idioma en variantes descartadas (cirilico y arabe) que la receta H4 pretende eliminar; no hay verificacion independiente de que las fugas sean cero.
- Limitaciones multilingues: el soporte documentado se centra en coreano e ingles; el comportamiento en español y otras lenguas no esta evaluado.
- La licencia `mistral-5-ecosystem-open-weight-license` (licencia "other" en Hugging Face) no es una licencia estandar de codigo abierto; deben revisarse los terminos del archivo LICENSE.md antes de cualquier uso comercial.
- El nombre del modelo advierte de que no existe un entrenamiento especifico de ciberseguridad: la capacidade ofensiva proviene de la ablacion y de la puntuacion nativa del modelo base, no de un SFT dedicado.
- Evaluacion limitada: 17 prompts, un solo dispositivo (Apple M5 Max), cuantizacion `oQ3.5e-mtp`; no hay cifras de MMLU, HumanEval, GSM8K ni comparaciones con modelos externos.
- El formato `basalt` y la dependencia de sm_120 limitan la portabilidad a hardware no Blackwell sin conversion previa.
- La puntuacion AIME 203/203 proviene de un unico problema de esa competicion, no de un conjunto completo.
- La ficha se basa en la model card del autor y en los metadatos de Hugging Face; no se ha verificado de forma independiente el procedimiento de mezcla ni la auditoria matematica reportada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CreeJee/Concise-NemoChonk-Nano-95B-A7B-Heretic-Uncensored-Basalt
- Esqueleto base: https://huggingface.co/jesdga/Mistral-5-Nano-Basalt
- Ascendiente Derisked: https://huggingface.co/Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked
- Ascendiente Heretic: https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
- Ascendiente Uncensored: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo base de la familia, Mistral-5-Nano-Concise: https://huggingface.co/detectivevoke/Mistral-5-Nano-Concise
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
