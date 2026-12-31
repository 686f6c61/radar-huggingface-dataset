# nabshah/Gemma-4-26B-A4B-MLX-10.5G

## Resumen

Gemma-4-26B-A4B-MLX-10.5G es una cuantificación mixta en formato MLX del modelo multimodal Gemma 4 26B A4B Instruct de Google (`google/gemma-4-26b-a4b-it`), publicada por el usuario nabshah. El objetivo es ejecutar el modelo completo, incluida la torre de visión nativa, de forma íntegra en Macs con Apple Silicon de 16 GB de memoria unificada usando `mlx-lm` estándar, sin modificaciones del runtime. Se distribuye con 10,40 GiB de pesos (11,16 GB) en precisión mixta de 3 bits (3,2 bpw) con OnlineQAT.

La arquitectura del modelo base es un transformer de mezcla de expertos (MoE) con 26B parámetros totales y 4B activos por token, lo que reduce de forma drástica el coste de cómputo por paso frente a un modelo denso equivalente. El checkpoint está pensado para inferencia local en portátiles y equipos de escritorio con chip M-series, con soporte de prompt en imagen y texto, modo de razonamiento (`thinking`) y llamadas a funciones nativas.

Su relevancia inmediata radica en que demostró que un modelo de 26B con visión y razonamiento puede residir por completo en 16 GB de memoria Metal, con 37 tok/s de generación a 512 tokens de contexto y 254,72 tok/s de procesamiento de prompt. La revisión `v2` aplica destilación posterior a la cuantización (OnlineQAT) sin aumentar el tamaño: GPQA Diamond sube de 70,20 % a 74,24 % y AIME 2025 de 50,00 % a 66,67 %, con un 63 % menos de respuestas truncadas por el límite de 32K tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), multimodal (texto e imagen) |
| Parametros totales | 26B (segun nombre del modelo base; alcance sin verificar en el repo) |
| Parametros activos | 4B (segun nombre del modelo base; alcance sin verificar) |
| Longitud de contexto | 81.920 tokens usados en las evaluaciones con harness; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | MLX de precision mixta, 3 bits (3,2 bpw), sub-4 bits, OnlineQAT; existe tambien una revision `v1-ptq` solo PTQ |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors para MLX (`mlx-lm`), tamano del repo 22,4 GB |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-26b-a4b-it` es un transformer MoE de 26B parámetros totales con 4B activos, con capacidad multimodal nativa de imagen y texto y soporte de modo de razonamiento (`thinking`) y de llamadas a funciones. Sobre ese checkpoint, nabshah ha aplicado una cuantización de precisión mixta en MLX a 3,2 bits por peso, con la particularidad de conservar la torre de visión dentro de los 10,40 GiB de pesos. Los tokens de plantilla del lenguaje de razonamiento se describen en la model card como "etiquetas think".

La revisión `main` (v2) aplica OnlineQAT, un proceso de destilación posterior a la cuantización que no incrementa el tamaño de los ficheros ni cambia el formato de `mlx-lm`. La revisión `v1-ptq`, conservada como etiqueta de git, permite reproducir las evaluaciones originales. Las evaluaciones de razonamiento se realizaron reconstruyendo bit a bit cada checkpoint MLX en BF16 para ejecutarlo con vLLM por lotes, con muestreo oficial de Gemma-4 Thinking (`temperature=1.0`, `top_p=0.95`, `top_k=64`, `max_tokens=32768`, una muestra por pregunta) y caché KV en BF16.

## Capacidades

- Generación de texto y razonamiento en modo `thinking`, con presupuesto de hasta 32.768 tokens por turno en las evaluaciones publicadas.
- Procesamiento multimodal de imagen y texto (`image-text-to-text`), con visión nativa incluida en el checkpoint cuantizado.
- Llamadas a funciones y herramientas nativas, compatibles con harness agenticos.
- Resolución de problemas matemáticos y científicos con apoyo de cálculo simbólico cuando se le proporciona un REPL de Python o bash.
- Generación de código: HumanEval 96,34 % en la revisión `v1-ptq`.
- Seguimiento de instrucciones: IFEval 82,99 % (verificador local que cuenta los tipos no soportados como aprobados).
- Conversación multiturno y despliegue como servidor OpenAI-compatible mediante `mlx_lm.server`.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente de razonamiento local en portátil de 16 GB: el modelo cabe íntegro en memoria Metal (10,05 GiB activos, 10,82 GiB de pico), por lo que se puede usar sin conexión en un M1 Pro de 16 GB para problemas de matemáticas y ciencia con modo `thinking` activado.
- Agente de código con REPL local: combinando `mlx_lm.server` con un harness como `pi`, las evaluaciones muestran que se recuperan 5 de 10 fallos en AIME 2025 (de 20/30 a 25/30, un 83,33 % efectivo) y 2 de 15 fallos en GPQA, con 4,4 llamadas a herramienta de media en AIME.
- Atención al cliente multimodal: al aceptar imagen y texto, puede atender consultas con capturas de pantalla o fotos de producto; en Macs de 16 GB conviene limitar la longitud de contexto, ya que los contextos largos requieren caché KV adicional más allá del 1,02 GiB de margen Metal disponible.
- Extracción de información y clasificación con salida estructurada: mediante llamadas a funciones nativas se pueden definir esquemas JSON para extraer campos de documentos o imágenes, con validación en el servidor local.
- Automatización de tareas de razonamiento científico: con 74,24 % en GPQA Diamond (147/198) y 78,8 % en respuestas completadas, es adecuado para asistencia a investigadores en preguntas de posgrado con revisión humana posterior.
- Generación de código offline en un portátil Apple Silicon: HumanEval de 96,34 % y generación a 37 tok/s con 512 tokens de contexto lo hacen viable para autocompletado y generación de funciones en entornos sin acceso a la nube.
- Despliegue de demostraciones y prototipos: `mlx_lm.generate` y `mlx_lm.server` permiten levantar un servidor compatible con OpenAI en una línea, útil para probar integraciones de agentes antes de migrar a GPUs.

## Benchmarks y rendimiento

Evaluaciones oficiales con Gemma-4 Thinking a 32.768 tokens (reconstrucción BF16 sobre vLLM):

| Revision | GPQA Diamond (N=198) | AIME 2025 (N=30) | Truncadas a 32K (GPQA / AIME) | Precision solo completadas (GPQA / AIME) |
|---|---:|---:|---:|---:|
| `main` (v2 OnlineQAT) | 147/198 (74,24 %) | 20/30 (66,67 %) | 14 / 11 | 145/184 (78,8 %) / 19/19 (100,0 %) |
| `v1-ptq` Thinking | 139/198 (70,20 %) | 15/30 (50,00 %) | 38 / 27 | 119/160 (74,4 %) / 2/3 (66,7 %) |
| `v1-ptq` Default (temp=0,6, 16K/32K) | 126/198 (63,64 %) | 17/30 (56,67 %) | 20 / 21 | — |

Evaluación por pares entre `v1-ptq` y `v2`: GPQA +26/-18 (McNemar exacto p=0,2912); AIME +5/-0 (p=0,0625).

Harness agentico sobre `main` v2 (contexto 81.920, 32.768 tokens por turno):

| Harness | AIME 2025 fallos rescatados (de 10) | AIME 2025 efectivo (N=30) | GPQA fallos rescatados (de 15) | Llamadas por item (AIME / GPQA) |
|---|---:|---:|---:|---:|
| Sin herramientas (32K) | 0/10 (0,0 %) | 20/30 (66,67 %) | 0/15 (0,0 %) | 0,0 / 0,0 |
| REPL Python/SymPy minimo | 3/10 (30,0 %) | 23/30 (76,67 %) | 3/15 (20,0 %) | 1,0 / 0,4 |
| Harness `pi` (bash + Python) | 5/10 (50,0 %) | 25/30 (83,33 %) | 2/15 (13,3 %) | 4,4 / 0,6 |

Evaluaciones suplementarias de `v1-ptq`:

| Benchmark | Resultado | Alcance |
|---|---:|---|
| HumanEval | 158/164 (96,34 %) | Completo |
| MMLU-Pro | 107/140 (76,43 %) | Muestra de 14 categorias |
| IFEval | 449/541 (82,99 %) | Verificador local de prompt |
| MATH-500 | 402/500 (80,40 %) | Completo |
| LiveCodeBench v6 | 75/175 (42,86 %) | 111 respuestas alcanzaron el limite |

Rendimiento medido nativamente en un M1 Pro de 16 GB (`mlx 0.33.0`, `mlx-lm 0.32.2`, límite Metal por defecto de 11,84 GiB):

| Metrica | `main` (v2) | `v1-ptq` (prompt corto) |
|---|---:|---:|
| Tamaño exacto de pesos | 10,40 GiB (11,16 GB, con vision) | 10,40 GiB |
| Tiempo de carga en frio | 12,12 s | 15,7 s |
| Memoria Metal activa / pico | 10,05 GiB / 10,82 GiB | 9,89 GiB / 10,03 GiB |
| Procesamiento de prompt (`pp512`) | 254,72 tok/s | 57,6 tok/s |
| Generacion (`tg128`, a 512 de contexto) | 37,01 tok/s | 45,3 tok/s |

## Requisitos de hardware

- Memoria para pesos: 10,40 GiB (11,16 GB) en el formato publicado; 22,4 GB de tamaño total del repo, incluyendo ficheros auxiliares.
- Inferencia probada en un Apple M1 Pro de 16 GB con límite Metal de 11,84 GiB: 10,05 GiB activos y 10,82 GiB de pico.
- Contextos largos requieren memoria KV adicional más allá del 1,02 GiB de margen restante en Macs de 16 GB; para ventanas de decenas de miles de tokens se recomienda 24 GB o más.
- GPU NVIDIA: la información publicada no documenta ejecución nativa del checkpoint MLX en CUDA; las evaluaciones se hicieron reconstruyendo a BF16 en vLLM, cuyo requisito de VRAM para BF16 no está disponible.
- GPU recomendadas: no disponible para el formato MLX; no aplica a A100, H100 o RTX 4090 en este formato.
- Cabe en GPU de consumo: sí en Apple Silicon de 16 GB (M1 Pro como mínimo verificado; otros chips no están documentados en la información disponible).
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`, `mlx_lm.server` compatible con OpenAI), harness `pi` contra el servidor local; vLLM solo tras reconstrucción a BF16, tal como se usó en las evaluaciones.
- Latencia y throughput: 254,72 tok/s de prompt y 37,01 tok/s de generación a 512 de contexto en M1 Pro de 16 GB; 12,12 s de carga en frío.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| nabshah/Gemma-4-26B-A4B-MLX-10.5G | 26B totales / 4B activos (sin verificar) | 81.920 en evaluaciones; nativo no disponible | Gemma Terms of Use | Hugging Face, MLX | Cuantizacion 3,2 bpw con OnlineQAT; GPQA 74,24 %, AIME 66,67 % |
| nabshah/Gemma-4-31B-MLX-14G | 31B (nombre) | no disponible | Gemma Terms of Use | Hugging Face, MLX | Pensado para Macs de 24 GB o mas |
| google/gemma-4-26b-a4b-it | 26B totales / 4B activos | no disponible | Gemma Terms of Use | Hugging Face | Modelo base en precision original; su VRAM/BF16 no esta cuantificada aqui |

No se han encontrado en la información proporcionada otros modelos comparables fuera de la familia Gemma 4.

## Limitaciones y advertencias

- Licencia Gemma Terms of Use: existen condiciones específicas de uso, incluida la política de uso prohibido; revisar antes de desplegar en producción comercial.
- El alcance del recuento de parámetros está sin verificar en el repositorio; los datos de 26B totales y 4B activos proceden del nombre del modelo base.
- Idiomas soportados: no disponible; no asumir cobertura multilingüe más allá del inglés sin evaluar.
- En Macs de 16 GB el margen Metal es de solo 1,02 GiB con contexto corto; los contextos largos activan más caché KV y pueden provocar presión de memoria.
- Truncamiento en razonamiento: con presupuesto de 32K tokens, `main` v2 truncó 14 de 198 respuestas de GPQA y 11 de 30 de AIME; los resultados por debajo del 100 % en completadas dependen del presupuesto asignado.
- Evaluación con una sola muestra por pregunta: la varianza es elevada, como reflejan los valores p de McNemar (0,2912 y 0,0625).
- LiveCodeBench v6 con 42,86 % y 111 respuestas que agotaron el límite indica limitaciones en tareas de código complejo de última generación.
- IFEval se midió con un verificador local que cuenta los tipos no soportados como aprobados; la cifra no es directamente comparable con la evaluación oficial.
- El resultado de AIME con harness asume que los 20 aciertos previos siguen siendo aciertos; GPQA se evaluó sobre un subconjunto selectivo de 15 fallos, no sobre el total.
- Riesgo de alucinación y sesgos: no hay datos publicados en la información disponible; aplican los del modelo base Gemma 4.
- El formato MLX solo se ejecuta en Apple Silicon; para NVIDIA es necesario reconstruir a BF16 y desplegar con vLLM, con requisitos de VRAM superiores no cuantificados aquí.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nabshah/Gemma-4-26B-A4B-MLX-10.5G
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Modelo hermano para Macs de 24 GB: https://huggingface.co/nabshah/Gemma-4-31B-MLX-14G
- Harness `pi`: https://github.com/badlogic/pi-mono
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Resultados nativos M1 Pro de 16 GB: `./results/m1_pro_16gb_native_mlx.json` (en el repositorio)
- Evaluacion OnlineQAT con Thinking oficial: `./results/eval_gemma4_26b_a4b_online_qat_10.4g_OFFICIAL_THINKING.json`
- Evaluacion `v1-ptq` con Thinking oficial: `./results/eval_gemma4_26b_a4b_OFFICIAL_THINKING.json`
- Evaluacion por defecto de `v1-ptq`: `./results/eval_full_gemma4_26b_a4b_vllm.json` y `./results/eval_gemma4_26b_a4b_vllm.json`
- Evaluacion del harness agentico: `./results/harness_ab_26b_25fails_81k.json`
