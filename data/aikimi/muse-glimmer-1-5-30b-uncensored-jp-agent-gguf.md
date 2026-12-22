# Aikimi/Muse-Glimmer-1.5-30B-Uncensored-JP-Agent-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-JP-Agent-GGUF es una ficha de cuantizaciones GGUF publicada por el usuario Aikimi a partir de un ajuste fino del modelo base meta-models/Muse-Glimmer-1.5-30B (en su variante sin censura de AtomicChat). El trabajo añade un entrenamiento QLoRA sobre las 52 capas del modelo (416 puntos) con datos en japonés, orientado a llamadas a herramientas y flujos de agente de varios pasos, seguido de una cuantización de precisión mixta tensor a tensor guiada por una matriz de importancia (`imatrix`) específica para japonés, tool calling y código.

El resultado se distribuye en cuatro variantes GGUF (IQ4_XS, IQ3_M, Q4_K_M y Q5_K_M) pensadas para equipos con 16 GB de VRAM, MacBook Air de 32 GB y GPUs de 24 GB de VRAM, con soporte de contexto largo (hasta 65.536 tokens en la variante de 16 GB) y compatibilidad con decodificación especulativa DFlash-2. El modelo tiene 27.854.794.240 parámetros en pesos completos y se publica bajo licencia Apache 2.0, con idiomas declarados japonés e inglés.

Su relevancia práctica está en que ofrece un modelo de aproximadamente 28B parámetros ejecutable en hardware de consumo, con una reducción medida de la perplejidad en japonés de entre el 6,34 % y el 12,59 % frente a la versión original de la misma banda de cuantización, y una mejora en tareas de agente multi-paso (65/72 frente a 59/72 en la variante Q4_K_M).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (52 capas, segun la model card); detalles completos de atencion no disponibles |
| Parametros totales | 27.854.794.240 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 65.536 tokens en la variante de 16 GB (IQ4_XS con KV `q8_0`); configuraciones de referencia de 16.384 y 32.768 tokens |
| Tipos de cuantizacion | GGUF: IQ4_XS, IQ3_M, Q4_K_M, Q5_K_M (418 matrices por variante, mezcla de IQ3_S, IQ4_XS, Q4_K, Q5_K y Q6_K) |
| Idiomas soportados | Japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector de vision BF16 opcional en GGUF |

Tamanos y pico de memoria declarados:

| Formato | Tamano | Pico con 65K (`q8_0` KV) | Entorno recomendado |
|---|---:|---:|---|
| 16GB IQ4_XS | 13,976 GiB | 14,812 GiB | VRAM 16 GB |
| 16GB IQ3_M | 12,992 GiB | 13,826 GiB | VRAM 16 GB con margen |
| Mac32GB Q4_K_M | 16,184 GiB | 17,021 GiB | MacBook Air 32 GB / VRAM 24 GB |
| 24GB Q5_K_M | 19,155 GiB | 19,990 GiB | VRAM 24 GB |

## Arquitectura y entrenamiento

La model card indica que el modelo parte de meta-models/Muse-Glimmer-1.5-30B, pasa por la variante sin censura de AtomicChat y recibe un ajuste fino QLoRA en las 52 capas (416 puntos) con una fusión acumulada en FP32. Según el autor, esa fusión conserva el 99,89 % de la dirección de rechazo y no produce inversiones de signo. La cuantización posterior es de precisión mixta a nivel de tensor, guiada por una `imatrix` construida con datos de japonés, llamadas a herramientas ATEM y código. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO.

Entre las innovaciones técnicas documentadas destacan: la reducción del número de tokens de razonamiento (entre el 34,3 % y el 46,7 % menos en una prueba de 600 preguntas, sin respuestas vacías, truncamientos ni caracteres simplificados), la compatibilidad con decodificación especulativa DFlash-2 mediante un borrador de 1,75 GiB, el soporte de imagen a través de un proyector BF16 de 3,59 GiB y un ajuste de esfuerzo de razonamiento (`reasoning_effort`: low, medium, xhigh) controlado desde la plantilla de chat. La plantilla oficial usa etiquetas think y el formato de razonamiento `deepseek` en llama.cpp.

## Capacidades

- Generación de texto en japonés e inglés, con especial refuerzo del japonés (perplejidad reducida entre el 6,34 % y el 12,59 % frente al original).
- Llamadas a herramientas y function calling: 99/100 en la prueba de herramientas y 39/40 en la prueba de alta dificultad, en las cuatro variantes.
- Razonamiento de agente multi-paso: 63/72 en IQ4_XS, 65/72 en Q4_K_M y 62/72 en IQ3_M, frente a 59/72 y 56/72 del original.
- Modo de razonamiento configurable con etiquetas think y niveles de esfuerzo (`low`, `medium`, `xhigh`), con reducción de tokens de pensamiento.
- Generación de código: 24/24 en la prueba de código declarada.
- Comprensión lectora: 67/80 (IQ4_XS y Q5_K_M), 70/80 (IQ3_M) y 68/80 (Q4_K_M).
- Capacidad de visión opcional mediante proyector BF16 (`--mmproj`), con descripción de imágenes en japonés verificada en las cuatro variantes.
- Compatibilidad con decodificación especulativa DFlash-2 para acelerar la generación.
- Orientación "uncensored": el ajuste busca reducir los rechazos del modelo original.

## Casos de uso

- Agentes de automatización en japonés: el modelo ejecuta flujos de varios pasos con llamadas a herramientas (65/72 en la prueba de 72 preguntas) y puede encadenar acciones como consultar APIs, leer ficheros o rellenar formularios dentro de un bucle de agente.
- Atención al cliente en japonés: con hasta 65.536 tokens de contexto en la variante IQ4_XS, permite mantener conversaciones multi-turno largas con historial extenso y documentación de producto incluida en el prompt.
- Asistente de código local: la puntuación de 24/24 en la prueba de código y el soporte de tool calling lo hacen apto para integración en editores o pipelines de CI/CD en equipos con 16-24 GB de VRAM.
- Procesamiento de documentos con imagen: usando el proyector BF16, puede describir y extraer información de capturas, formularios o páginas escaneadas en japonés, con la opción de descargar el procesamiento de imagen a CPU si falta VRAM.
- Despliegue en portátil Apple Silicon: la variante Mac32GB Q4_K_M está pensada para MacBook Air de 32 GB con Metal, con un lanzador incluido que descarga y verifica el binario de llama.cpp.
- Generación acelerada en servidor: con DFlash-2 se miden 82,68 tok/s en Q4_K_M (5,86x) y 72,29 tok/s en Q5_K_M (5,96x) en el entorno de evaluación, útil para servicios interactivos con requisitos de latencia estrictos.
- Evaluación de modelos sin censura: para investigadores que necesitan estudiar el comportamiento de un modelo con rechazos reducidos en tareas de seguridad o análisis de contenido sensible.

## Benchmarks y rendimiento

Evaluación del autor en NVIDIA L4 (Colab), llama.cpp b13528, plantilla oficial, `reasoning_effort: low`, temperatura 0 y seed 20261220, comparando con el original de AtomicChat:

| Version | GiB | Pasos /72 | Alta dif. /24 | Herramientas /100 | Alta dif. /40 | PPL JP | PPL EN | Lectura /80 | Codigo /24 | Tokens de pensamiento |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 16GB IQ4_XS | 13,976 | 63 | 15 | 99 | 39 | 9,763 | 4,558 | 67 | 24 | 45.702 |
| 16GB IQ3_M | 12,992 | 62 | 14 | 99 | 39 | 9,961 | 4,621 | 70 | 24 | 49.169 |
| Mac32GB Q4_K_M | 16,184 | 65 | 17 | 99 | 39 | 9,656 | 4,532 | 68 | 24 | 40.906 |
| 24GB Q5_K_M | 19,155 | 63 | 15 | 99 | 39 | 9,622 | 4,515 | 67 | 24 | 42.14x (valor truncado en la fuente) |

Mejoras declaradas frente al original: perplejidad en japonés entre 6,34 % y 12,59 % menor (inglés entre 5,65 % y 10,96 % menor), tokens de pensamiento entre 34,3 % y 46,7 % menores, y 65/72 frente a 59/72 en Q4_K_M y 63/72 frente a 56/72 en IQ4_XS. El detalle por caso y los intervalos de confianza por bootstrap (20.000 remuestreos) están en `evaluation.json` del repositorio. No hay resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: 13,976 GiB (IQ4_XS), 12,992 GiB (IQ3_M), 16,184 GiB (Q4_K_M) y 19,155 GiB (Q5_K_M); con contexto de 65.536 tokens y KV `q8_0`, los picos son 14,812, 13,826, 17,021 y 19,990 GiB respectivamente.
- GPU recomendadas: NVIDIA L4 (entorno usado en la evaluación), GPUs con 16 GB de VRAM para IQ4_XS/IQ3_M, y 24 GB de VRAM para Q4_K_M/Q5_K_M. No se documentan pruebas en A100, H100 ni RTX 4090.
- Consumer GPU: cabe en GPUs de 16 GB y 24 GB; el autor confirma que la variante IQ4_XS ocupa 65.536 tokens con KV `q8_0` sin capas desplazadas a CPU.
- Apple Silicon: variante Mac32GB Q4_K_M para MacBook Air de 32 GB con Metal; velocidad, temperatura y consumo reales no se han medido en el dispositivo.
- Despliegue: llama.cpp b13528 (llama-server), con `-ngl 99`, `-fa on`, `-np 1`, `-ot '^token_embd[.]weight$=CUDA0'`, `--fit off` y `--reasoning-format deepseek`. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: con DFlash-2, 82,68 tok/s en Q4_K_M (frente a 14,11 sin especulación) y 72,29 tok/s en Q5_K_M (frente a 12,13), con 9/9 de acierto mantenido. El borrador requiere unos 2,1 GiB de memoria libre.
- Visión: proyector BF16 de 3,59 GiB; se puede usar `--no-mmproj-offload` para procesar imágenes en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Este modelo (Muse-Glimmer-1.5-30B-Uncensored-JP-Agent-GGUF) | 27,85B | Hasta 65.536 | 65/72 agente, 99/100 herramientas, PPL JP 9,656 (Q4_K_M) | Apache 2.0 | GGUF en Hugging Face, 2.700 descargas |
| AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF (original) | 27,85B | No disponible | 59/72 agente, 56/72 en IQ4_XS | No disponible en la fuente | GGUF en Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B (base) | 27,85B | No disponible | No disponible | No disponible en la fuente | Hugging Face |
| Otros modelos de ~30B densos | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación cuantificada disponible es la del propio autor frente a la versión original de AtomicChat; no se aportan datos de modelos de terceros.

## Limitaciones y advertencias

- El ajuste es "uncensored": reduce los rechazos del original, lo que aumenta el riesgo de generar contenido inapropiado o no alineado con políticas de uso en producción.
- Riesgo de alucinación no evaluado de forma específica en la información disponible.
- Idiomas limitados a japonés e inglés; no se documenta comportamiento en castellano ni en otros idiomas.
- La evaluación del agente se apoya en un conjunto de 72 preguntas y una prueba de herramientas de 100 ítems, con tamaños de muestra reducidos; las cifras deben interpretarse con cautela.
- El lanzador para MacBook Air 32 GB solo tiene verificada la sintaxis, el SHA-256 y los códigos de salida; no hay mediciones reales de velocidad, temperatura ni memoria en el dispositivo.
- En llama.cpp b13528, `--reasoning-budget` no funciona como límite de pensamiento `to=self` en este modelo; hay que usar `reasoning_effort` en la plantilla de chat.
- La plantilla oficial usa por defecto `xhigh` (512 de esfuerzo de pensamiento), lo que incrementa el coste en tokens si no se ajusta.
- El valor de tokens de pensamiento de la variante Q5_K_M aparece truncado en la fuente ("42,14"), por lo que no se puede dar la cifra completa.
- La licencia Apache 2.0 permite uso comercial, pero la condición de modelo derivado de un ajuste "uncensored" conviene revisarla con el marco legal y de políticas aplicable.
- El tamaño del repositorio (66,9 GB) implica descargas pesadas; hay que verificar los ficheros con `SHA256SUMS`.

## Enlaces

- Hugging Face: https://huggingface.co/Aikimi/Muse-Glimmer-1.5-30B-Uncensored-JP-Agent-GGUF
- Modelo base (original): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Modelo intermedio (AtomicChat, sin censura): https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF/tree/8ef2a4b676103e8541a885c86f28203a9b0e49d4
- Proyector de visión BF16: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF/resolve/8ef2a4b676103e8541a885c86f28203a9b0e49d4/mmproj-Muse-Glimmer-1.5-30B-Uncensored-BF16.gguf
- Borrador DFlash-2: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF/resolve/3fd47b689ebdc2e160b537717cae869a85e1811a/dflash-Muse-Glimmer-1.5-30B-Q4_K_M.gguf
- llama.cpp b13528: https://github.com/ggml-org/llama.cpp/releases/tag/b13528
