# kayceesamuel/Qwen4-35B-A3B-NF4DQ

## Resumen

Qwen4-35B-A3B-NF4DQ es una cuantización del modelo multimodal Qwen4-35B-A3B, desarrollada por el usuario runciu (kayceesamuel) y publicada en Hugging Face. Se trata de la primera compilación NF4DQ (un nuevo tipo de bloque ggml, tipo 100) aplicada a un modelo de mezcla de expertos (MoE) con capacidades de visión. El modelo base, Qwen/Qwen4-35B-A3B, emplea una arquitectura propietaria `qwen4exp` con 256 expertos, de los cuales 8 son enrutados y 1 compartido por token.

El interés principal de esta ficha radica en su formato de cuantización innovador: NF4DQ almacena 1024 pesos en 532 bytes (4,1562 bits por peso), combinando índices NF4 de 4 bits sobre un codebook int8, un índice de escala de 4 bits por sub-bloque de 32 pesos y una super-escala fp16 por bloque. El resultado es un archivo de 28,5 GiB, un 15,2 % más pequeño que un Q4_K_M equivalente, con solo un 3,3 % más de perplejidad y prácticamente la misma velocidad de decodificación.

La relevancia actual del modelo reside en que demuestra que es posible cuantizar arquitecturas MoE multimodales complejas a ~4,34 bits por peso manteniendo visión y cabecera de predicción multi-token, aunque requiere un fork específico de llama.cpp (`nf4dq-rebase`) y no funciona en herramientas estándar como Ollama o LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4exp` (transformer MoE multimodal) |
| Parametros totales | 56.376.690.560 (~56,4 B) |
| Parametros activos | 8 expertos enrutados + 1 compartido por token (sobre 256 expertos) |
| Longitud de contexto | No disponible en la informacion proporcionada (ejemplo de ejecucion con `-c 8192`) |
| Tipos de cuantizacion | NF4DQ (4,1562 bpw), NF4DQ512 (4,1875 bpw), IQ4_NL (4,50 bpw para tabla de embeddings); media global 4,3419 bpw |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ggml tipo 100 para NF4DQ) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos denominada `qwen4exp`, con 256 expertos, de los cuales 8 son enrutados y 1 compartido por token. La dimensión oculta es de 2048, la dimensión intermedia de los expertos es 512, el vocabulario alcanza 248.320 tokens y cuenta con una tabla de embeddings por capa de 160.003.584 filas. El modelo contiene 912 tensores en total. Incluye además una cabecera de predicción multi-token (MTP) que se utiliza para decodificación especulativa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La cuantización NF4DQ es una innovación técnica destacable: introduce un nuevo tipo de bloque ggml que, por primera vez, permite cuantizar un modelo MoE multimodal. Dado que las proyecciones down de los expertos tienen filas de 512 pesos y la tabla de embeddings por capa filas de 128, un único tamaño de superbloque de 1024 no puede dividir estas dimensiones, por lo que se añadió NF4DQ512 (medio superbloque) y se recurrió a IQ4_NL para la tabla de embeddings. El cuantizador selecciona automáticamente el formato adecuado según la divisibilidad del tensor.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con torre de visión incluida en archivo separado `mmproj-Qwen4-35B-A3B-F16.gguf` (861 MiB).
- Razonamiento y generación de código (capacidades inferidas del modelo base Qwen4, no detalladas explícitamente en la información proporcionada).
- Decodificación especulativa mediante cabecera de predicción multi-token (MTP), con una mejora de ~19 % en velocidad de decodificación.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de un modelo multimodal de gran tamaño en hardware de gama media: gracias a la arquitectura MoE (solo 8+1 expertos activos por token) y a la opción `--override-tensor ".ffn_.*_exps.=CPU"`, se puede ejecutar en una máquina con 32 GB de RAM y una GPU de gama media, manteniendo los expertos en memoria del sistema y el resto en la tarjeta gráfica.
- Asistente conversacional con visión: el modelo puede procesar imágenes junto con texto (pasando `--mmproj`), adecuado para aplicaciones de descripción de imágenes, respuesta a preguntas visuales o análisis de documentos escaneados.
- Generación de código en producción: aunque no se detallan benchmarks específicos, el modelo base Qwen4 está orientado a tareas de código; la cuantización permite integrarlo en pipelines de CI/CD con llama-server.
- Investigación en cuantización: NF4DQ es un formato novedoso (tipo ggml 100) que sirve como caso de estudio para investigadores interesados en técnicas de cuantización post-entrenamiento para arquitecturas MoE.
- Prototipado rápido con llama.cpp: el fork `nf4dq-rebase` permite experimentar con decodificación especulativa MTP y visión en un solo servidor, útil para evaluar latencia y throughput antes de invertir en infraestructura mayor.
- Atención al cliente automatizada: la ventana de contexto (configurable, con ejemplo de 8192 tokens) y el soporte conversacional permiten gestionar diálogos multi-turno, aunque se requiere el fork específico de llama.cpp.
- Análisis de imágenes en local: al incluir la torre de visión en un archivo separado de 861 MiB, se puede habilitar o deshabilitar según la tarea, reduciendo el consumo de VRAM cuando solo se necesita texto.

## Benchmarks y rendimiento

Los únicos datos disponibles comparan la cuantización NF4DQ con Q4_K_M sobre el mismo modelo base, medidos en una A40 con wikitext-2 (contexto 512, primeros 200 chunks) y `llama-bench` tg128 con cinco repeticiones:

| Build | Tamano | PPL @512 | Decode |
|---|---|---|---|
| Q4_K_M | 33,59 GiB | 7,5814 | 116,07 t/s |
| NF4DQ | 28,50 GiB | 7,8279 | 115,21 t/s |

Con la cabecera MTP habilitada (`--spec-type draft-mtp --spec-draft-n-max 2`), la decodificación alcanza aproximadamente 127 t/s, un ~19 % más rápida. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 28,5 GiB para el archivo principal; ~1,9 GiB adicionales si se usa la cabecera MTP; 861 MiB para la torre de visión.
- GPU recomendadas: A40 (usada en las mediciones), A100, H100 para ejecución completa en VRAM. Con `--override-tensor ".ffn_.*_exps.=CPU"`, una GPU de gama media es suficiente.
- Cabe en GPU de consumo: sí, parcialmente. Con 32 GB de RAM y una GPU de gama media se puede ejecutar manteniendo los expertos en memoria del sistema. En una RTX 4090 (24 GB) no cabe el archivo completo, pero sí con la estrategia de offloading de expertos.
- Opciones de despliegue: exclusivamente llama.cpp con el fork `nf4dq-rebase` (rama específica). No funciona en llama.cpp estándar, Ollama ni LM Studio. Backends soportados: CUDA y Metal; no hay soporte Vulkan.
- Latencia y throughput: 115,21 t/s en decodificación (A40, tg128) sin MTP; ~127 t/s con MTP. La decodificación especulativa requiere `--spec-draft-n-max 2`; valores superiores empeoran el rendimiento.
- Nota importante: `-np 1` es necesario porque `-c` es por slot y el valor por defecto son 4 slots.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NF4DQ | ~56,4 B (MoE, 8+1 activos) | No disponible | NF4DQ 4,34 bpw | Apache 2.0 | Hugging Face (fork llama.cpp) |
| Qwen4-35B-A3B (base) | ~56,4 B (MoE) | No disponible | BF16 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B Q4_K_M | ~56,4 B (MoE) | No disponible | Q4_K_M (33,59 GiB) | Apache 2.0 | Construible desde el base |
| Alternativas de otros fabricantes | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables de otros fabricantes en la documentación proporcionada.

## Limitaciones y advertencias

- No funciona en llama.cpp estándar, Ollama ni LM Studio: requiere compilar el fork `nf4dq-rebase` desde `github.com/runciu/llama.cpp`.
- La cabecera MTP solo funciona en `llama-server`; no está soportada en `llama-cli` ni en `llama-completion`.
- El parámetro `--spec-draft-n-max` debe ser 2; valores superiores reducen el rendimiento por debajo de no usar MTP.
- El flag `-np 1` es crítico: sin él, una petición de 8k contexto asigna 32k tokens de caché (4 slots por defecto).
- No hay backend Vulkan disponible; solo CUDA y Metal.
- La tabla de embeddings por capa (20,5 B parámetros, un tercio del total) se cuantiza a IQ4_NL (4,50 bpw), lo que eleva la media global a 4,3419 bpw frente al 4,16 del resto del modelo.
- Las cifras de perplejidad no son comparables entre modelos con tokenizadores distintos; solo la comparación interna de la tabla es válida.
- Riesgo de alucinación y sesgos: no se dispone de información específica en la documentación proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el fork de llama.cpp necesario para ejecutarlo es un proyecto independiente cuya licencia no se detalla en la información proporcionada.
- El modelo tiene solo 22 descargas y 0 likes en el momento de la consulta, lo que indica poca validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/kayceesamuel/Qwen4-35B-A3B-NF4DQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fork de llama.cpp: https://github.com/runciu/llama.cpp (rama `nf4dq-rebase`)
- Issues del proyecto: https://github.com/runciu/ciu/issues
- Contacto del autor: hello@runciu.com
