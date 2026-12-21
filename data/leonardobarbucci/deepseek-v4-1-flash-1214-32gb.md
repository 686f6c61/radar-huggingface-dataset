# LeonardoBarbucci/DeepSeek-V4.1-Flash-1214-32GB

## Resumen

DeepSeek-V4.1-Flash-1214-32GB es una cuantización GGUF en formato Open Model Kit del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario LeonardoBarbucci. Su objetivo es ejecutar el modelo completo (40 capas y 384 expertos por capa, incluido el módulo Engram) en un Mac de 32 GB de RAM mediante streaming de expertos desde el SSD, sin podar ni eliminar parámetros del modelo original.

La propuesta es técnicamente singular: en lugar de reducir el modelo, separa los pesos en tres ficheros (núcleo de atención y router en GGUF, expertos enrutados en un binario de acceso directo y tablas Engram en otro binario) y mantiene en RAM solo una caché caliente de expertos. El autor reporta 5,8 tok/s en un Mac mini M2 Pro de 32 GB con contexto de 8K, una perplejidad de 3,08 sobre un texto fijo de 600 tokens y una caché de 20 GB que cubre aproximadamente el 13 % de los expertos.

Es relevante porque demuestra una vía práctica para inferir modelos MoE de gran escala en hardware de consumo con memoria unificada limitada, aunque el propio autor lo etiqueta explícitamente como material de investigación, lento y probado en una única máquina. El repositorio ocupa 272,2 GB y requiere unos 275 GB de SSD libre.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con 40 capas y 384 expertos enrutados por capa; incluye módulo Engram |
| Parámetros totales | 8.299.036.784 según metadatos del Hub (no disponible el desglose de parámetros activos del modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | 8.192 tokens en la configuración medida por el autor |
| Tipos de cuantización | Núcleo en Q6_K/Q5_K; expertos gate/up en IQ2_XXS y down en Q2_K (formato compatible con UD-IQ2_XXS de Unsloth); tablas Engram en Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`core.gguf`) más binarios de acceso directo (`experts.bin`, `engram.int4.bin`) e índice `engram_top500k.idx` |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos: 40 capas, 384 expertos enrutados por capa, expertos compartidos, router por capa y un componente adicional denominado Engram. La cuantización conserva la totalidad de la estructura, incluidos todos los expertos y las tablas Engram, y distribuye los pesos en ficheros separados según su patrón de uso: el núcleo (atención, expertos compartidos, router y embeddings) va en `core.gguf` (8,8 GB); los expertos enrutados, en `experts.bin` (152,9 GB, con ranuras fijas para lecturas directas, 9,95 MB por experto); y las tablas Engram, en `engram.int4.bin` (110,6 GB) con un índice de las 500.000 filas más usadas que se precargan al arranque.

No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO). La innovación técnica de esta ficha no está en el entrenamiento sino en el mecanismo de inferencia: streaming de expertos desde SSD con varias lecturas en vuelo, enrutamiento consciente de caché (cuando la puntuación del router de un experto frío está dentro de un margen pequeño respecto a uno cacheado se usa el cacheado, sin reemplazar nunca los dos primeros rangos, lo que según el autor reduce a la mitad las lecturas de SSD sin cambiar la perplejidad) y predicción anticipada del router de la capa siguiente para leer expertos fríos mientras se calcula la capa actual. El encoder de visión y las cabezas de borrador MTP del modelo base no están incluidos: el paquete es solo de texto.

## Capacidades

- Generación de texto en modo solo texto; el encoder de visión no está incluido en el paquete.
- Razonamiento y generación de código heredados del modelo base, aunque no se documentan evaluaciones específicas en esta cuantización.
- Ejecución íntegra de un MoE de 40 capas y 384 expertos por capa sin poda, con todos los expertos disponibles bajo demanda.
- Streaming de expertos desde SSD con caché en RAM configurable (20 GB en la medición del autor).
- Precarga de las 500.000 filas Engram más usadas mediante índice.
- Decodificación greedy documentada; no se mencionan otras estrategias de muestreo ni decodificación especulativa (las cabezas MTP no se incluyen).
- Soporte multilingüe: no disponible.
- Tool calling, function calling y uso en agentes: no disponible en la documentación proporcionada.

## Casos de uso

- Investigación de inferencia eficiente en memoria: el paquete permite estudiar el comportamiento de un MoE de gran escala con presupuesto de RAM fijo, variando el tamaño de la caché de expertos y midiendo el impacto en latencia y perplejidad.
- Experimentación con enrutamiento consciente de caché: al ser un mecanismo implementado en el fork ds4, sirve como banco de pruebas para evaluar políticas de sustitución de expertos y su efecto sobre la calidad (el autor reporta perplejidad 3,08 sin degradación aparente frente a la política sin sustitución).
- Evaluación de cuantizaciones agresivas IQ2_XXS/Q2_K en modelos MoE: permite comparar la calidad de este formato con las cifras publicadas por Unsloth (media de 86,63 en 6 benchmarks frente a 87,68 de Q8_K_XL) usando los mismos ficheros de referencia.
- Prototipado de asistentes de texto en local en equipos Apple Silicon de 32 GB: con 5,8 tok/s y contexto de 8K es viable para pruebas de concepto y generación por lotes no interactiva, no para chat en tiempo real.
- Validación de pipelines Open Model Kit: el diseño de ficheros separados con checksums (`SHA256SUMS.txt`) facilita verificar integridad y reproducir despliegues en otras máquinas con el mismo fork.
- Estudio de cuellos de botella SSD-RAM: el caso mide explícitamente el límite de rendimiento cuando solo el 13 % de los expertos cabe en caché, útil para dimensionar hardware de almacenamiento en despliegues de modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo en la información disponible. El autor indica explícitamente que no ha ejecutado benchmarks sobre este kit y que las cifras de calidad citadas corresponden a Unsloth para su propia cuantización UD-IQ2_XXS (build 1017).

| Métrica | Valor | Condiciones |
|---|---|---|
| Velocidad de generación | 5,8 tok/s (200 tokens) | Mac mini M2 Pro, 32 GB RAM, SSD interno, decodificación greedy, contexto 8K |
| Caché de expertos en RAM | 20 GB (≈13 % de los expertos) | Configuración `--ssd-streaming-cache-experts 20GB` |
| Perplejidad | 3,08 | Texto fijo de 600 tokens |
| Media de 6 benchmarks (referencia Unsloth, no medida en este kit) | 86,63 frente a 87,68 de Q8_K_XL | Cuantización UD-IQ2_XXS, build 1017, ficheros de Unsloth |

## Requisitos de hardware

- VRAM/RAM estimada: 32 GB de memoria unificada como mínimo documentado; la caché de expertos se configura en 20 GB y el resto del espacio lo ocupa el núcleo y el sistema. La variable `DS4_V41_FULL_WORKING_SET=1` permite que la GPU use casi toda la memoria.
- Almacenamiento: unos 275 GB de SSD libre para el kit completo (272,2 GB de repositorio).
- GPU recomendadas: Apple Silicon con 32 GB o más (probado en Mac mini M2 Pro). No hay datos para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon de 32 GB; no hay información sobre GPUs de consumo con memoria dedicada.
- Opciones de despliegue: fork ds4, rama `omk-32gb` (https://github.com/leoperleo/ds4/tree/omk-32gb), derivado de antirez/ds4. El ds4 estándar no arranca en 32 GB. No se menciona compatibilidad con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: 5,8 tok/s en la máquina de prueba; el autor señala que el límite es la RAM, ya que con el 13 % de expertos en caché la mayoría de tokens esperan al SSD.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar con alternativas concretas de la misma categoría; la información proporcionada solo menciona la cuantización UD-IQ2_XXS de Unsloth como referencia de formato y calidad.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-32GB (esta ficha) | 8.299.036.784 (metadatos Hub) | 8.192 en la configuración medida | 5,8 tok/s en Mac mini M2 Pro 32 GB | MIT | Hugging Face, 382 descargas |
| Cuantización UD-IQ2_XXS de Unsloth (referencia de formato) | no disponible | no disponible | media de 86,63 en 6 benchmarks (dato de Unsloth) | no disponible | no disponible |
| Modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | no disponible | MIT (según el autor) | Hugging Face |

## Limitaciones y advertencias

- El propio autor lo etiqueta como material de investigación: funciona, no es rápido y se probó en una única máquina.
- Rendimiento de 5,8 tok/s, insuficiente para uso interactivo en tiempo real; el cuello de botella es la RAM, no el SSD.
- Solo texto: el encoder de visión y las cabezas de borrador MTP no están incluidos.
- Requiere cerrar otras aplicaciones y dedicar la máquina en exclusiva al modelo; con `DS4_V41_FULL_WORKING_SET=1` la GPU consume casi toda la memoria.
- Dependencia de un fork no estándar de ds4 (rama `omk-32gb`); el ds4 estándar no arranca en 32 GB.
- No se han ejecutado benchmarks sobre este kit; las cifras de calidad son las de Unsloth para su propia cuantización.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.
- Licencia MIT, sin restricciones conocidas para uso comercial, aunque el carácter experimental del kit y la ausencia de evaluaciones de calidad lo desaconsejan en producción sin validación previa.
- La cuantización IQ2_XXS/Q2_K implica pérdida de precisión frente a Q8_K_XL (86,63 frente a 87,68 en la referencia de Unsloth).

## Enlaces

- Hugging Face: https://huggingface.co/LeonardoBarbucci/DeepSeek-V4.1-Flash-1214-32GB
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Fork ds4 (rama omk-32gb): https://github.com/leoperleo/ds4/tree/omk-32gb
- Repositorio ds4 de antirez: https://github.com/antirez/ds4
