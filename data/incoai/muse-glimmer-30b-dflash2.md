# incoai/Muse-Glimmer-30B-DFlash2

## Resumen

Muse-Glimmer-30B-DFlash2 es un modelo borrador (draft model) para decodificación especulativa, desarrollado por Inco AI y afinado a partir de meta-models/Muse-Glimmer-30B-assistant, el borrador oficial de Meta para el modelo objetivo meta-models/Muse-Glimmer-30B. No es un modelo de lenguaje autónomo: se ejecuta dentro de un servidor de decodificación especulativa (SGLang o vLLM) y propone bloques de tokens que el modelo objetivo verifica después.

Su relevancia reside en que implementa DFlash 2, un mecanismo de block diffusion que predice un bloque completo de tokens en una sola pasada y conserva los mejores candidatos en cada posición, seleccionando después una trayectoria coherente mediante un selector ligero. Frente al borrador oficial DFlash y al borrador comunitario DSpark, DFlash 2 eleva la longitud de aceptación de 5,43 a 6,57 en GSM8K y el throughput a concurrencia 1 de 3,88× a 4,59× respecto a la decodificación autorregresiva, manteniendo una decodificación sin pérdida (la salida greedy coincide exactamente con el modelo objetivo).

El checkpoint tiene 2.772.159.744 parámetros de pesos completos según los metadatos del Hub y un tamaño de repositorio de 5,5 GB. Se publica con licencia Apache 2.0 y está orientado exclusivamente a inferencia acelerada en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de block diffusion (DFlash 2) con decodificación especulativa; backbone con convoluciones dinámicas de dos tomas |
| Parametros totales | 2.772.159.744 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo objetivo, no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

DFlash 2 es un drafter de difusión por bloques para decodificación especulativa. En lugar de generar tokens de forma autorregresiva, predice un bloque completo de tokens en una única pasada y mantiene los mejores candidatos en cada posición; un selector ligero traza después una única trayectoria coherente a través de esos candidatos. El backbone incorpora convoluciones dinámicas de dos tomas que evitan la degradación del borrador hacia el final del bloque. El resultado es una decodificación sin pérdida: la salida greedy coincide exactamente con la del modelo objetivo y el muestreo preserva su distribución.

El modelo está afinado desde meta-models/Muse-Glimmer-30B-assistant, el drafter oficial DFlash que Meta distribuye con Muse-Glimmer-30B. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Existe un espejo del checkpoint en z-lab/Muse-Glimmer-30B-DFlash2. El método se apoya en el trabajo previo DFlash (ICML 2026) y en la publicación técnica DFlash 2 de Inco AI.

## Capacidades

- Propuesta de bloques de tokens en paralelo para decodificación especulativa sobre Muse-Glimmer-30B.
- Selección de trayectoria coherente entre los mejores candidatos por posición mediante un selector ligero.
- Decodificación sin pérdida: coincidencia exacta con el objetivo en modo greedy y preservación de la distribución en muestreo.
- Integración con SGLang (versión 1.0.1) y vLLM (rama del PR 52816) mediante los algoritmos `DFLASH`/`dflash`.
- Soporte de bloques de 16 tokens (15 tokens de borrador por paso de verificación) y configuración de `num_speculative_tokens`.
- Evaluado en tareas de razonamiento matemático (GSM8K, MATH-500), código (HumanEval, MBPP) y conversación (MT-Bench).
- No es un modelo autónomo: no genera respuestas por sí mismo, no soporta tool calling ni capacidades de agente propias, y no se documentan capacidades multilingües, de visión o de audio.

## Casos de uso

- Servicio de razonamiento matemático de baja latencia: desplegado con SGLang sobre Muse-Glimmer-30B, el borrador eleva la longitud de aceptación a 6,57 en GSM8K y multiplica por 4,59 el throughput a concurrencia 1 (293,7 tok/s frente a 63,9 autorregresivos), lo que reduce la latencia percibida en asistentes de resolución de problemas.
- Generación de código en producción: en HumanEval y MBPP el borrador alcanza 5,66 y 5,30 tokens aceptados por paso de verificación, con 4,09× y 4,14× de speedup a concurrencia 1, adecuado para completado de código interactivo en IDE o pipelines de CI/CD.
- Chat multi-turno de alto volumen: en MT-Bench mantiene 4,42 de longitud de aceptación y 3,08× de speedup a concurrencia 1, útil para despliegues de atención al cliente donde el coste por token es crítico.
- Servidores con batching concurrente: a concurrencia 32 sigue ofreciendo 1,65× en GSM8K y 1,56× en MBPP, lo que permite amortizar el coste del borrador en cargas de producción agregadas.
- Sustitución del drafter oficial: al estar afinado desde Muse-Glimmer-30B-assistant y usar la misma interfaz de motor, puede reemplazar al borrador oficial en despliegues existentes de SGLang o vLLM sin cambios de modelo objetivo.
- Evaluación comparativa de técnicas de speculative decoding: sirve como referencia reproducible para medir aceptación y throughput frente a DFlash y DSpark con los mismos prompts y parámetros de muestreo.

## Benchmarks y rendimiento

Longitud de aceptación (tokens de finalización por paso de verificación; mayor es mejor), con bloque de 16 y 15 tokens de borrador por verificación, en una NVIDIA H200 con FlashAttention 3:

| Tarea | Official DFlash | DSpark | DFlash 2 |
| :--- | ---: | ---: | ---: |
| GSM8K | 5,43 | 5,45 | **6,57** |
| MATH-500 | 5,39 | 5,01 | **6,56** |
| HumanEval | 4,11 | 4,33 | **5,66** |
| MBPP | 3,74 | 4,02 | **5,30** |
| MT-Bench | 3,52 | 3,59 | **4,42** |

Throughput a concurrencia 1 (tokens de salida por segundo y speedup frente a autorregresivo):

| Tarea | Autoregressive | Official DFlash | DSpark | DFlash 2 |
| :--- | ---: | ---: | ---: | ---: |
| GSM8K | 63,9 | 247,8 (3,88×) | 236,5 (3,70×) | **293,7 (4,59×)** |
| MATH-500 | 64,0 | 246,3 (3,85×) | 218,4 (3,41×) | **295,5 (4,62×)** |
| HumanEval | 65,1 | 210,5 (3,23×) | 201,4 (3,09×) | **266,2 (4,09×)** |
| MBPP | 63,9 | 196,8 (3,08×) | 192,7 (3,02×) | **264,8 (4,14×)** |
| MT-Bench | 64,0 | 164,6 (2,57×) | 159,7 (2,49×) | **197,4 (3,08×)** |

Throughput a concurrencia 8:

| Tarea | Autoregressive | Official DFlash | DSpark | DFlash 2 |
| :--- | ---: | ---: | ---: | ---: |
| GSM8K | 476,6 | 1.574,4 (3,30×) | 1.456,1 (3,06×) | **1.816,6 (3,81×)** |
| MATH-500 | 466,0 | 1.582,9 (3,40×) | 1.386,0 (2,97×) | **1.859,3 (3,99×)** |
| HumanEval | 499,9 | 1.419,8 (2,84×) | 1.315,4 (2,63×) | **1.784,9 (3,57×)** |
| MBPP | 491,6 | 1.278,9 (2,60×) | 1.266,6 (2,58×) | **1.719,7 (3,50×)** |
| MT-Bench | 470,0 | 1.078,4 (2,29×) | 1.052,6 (2,24×) | **1.288,9 (2,74×)** |

Throughput a concurrencia 32:

| Tarea | Autoregressive | Official DFlash | DSpark | DFlash 2 |
| :--- | ---: | ---: | ---: | ---: |
| GSM8K | 1.705,6 | 2.330,3 (1,37×) | 2.301,7 (1,35×) | **2.818,3 (1,65×)** |
| MATH-500 | 1.710,2 | 2.427,3 (1,42×) | 2.185,0 (1,28×) | **2.869,6 (1,68×)** |
| HumanEval | 1.798,1 | 2.170,0 (1,21×) | 2.068,9 (1,15×) | **2.780,2 (1,55×)** |
| MBPP | 1.717,5 | 1.964,6 (1,14×) | 2.006,5 (1,17×) | **2.685,4 (1,56×)** |
| MT-Bench | 1.721,8 | 1.668,0 (0,97×) | 1.627,2 (0,95×) | **1.975,5 (1,15×)** |

Condiciones de evaluación: SGLang sobre una NVIDIA H200 con FlashAttention 3 en atención de objetivo y borrador, bloque de especulación de 16, parámetros recomendados de Muse (temperatura 1,0, top-p 0,95, top-k 64), fuerza de razonamiento alta y máximo de 4096 tokens nuevos. Los prompts siguen el formato de z-lab/dflash.

## Requisitos de hardware

- El checkpoint ocupa 5,5 GB en el repositorio y suma 2.772.159.744 parámetros, por lo que el borrador debe residir junto al modelo objetivo Muse-Glimmer-30B; no se especifica VRAM adicional concreta en la model card.
- Los datos de rendimiento se obtuvieron con una única NVIDIA H200 y FlashAttention 3; no se documentan resultados en otras GPU.
- No se indica compatibilidad con GPU de consumo (RTX 4090 u otras); el requisito viene determinado por el modelo objetivo de 30B, no por el borrador.
- Motores soportados: SGLang (requiere la versión 1.0.1 con `--speculative-algorithm DFLASH` y `--speculative-draft-model-path`) y vLLM (rama del PR 52816 con `--speculative-config` y método `dflash`). No se mencionan llama.cpp, Ollama ni TGI para este borrador.
- Throughput observado: 197,4–295,5 tok/s a concurrencia 1, 1.288,9–1.859,3 tok/s a concurrencia 8 y 1.975,5–2.869,6 tok/s a concurrencia 32, según la tarea.
- La model card marca `inference: false` en los metadatos de Hugging Face: no está pensado para cargarse de forma aislada en la librería transformers.

## Comparativa con modelos similares

| Modelo | Papel | Parametros | Licencia | Disponibilidad | Rendimiento destacado |
|---|---|---|---|---|---|
| incoai/Muse-Glimmer-30B-DFlash2 | Borrador DFlash 2 | 2.772.159.744 | Apache 2.0 | Hugging Face (incoai y espejo z-lab) | 6,57 aceptación en GSM8K; 4,59× throughput a concurrencia 1 |
| meta-models/Muse-Glimmer-30B-assistant | Borrador DFlash oficial | no disponible | no disponible | Hugging Face | 5,43 aceptación en GSM8K; 3,88× throughput a concurrencia 1 |
| DaoCloud/Muse-Glimmer-30B-DSpark | Borrador DSpark comunitario | no disponible | no disponible | Hugging Face | 5,45 aceptación en GSM8K; 3,70× throughput a concurrencia 1 |
| meta-models/Muse-Glimmer-30B | Modelo objetivo | 30B (según denominación) | no disponible | Hugging Face | Referencia autorregresiva: 63,9–65,1 tok/s a concurrencia 1 |

## Limitaciones y advertencias

- No es un modelo autónomo: requiere siempre un servidor de decodificación especulativa y el modelo objetivo Muse-Glimmer-30B. Usarlo como modelo de texto independiente no funciona.
- Los metadatos del Hub indican `inference: false`, por lo que no está previsto su uso directo en transformers.
- vLLM necesita una rama específica (PR 52816) y SGLang la versión 1.0.1; versiones distintas pueden no soportar el método DFlash.
- Los datos de rendimiento proceden de una sola configuración de hardware (H200, FlashAttention 3) y de un conjunto fijo de benchmarks; no hay garantía de trasladar esos speedups a otras GPU, cargas o modelos objetivo.
- A concurrencia 32, el speedup en MT-Bench cae a 1,15×, y tanto DFlash oficial como DSpark quedan por debajo de 1× en esa misma configuración: el beneficio de la especulación puede desaparecer en escenarios de saturación.
- La model card no documenta sesgos, tasas de alucinación ni idiomas soportados; al ser un borrador sin pérdida, la calidad final depende íntegramente del modelo objetivo, pero la información sobre sesgos del objetivo no está en esta ficha.
- Aunque la licencia del borrador es Apache 2.0, la del modelo objetivo (meta-models/Muse-Glimmer-30B) no se especifica en la información disponible y debe verificarse antes de un uso comercial.
- No se detallan cuantizaciones soportadas ni requisitos de VRAM adicionales para el borrador.

## Enlaces

- Hugging Face: https://huggingface.co/incoai/Muse-Glimmer-30B-DFlash2
- Espejo del checkpoint: https://huggingface.co/z-lab/Muse-Glimmer-30B-DFlash2
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Borrador oficial de Meta: https://huggingface.co/meta-models/Muse-Glimmer-30B-assistant
- Borrador DSpark comunitario: https://huggingface.co/DaoCloud/Muse-Glimmer-30B-DSpark
- Blog DFlash 2: https://inco.ai/blog/dflash2/
- Repositorio z-lab/dflash: https://github.com/z-lab/dflash
- SGLang: https://github.com/sgl-project/sglang
- vLLM: https://github.com/vllm-project/vllm
