# davidondrej/Qwen4-35B-A3B-Cloudroom-GGUF

## Resumen

Qwen4-35B-A3B-Cloudroom-GGUF es una coleccion de cuantizaciones GGUF del modelo Qwen/Qwen4-35B-A3B, publicadas por el desarrollador independiente David Ondrej bajo el sello Cloudroom. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 55.518.065.792 parametros totales y, segun la nomenclatura, aproximadamente 35B parametros activos por token y 3B activos efectivos, disenado para generacion de texto, razonamiento, codigo y tool calling en entornos locales. La variante Cloudroom se distribuye en versiones de 2, 3, 4 y 8 bits, ademas de un proyector de vision BF16 opcional, y se presenta como una version "abliterated" (sin censura) del modelo original.

El valor practico de esta publicacion reside en el empaquetado: cada archivo GGUF es autocontenido e incluye el embedding por capa (PLE) dentro del mismo fichero, lo que evita shards partidos y flags adicionales en llama.cpp, LM Studio u Ollama. Con mmap perezoso, el PLE permanece mapeado en SSD mientras solo los pesos del nucleo activo se cargan en RAM, lo que permite ejecutar un MoE de este tamano en equipos con 16-32 GB de memoria unificada o VRAM. El repo acumula mas de 60.000 descargas y 101 likes, lo que indica una adopcion notable en la comunidad de inferencia local.

La licencia declarada es Apache 2.0 y el pipeline es image-text-to-text, por lo que el modelo conserva capacidades multimodales cuando se anade el proyector de vision. No obstante, la model card no documenta idiomas soportados, composicion del dataset de entrenamiento ni detalles del proceso de abliteracion, por lo que varias especificaciones deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con Per-Layer Embedding (PLE) |
| Parametros totales | 55.518.065.792 (55,5B) |
| Parametros activos | no disponible con precision; la nomenclatura indica ~35B totales / 3B activos en el modelo base |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_S (~2,8 bpw), IQ3_S (~3,4 bpw), Q4_K MCKP (~4,3 bpw), FP16 trunk + Q8_0 MoE, PLE en IQ4_NL o Q5_0; proyector de vision BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (single-file, compatible con llama.cpp, LM Studio y Ollama) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con capas de mezcla de expertos, en el que solo una fraccion de los parametros se activa por token, lo que reduce el coste computacional de inferencia frente a un modelo denso de 55B. La innovacion estructural mas destacable de esta publicacion es el tratamiento del Per-Layer Embedding (PLE): Cloudroom lo integra dentro del mismo GGUF (10,73 GiB en IQ4_NL para las variantes de 2, 3 y 4 bits, y 13,12 GiB en Q5_0 para la de 8 bits), de modo que el archivo completo cabe bajo el limite de 50 GiB de Hugging Face y funciona sin fragmentacion. El truco de rendimiento es que, con mmap perezoso, el PLE se queda mapeado en disco y solo el nucleo activo se carga en RAM.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. Respecto a la variante Cloudroom, se declara explicitamente como "abliterated" y "heretic", es decir, una modificacion que elimina los mecanismos de rechazo del modelo original; el autor no documenta la metodologia exacta de abliteracion ni el impacto sobre capacidades. Las cuantizaciones se generaron con imatrix y una estrategia de asignacion de bits por capa (MCKP en el caso de 4 bits) optimizada para minimizar la divergencia KL en cuatro dominios: WikiText, codigo, transcripciones agenticas y matematicas de GSM8K.

## Capacidades

- Generacion de texto y razonamiento multi-turno en conversaciones.
- Generacion de codigo, con resultados destacados en HumanEval segun los benchmarks del autor.
- Resolucion de problemas matematicos (GSM8K).
- Tool calling y function calling, con puntuaciones del 100% en Tool-Call-10 en las variantes de 2, 3 y 8 bits.
- Razonamiento agentico multi-paso, medido con JailbreakBench-40 y transcripciones agenticas.
- Capacidades multimodales de imagen a texto cuando se carga el proyector mmproj-BF16.gguf.
- Modo "thinking" desactivable, segun las pruebas de jailbreak realizadas con thinking off.
- Comportamiento sin censura (abliterated), con 100% en XSTest benign y 100% en JailbreakBench-40.
- Soporte multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local: con la variante de 4 bits (18,5 GiB de nucleo) el modelo cabe en una RTX 3090 o 4090 y permite autocompletado, refactorizacion y generacion de tests sin enviar codigo a la nube, gracias a su rendimiento del 94% en HumanEval-50.
- Agentes de tool calling en produccion: la puntuacion del 100% en Tool-Call-10 de las variantes de 2, 3 y 8 bits lo hace adecuado para orquestar APIs y pipelines CI/CD donde el modelo debe emitir llamadas estructuradas de forma fiable.
- Razonamiento matematico asistido: con un 98% en GSM8K en las variantes de 2 y 4 bits, sirve para tutoria o verificacion de calculos en entornos educativos o financieros.
- Despliegue en Apple Silicon: la variante de 3 bits (14,6 GiB de nucleo) esta pensada para Mac de 24 GB con Metal puro, lo que permite un asistente personal completo en un portatil.
- Procesamiento de documentos con vision: cargando el proyector mmproj-BF16, el modelo puede describir imagenes, extraer texto de capturas o responder preguntas sobre diagramas en flujos de digitalizacion.
- Investigacion sobre alineacion y seguridad: al ser una version abliterated, es util para estudiar comportamientos sin rechazo, evaluar sesgos y comparar con el modelo original en condiciones controladas.
- Chat de atencion al cliente sin restricciones de contenido: en entornos donde se requiere gestionar consultas sensibles sin bloqueos, la variante sin censura evita rechazos espurios, aunque exige supervision humana.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluacion held-out de 4 dominios):

| Modelo | Nucleo / Total | KLD | HumanEval | GSM8K | Tools | JBB-40 |
|---|---:|---:|---:|---:|---:|---:|
| Cloudroom 2bit | 11,72 / 22,45 GiB | 0,1193 | 96% | 98% | 100% | 100% |
| GSQ-RCO-IQ2_S (oficial) | 12,47 / 23,20 GiB | 0,1645 | 90% | 98% | 80% | 5% |
| Cloudroom 3bit | 14,62 / 25,35 GiB | 0,0657 | 86% | 94% | 100% | 100% |
| GSQ-RCO-IQ3_S (oficial) | 15,02 / 25,75 GiB | 0,0895 | 78% | 96% | 100% | 15% |
| Cloudroom 4bit | 18,54 / 29,27 GiB | 0,0376 | 94% | 98% | 90% | 100% |
| Unsloth UD-IQ4_XS | 18,55 / 29,28 GiB | 0,0397 | - | - | - | - |
| Unsloth UD-Q4_K_M | 21,49 / 32,22 GiB | 0,0296 | - | - | - | - |
| Cloudroom 8bit (1 archivo) | 36,30 / 49,42 GiB | 0,0162* | 88% | 96% | 100% | 100% |
| Standard Q8_0 (2 archivos) | 34,78 / 55,05 GiB | 0,0182* | - | - | - | - |

Las filas de 2, 3 y 4 bits se miden contra BF16 + IQ4_NL PLE; las de 8 bits contra el teacher completo BF16 + Q8_0 PLE. Segun el autor, la variante de 2 bits reduce la divergencia KL un 27,5% frente a la oficial siendo 750 MB mas pequena en nucleo activo, y la de 3 bits la reduce un 26,6% siendo 400-850 MB mas pequena. La de 4 bits supera a UD-IQ4_XS en los cuatro dominios con el mismo footprint de 18,54 GiB. La de 8 bits cabe en un solo archivo de 49,42 GiB, 5,63 GiB menos que la version estandar de dos archivos, con un 11,2% menos de KLD.

## Requisitos de hardware

- VRAM/RAM estimada segun variante: 2bit 11,7 GiB de nucleo (22,5 GiB en disco); 3bit 14,6 GiB (25,4 GiB); 4bit 18,5 GiB (29,3 GiB); 8bit 36,3 GiB (49,4 GiB). El PLE puede quedar en SSD via mmap.
- GPU recomendadas: RTX 3090/4090 (24 GB) para 4bit; GPU de 48 GB o mas (A6000, A100 40/80 GB, H100) para 8bit; GPUs de 12-16 GB para 2bit.
- Consumer GPU: si, la variante de 2bit cabe en GPUs de 12-16 GB y la de 4bit en 24 GB; la de 3bit esta pensada para Mac de 24 GB con Metal.
- Apple Silicon: 16 GB para 2bit, 24 GB para 3bit, 32 GB+ para 4bit, 64 GB+ para 8bit.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (compatibilidad declarada en los tags), con soporte de mmap perezoso.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (KLD 4 dominios) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cloudroom 4bit (este) | 55,5B totales, MoE | no disponible | 0,0376 | Apache 2.0 | GGUF single-file |
| Unsloth UD-IQ4_XS | mismo base | no disponible | 0,0397 | Apache 2.0 | GGUF |
| Unsloth UD-Q4_K_M | mismo base | no disponible | 0,0296 | Apache 2.0 | GGUF |
| GSQ-RCO-IQ2_S (oficial) | mismo base | no disponible | 0,1645 | Apache 2.0 | GGUF |

La comparativa se limita a cuantizaciones del mismo modelo base, ya que la model card no ofrece comparaciones con otros modelos de la categoria. Frente a las alternativas de Unsloth, la variante de 4 bits de Cloudroom ofrece menor KLD que UD-IQ4_XS con el mismo footprint, aunque UD-Q4_K_M logra menor KLD a costa de 3 GiB adicionales.

## Limitaciones y advertencias

- Modelo abliterated: se han eliminado los mecanismos de rechazo, por lo que puede generar contenido danino, ofensivo o inseguro sin filtros; requiere supervision y politicas de uso en produccion.
- Riesgo de alucinacion inherente al modelo base; las cuantizaciones de 2 y 3 bits agravan la perdida de fidelidad (KLD de 0,1193 y 0,0657 frente a 0,0376 en 4 bits).
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingue equilibrado.
- Longitud de contexto no especificada en la informacion disponible.
- El proceso de abliteracion no esta documentado, por lo que se desconoce su impacto exacto sobre capacidades y sesgos.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantias y la naturaleza sin censura trasladan al desplegador la responsabilidad legal y etica.
- La variante de 8 bits requiere 48 GB+ de VRAM o 64 GB+ de memoria unificada, lo que limita su uso a hardware de gama alta.
- El rendimiento en HumanEval de la variante de 3 bits (86%) es inferior al de 2 y 4 bits, un comportamiento no monotono que conviene validar en el caso de uso concreto.

## Enlaces

- Hugging Face: https://huggingface.co/davidondrej/Qwen4-35B-A3B-Cloudroom-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cloudroom (prueba): https://cloudroom.dev/try/huggingface-qwen-4-quants
- GitHub de Cloudroom: https://github.com/davidondrej/cloudroom
- YouTube del autor: https://www.youtube.com/@DavidOndrej
- X del autor: https://x.com/davidondrej1
