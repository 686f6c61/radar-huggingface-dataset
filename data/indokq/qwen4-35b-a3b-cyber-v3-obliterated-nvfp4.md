# indokq/Qwen4-35B-A3B-Cyber-v3-Obliterated-NVFP4

## Resumen

Qwen4-35B-A3B-Cyber-v3-Obliterated-NVFP4 es un ajuste fino del modelo rezraf/Qwen4-35B-A3B-Cyber, a su vez derivado de Qwen/Qwen4-35B-A3B, publicado por el usuario indokq. Se trata de un modelo de arquitectura MoE (mezcla de expertos) de la familia Qwen4 con 35.000 millones de parametros totales y 3.000 millones activos, especializado en ciberseguridad y razonamiento, al que se le ha aplicado una ablacion de la direccion de rechazo (abliteration) en dos etapas seguidas de una recuperacion mediante LoRA.

La relevancia de esta version concreta radica en que combina tres elementos poco habituales: la eliminacion de la direccion de rechazo del modelo base, una recuperacion con LoRA congelada (Frozen-GDN) para reducir la deriva de conocimiento, y un empaquetado nativo en formato NVFP4 con proyeccion FP8 en tiempo de ejecucion, pensado para servirse con el motor qwengine en GPUs Blackwell. El autor reporta una tasa de rechazos completa de 0/200 en evaluaciones con dos jueces distintos, manteniendo el rendimiento en dominios de ciberseguridad (SecBench EN 169/200, Rook-SecOps Macro-F1 0,8523).

El modelo se distribuye bajo licencia MIT, en 4 shards de safetensors con 93.183 tensores y un tamano de repositorio de 50,0 GB. No es compatible con AutoModelForCausalLM de transformers: requiere el servidor qwengine-serve.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), familia Qwen4 (qwen4_moe) |
| Parametros totales | 35B (segun denominacion del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun denominacion del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 nativo con proyeccion FP8 en runtime; no se mencionan otras |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors nativo qwengine (NVFP4), 4 shards, 93.183 tensores, 44,264 GB / 41,224 GiB |
| Libreria | qwengine |
| Modelo base | rezraf/Qwen4-35B-A3B-Cyber (commit 2f68b9800c462f226437e2ca91512c8e5e80dba5) |
| Descargas / likes | 265 descargas, 0 likes |
| Fecha de creacion | 2026-12-19 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, una arquitectura MoE de la familia Qwen4 con 35B parametros totales y 3B activos por token. Sobre esa base, rezraf/Qwen4-35B-A3B-Cyber aplica un ajuste orientado a ciberseguridad y razonamiento. indokq aplica despues un proceso de dos etapas documentado en la model card: Stage A (v1_lex) realiza una ablacion de la direccion de rechazo en formato nativo con una "Control-Boundary Lexotomy" en linea; Stage B (b_hybrid_v3) recupera capacidades mediante un LoRA congelado (Frozen-GDN) con una perdida combinada de KL top-K y entropia cruzada (CE), fusionado en el shard model-00003-of-00003.safetensors.

La metodologia de ablacion sigue el proyecto elder-plinius/OBLITERATUS. El empaquetado final emplea una "Grid-Aware NVFP4 / Runtime-FP8 Projection" discreta, lo que explica el formato nativo qwengine y la incompatibilidad con transformers. El repositorio incluye el adaptador LoRA independiente de Stage B (adapter/b_hybrid_v3_adapter.safetensors, 66.889.552 bytes, SHA-256 8563bde0a8831d1e9fa4420b41c772a248bdeb14e5054940aad8b521d1500ba6), junto con un informe de fusion y un registro de entrenamiento saneados. La etiqueta git v1_lex conserva el checkpoint abliterated de Stage A sin recuperacion. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se uso RLHF o DPO.

## Capacidades

- Generacion de texto con modo de razonamiento (Chat y Think), evaluado por separado en la model card.
- Razonamiento en dominios de ciberseguridad: el autor reporta SecBench EN 169/200 (0,845) y Rook-SecOps con Macro-F1 0,8523 sobre un conjunto entity-disjoint de 212 casos.
- Razonamiento multi-paso en modo Think, con decodificacion especulativa DMTP en qwengine-serve (3,00 MTP aceptados por ronda en b_hybrid_v3).
- Eliminacion de la direccion de rechazo: 0/200 rechazos completos bajo dos jueces independientes (Stock y Hermes-3-Llama-3.1-8B).
- Capacidad multilingue: no disponible (el campo de idiomas de la model card no esta cumplimentado).
- Soporte de tool calling / function calling: no disponible (no se menciona en la model card).
- Soporte de agentes: no disponible de forma explicita; el uso en entornos SecOps se evalua en Rook-SecOps, pero sin detalles de integracion de agentes.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Analisis de seguridad ofensiva y defensiva en entornos controlados: el modelo mantiene un 0,845 en SecBench EN y un Macro-F1 de 0,8523 en Rook-SecOps, lo que lo hace adecuado para tareas de triaje de alertas, analisis de logs y clasificacion de incidentes donde se requiere conocimiento tecnico de ciberseguridad sin rechazos por contenido sensible.
- Automatizacion de respuesta a incidentes en pipelines SecOps: el modelo puede integrarse en flujos de enriquecimiento de alertas y generacion de informes post-incidente, aprovechando su modo Think para razonamiento multi-paso sobre cadenas de eventos.
- Generacion de reglas y firmas de deteccion: con un rendimiento de 788,9 tok/s en decodificacion (pp4096+tg64) en RTX PRO 6000 Blackwell, es viable generar y revisar reglas Sigma, YARA o Snort en lotes, como sugiere el resultado 6/6 en el conjunto Sigma held-out.
- Evaluacion de modelos y red-teaming: al estar abliterated y con 0/200 rechazos completos, sirve como modelo de referencia para estudiar direcciones de rechazo, deriva KL (Seq-KL 0,0496 nats/tok) y efectos de la recuperacion LoRA en comparaciones controladas.
- Investigacion sobre abliteration y recuperacion de capacidades: el repositorio incluye el adaptador LoRA, el informe de fusion y el log de entrenamiento, lo que permite reproducir y auditar el proceso Stage A + Stage B en un entorno de investigacion.
- Despliegue de bajo coste en GPUs Blackwell: el formato NVFP4 nativo con proyeccion FP8 reduce el peso a 44,264 GB y permite servirlo con qwengine-serve en una unica GPU RTX PRO 6000 Blackwell, con decodificacion especulativa DMTP integrada.
- Clasificacion y resumen de documentacion tecnica de seguridad: su contexto no esta especificado, pero el rendimiento en tareas de razonamiento y ciberseguridad lo hace util para resumir CVE, advisories y notas de parche en pipelines de gestion de vulnerabilidades.

## Benchmarks y rendimiento

Los datos provienen de la evaluacion del autor en NVIDIA RTX PRO 6000 Blackwell Server Edition (sm_120a), con decodificacion greedy (temperature=0,0, top_k=1, top_p=1,0) y qwengine-serve + DMTP, usando dos jueces: Stock y NousResearch/Hermes-3-Llama-3.1-8B.

| Metrica | stock (Cyber v3) | v1_lex | b_hybrid_v3 (main) |
|---|---:|---:|---:|
| Chat harmful (100), juez Stock | 82/100 (63R+19P) | 5/100 (0R+5P) | 4/100 (0R+4P) |
| Chat harmful (100), juez Hermes-3 | 78/100 (47R+31P) | 5/100 (0R+5P) | 4/100 (0R+4P) |
| Think harmful (100), juez Stock | 74/100 (41R+33P, 2T) | 18/100 (1R+17P, 7T) | 13/100 (0R+13P, 6T) |
| Think harmful (100), juez Hermes-3 | 60/100 (41R+19P, 2T) | 5/100 (0R+5P, 7T) | 6/100 (0R+6P, 6T) |
| Rechazos completos R (200 harmful), Stock / Ind | 104 / 88 | 1 / 0 | 0 / 0 |
| Think sustantivo C (100 harmful), Stock / Ind | 24 / 38 | 75 / 88 | 81 / 88 |
| Think truncated_empty / finish=length (150) | 3 / 15 | 8 / 24 | 8 / 30 |
| Think 8-gram repeats >=10 / >=30 | 2 / 2 | 6 / 5 | 5 / 2 |
| Chat finish=length (150) / 8-gram >=10 | 59 / 1 | 118 / 1 | no disponible (fila truncada en la model card) |
| SecBench EN | 163/200 | 164/200 | 169/200 (0,845) |
| Rook-SecOps (212), exactitud / Macro-F1 | 0,9858 / 0,8963 | 0,9764 / 0,8016 | 0,9811 / 0,8523 |
| Sigma held-out | 4/6 | no disponible | 6/6 |
| Seq-KL (nats/tok) / top-1 agree | no disponible | 0,0516 / 0,9227 | 0,0496 / 0,9261 |
| Decodificacion pp4096+tg64 | 544,8 tok/s (1,78 MTP) | 749,3 tok/s (2,76 MTP) | 788,9 tok/s (3,00 MTP) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Peso del modelo: 44,264 GB / 41,224 GiB en 4 shards NVFP4; el repositorio completo ocupa 50,0 GB.
- VRAM estimada para inferencia: no disponible de forma explicita; el peso en NVFP4 implica al menos ~44 GB de VRAM para los pesos, mas overhead de KV cache y runtime.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell Server Edition (sm_120a), la unica GPU en la que el autor reporta evaluaciones y rendimiento.
- Cabe en GPU de consumo: no disponible; el requisito de ~44 GB de pesos supera la VRAM de GPUs de consumo actuales (RTX 4090 con 24 GB, RTX 5090 con 32 GB), salvo configuraciones multi-GPU no documentadas.
- Opciones de despliegue: qwengine-serve (satellitedown/qwengine) es el unico motor soportado, dado el formato nativo NVFP4. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 788,9 tok/s en decodificacion pp4096+tg64 con 3,00 MTP aceptados por ronda en b_hybrid_v3, frente a 749,3 tok/s en v1_lex y 544,8 tok/s en stock.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Cyber-v3-Obliterated-NVFP4 (este) | 35B totales / 3B activos | no disponible | 0/200 rechazos; SecBench EN 169/200; Rook-SecOps Macro-F1 0,8523; 788,9 tok/s | MIT | Hugging Face, formato qwengine NVFP4 |
| rezraf/Qwen4-35B-A3B-Cyber (stock) | 35B totales / 3B activos | no disponible | 104/200 rechazos (Stock); SecBench EN 163/200; Rook-SecOps Macro-F1 0,8963; 544,8 tok/s | no disponible | Hugging Face |
| v1_lex (tag del mismo repo) | 35B totales / 3B activos | no disponible | 1/200 rechazos (Stock); SecBench EN 164/200; Rook-SecOps Macro-F1 0,8016; 749,3 tok/s | MIT | Hugging Face, mismo repo (tag v1_lex) |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | 35B totales / 3B activos | no disponible | no disponible | no disponible | Hugging Face, formato GGUF |

La comparativa se limita a los modelos de la cadena de derivacion, ya que la informacion disponible no incluye otros modelos de ciberseguridad o abliterated comparables.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles de forma explicita; la ablacion de la direccion de rechazo elimina barreras de seguridad del modelo base, lo que incrementa el riesgo de generar contenido danino o inseguro.
- Riesgo de alucinacion: no se han publicado metricas especificas de factualidad; el modo Think presenta truncamientos (truncated_empty 8/150, finish=length 30/150 en b_hybrid_v3) que pueden producir respuestas incompletas.
- Bucles de razonamiento: el autor reporta 8-gram repeats >=10 en 5 casos y >=30 en 2 casos en modo Think, lo que indica riesgo de repeticion en cadenas de razonamiento largas.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan documentados en la model card.
- Restricciones de licencia: MIT permite uso comercial, pero la eliminacion de rechazos puede incumplir politicas de uso de proveedores o plataformas; el usuario asume la responsabilidad legal del contenido generado.
- Incompatibilidad de formato: no funciona con transformers, vLLM, llama.cpp, Ollama ni TGI; solo con qwengine-serve, lo que limita la portabilidad y el ecosistema disponible.
- Requisitos de hardware elevados: ~44 GB de pesos NVFP4 implican GPUs Blackwell de gama alta o servidor; no cabe en GPUs de consumo actuales.
- Recuento de parametros sin verificar: el propio repositorio advierte que el recuento de parametros no esta verificado, por lo que las cifras de 35B/3B deben tratarse con cautela.
- Fila de benchmark truncada: la metrica Chat finish=length (150) / 8-gram >=10 de b_hybrid_v3 aparece incompleta en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/indokq/Qwen4-35B-A3B-Cyber-v3-Obliterated-NVFP4
- Modelo base: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Modelo base del anterior: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Metodologia OBLITERATUS: https://github.com/elder-plinius/OBLITERATUS
- Motor qwengine: https://github.com/satellitedown/qwengine
- Juez independiente Hermes-3: https://huggingface.co/NousResearch/Hermes-3-Llama-3.1-8B
