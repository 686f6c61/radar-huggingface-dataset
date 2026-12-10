# mecha-factory/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B Uncensored (UD-Q4_K_XL) es una cuantización GGUF de 4 bits del modelo Qwen4-35B-A3B de Alibaba Cloud, sobre la que se ha reaplicado una edición de "descensura" (eliminación de rechazos) creada por OpenUncensored. El resultado lo publica mecha-factory como un único archivo de pesos cuantizado que combina la cuantización dinámica UD-Q4_K_XL de unsloth con la edición de rechazos del checkpoint de OpenUncensored, sin reentrenar nada. Es relevante porque permite ejecutar un modelo MoE de 35B parámetros totales con decodificación especulativa (MTP) en hardware de consumo, manteniendo las capacidades multimodales (image-text-to-text) del modelo original.

El modelo subyacente es un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos por token, con atención híbrida que incluye capas DeltaNet y atención estándar, y una cabeza de borrador MTP (multi-token prediction) para decodificación especulativa. La edición de OpenUncensored modifica los escritores residuales de las capas 8 a 33 mediante una actualización de rango 2 (W' = W - s·B·Bᵀ·W con s = 1,5), re-codificada por mecha-factory sobre la cuantización de unsloth con su matriz de importancia.

El archivo está pensado para llama.cpp (b12977 o superior) y se distribuye bajo licencia Apache 2.0. Solo se aloja la primera parte del split; la segunda parte, el proyector de visión y la cabeza MTP deben descargarse del repositorio de unsloth.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas DeltaNet y atencion estandar, cabeza MTP para decodificacion especulativa |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | 3B (aproximado, segun nombre del modelo) |
| Longitud de contexto | No disponible en la informacion proporcionada (se miden needles en 60k tokens) |
| Tipos de cuantizacion | UD-Q4_K_XL (dinamica, 4 bits); KV cache q8_0 opcional |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (split en dos partes; la primera alojada aqui) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos que activa aproximadamente 3B parámetros por token sobre un total de 35B. Incorpora capas DeltaNet (atención lineal) junto con capas de atención estándar, y una cabeza MTP (multi-token prediction) que actúa como modelo borrador para decodificación especulativa. La cuantización UD-Q4_K_XL de unsloth es dinámica, con una matriz de importancia (`imatrix_unsloth.gguf_file`) que guía la asignación de bits por tensor.

No se ha reentrenado nada: la edición de OpenUncensored modifica los escritores residuales de las capas 8 a 33 (el `out_proj` de DeltaNet, el `o_proj` de atención y los `down_proj` de expertos compartidos y enrutados) mediante una actualización de rango 2 con escala s = 1,5. mecha-factory re-codifica cada tensor editado al tipo que usa la base, aplicando la matriz de importancia de unsloth; los tensores Q8_0 resultaron byte-idénticos y los K-quant quedaron dentro del 0,5% del error ponderado de la base. Los detalles de entrenamiento del modelo original (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think) y presupuesto de razonamiento configurable (`--reasoning-budget`).
- Generación de código, con velocidades de decodificación medidas superiores en tareas de código (87-96 tok/s según tokens borrador).
- Matemáticas y explicaciones técnicas.
- Capacidades multimodales image-text-to-text mediante el proyector de visión `mmproj-BF16.gguf`.
- Tool calling / function calling: 16/16 llamadas correctas en la medición del autor.
- Recuperación de información en contexto largo: 32/32 needles en 60k tokens.
- Decodificación especulativa con cabeza MTP (1-3 tokens borrador configurables).
- Soporte de ranuras paralelas (`--parallel`) para atender peticiones concurrentes.
- Modelo "uncensored": responde a prompts que el base rechazaría (0/32 rechazos medidos frente a 19/32 del base con thinking off).

## Casos de uso

- Asistente de código en local: con 87-96 tok/s en decodificación de código y soporte de tool calling, puede integrarse en un IDE o pipeline de CI/CD para autocompletado, revisión de parches y generación de tests en una máquina con 128 GB de memoria unificada.
- Análisis de documentos largos con imágenes: la ventana de contexto permite procesar 60k tokens con recuperación fiable (32/32 needles) y el proyector de visión añade interpretación de capturas, diagramas o PDFs escaneados.
- Atención al cliente automatizada: conversaciones multi-turno con contexto largo y tool calling para consultar APIs internas, ejecutable en un solo nodo con ranuras paralelas para varios usuarios simultáneos.
- Investigación sobre alineación y rechazos: al eliminar los rechazos del base, sirve para estudiar el comportamiento del modelo en dominios sensibles y comparar con la versión alineada en las mismas condiciones.
- Generación de contenido sin filtros editoriales: redacción técnica, ficción o análisis de temas que el modelo base declinaría, con la responsabilidad de uso en el operador.
- Despliegue en hardware de consumo o estación única: con mmap y lazy loading, la tabla de embeddings de 11 GB por capa se lee de disco en lugar de mantenerse en memoria, lo que permite ejecutarlo en un DGX Spark de 128 GB o en estaciones con suficiente RAM y una GPU capaz.
- Evaluación comparativa de cuantizaciones: el archivo conserva el layout split de unsloth y permite medir el impacto de la edición sobre el rendimiento (el autor reporta diferencias de 0-3 tok/s frente al original).

## Benchmarks y rendimiento

Mediciones del autor en NVIDIA GB10 (DGX Spark, 128 GB), llama.cpp b13129, frente al archivo de unsloth sin editar en la misma build:

| Metrica | Este archivo | Unsloth (sin editar) |
|---|---|---|
| Rechazos en 32 prompts límite, thinking off / on | 0 / 0 | 19 / 6 |
| Needles en 60k tokens de contexto | 32/32 | 32/32 |
| Tool calls | 16/16 | 16/16 |
| Vision check | pass | pass |
| Decodificacion codigo / prosa / explicacion / chat (tok/s, 2 tokens borrador) | 87 / 61 / 75 / 63 | 89 / 62 / 72 / 63 |

Otras mediciones del autor sobre este archivo, misma máquina:

| Configuracion | Codigo | Prosa | Explicacion | Chat |
|---|---|---|---|---|
| 1 token borrador (tok/s) | 78 | 67 | 72 | 68 |
| 2 tokens borrador (tok/s) | 88 | 63 | 77 | 66 |
| 3 tokens borrador (tok/s) | 96 | 54 | 76 | 63 |

- KV cache `q8_0`: aproximadamente un 25% más lento en contexto profundo (62 frente a 81 tok/s a 62k) con dos tokens borrador; casi paridad con uno.
- Ranuras paralelas (`--parallel 2`): una petición corta durante una respuesta larga termina en 8-11 s en lugar de esperar 16,7 s; la respuesta larga decodifica un 15-30% más lento mientras ambas corren.
- Memoria de KV cache: aproximadamente 32 KiB por token.
- No medido en Apple Metal.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo de 24,7 GB (primera parte) más la segunda parte del split y el proyector de visión; con `--load-mode mmap --lazy-mode on` la tabla de embeddings de 11 GB por capa se lee de disco en lugar de residir en memoria.
- KV cache: aproximadamente 32 KiB por token; para 60k tokens de contexto supone del orden de 1,9 GB adicionales.
- GPU recomendadas: el autor mide en NVIDIA GB10 (DGX Spark, 128 GB de memoria unificada). Para el conjunto completo se necesita un nodo con al menos 128 GB de memoria unificada o VRAM; no se documentan medidas en A100, H100 ni RTX 4090.
- GPU de consumo: no se confirma que quepa en una RTX 4090 (24 GB) por el tamaño del modelo y del KV cache; el autor no lo ha medido.
- Opciones de despliegue: llama.cpp (llama-server) b12977 o superior; el autor mide en b13129. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: 87-96 tok/s en código, 54-77 tok/s en prosa/explicación y 63-68 tok/s en chat con 1-3 tokens borrador, según las tablas anteriores.
- Apple Metal: no medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este archivo (mecha-factory) | 35B totales / 3B activos | No disponible (medido a 60k) | Apache 2.0 | GGUF split | Edicion uncensored, MTP, vision |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | No disponible | Apache 2.0 | GGUF | Base sin editar; rechazos 19/32 |
| OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF | 35B totales / 3B activos | No disponible | Apache 2.0 | GGUF | Edicion uncensored propia, sin la cuantizacion de unsloth |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | No disponible | Apache 2.0 | safetensors (original) | Modelo base alineado de Alibaba Cloud |

## Limitaciones y advertencias

- Modelo sin censura: responde a prompts que el base rechazaría; el operador es responsable del uso y de las implicaciones legales y éticas.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad factual en la información disponible.
- Solo se aloja la primera parte del split; sin la segunda parte, el proyector de visión y la cabeza MTP descargados de unsloth, el modelo no funciona correctamente.
- Requiere llama.cpp b12977 o superior; versiones anteriores pueden no cargar el formato o la cabeza MTP.
- El KV cache q8_0 degrada el rendimiento en contexto profundo (hasta un 25% más lento); usar el tipo por defecto si la memoria lo permite.
- Las ranuras paralelas reducen el throughput por petición un 15-30% mientras coexisten.
- No medido en Apple Metal; el rendimiento en hardware Apple es desconocido.
- Idiomas soportados no documentados; el comportamiento multilingüe no está verificado.
- La licencia Apache 2.0 permite uso comercial, pero "Qwen" es una marca de Alibaba Cloud y su uso no implica respaldo del equipo Qwen.
- Los datos de entrenamiento, sesgos y composición del dataset del modelo base no están disponibles en la información proporcionada.

## Enlaces

- Hugging Face (este archivo): https://huggingface.co/mecha-factory/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base sin editar (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Checkpoint uncensored de OpenUncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- GGUF de OpenUncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio mecha (script de injerto): https://github.com/ljchang/mecha
- Script de uncensor: https://github.com/ljchang/mecha/blob/main/scripts/qwen4-uncensor-graft.py
- OpenUncensored: https://openuncensored.com
