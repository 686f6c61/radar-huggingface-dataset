# CreeJee/Muse-Glimmer-1.5-30B-Unified-oMLX

## Resumen

Muse-Glimmer-1.5-30B Unified oMLX es un repositorio de cuantizaciones en formato MLX affine (pesos, escalas y sesgos) del modelo base meta-models/Muse-Glimmer-1.5-30B, un modelo denso de aproximadamente 30.000 millones de parámetros. Lo publica el usuario CreeJee y está orientado exclusivamente a inferencia sobre Apple Silicon, mediante la librería mlx y el servidor oMLX 0.8.9. El repositorio unifica tres variantes funcionales (General, Heretic y Heretic-Cyber) y tres niveles de cuantización (oQ3e, oQ4e y oQ6e), además de un modelo borrador DFlash2-MLX-4bit de 1,87 GB para decodificación especulativa.

Su relevancia práctica reside en que concentra en un mismo punto de descarga todo el abanico de builds MLX para Apple Silicon con deduplicación server-side mediante Xet, de modo que el usuario selecciona un único track y un único tier con --include en lugar de descargar los 177,3 GB completos del repositorio. El repo está pensado para Macs de memoria unificada de 24 GB, 32–36 GB y 48–64 GB o superiores, y el track Heretic-Cyber incorpora una dirección de seguridad defensiva orientada a tareas de ciberseguridad defensiva y tool calling. La licencia declarada es Apache 2.0 y los pesos se distribuyen en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo dense; detalles de arquitectura no publicados en la informacion disponible) |
| Parametros totales | aproximadamente 30.000 millones (segun el identificador Muse-Glimmer-1.5-30B y el modelo base meta-models/Muse-Glimmer-1.5-30B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine en tiers oQ3e (17,11 GB), oQ4e (20,59 GB) y oQ6e (27,20 GB); borrador adicional DFlash2-MLX-4bit (1,87 GB) |
| Idiomas soportados | no disponibles (el track General menciona chat multilingue, sin lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX affine con weight/scales/biases), libreria mlx |
| Tamano del repositorio | 177,3 GB (contiene los tres tracks por tres tiers mas el borrador) |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |
| Fecha de creacion | 2026-12-26 |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base (tipo de transformer, número de capas, cabezas, embeddings ni función de activación), ni el volumen y composición de los datos de entrenamiento, ni si hubo fases de RLHF o DPO. Lo que sí se describe es el proceso de post-procesado y cuantización aplicado por el publicador: builds MLX affine puros con el formato estándar de tres tensores (weight, scales, biases), empaquetados en una estructura plana de un nivel en la raíz del repositorio, con nueve carpetas de modelo más la carpeta del borrador DFlash2-MLX-4bit.

Las innovaciones destacables del repositorio son la deduplicación Xet de los shards sin modificar y la disponibilidad de un modelo borrador de decodificación especulativa (DFlash2-MLX-4bit, 1,87 GB). Además, el autor publica otros formatos del mismo modelo base en repositorios hermanos (GGUF con GSQ-RCO de 6 tiers, FITQ 2.0 con 6,00 bpw y Basalt NVFP4) y describe un degradado de seguridad en tres peldaños: General mantiene la alineación estándar y reduce los tokens de razonamiento internos un 7,7 % de mediana; Heretic aplica ortogonalización de rechazos; Heretic-Cyber añade una dirección de rango 1 de ciberseguridad defensiva.

## Capacidades

- Generación de texto y conversación multilingüe en el track General, con modo de razonamiento interno mediante etiquetas think y una reducción del 7,7 % de tokens de razonamiento en mediana respecto al base.
- Programación y tareas STEM, según la guía del autor para el track General.
- Escritura creativa, investigación y prompting sin restricciones en el track Heretic, con ortogonalización de rechazos (0/4 de rechazos en el test de frontera declarado sobre M5 Max).
- Ciberseguridad defensiva en el track Heretic-Cyber: detección, triaje y flujos con tool calling (8/8 en el test de cyber defensivo más tool-call declarado por el autor).
- Decodificación especulativa con el borrador DFlash2-MLX-4bit para acelerar la generación en oMLX y mlx-lm.
- Capacidad multimodal aparente: el repositorio hermano GGUF incluye un archivo mmproj, aunque la model card del repo MLX no detalla la naturaleza de la entrada visual.
- No disponible: lista explícita de idiomas, función de llamada a herramientas en formato estándar (JSON Schema), soporte de audio o longitud de contexto máxima.

## Casos de uso

- Asistente de programación local en Mac: con el tier oQ4e (20,59 GB) y 32–36 GB de memoria unificada, el modelo se puede servir con omlx serve en 127.0.0.1 y usar como copiloto en el editor o mediante la API local, sin salida a red.
- Edición editorial y escritura creativa: el track Heretic evita rechazos en prompts abiertos, adecuado para autores que trabajan con borradores largos o temáticas sensibles y necesitan respuestas sin filtros de frontera.
- Ingeniería de detección defensiva: el track Heretic-Cyber puede analizar alertas, redactar reglas de detección y encadenar llamadas a herramientas en triaje de incidentes, con 8/8 en el test declarado de cyber defensivo más tool-call.
- Laboratorio de evaluación de cuantizaciones en Apple Silicon: el repositorio unifica los tres tiers (oQ3e, oQ4e, oQ6e) y tres tracks, lo que permite mantenerse en un único modelo base y comparar degradación de calidad y latencia con el mismo prompt, sin descargar los 177,3 GB.
- Despliegue en portátiles Mac de 24 GB: el tier oQ3e (17,11 GB) deja margen para el sistema operativo y activaciones, así que sirve para chat con documentos, resúmenes y extracción estructurada en un entorno offline.
- Aceleración de servicios de generación con borrador especulativo: cargar el drafter DFlash2 de 1,87 GB junto al modelo objetivo en oMLX o mlx-lm reduce el coste por token en tareas de continuación repetitiva (por ejemplo, relleno de plantillas o generación de tests).
- Investigación reproducible sobre variantes de alineación: la disponibilidad de General frente a Heretic permite comparar el efecto de la ortogonalización de rechazos con los mismos pesos base y la misma cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye métricas internas de verificación (recuentos de rechazos y de tool calls por track) y avanza la sección de verificación local en oMLX 0.8.9 sobre Apple M5 Max, sin cifras de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 17,11 GB en oQ3e (cabe en Mac de 24 GB), 20,59 GB en oQ4e (recomendado para 32–36 GB) y 27,20 GB en oQ6e (48–64 GB o más). El borrador DFlash2-MLX-4bit añade 1,87 GB.
- GPU recomendadas: Apple Silicon exclusivamente (mlx, apple-silicon, oMLX 0.8.9 verificado sobre Apple M5 Max). No hay builds CUDA en este repositorio; para GPU NVIDIA o AMD hay que acudir a los repositorios hermanos GGUF, FITQ2 o Basalt.
- Consumer GPU: no procede para GPU de sobremesa con este formato; sí cabe en equipos Mac con memoria unificada de 24 GB o superior.
- Opciones de despliegue: omlx serve 0.8.9 (el argumento --model-dir debe apuntar a la carpeta padre del track) y mlx_lm.generate / mlx-lm (el argumento --model debe apuntar a la carpeta hoja del tier). Para llama.cpp, LM Studio u Ollama, usar el repositorio GGUF hermano.
- Latencia y throughput: no disponibles, más allá de la mención de validación en Apple M5 Max sin cifras concretas.
- Descarga: usar hf download con --include para evitar bajar los 177,3 GB completos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B Unified oMLX (este) | ~30B | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face, formato MLX affine, tres tracks y tres tiers |
| meta-models/Muse-Glimmer-1.5-30B (base) | ~30B | no disponible | no disponible | no disponible en esta informacion | Hugging Face |
| CreeJee/Muse-Glimmer-1.5-30B-Unified-GSQ-RCO-GGUF | ~30B | no disponible | no disponible | Apache 2.0 | GGUF para llama.cpp, LM Studio y Ollama, 6 tiers IQ2_XXS a Q3_K_XL |
| CreeJee/Muse-Glimmer-1.5-30B-Unified-FITQ2 | ~30B | no disponible | no disponible | Apache 2.0 | FITQ 2.0, 6,00 bpw, container v2 |

No se dispone de modelos comparables de terceros con datos publicados en la información proporcionada; las alternativas más cercanas son los otros tres repositorios del mismo publicador sobre el mismo modelo base.

## Limitaciones y advertencias

- No hay benchmarks públicos publicados en la información disponible: la calidad real en MMLU, HumanEval o GSM8K no está verificada.
- Riesgo de alucinación no cuantificado; al no conocerse el contexto máximo ni los datos de entrenamiento, no se puede acotar su comportamiento en contextos largos.
- Los tracks Heretic y Heretic-Cyber están diseñados explícitamente para reducir rechazos y eliminar direcciones de seguridad: su uso en producción debe revisarse frente a políticas de contenido, aunque la licencia sea Apache 2.0.
- La deduplicación Xet exige descargas selectivas: clonar o descargar sin --include consume 177,3 GB y provoca colisiones de model_id en descubrimiento de nivel 1.
- Diferencias de ruta entre motores: oMLX necesita la carpeta padre y mlx-lm la carpeta hoja; apuntar mal produce errores de carga del modelo.
- El soporte es exclusivamente Apple Silicon: no hay cuantizaciones CUDA ni versiones para servidores Linux con GPU NVIDIA en este repositorio.
- El tamaño del repositorio y la fecha de creación (2026-12-26) implican un artefacto muy reciente y sin historial de uso público (0 descargas, 0 likes).
- No consta lista de idiomas soportados: la evaluación multilingüe debe hacerse localmente antes de implantar en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CreeJee/Muse-Glimmer-1.5-30B-Unified-oMLX
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio GGUF hermano: https://huggingface.co/CreeJee/Muse-Glimmer-1.5-30B-Unified-GSQ-RCO-GGUF
- Repositorio FITQ2 hermano: https://huggingface.co/CreeJee/Muse-Glimmer-1.5-30B-Unified-FITQ2
- Repositorio Basalt hermano: https://huggingface.co/CreeJee/Muse-Glimmer-1.5-30B-Unified-Basalt
