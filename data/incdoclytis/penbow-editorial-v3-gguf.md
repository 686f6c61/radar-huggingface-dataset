# incdoclytis/penbow-editorial-v3-GGUF

## Resumen

Penbow Editorial v3 GGUF es una familia de modelos de lenguaje afinados para edicion editorial de ficcion, desarrollados por el usuario incdoclytis (proyecto Penbow) a partir de Qwen/Qwen3.5-4B y Qwen/Qwen3.5-9B. El objetivo concreto es revisar continuidad narrativa, punto de vista (POV), coherencia logica, canon de una Story Bible, setups y payoffs, convenciones de libro y sugerencias conservadoras de correccion en manuscritos de ficcion en ingles.

El ajuste fino se realizo sobre 1.304 ejemplos de edicion editorial sin contaminacion, fusionados a precision completa en CPU y cuantizados posteriormente con una matriz de importancia especifica para ficcion y JSON estructurado generada con llama-imatrix (llama.cpp b13683). Se distribuye exclusivamente en formato GGUF en tres variantes: 4B en Q3_K_M y Q4_K_M, y 9B en Q4_K_M, con un tamano de repositorio de 5,0 GB.

Su relevancia actual radica en dos factores: por un lado, ofrece un caso poco comun de modelo pequeno (4B-9B) especializado en una tarea editorial muy restringida y ejecutable en local sobre hardware de consumo; por otro, publica checksums SHA-256 verificados y benchmarks internos sobre conjuntos held-out sin solapamiento de nombres, lo que permite evaluar la calidad concreta del ajuste frente al modelo base y a una iteracion previa (LoRA v2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5, tipo no especificado en la ficha) |
| Parametros totales | 4.205.751.296 (variante 4B); 9B no disponible en detalle |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q3_K_M (imatrix, 4B), Q4_K_M (imatrix, 4B y 9B) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La familia se construye mediante ajuste fino supervisado (LoRA) sobre modelos base Qwen/Qwen3.5-4B y Qwen/Qwen3.5-9B. El autor no detalla la arquitectura interna de los modelos base; unicamente se identifica la familia como transformadores densos de Qwen3.5. El conjunto de entrenamiento consta de 1.304 ejemplos de edicion editorial de ficcion sin contaminacion, orientados a deteccion de continuidad, POV, logica, canon de Story Bible, setups y payoffs, convenciones de libro y sugerencias conservadoras de correccion.

Tras el entrenamiento, los pesos se fusionaron a precision completa en CPU y se cuantizaron con llama-imatrix (build b13683 de llama.cpp) utilizando una matriz de importancia especifica que combina texto de ficcion con JSON estructurado, lo cual resulta relevante porque la tarea requiere salida en JSON (casos evaluados como 20-Case JSON, 7-Case Story Bible & Focus, 6-Case v3 Features). No se menciona el uso de RLHF, DPO ni otras tecnicas de alineacion adicionales, ni el volumen de tokens de entrenamiento.

## Capacidades

- Edicion editorial de ficcion en ingles: deteccion de errores de continuidad, cambios de POV, incoherencias logicas y conflictos con el canon de la Story Bible.
- Revision de setup/payoff ("Chekhov's Gun") en manuscritos completos y verificaciones Pass 2 de contradicciones.
- Adaptacion a convenciones de libro y generacion de sugerencias conservadoras de correccion en JSON estructurado.
- Salida en JSON valida, requisito explicito de la tarea (los benchmarks internos miden la tasa de acierto en JSON sobre 20 casos).
- Soporte de enfoque de edicion ("Focus" mode, por ejemplo Focus=POV).
- Funcionamiento local en llama.cpp y compatibilidad con la app de escritorio Penbow (Preferences -> Language -> Local Editorial Pack).
- No se declaran capacidades de codigo, matematicas, vision, audio, tool calling, agentes ni modo de razonamiento con etiquetas think.

## Casos de uso

- Revision de continuidad en novelas en produccion: el modelo detecta contradicciones entre capitulos y cambios involuntarios de POV sobre fragmentos de prosa sin anclas de calendario, una tarea para la que los benchmarks internos muestran acierto de 10/14 verdaderos positivos y 20/20 en formato JSON en la variante 4B Q4_K_M.
- Auditoria de una Story Bible: con entrada estructurada de canon + escena, verifica contradicciones (casos medidos: 6/7 en la variante 4B v3 Q4_K_M, 5/7 en 9B) incluyendo escenas limpias y bluffs intencionados.
- Verificacion Pass 2 sobre manuscrito completo: la suite v3 Features evalua contradicciones reales, rechazo de suenos y rechazo de bluffs; la variante 9B alcanza 6/6 y la 4B Q3_K_M tambien 6/6.
- Deteccion de setups abandonados o payoffs sin setup: util en revisiones editoriales intermedias de novelas en serie.
- Adaptacion a convenciones de libro (formato, estilo, nomenclatura) en el flujo de edicion de Penbow Desktop, ejecutandose 100% en local por loopback (127.0.0.1).
- Sugerencias de correccion conservadoras en un editor de escritorio: dado que genera JSON estructurado y funciona en llama.cpp local, puede integrarse en pipelines de edicion de autores sin subir el manuscrito a la nube.
- Uso en portatil o equipo sin GPU: la variante 4B Q3_K_M (2,30 GB) esta pensada para equipos con 8 GB de RAM y procesa escenas en 8 nucleos de CPU (benchmark de la variante 4B v3 Q4_K_M: 33,9 s y 4,2 s; la Q3_K_M no tiene dato de CPU publicado).

## Benchmarks y rendimiento

Resultados internos publicados por el autor (llama.cpp b13683, conjuntos held-out sin solapamiento de nombres). Se reproduce la tabla tal cual la ofrece la ficha:

| Modelo | Val loss (ppl) | 20-Case JSON | TP verificados / 14 | FP | Precision | Limpias / 7 | Story Bible & Focus / 7 | v3 Features / 6 | Tokens prop. medios | GPU en caliente / escena | CPU 8 nucleos (`locked_door` / `noir_clean`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Stock Qwen3.5-4B (`Q4_K_M`) | — | 19/20 | 10/14 | 2 | 83,3% | 6/7 | — | — | 1.684 | 34,5 s (T4) | 242,6 s / 220,0 s |
| LoRA v2 4B (`Q4_K_M`) | 0,604 | 20/20 | 10/14 | 1 | 90,9% | 6/7 | 5/7 | — | 248 | 5,8 s (T4) | 47,3 s / 17,3 s |
| **LoRA v3 4B (`imatrix Q4_K_M`)** | 0,521 (1,68) | 20/20 | 10/14 | 2 | 83,3% | 6/7 | 6/7 | 5/6 | 244 | 5,4 s (T4) | 33,9 s / 4,2 s |
| **LoRA v3 4B (`imatrix Q3_K_M`)** | 0,521 (1,68) | 20/20 | 6/14 | 1 | 85,7% | 7/7 | 3/7 | 6/6 | 147 | 3,8 s (T4) | — |
| **LoRA v3 9B (`imatrix Q4_K_M`)** | 0,434 (1,54) | 20/20 | 10/14 | 1 | 90,9% | 6/7 | 5/7 | 6/6 | 177 | 4,9 s (L4) | — |

Observaciones: todos los modelos v3 mantienen 20/20 en validez de JSON; el 9B Q4_K_M obtiene la mejor precision (90,9%), el menor valor de perdida (0,434) y 6/6 en la suite v3; la variante 4B Q3_K_M mejora la latencia (3,8 s con T4) y la tasa de falsos positivos pero reduce los verdaderos positivos a 6/14 en el conjunto de 20 casos.

## Requisitos de hardware

- VRAM/RAM estimada: 2,30 GB de pesos para la 4B Q3_K_M (perfil "Compact", 8 GB de RAM); 2,74 GB para 4B Q4_K_M (perfil "Standard", recomendado); 5,68 GB para 9B Q4_K_M (perfil "High-Accuracy", 16+ GB de RAM o GPU). El repo completo ocupa 5,0 GB.
- GPU de referencia en los benchmarks: NVIDIA T4 para las variantes 4B (5,4 s y 3,8 s por escena) y NVIDIA L4 para la 9B (4,9 s por escena).
- Cabe en GPU de consumo: los tres GGUF son compatibles con llama.cpp, por lo que entran en GPUs de 8-16 GB de VRAM (no se publican metricas para RTX 4090, 3090 ni similares).
- Despliegue: llama.cpp (build b13683), llama-imatrix para recuantizacion, y la integracion nativa en Penbow Desktop con verificacion SHA-256 y ejecucion por loopback (127.0.0.1). No se mencionan vLLM, TGI ni Ollama.
- Latencias CPU publicadas (8 nucleos, variante 4B v3 Q4_K_M): 33,9 s en el caso `locked_door` y 4,2 s en `noir_clean`. El modelo base stock tardaba 242,6 s / 220,0 s, por lo que el ajuste y la matriz de importancia reducen la longitud de salida (1.684 -> 244 tokens medios propuestos) y con ello el tiempo.
- Throughput en tokens por segundo no disponible.

## Comparativa con modelos similares

No se describen en la informacion disponible modelos externos comparables de edicion editorial. La comparacion relevante que si se publica es frente a versiones anteriores y al modelo base:

| Modelo | Parametros | Contexto | Val loss / rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| Penbow Editorial v3 4B (Q4_K_M) | 4,2 B | no disponible | Val loss 0,521; 20/20 JSON; 10/14 TP; 6/7 BB | Apache 2.0 | GGUF |
| Penbow Editorial v3 4B (Q3_K_M) | 4,2 B | no disponible | Val loss 0,521; 20/20 JSON; 6/14 TP; 7/7 limpias | Apache 2.0 | GGUF |
| Penbow Editorial v3 9B (Q4_K_M) | no disponible | no disponible | Val loss 0,434; 20/20 JSON; 10/14 TP; precision 90,9% | Apache 2.0 | GGUF |
| LoRA v2 4B (Q4_K_M, iteracion previa) | 4,2 B | no disponible | Val loss 0,604; 20/20 JSON; 10/14 TP | Apache 2.0 | GGUF |
| Stock Qwen3.5-4B (Q4_K_M) | 4,2 B | no disponible | 19/20 JSON; 10/14 TP; 2 FP; precision 83,3% | Apache 2.0 | GGUF |

## Limitaciones y advertencias

- El modelo solo admite ingles (`language: en`); no hay soporte multilingue declarado.
- No se publica la longitud de contexto, dato critico para evaluar el uso con escenas o manuscritos largos (la suite v3 incluye comprobaciones Pass 2 sobre manuscrito completo, pero no se informa del tamano maximo de entrada).
- No existe informacion publicada sobre sesgos, tratamientos de contenido sensible ni evaluaciones de seguridad.
- Riesgo de alucinacion no cuantificado fuera del conjunto interno: aunque el JSON es valido en 20/20 casos, la tasa de falsos positivos llega a 2 en la variante 4B Q4_K_M y la de falsos negativos es notable (solo 6/14 TP en la 4B Q3_K_M y 10/14 en las demas).
- Licencia Apache 2.0 permite uso comercial, pero el modelo base (Qwen3.5) puede tener sus propios terminos; conviene verificar la licencia del modelo base antes de redistribuir derivados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion externa de la comunidad ni pruebas independientes.
- El autor cita modelos base Qwen/Qwen3.5-4B y Qwen/Qwen3.5-9B, pero los metadatos de pesos completos solo aportan el conteo de la variante 4B.
- Disenado para una tarea muy acotada (edicion editorial de ficcion con salida JSON): no se recomienda como modelo generalista de generacion, codigo o razonamiento abierto.
- La integracion en Penbow Desktop ejecuta por loopback; cualquier exposicion a red requeriria anadir capas de seguridad no descritas.

## Enlaces

- Hugging Face: https://huggingface.co/incdoclytis/penbow-editorial-v3-GGUF
- Repositorio Penbow (aplicacion): https://github.com/nechanical/writingapp
- Scripts de entrenamiento y prompts: https://github.com/nechanical/writingapp/tree/main/tools/editorial_llm
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
