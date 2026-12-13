# esatapedico/Qwen4-35B-A3B-NVFP4-MTP-GGUF

## Resumen
Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen (Alibaba). Con 35 mil millones de parametros totales y aproximadamente 3 mil millones activos por token, emplea una arquitectura hibrida que combina Gated-DeltaNet con Qwen-Sparse-Attention, e incorpora una torre de vision nativa y una ventana de contexto de hasta 1 millon de tokens. El repositorio analizado, publicado por el usuario esatapedico, no contiene el modelo original sino una familia de conversiones a formato GGUF cuantizadas en NVFP4 para GPU Blackwell (sm_120).

La relevancia de esta publicacion reside en su enfoque de despliegue: ofrece seis niveles de cuantizacion (LOW, MEDIUM, MID-HIGH, HIGH, VERY-HIGH y HIGHEST) que comparten un backbone de expertos en NVFP4 byte-identico, diferenciandose en la precision del tronco, embeddings, tabla PLE y cabeza MTP. Incluye una cabeza de decodificacion especulativa MTP integrada en cada fichero, lo que elimina la necesidad de un drafter separado, y un sidecar de vision (mmproj) para habilitar capacidades multimodales.

El objetivo declarado es mantener la densidad nativa de NVFP4 en los expertos para hardware Blackwell, ofreciendo una escalera de tamano y precision que permita elegir el equilibrio adecuado entre calidad, VRAM y velocidad. Todos los niveles requieren al menos 16 GB de VRAM en la configuracion del autor, y el rango de VRAM medido va de 20,4 GiB a 23,4 GiB.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) hibrida: Gated-DeltaNet + Qwen-Sparse-Attention, 40 capas, 256 expertos enrutados por capa mas experto compartido por capa |
| Parametros totales | 35B (segun denominacion del modelo base); 446.571.248 parametros reportados en safetensors del repo (dato no coincidente con la denominacion, posiblemente parcial) |
| Parametros activos | Aproximadamente 3B (denominacion A3B) |
| Longitud de contexto | 1.000.000 tokens (contexto nativo) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), IQ4_XS, Q5_0, Q6_K, Q8_0, BF16 segun nivel |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con ruta nativa NVFP4 para Blackwell sm_120 |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 40 capas, 256 expertos enrutados por capa y un experto compartido por capa. Combina mecanismos de atencion dispersa (Qwen-Sparse-Attention) con capas de estado recurrente (Gated-DeltaNet), lo que configura una arquitectura hibrida orientada a eficiencia en contexto largo. Incorpora una tabla PLE (phrase-level embedding) de 10 millones de entradas, una cabeza de borrador MTP (multi-token prediction) de una capa para decodificacion especulativa, y una torre de vision nativa.

Las conversiones del repositorio se han realizado con la ruta nativa NVFP4 de llama.cpp para Blackwell. El backbone de expertos enrutados consta de 120 tensores NVFP4 (16,88 GiB) byte-identicos en todos los niveles, con escalas por peso. El resto de componentes (tronco, embeddings, tabla PLE, cabeza MTP, atencion) varian en precision segun el nivel. La tabla PLE es el componente de mayor peso: 38,15 GiB en BF16 y aproximadamente 10 GiB en Q2_K, y es obligatoria en carga. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

## Capacidades
- Generacion de texto y razonamiento general en ingles y otros idiomas.
- Procesamiento multimodal: la torre de vision se habilita emparejando el fichero `mmproj-Qwen4-35B-A3B-NVFP4.gguf` mediante el flag `--mmproj`.
- Contexto largo: ventana nativa de hasta 1 millon de tokens.
- Decodificacion especulativa integrada: la cabeza MTP esta incluida en cada fichero GGUF, sin necesidad de un modelo borrador separado.
- Recuperacion y calidad en contexto largo potenciadas por la tabla PLE de 10 millones de entradas.
- Compatibilidad con llama.cpp y su ruta NVFP4 para GPU Blackwell.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (thinking): no disponible en la informacion proporcionada.

## Casos de uso
- Analisis de documentos extensos: gracias a su contexto nativo de 1 millon de tokens, el modelo puede procesar informes, expedientes o bases de codigo completas en una sola pasada sin necesidad de fragmentacion, lo que resulta adecuado para tareas de resumen y extraccion de informacion en entornos de investigacion.
- Asistencia multimodal en escritorio: emparejando el sidecar mmproj, el modelo puede describir imagenes, responder preguntas sobre capturas de pantalla o extraer datos de diagramas, lo que lo hace util para herramientas de accesibilidad o documentacion tecnica.
- Despliegue en estaciones de trabajo con GPU Blackwell: los niveles LOW y MEDIUM caben en configuraciones de 16 GB o mas de VRAM, permitiendo inferencia local de un modelo de 35B con calidad cercana al checkpoint original para prototipado y desarrollo.
- Generacion de codigo y documentacion tecnica: con un rendimiento reportado de 77,2 a 78,6 en MMLU y 0,945 a 0,970 en GSM8K segun nivel, el modelo es adecuado para tareas de programacion asistida y explicacion de fragmentos de codigo en pipelines de desarrollo.
- Investigacion sobre cuantizacion: la familia de seis niveles con backbone de expertos byte-identico permite estudiar el impacto de la precision del tronco, embeddings y atencion en la calidad final, util para laboratorios que investigan tecnicas de compresion.
- Procesamiento por lotes con requisitos de velocidad: el nivel LOW alcanza 97,6 tok/s, lo que lo hace adecuado para tareas de generacion masiva donde la latencia no es critica pero el throughput si, como clasificacion de textos o generacion de metadatos.
- Chat multi-turno con contexto largo: la combinacion de contexto de 1M tokens y decodificacion especulativa MTP permite mantener conversaciones extensas con historial completo sin degradacion significativa del rendimiento.

## Benchmarks y rendimiento
| Metrica | Rango entre niveles | Notas |
|---|---|---|
| Perplejidad | Ancla del checkpoint original: 4,11; todos los niveles por encima de LOW dentro de la banda de ruido | Medido por el autor |
| MMLU | 77,2 a 78,6 | Variacion maxima de 2,5 puntos entre niveles |
| GSM8K | 0,945 a 0,970 | Variacion maxima de 2,5 puntos entre niveles |
| Throughput | 97,6 tok/s (LOW) a 61,4 tok/s (HIGHEST) | Medido por el autor |

No se han publicado resultados de benchmarks adicionales (HumanEval, MMLU-Pro, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: de 20,4 GiB (LOW) a 23,4 GiB (HIGHEST) segun medicion del autor. El nivel LOW ocupa 31,8 GB en disco pero requiere 19,9 GB de VRAM.
- GPU recomendadas: GPU Blackwell con sm_120 para aprovechar la ruta nativa NVFP4. El autor indica que todos los niveles requieren al menos tarjetas de 16 GB en su configuracion, aunque la VRAM medida supera los 20 GiB.
- No existe un nivel que quepa en una unica GPU de 16 GB: la tabla PLE por si sola ocupa 38,15 GiB en BF16 y aproximadamente 10 GiB en Q2_K, y es obligatoria en carga.
- Opciones de despliegue: llama.cpp con soporte NVFP4 nativo; el flag `--mmproj` habilita la vision.
- Latencia y throughput: 97,6 tok/s en LOW y 61,4 tok/s en HIGHEST, medidos por el autor.
- Tamano en disco: de 31,80 GB (LOW) a 66,51 GB (HIGHEST); el sidecar de vision ocupa 0,90 GB.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B totales, ~3B activos | 1M | Apache 2.0 | safetensors | Checkpoint de referencia; perplejidad 4,11 |
| Qwen4-35B-A3B-NVFP4-MTP-GGUF (LOW) | 35B totales, ~3B activos | 1M | Apache 2.0 | GGUF NVFP4 | 31,80 GB en disco, 19,9 GB VRAM, 97,6 tok/s |
| Qwen4-35B-A3B-NVFP4-MTP-GGUF (HIGHEST) | 35B totales, ~3B activos | 1M | Apache 2.0 | GGUF NVFP4/BF16 | 66,51 GB en disco, 23,4 GB VRAM, 61,4 tok/s |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- Requiere hardware Blackwell (sm_120) para aprovechar la ruta NVFP4 nativa; en otras arquitecturas el rendimiento puede degradarse o la ruta no estar disponible.
- No existe ningun nivel que quepa en una GPU de 16 GB, a pesar de que el autor menciona tarjetas de 16 GB en su configuracion; la tabla PLE obligatoria impone un minimo de VRAM superior a 20 GiB.
- El modelo base esta entrenado principalmente en ingles y contenido multilingue; el rendimiento en idiomas distintos del ingles puede ser inferior.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado en contextos muy largos donde la recuperacion de informacion puede ser imperfecta.
- La licencia Apache 2.0 permite uso comercial, pero las conversiones GGUF son obra del autor del repositorio y no del equipo Qwen; conviene verificar la procedencia y las condiciones del checkpoint base.
- El dato de parametros totales en safetensors (446.571.248) no coincide con la denominacion de 35B del modelo base, lo que sugiere que el repo puede contener ficheros parciales o metadatos incompletos.
- El rendimiento medido (perplejidad, MMLU, GSM8K, throughput) procede del autor del repositorio y no ha sido verificado de forma independiente.
- La tabla PLE de 10 millones de entradas anade complejidad al despliegue y consume espacio en disco significativo incluso en cuantizaciones agresivas.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/esatapedico/Qwen4-35B-A3B-NVFP4-MTP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio del autor: https://www.esatapedico.com
