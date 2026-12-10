# chida82/qwen4-35b-a3b-q8-gguf

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba, publicado bajo licencia Apache-2.0. El repositorio que nos ocupa, `chida82/qwen4-35b-a3b-q8-gguf`, no es una publicacion oficial de Qwen, sino una re-cuantizacion GGUF derivada del fichero de antirez `Qwen4-35B-A3B-Q4_K-Routed-BF16.gguf`, pensada para ejecutarse con el runtime DwarfStar (ds4). La modificacion respecto al original es acotada: se sustituyen las proyecciones gate, up y down de los expertos enrutados por versiones en Q8_0, tomadas byte a byte del GGUF `UD-Q8_K_XL` de Unsloth, y se actualiza la capa MTP a la version republicada por Qwen el 2026-12-07.

El modelo resuelve un problema muy concreto: los procesos agenticos largos, con lectura de documentos, llamadas a herramientas y memoria estructurada de hechos, pierden detalles cuando los expertos enrutados se almacenan en Q4_K. El autor reporta que, en sus propias pruebas, la version Q8_0 recupera el 95 % de los casos (20 de 21) frente al 81 % (17 de 21) del fichero Q4_K, a cambio de un coste de velocidad de en torno al 10 % y de unos 16,1 GiB adicionales de memoria.

El repositorio pesa 83,5 GB e incluye una tabla n-gram en BF16 de 38,15 GiB y el codificador de vision original, por lo que el pipeline declarado es image-text-to-text. El modelo base declara 56.376.690.560 parametros totales segun los safetensors del checkpoint original, aunque el nombre comercial "35B-A3B" indica 35 mil millones de parametros totales con aproximadamente 3 mil millones activos por token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (DeltaNet + atencion BF16) y capa MTP |
| Parametros totales | 56.376.690.560 (safetensors del modelo base); nombre comercial 35B |
| Parametros activos | Aproximadamente 3B (denominacion A3B) |
| Longitud de contexto | 256K (probado a 256K con `--mtp` en DwarfStar) |
| Tipos de cuantizacion | Q8_0 en expertos enrutados, BF16 en atencion, DeltaNet, expertos compartidos, router y capa MTP; tabla n-gram en BF16 |
| Idiomas soportados | No disponibles en la informacion proporcionada (el autor menciona uso intensivo en italiano) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero unico `Qwen4-35B-A3B-Q8_0-Routed-BF16.gguf`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas, atencion hibrida que combina DeltaNet con atencion clasica en BF16, expertos compartidos y una capa MTP (multi-token prediction) que actua como cabezal de decodificacion especulativa. El fichero de chida82 conserva intactos los metadatos, los pesos BF16 de atencion, DeltaNet, expertos compartidos y router, la tabla n-gram de 38,15 GiB y el codificador de vision, todos ellos heredados del GGUF de antirez. La unica intervencion es el injerto de tensores (splice) de los expertos enrutados desde el GGUF de Unsloth.

El proceso de construccion es reproducible mediante el script `splice_mixed_expert_layers_gguf.py` incluido en el repositorio, que solo acepta los expertos de una capa si el router del donante es byte-identico al del fichero de salida, y verifica cada tensor escrito contra su origen antes de renombrar el fichero. El SHA-256 esperado es `3b3d32028e9f7cc609b936b1f0cb6a4136f28fa363acd165de95096d7ed9ad89` para 83.517.323.392 bytes. No se realizo ningun proceso de desquantizacion ni de reentrenamiento; se trata exclusivamente de una sustitucion de tipos de tensor. La capa MTP procede de la republicacion de Qwen del 2026-12-07, con expertos en BF16.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de contexto de hasta 256K tokens.
- Razonamiento y resolucion de problemas (el autor evalua con GPQA Diamond, SuperGPQA y AIME 2025).
- Generacion y revision de codigo, incluida revision de seguridad de codigo.
- Vision: el codificador integrado permite image-text-to-text; el autor verifico lectura de texto y colores en imagenes con y sin `--mtp`.
- Llamada a herramientas (tool calling) y procesos agenticos de multiples pasos.
- Memoria estructurada de hechos, planes y supersesiones entre hechos a lo largo de ejecuciones largas.
- Decodificacion especulativa mediante la capa MTP (`--mtp`), que eleva el throughput de decodificacion.
- Tabla n-gram almacenable en disco o en RAM (`--ngrams-in-ram`) para acelerar la generacion.
- Capacidades multilingues: el autor reporta uso intensivo en italiano, aunque no se detalla la lista oficial de idiomas.

## Casos de uso

- Procesos agenticos de larga duracion: el modelo lee documentos y conversaciones durante muchos pasos, llama a herramientas y mantiene una memoria estructurada de hechos y planes. La mejora en retencion de detalles frente a Q4_K (180 hechos correctos frente a 164 en la prueba del autor) lo hace adecuado para flujos donde perder un dato temprano rompe el resultado.
- Analisis documental con memoria de supersesiones: en corpus donde un hecho posterior invalida uno anterior, la version Q8_0 mantuvo 15 hechos obsoletos como vigentes frente a 17 del Q4_K, lo que reduce el riesgo de respuestas basadas en informacion caducada.
- Revision de seguridad de codigo: incluida en el conjunto `core` de DwarfStar, el modelo puede integrarse en pipelines de revision automatica que detecten patrones inseguros en cambios de codigo.
- Razonamiento cientifico y matematico: los casos GPQA Diamond, SuperGPQA y AIME 2025 del eval `core` indican uso en asistencia a investigacion y resolucion de problemas cuantitativos.
- Asistencia multimodal: gracias al codificador de vision integrado, puede procesar capturas, diagramas o documentos escaneados y responder sobre su contenido textual y cromatico.
- Despliegue local en estaciones de trabajo Apple Silicon: con DwarfStar sobre Metal, el modelo cabe en un equipo de 128 GB y sirve contexto de 256K con un plan de memoria de 53,1 GiB, lo que permite agentes privados sin dependencia de la nube.
- Generacion asistida por n-gram para dominios repetitivos: la tabla n-gram en disco o RAM acelera la decodificacion en cargas con patrones predecibles, como plantillas o documentacion tecnica.

## Benchmarks y rendimiento

Los datos disponibles provienen de las pruebas del propio autor, no de un benchmark estandar publicado. Se presentan tal cual, con la advertencia de que son muestras pequenas de cargas de trabajo personales.

| Prueba | Q4_K (antirez) | Q8_0 (este fichero) |
|---|---|---|
| Casos agenticos superados (7 casos x 3 semillas) | 17 de 21 | 20 de 21 |
| Tiempo para los 7 casos | 9,7 min | 11,5 min |
| Memoria construida: hechos correctos / perdidos / obsoletos vigentes | 164 / 50 / 17 | 180 / 34 / 15 |
| Eval `core` de DwarfStar (92 casos) | 76 de 92 | 77 de 92 |
| Decodificacion simple (tokens/s) | 74,2 | 67,0 |
| Decodificacion con `--mtp`, codigo (tokens/s) | 123 | 106 |
| Decodificacion con `--mtp`, prosa italiana (tokens/s) | 90 | 82 |

Variantes intermedias probadas por el autor: Q8_0 en las 4 primeras y 4 ultimas capas dio 17 de 21 en 10,3 min; Q8_0 en las 8 primeras y 8 ultimas dio 18 de 21 en 9,1 min; Q8_0 en los extremos con Q6_K en el centro dio 15 de 21 en 11,6 min. El autor senala que el eval `core` no discrimina entre ambos ficheros (mismo resultado en 82 casos, los otros 10 se reparten 5 a 4), por lo que la evidencia de mejora se limita a los casos agenticos.

## Requisitos de hardware

- VRAM/memoria unificada: el fichero pesa 77,78 GiB en descarga, de los cuales 39,64 GiB son pesos sin la tabla n-gram. Servido a 256K de contexto con `--mtp`, el plan de memoria es de 53,1 GiB: 38,8 GiB de modelo residente con codificador de vision, 7,0 GiB de KV y 7,2 GiB de buffers.
- Comparado con el fichero Q4_K, requiere aproximadamente 16,1 GiB adicionales de memoria, mas los buffers de contexto y runtime.
- GPU recomendadas: el autor solo ha probado Metal en Apple Silicon (M5 Max con 128 GB, diciembre de 2026). No hay datos publicados para A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe en GPU de consumo: no confirmado. Un equipo Apple Silicon de 128 GB es el unico entorno verificado.
- Opciones de despliegue: DwarfStar (ds4) con soporte de `--mtp` y `--ngrams-in-ram`; el formato GGUF es compatible con llama.cpp y Ollama, aunque el autor no los ha probado con este fichero.
- Latencia y throughput: 67,0 tokens/s en decodificacion simple y 106 tokens/s con `--mtp` en codigo sobre M5 Max; el prefill es aproximadamente un 10 % inferior al del fichero Q4_K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chida82/qwen4-35b-a3b-q8-gguf | 35B totales / ~3B activos | 256K | Q8_0 expertos, BF16 resto | Apache-2.0 | Hugging Face, DwarfStar |
| antirez/qwen4-35b-a3b-gguf | 35B totales / ~3B activos | 256K | Q4_K expertos, BF16 resto | Apache-2.0 | Hugging Face, DwarfStar |
| unsloth/Qwen4-35B-A3B-GGUF (UD-Q8_K_XL) | 35B totales / ~3B activos | 256K | Q8_K_XL (mixta) | Apache-2.0 | Hugging Face, llama.cpp/Ollama |
| Qwen/Qwen4-35B-A3B (original) | 56.376.690.560 | 256K | BF16 | Apache-2.0 | Hugging Face |

La diferencia principal entre las tres variantes GGUF es el equilibrio entre precision de los expertos enrutados y coste de memoria/velocidad: Q4_K es mas rapido y ligero, Q8_0 mejora la retencion de detalles en tareas agenticas, y el UD-Q8_K_XL de Unsloth es la fuente de los tensores Q8_0 pero con una mezcla de tipos distinta.

## Limitaciones y advertencias

- No es una publicacion oficial de Qwen, antirez ni Unsloth; es una re-cuantizacion de un tercero. La trazabilidad depende del SHA-256 publicado.
- Los benchmarks del autor son muestras pequenas (7 casos, 3 semillas; 92 casos en `core`) y no constituyen una evaluacion estandarizada. La mejora agentica no se refleja en el eval `core`.
- El coste de velocidad es de aproximadamente un 10 % en decodificacion y prefill, y el coste de memoria de unos 16,1 GiB frente al fichero Q4_K.
- Solo se ha probado en Metal (Apple Silicon M5 Max, 128 GB). No hay validacion publicada en CUDA, ROCm ni en GPUs de consumo.
- La capa MTP solo genera borradores que el modelo verifica, por lo que su precision afecta a la velocidad y no a las respuestas; aun asi, se ha actualizado a la republicacion de Qwen del 2026-12-07.
- La tabla n-gram en BF16 ocupa 38,15 GiB del total y puede residir en disco o en RAM; su gestion afecta al rendimiento y al consumo de memoria.
- No se detalla la lista oficial de idiomas soportados; el autor reporta uso en italiano, pero no hay evaluacion multilingue publicada.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card; se aplican los riesgos habituales del modelo base Qwen4-35B-A3B.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los ficheros donantes (Unsloth y antirez) antes de redistribuir.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/chida82/qwen4-35b-a3b-q8-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint de Qwen usado por antirez: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- GGUF de antirez: https://huggingface.co/antirez/qwen4-35b-a3b-gguf
- GGUF de Unsloth (fuente de los expertos Q8_0): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Runtime DwarfStar: https://github.com/antirez/ds4
