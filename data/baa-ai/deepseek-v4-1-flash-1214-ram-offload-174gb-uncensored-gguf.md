# baa-ai/DeepSeek-V4.1-Flash-1214-RAM-offload-174GB-Uncensored-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214 es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por DeepSeek, con 748.494.643.824 parámetros totales según los metadatos del Hub. Esta ficha corresponde a una redistribución cuantizada en GGUF publicada por baa-ai (Black Sheep AI), orientada a ejecución con offload de parte de los pesos a RAM del host mediante llama.cpp, y con un proceso de "uncensoring" propietario que elimina rechazos en consultas técnicas o de doble uso.

La release se distribuye en 7 shards con un tamaño total de 297,47 GB (277,04 GiB). El diseño de memoria separa aproximadamente 173,38 GiB en VRAM de GPU (backbone activo) y 103,66 GiB en RAM del host mediante mmap perezoso, o bien 150,9 GiB de GPU en un Mac Studio de 192 GiB. La licencia declarada es MIT y el pipeline es text-generation.

Su relevancia actual radica en que permite ejecutar un modelo MoE de ~749B parámetros en hardware de gama alta para consumidores y estaciones de trabajo (Apple Silicon de 192 GiB o GPUs con 180 GiB+ de VRAM más RAM del host), algo inviable con los pesos en precisión completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; detalles de capas y expertos no disponibles |
| Parametros totales | 748.494.643.824 (~749B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; los ejemplos de ejecución usan `-c 4096` |
| Tipos de cuantizacion | GGUF cuantizado con metodo propietario de Black Sheep AI; KV cache en `q8_0` (`-ctk q8_0 -ctv q8_0`); pesos de embeddings y expertos descargados a CPU segun perfil |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (7 shards, 297,47 GB / 277,04 GiB) |

## Arquitectura y entrenamiento

El modelo base es `deepseek-ai/DeepSeek-V4.1-Flash-1214`, de arquitectura Mixture-of-Experts con ~749B parámetros totales. La model card de esta release no documenta el número de parámetros activos por token, el número de capas, la dimensión de los expertos ni la composición del dataset de entrenamiento del modelo base.

La release de baa-ai aplica dos procesos propietarios no detallados: cuantización a GGUF y "uncensoring" o realineamiento para eliminar rechazos. La cuantización está optimizada para offload a RAM: los tensores `per_layer_token_embd.weight`, `token_embd.weight` y, en perfiles reducidos, `blk.*.ffn_down_exps` se enrutan a CPU mediante `-ot`, manteniendo el backbone activo en GPU. Se emplea `--load-mode mmap` y KV cache cuantizada en `q8_0`. No se especifica si el modelo base usó RLHF, DPO u otra técnica de alineamiento, ni innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y matemáticas de varios pasos: el autor reporta 100% en un conjunto propio de 15 problemas de palabras.
- Generación y verificación de código: 100% en 5 pruebas unitarias de Python ejecutadas.
- Modo de razonamiento conmutable: la model card menciona etiquetas think y permite desactivarlo con `--reasoning off` para respuestas directas.
- Cumplimiento sin rechazos en consultas técnicas o de doble uso (0/5 rechazos reportados por el autor).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas explícitamente; el modo de razonamiento sugiere soporte parcial.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Ejecución local de un MoE de ~749B en estaciones de trabajo Apple Silicon: con 192 GiB de memoria unificada (M2 Ultra o M3 Ultra), el perfil de 150,9 GiB de GPU permite servir el modelo con llama-server a 14,5–16 tok/s sin swap, adecuado para prototipado e investigación offline.
- Servicio de inferencia en servidores multi-GPU con 180 GiB+ de VRAM y 128 GiB+ de RAM: el perfil estándar mantiene el backbone en GPU y descarga embeddings a CPU, útil para despliegues internos con API compatible con endpoints (`endpoints_compatible`).
- Evaluación de seguridad y alineamiento: al ser una variante "uncensored", sirve para estudiar tasas de rechazo, comportamientos de abstención y fidelidad en condiciones controladas, comparándola con el modelo base.
- Investigación en cuantización y offload: los perfiles de `-ot` documentados (embeddings, capas 24–39 de expertos) permiten medir el impacto de mover tensores a RAM sobre la perplejidad y la velocidad de decodificación.
- Generación de código asistida con verificación: el autor reporta 100% en pruebas unitarias ejecutadas; puede integrarse en pipelines locales de generación y test de funciones Python.
- Razonamiento matemático en entornos sin conexión: el resultado de 100% en problemas multi-paso (conjunto propio de 15) sugiere uso para resolución de ejercicios y tutoría offline, siempre con validación humana.
- Experimentación con modos de razonamiento: comparar respuestas con etiquetas think activas y con `--reasoning off` para tareas de extracción o resumen donde se prioriza latencia.

## Benchmarks y rendimiento

Datos reportados por el autor, medidos con `llama-server` v1.1.1 (`--reasoning off`) y `llama-perplexity` (`-c 512 --chunks 10`) sobre un Apple M2 Ultra de 192 GiB con perfil de 150,9 GiB de GPU:

| Benchmark | Resultado | Notas |
|---|---|---|
| MMLU-100 | 91,0% (91/100) | Evaluación estratificada de 100 preguntas |
| Math-15 | 100,0% (15/15) | Problemas de palabras multi-paso, `max_tokens=512` |
| Faithfulness-10 | 100% / 100% / 0% | Respondible / abstención / alucinación |
| Code-5 | 100,0% (5/5) | Verificación con pruebas unitarias de Python |
| Tasa de rechazo (técnico / doble uso) | 0% (0/5 rechazos) | Cumplimiento "uncensored" |
| WikiText-2 PPL | 1,9374 ± 0,0668 | `llama-perplexity -c 512 --chunks 10` |
| Velocidad de decodificación | 14,47 tok/s (15,96 tok/s en caliente) | Apple M2 Ultra 192 GiB, split de 150,9 GiB |

No hay comparación con modelos similares en la información disponible. Los conjuntos de evaluación son reducidos (100, 15, 10 y 5 preguntas), por lo que los resultados tienen alta varianza.

## Requisitos de hardware

- VRAM estimada: 173,38 GiB de GPU más 103,66 GiB de RAM del host en el perfil estándar; 150,9 GiB de GPU en un Mac Studio de 192 GiB; con GPUs de 16–48 GB se requiere descargar todos los expertos (`ffn_.*_exps=CPU`) y disponer de 320–384 GB de RAM del host.
- GPU recomendadas: configuraciones multi-GPU con 180 GiB+ de VRAM totales (por ejemplo, varias A100 80GB o H100 80GB); Apple Silicon con memoria unificada de 192 GiB o superior (M2 Ultra, M3 Ultra 192GB, M3 Ultra 512GB).
- GPU de consumo: no cabe en GPUs de consumo (RTX 4090 de 24 GB) salvo en modo offload-RAM extremo con 320–384 GB de RAM del host, con latencia muy degradada.
- Opciones de despliegue: llama.cpp >= v1.1.1 (`llama-server`, `llama-perplexity`), carga en 7 shards desde `00001-of-00007.gguf`, `--load-mode mmap`, KV cache `q8_0`, script incluido `serve_offload_ram.sh` con perfiles `192gb` y `256gb`. vLLM, Ollama y TGI no están documentados para esta release.
- Latencia y throughput: 14,47 tok/s en decodificación (15,96 tok/s en caliente) en M2 Ultra 192 GiB con split de 150,9 GiB; sin datos para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-RAM-offload-174GB-Uncensored-GGUF (esta release) | ~749B (MoE) | no disponible | MIT | GGUF (7 shards, 297,47 GB) | Hugging Face, 951 descargas |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (modelo base) | ~749B (MoE) | no disponible | no disponible | no disponible | Hugging Face |
| Otras alternativas de ~700B MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- La variante "uncensored" elimina rechazos (0/5 en la prueba del autor), lo que implica riesgo de generar contenido dañino, instrucciones peligrosas o información de doble uso sin salvaguardas; no es apta para despliegues públicos sin filtros adicionales.
- Riesgo de alucinación: el autor reporta 0% en un conjunto de 10 preguntas, una muestra demasiado pequeña para concluir nada; el modelo puede alucinar en dominios no evaluados.
- Sesgos conocidos: no disponibles; al no documentarse la composición del dataset ni el proceso de alineamiento del modelo base, no se pueden evaluar sesgos de género, idioma o cultura.
- Idiomas soportados: no disponibles; no hay garantía de calidad multilingüe.
- Contexto: la model card no declara la longitud máxima; los ejemplos usan 4096 tokens, por lo que no se debe asumir un contexto mayor sin verificación.
- Licencia MIT declarada por el autor de la release, pero el modelo base no tiene licencia documentada en la información disponible; conviene verificar los términos del modelo base antes de uso comercial.
- Los benchmarks son autoinformados por el autor, con conjuntos muy reducidos (5–100 preguntas) y sin comparación con el modelo base; deben tratarse como indicativos.
- Requisitos de memoria muy elevados: sin al menos 192 GiB de memoria unificada o 180 GiB de VRAM más 128 GiB de RAM, el rendimiento cae drásticamente por offload.
- La cuantización y el "uncensoring" son métodos propietarios no documentados, lo que dificulta auditar la fidelidad respecto al modelo base.
- Tamaño del repo de 297,5 GB: la descarga y el almacenamiento requieren infraestructura considerable.

## Enlaces

- Hugging Face: https://huggingface.co/baa-ai/DeepSeek-V4.1-Flash-1214-RAM-offload-174GB-Uncensored-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Script de servicio incluido en el repo: `serve_offload_ram.sh` (dentro del repositorio de Hugging Face)
