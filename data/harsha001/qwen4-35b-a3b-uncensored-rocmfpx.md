# Harsha001/Qwen4-35B-A3B-Uncensored-ROCmFPX

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen, con 56.376.711.040 parámetros totales y aproximadamente 3B parámetros activos por token (256 expertos, 8 activos). Incorpora modos de razonamiento (thinking), entrada de visión y una ventana de contexto de hasta 1M tokens. Este repositorio concreto, publicado por el usuario Harsha001, no es una versión oficial de Qwen, sino una cuantización del modelo base para el fork de llama.cpp denominado ROCmFPX, orientado a GPUs AMD mediante Vulkan y HIP/ROCm.

La particularidad técnica principal del repositorio es la inclusión de una tabla n-grama (`per_layer_token_embd`) que ocupa 20.500 millones de los 56.400 millones de pesos del modelo (41 GB en BF16), y que puede residir en GPU, en RAM del sistema o incluso en SSD, lo que permite ejecutar el modelo en GPUs consumer de 8 a 24 GB sacrificando velocidad. El repositorio incluye cuantizaciones Q8_0, Q6_K, Q4_0 con ROCMFP4 y IQ2_XXS con ROCMIQ, además del proyector de visión F16.

El modelo se distribuye bajo licencia Apache 2.0 y está pensado para despliegues en hardware AMD, incluyendo máquinas de memoria unificada como Strix Halo o DGX Spark. Es relevante ahora porque demuestra la viabilidad de ejecutar un MoE de 56B con contexto de 1M tokens en equipos de consumo mediante cuantización agresiva y offloading selectivo de la tabla n-grama, aunque el autor advierte que los archivos solo se han verificado en CPU y no en GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer con 256 expertos y 8 activos; incluye torre de visión y tabla n-grama `per_layer_token_embd` |
| Parámetros totales | 56.376.711.040 |
| Parámetros activos | Aproximadamente 3B por token |
| Longitud de contexto | 1.000.000 tokens (según model card) |
| Tipos de cuantización | Q8_0, Q6_K (expertos en Q6_0_ROCMFPX), Q4_0 con ROCMFP4 y base Q8, IQ2_XXS con ROCMIQ; proyector de visión F16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería gguf); requiere el fork ROCmFPX, rama `qwen4` |
| Tamaño del repositorio | 198,5 GB |
| Pipeline | image-text-to-text |
| Escala por tensor | `LLAMA_ROCMFPX_TENSOR_SCALE=1` (escala potencia de dos por tensor de pesos, aplicada en tiempo de ejecución) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 expertos por capa y 8 activos por token, lo que resulta en unos 3B parámetros activos sobre un total de 56.376.711.040. Incorpora modos de pensamiento (etiquetas think), entrada de visión mediante un proyector multimodal separado y una ventana de contexto de 1M tokens. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esa información no está disponible en los datos proporcionados.

La innovación técnica destacable de esta distribución es la tabla n-grama `per_layer_token_embd`, una gran tabla de búsqueda de la que solo se leen unas pocas filas por token. Sus filas tienen 128 valores de ancho, por lo que los tipos K-quant caen a Q8_0, Q5_1 o Q5_0, y tanto Q8 como Q6 la almacenan en Q8_0. El fork ROCmFPX añade tipos de peso de baja precisión para GPUs AMD (Vulkan y HIP/ROCm) y una escala potencia de dos por tensor de pesos aplicada en tiempo de ejecución. Las cuantizaciones se generaron con una matriz de importancia (imatrix) y se evaluaron con divergencia KL y perplejidad frente a BF16 sobre WikiText-2.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Razonamiento explícito mediante modos de pensamiento (etiquetas think), con respuestas precedidas de razonamiento normal según las comprobaciones del autor.
- Entrada de imágenes a través del proyector de visión F16 (`--mmproj`), incluyendo descripción de formas, colores, posiciones y texto en imágenes.
- Generación de código: en las pruebas del autor produjo correctamente una función Python `merge_sorted(a, b)`.
- Generación de comandos de shell: resolvió correctamente un one-liner de bash para contar líneas de todos los archivos `.py`.
- Conocimiento factual: respondió correctamente a la pregunta sobre las tres ciudades más grandes de Alemania.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente en la información proporcionada.
- Capacidades multilingües: no disponibles; el repositorio no declara idiomas.
- Capacidad de ejecución con la tabla n-grama fuera de la GPU (RAM o SSD), lo que habilita despliegues en hardware limitado.

## Casos de uso

- Asistente conversacional de contexto largo: con 1M tokens de ventana, el modelo puede mantener conversaciones o procesar documentos extensos (manuales, expedientes, bases de código) sin truncar, siempre que se disponga de suficiente RAM o SSD para la tabla n-grama.
- Análisis de documentos con imágenes: gracias al pipeline image-text-to-text y al proyector F16, puede describir capturas, diagramas o documentos escaneados, integrándose en flujos de digitalización y extracción de información.
- Generación de código en entornos AMD: al ejecutarse sobre el fork ROCmFPX con soporte HIP/ROCm y Vulkan, encaja en estaciones de trabajo con GPUs AMD para autocompletado y generación de funciones, como demuestra la prueba con `merge_sorted`.
- Automatización de tareas de sistema: la capacidad verificada de generar one-liners de bash permite usarlo en asistentes de administración de sistemas y generación de scripts de mantenimiento.
- Despliegue en equipos de memoria unificada: en Strix Halo o DGX Spark basta con cargar el archivo completo (Q8 o Q6), lo que lo hace adecuado para prototipado local de un MoE de 56B sin infraestructura de centro de datos.
- Inferencia en GPUs consumer de 8 a 24 GB: colocando la tabla n-grama en RAM o SSD y, si es necesario, parte de los expertos en CPU con `--n-cpu-moe N`, se puede servir el modelo en estaciones modestas para tareas de razonamiento y código con latencia aceptable.
- Evaluación de cuantizaciones de baja precisión: investigadores interesados en técnicas de compresión pueden usar los archivos IQ2_XXS_ROCMIQ y Q4_0_ROCMFP4 como referencia con métricas publicadas de KL, coincidencia de token top y perplejidad.

## Benchmarks y rendimiento

El autor publica métricas de calidad de cuantización (no benchmarks de tareas como MMLU o HumanEval) medidas sobre 40 fragmentos de 512 tokens de WikiText-2 frente al GGUF BF16, en CPU. La perplejidad BF16 de referencia es 6,51.

| Archivo | Tamaño total | Tabla n-grama | Resto del modelo | KL vs BF16 | Mismo token top que BF16 | Perplejidad |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0_ROCMFPX | 59,0 GB | 21,8 GB | 37,2 GB | 0,028 | 93,4% | 6,49 |
| Q6_K_ROCMFPX | 51,6 GB | 21,8 GB | 29,9 GB | 0,033 | 93,1% | 6,48 |
| Q4_0_ROCMFP4_Q8BASE | 37,0 GB | 15,4 GB | 21,6 GB | 0,070 | 89,9% | 6,51 |
| IQ2_XXS_ROCMIQ | 26,3 GB | 14,1 GB | 12,2 GB | 0,373 | 76,5% | 7,26 |

Como referencia, el autor indica que las cuantizaciones equivalentes de llama.cpp estándar con la misma matriz de importancia dieron Q8_0 de 60,0 GB con KL 0,029 (93,7%) y Q4_K_M de 36,1 GB con KL 0,108 (87,0%). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: depende de dónde se coloque la tabla n-grama. Con la tabla en GPU se necesita el tamaño total del archivo (26,3 GB a 59,0 GB). Con la tabla fuera de la GPU, solo debe caber el "resto del modelo" más unos pocos GB de contexto.
- GPU de 16 GB: cabe IQ2_XXS_ROCMIQ (12,2 GB del resto del modelo).
- GPU de 24 GB: cabe Q4_0_ROCMFP4_Q8BASE (21,6 GB) con contexto corto.
- GPU de 32 GB: cabe Q6_K_ROCMFPX (29,9 GB) con contexto corto.
- GPU de 8 o 12 GB: además de sacar la tabla n-grama, mantener expertos en RAM con `--n-cpu-moe N` (expertos de las primeras N capas en CPU, subir N hasta que quepa); al haber solo ~3B parámetros activos, la penalización de velocidad es menor que en un modelo denso.
- Equipos de 128 GB (Strix Halo, DGX Spark): cargar el archivo completo, recomendando Q8 o Q6 por su cercanía a BF16.
- Opciones de despliegue: exclusivamente el fork ROCmFPX (rama `qwen4`) de HarshaVardhan3002, que incorpora el soporte de Qwen4 de llama.cpp upstream (PR #33626). llama.cpp estándar, LM Studio y Ollama no cargan estos archivos. Para visión, usar `llama-mtmd-cli` con `--mmproj`.
- Latencia y throughput: no medidos. El autor indica que las velocidades con los repartos GPU/RAM/SSD no se han medido y que los archivos no se han probado aún en GPUs (solo en CPU).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización evaluada | KL vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B ROCmFPX (este repo) | 56,4B totales, ~3B activos | 1M | Q4_0_ROCMFP4 | 0,070 | Apache 2.0 | GGUF para fork ROCmFPX |
| Qwen4-35B-A3B llama.cpp estándar (referencia del autor) | 56,4B totales, ~3B activos | 1M | Q4_K_M | 0,108 | Apache 2.0 | GGUF para llama.cpp estándar |
| Qwen/Qwen4-35B-A3B (modelo base) | 56,4B totales, ~3B activos | 1M | BF16 | 0 (referencia) | Apache 2.0 | Pesos originales en Hugging Face |

No se dispone de datos de benchmarks de tareas que permitan comparar el rendimiento cualitativo con otras familias de modelos; esa información no está disponible.

## Limitaciones y advertencias

- Los archivos solo se han verificado en CPU; no se han probado en GPUs AMD y las nuevas operaciones de Qwen4 pueden no funcionar en Vulkan o HIP hasta que se validen.
- Requieren el fork ROCmFPX en la rama `qwen4`; no cargan en llama.cpp estándar, LM Studio ni Ollama.
- El repositorio está en proceso de reconstrucción hacia pesos sin censura (OpenUncensored/Qwen4-35B-A3B-Uncensored); los archivos actuales son la versión original censurada de Qwen y serán reemplazados bajo los mismos nombres.
- No es una versión oficial de Qwen; la autoría del modelo corresponde al equipo Qwen.
- La cuantización IQ2_XXS_ROCMIQ se aleja notablemente de BF16 (KL 0,373, 76,5% de coincidencia en token top), con mayor riesgo de degradación en tareas sensibles.
- La tabla n-grama en SSD introduce latencia adicional, especialmente en los primeros tokens y cuando escasea la RAM.
- El nombre del archivo Q6_K no refleja el tipo real de los expertos (Q6_0_ROCMFPX), lo que puede confundir en herramientas que infieran el tipo por el nombre.
- Riesgo de alucinación y sesgos: no se documentan en la información proporcionada; deben asumirse los del modelo base.
- Idiomas soportados no declarados; no se garantiza cobertura multilingüe más allá del comportamiento del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de validación en GPU y el estado de reconstrucción del repositorio desaconsejan su uso en producción sin pruebas previas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Qwen4-35B-A3B-Uncensored-ROCmFPX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión sin censura referenciada: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Fork ROCmFPX: https://github.com/HarshaVardhan3002/ROCmFPX
- Rama qwen4 del fork: https://github.com/HarshaVardhan3002/ROCmFPX/tree/qwen4
