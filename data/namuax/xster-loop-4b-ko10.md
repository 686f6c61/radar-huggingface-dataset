# namuax/Xster-Loop-4B-ko10

## Resumen

Xster-Loop-4B-ko10 es un modelo de lenguaje de 4.022 millones de parametros (4B) desarrollado por namuax que aplica una modificacion estructural sobre Qwen3-4B-Base: sustituye 18 capas decoder intermedias (capas 9 a 26) por un unico bloque compartido que se ejecuta repetidamente `r` veces. La tecnica se denomina "looped transformer" con "recurrent depth" y se complementa con mHC (multi-stream hyper-connections) en la frontera del bucle, que mantiene cuatro flujos de estado oculto con una matriz de mezcla normalizada por Sinkhorn.

El modelo parte de los pesos preentrenados de Qwen3-4B-Base (un "retrofit", no entrenamiento desde cero) y se somete a preentrenamiento continuado con 26.2B tokens (90% ingles de FineWeb-Edu, 10% coreano de FineWeb-2). En la configuracion recomendada `r=4` obtiene medias superiores al modelo base tanto en ingles (71.7 frente a 70.7) como en coreano (54.8 frente a 54.4), segun la evaluacion publicada por el autor con lm-evaluation-harness.

Es relevante porque demuestra que reutilizar un bloque de capas con profundidad recurrente puede mejorar el rendimiento de un modelo preentrenado sin aumentar el numero de parametros, a costa de mayor coste computacional por consulta (aproximadamente 2.36 veces los FLOPs de `r=1`). Su licencia Apache-2.0 y su compatibilidad con transformers (con `trust_remote_code=True`) lo hacen accesible para experimentacion, aunque no dispone de ajuste por instrucciones ni alineacion de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con bloque de bucle compartido (capas 9-26, 18 capas repetidas `r` veces) y mHC (multi-stream hyper-connections) en la frontera del bucle |
| Parametros totales | 4.022.468.120 (4B, igual que el modelo base mas 24 escalares mHC) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenado con secuencias de 2.048 tokens; no se declara ventana extendida |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; parametros mHC en FP32) |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (requiere `trust_remote_code=True` y `modeling_loop_qwen3.py` del repositorio) |

## Arquitectura y entrenamiento

Xster-Loop reemplaza un bloque contiguo de capas decoder intermedias por un unico bloque compartido que puede ejecutarse `r` veces. En la frontera del bucle se anaden mHC (multi-stream hyper-connections): el estado oculto se copia en 4 flujos, cada pasada lee una mezcla ponderada de los flujos y escribe su incremento a traves de una matriz de mezcla normalizada por Sinkhorn. Con `r=1` y los valores iniciales de mHC, el bloque reproduce exactamente el modelo original, de modo que el entrenamiento parte de los pesos preentrenados de Qwen3-4B-Base. Los parametros mHC (`res`, `pre`, `post`) se mantienen en FP32 y el resto de pesos en BF16. Cada pasada del bucle utiliza sus propias ranuras de cache KV.

El preentrenamiento continuado emplea 26.2B tokens: 90% FineWeb-Edu (100BT) en ingles y 10% FineWeb-2 coreano (`kor_Hang`), con secuencias de 2.048 tokens y 262.144 tokens por paso. Se aplica un curriculum de bucle a lo largo de 114.441 pasos: `r=1` durante el primer 30%, `r=2` durante el 30% siguiente, `r=4` durante otro 30% y alternancia `r=1`/`r=4` en el 10% final. La matriz de mezcla `res` de mHC permanece congelada en su valor inicial. El checkpoint publicado corresponde al paso 100.000 (aproximadamente 26.2B tokens), que segun el autor puntua mejor que el paso final en ingles y coreano. Se uso AdamW con lr 3e-5 (1e-2 para parametros mHC), 500 pasos de warm-up y FSDP2 con precision mixta BF16 sobre 8 GPU NVIDIA B300.

## Capacidades

- Generacion de texto autoregresiva en ingles y coreano.
- Razonamiento de sentido comun y conocimiento general (evaluado en ARC, PIQA, WinoGrande, HellaSwag y MMLU).
- Razonamiento matematico basico (GSM8K con coincidencia exacta estricta).
- Evaluacion especifica en coreano mediante KMMLU y HAE-RAE.
- Profundidad recurrente configurable en inferencia mediante `model.set_loops(r)`, con `r=4` recomendado.
- Compatibilidad con cache KV por pasada del bucle (generacion greedy identica con y sin cache).
- No dispone de soporte de tool calling, function calling, modo agente, vision, audio ni modo thinking en la informacion disponible.
- Es un modelo base preentrenado: no incluye ajuste por instrucciones ni alineacion de seguridad.

## Casos de uso

- Experimentacion en investigacion sobre arquitecturas recurrentes: el modelo sirve como referencia reproducible para estudiar el compromiso entre profundidad efectiva, numero de parametros y coste computacional, ya que permite variar `r` en inferencia sin cambiar los pesos.
- Evaluacion comparativa de tecnicas de retrofit: al partir de Qwen3-4B-Base con pesos conocidos, permite medir el efecto de sustituir capas por un bloque compartido frente al modelo original bajo el mismo harness.
- Generacion de texto en ingles y coreano para tareas de continuacion y completado de documentos, aprovechando el entrenamiento bilingue con 10% de datos coreanos.
- Clasificacion y evaluacion de conocimiento en coreano mediante tareas tipo KMMLU y HAE-RAE, donde el modelo supera al base en la media coreana publicada.
- Base para ajuste fino posterior (SFT/DPO) en dominios concretos: al ser un modelo base con licencia Apache-2.0, puede adaptarse a tareas especificas antes de desplegarse.
- Investigacion sobre mecanismos de mezcla de estado (mHC): los parametros `res`, `pre` y `post` en FP32 permiten analizar como se combinan los cuatro flujos a traves de las pasadas del bucle.
- Pruebas de recuperacion de informacion en contexto corto (hasta 2.048 tokens), donde el modelo mantiene un comportamiento comparable al base.

## Benchmarks y rendimiento

Resultados publicados por el autor con lm-evaluation-harness (prompts y shots por defecto, batch 32, longitud maxima 4096, BF16, conjuntos de test completos). Metricas: acc_norm para ARC/PIQA/HellaSwag/HAE-RAE, acc para WinoGrande/MMLU/KMMLU y coincidencia exacta estricta para GSM8K (%). EN avg = media de las 7 primeras tareas; KO avg = media de KMMLU y HAE-RAE.

| Modelo | r | arc_easy | arc_challenge | piqa | winogrande | hellaswag | mmlu | gsm8k | kmmlu | haerae | EN avg | KO avg |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Xster-Loop-4B-ko10 (este modelo) | 4 | 79.8 | 57.2 | 79.0 | 68.5 | 74.0 | 67.8 | 75.7 | 44.3 | 65.4 | 71.7 | 54.8 |
| Qwen3-4B-Base | 1 | 76.1 | 51.6 | 77.7 | 70.6 | 73.7 | 71.2 | 74.1 | 50.0 | 58.9 | 70.7 | 54.4 |
| Xster-Loop-4B-ko10-R1-cm (control con computo equiparado, solo r=1) | 1 | 79.7 | 55.7 | 78.7 | 66.5 | 73.3 | 64.9 | 63.2 | 41.8 | 60.1 | 68.9 | 51.0 |

Observaciones del autor: el modelo supera al base en arc_easy, arc_challenge, piqa, hellaswag, gsm8k y haerae, pero queda por debajo en winogrande, mmlu y kmmlu. En la tarea sintetica de razonamiento multi-paso (copy-chain de profundidad 2-4, 1-2K tokens), el control `r=1` con computo equiparado puntua 7-8 puntos por encima de este modelo en `r=4`.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8 GB solo para pesos (4.022 millones de parametros a 2 bytes), mas cache KV y activaciones; el tamano del repositorio es de 8.0 GB.
- Con cuantizacion a 8 bits o 4 bits (no publicada por el autor, pero factible con herramientas estandar sobre safetensors) el consumo de pesos baja a unos 4 GB o 2 GB respectivamente.
- GPU recomendadas: el autor entreno con 8 GPU NVIDIA B300; para inferencia en BF16 se requiere al menos una GPU con 10-12 GB de VRAM (por ejemplo RTX 3080/4070 Ti o superiores).
- Cabe en GPU de consumo en cuantizacion 4 u 8 bits (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB).
- Opciones de despliegue: transformers con `trust_remote_code=True` (probado con transformers 5.25); el bloque de bucle esta definido en `modeling_loop_qwen3.py` en PyTorch puro. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, y la naturaleza de codigo personalizado puede requerir adaptaciones.
- Latencia y throughput: no disponibles. El autor indica que `r=4` cuesta aproximadamente 2.36 veces los FLOPs de `r=1` por consulta (4 veces dentro del bloque de bucle).
- Cada pasada del bucle usa sus propias ranuras de cache KV, lo que incrementa el consumo de memoria de cache respecto a un modelo de 4B convencional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | EN avg / KO avg (segun autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xster-Loop-4B-ko10 (r=4) | 4.022M | 2.048 tokens de entrenamiento | 71.7 / 54.8 | Apache-2.0 | Hugging Face, requiere `trust_remote_code` |
| Qwen3-4B-Base | 4B | No disponible en la informacion | 70.7 / 54.4 | Apache-2.0 | Hugging Face |
| Xster-Loop-4B-ko10-R1-cm (control r=1) | 4.022M | 2.048 tokens de entrenamiento | 68.9 / 51.0 | Apache-2.0 | No se indica publicacion separada |

La comparativa se limita a los modelos incluidos en la evaluacion del autor. No se dispone de datos de otros modelos de 4B comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Usar `r=4`: otros valores de bucle se entrenaron menos y puntuan peor.
- Coste de inferencia: `r=4` supone aproximadamente 2.36 veces los FLOPs de `r=1` por consulta, con 4 veces el coste dentro del bloque de bucle.
- Razonamiento multi-paso: en la tarea sintetica copy-chain (profundidad 2-4, 1-2K tokens) el control `r=1` con computo equiparado supera a este modelo en 7-8 puntos; la mejora en benchmarks no se traduce en mejor razonamiento en profundidad a 4B.
- Longitud de contexto: entrenado solo con secuencias de 2.048 tokens; la precision cae bruscamente mas alla (por ejemplo, 0.44 frente a 1.00 del modelo base en una tarea de recuperacion single-hop de 3.5K tokens).
- Es un modelo base preentrenado sin ajuste por instrucciones ni alineacion de seguridad: puede generar contenido inapropiado o seguir instrucciones de forma deficiente.
- Riesgo de alucinacion propio de un modelo preentrenado de 4B sin post-entrenamiento; no se han publicado evaluaciones de sesgo.
- Idiomas limitados a ingles y coreano; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- Requiere `trust_remote_code=True` para cargar el modelo, lo que implica ejecutar codigo del repositorio (`modeling_loop_qwen3.py`); el autor indica que es PyTorch puro sin acceso a red ni a ficheros.
- Licencia Apache-2.0 heredada del modelo base: permite uso comercial, pero el modelo no incluye garantias de seguridad ni de calidad para produccion.
- No se han publicado datos de cuantizacion oficial ni de despliegue en servidores de inferencia optimizados (vLLM, TGI, llama.cpp).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/namuax/Xster-Loop-4B-ko10
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
