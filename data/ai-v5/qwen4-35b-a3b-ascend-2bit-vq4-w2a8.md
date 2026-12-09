# ai-v5/Qwen4-35B-A3B-Ascend-2bit-VQ4-W2A8

## Resumen

Qwen4-35B-A3B-Ascend-2bit-VQ4-W2A8 es un checkpoint de cuantizacion post-entrenamiento (PTQ) del modelo Qwen4-35B-A3B-FP8, publicado por el usuario ai-v5. Se trata de una variante de investigacion que aplica cuantizacion vectorial (VQ4) sobre los expertos enrutados de una arquitectura Mixture-of-Experts, reduciendo el peso medio de esos expertos a 2,356 bits por peso, incluidos los metadatos de cuantizacion. El checkpoint es la base en el mismo formato que un modelo VQ4-SFT complementario, y se distribuye como artefacto de investigacion antes de la fase de ajuste supervisado.

El modelo hereda del upstream Qwen4-35B-A3B la arquitectura MoE con 35B parametros totales y 3B activos por token (segun la nomenclatura del ID), aunque la model card no detalla la configuracion exacta de capas ni el numero de expertos. La innovacion principal es el esquema de cuantizacion: codebooks VQ4 compartidos, agrupacion de 32 pesos y codificacion de deltas de escala a 3 bits. En la ruta de inferencia evaluada, la rama W2 de los expertos enrutados usa W2A8 con activaciones MXFP8, mientras el resto de ramas de esos expertos mantiene BF16 en la multiplicacion matricial.

Su relevancia actual es doble: por un lado, demuestra que es viable comprimir expertos enrutados a ~2,36 bits por peso manteniendo un rendimiento razonable en tareas de razonamiento; por otro, esta orientado al ecosistema Ascend, lo que lo convierte en una pieza relevante para quienes despliegan modelos abiertos en hardware no-NVIDIA. La licencia Apache 2.0 facilita su reutilizacion, aunque el uso practico queda limitado por el soporte de kernels especificos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, derivada de Qwen4-35B-A3B |
| Parametros totales | 35B (segun nomenclatura del ID; no detallado en la model card) |
| Parametros activos | 3B (segun nomenclatura del ID; no detallado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | PTQ con codebooks VQ4 compartidos, grupos de 32 pesos, deltas de escala a 3 bits; peso medio 2,356 bits/peso en expertos enrutados; rama W2A8 con activaciones MXFP8; resto de ramas en BF16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen4-35B-A3B-FP8 |
| Tamano del repositorio | 56,1 GB |
| Pipeline | text-generation |
| Region | us |

## Arquitectura y entrenamiento

El modelo parte del checkpoint Qwen4-35B-A3B-FP8 y aplica cuantizacion post-entrenamiento sobre los expertos enrutados de la arquitectura MoE. La tecnica combina cuantizacion vectorial (VQ4) con codebooks compartidos entre expertos, agrupacion de 32 pesos por bloque y codificacion de los deltas de escala a 3 bits. El resultado es un payload de precision mixta que promedia 2,356 bits por peso en los expertos enrutados, metadatos incluidos. En la ruta de inferencia evaluada, la rama W2 de esos expertos opera con W2A8 y activaciones MXFP8, mientras el resto de ramas de los expertos enrutados mantiene multiplicaciones matriciales en BF16.

No se especifican en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; el checkpoint es explicitamente previo al ajuste supervisado (PTQ baseline). La innovacion tecnica destacable es el esquema de compresion vectorial aplicado a expertos enrutados, que reduce drasticamente el coste de almacenamiento frente a cuantizaciones escalares convencionales, a costa de requerir kernels y rutas de inferencia especificos (orientados a Ascend) para materializar la decodificacion de codebooks.

## Capacidades

- Generacion de texto en ingles y chino, con foco en tareas de razonamiento y respuesta a preguntas.
- Razonamiento logico y silogistico: evaluado especificamente en SemEval-2026 Task 11, Subtask 1 (validez silogistica en ingles).
- Conocimiento general y razonamiento multidisciplinar: evaluado en MMLU-Pro.
- Capacidad multilingue limitada a en y zh segun los metadatos de la model card.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documenta modo thinking, vision ni audio; el checkpoint es text-only.
- Capacidades de codigo y matematicas: no documentadas especificamente en la model card.

## Casos de uso

- Investigacion en cuantizacion de modelos MoE: sirve como referencia reproducible para estudiar el impacto de VQ4 con codebooks compartidos y codificacion de deltas de escala a 3 bits sobre el rendimiento en razonamiento, comparando contra el upstream FP8.
- Base para ajuste supervisado: al ser el checkpoint PTQ del que deriva el modelo VQ4-SFT complementario, es el punto de partida natural para experimentos de SFT sobre pesos ya comprimidos, evitando re-cuantizar desde el modelo completo.
- Despliegue en hardware Ascend: pensado para entornos con aceleradores Ascend donde el ahorro de memoria y ancho de banda de los expertos enrutados es critico para servir modelos MoE de 35B.
- Evaluacion de robustez en razonamiento silogistico: util para medir como afecta una compresion agresiva a tareas de logica formal, usando el conjunto de 191 items de SemEval-2026 Task 11.
- Benchmarking de pipelines de cuantizacion: permite comparar rutas W2A8 con MXFP8 frente a rutas BF16 en las ramas de expertos, aislando el efecto de cada decision de precision.
- Prototipado de asistentes en ingles y chino: para aplicaciones de generacion de texto donde el contexto no sea extremadamente largo y se priorice el ahorro de memoria sobre la maxima calidad.

## Benchmarks y rendimiento

| Benchmark | Resultado (checkpoint PTQ) | Detalle de evaluacion |
|---|---:|---|
| SemEval-2026 Task 11, Subtask 1 | 78,53% (150/191) | Generacion greedy sobre 191 items en ingles de validez silogistica; respuestas no parseables cuentan como incorrectas |
| MMLU-Pro | 52,78% (6.351/12.032) | Puntuacion del siguiente token mas alto entre las opciones disponibles, sobre 12.032 items |

No se han publicado en la informacion disponible resultados comparativos frente al modelo base FP8 ni frente a otros modelos, ni datos de HumanEval, GSM8K u otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 56,1 GB en safetensors, lo que da una cota inferior del orden de 56 GB solo para pesos; a ello hay que sumar activaciones MXFP8, cache KV y overhead del runtime. No se detalla en la model card el consumo exacto.
- GPU recomendadas: el modelo esta orientado explicitamente al ecosistema Ascend (tag `ascend`), por lo que el hardware de referencia son aceleradores Ascend. No se documenta compatibilidad ni rendimiento en A100, H100 o RTX 4090.
- GPU de consumo: no cabe en GPUs de consumo convencionales (24 GB o menos) por el tamano del repositorio; se requiere hardware con al menos ~56 GB de memoria para los pesos.
- Opciones de despliegue: no se especifican en la model card frameworks soportados (vLLM, llama.cpp, Ollama, TGI). El esquema VQ4 con codebooks y la ruta W2A8/MXFP8 requieren kernels especificos, por lo que el soporte generico no esta garantizado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Ascend-2bit-VQ4-W2A8 (este) | 35B totales / 3B activos (segun ID) | no disponible | Apache 2.0 | safetensors, VQ4 + W2A8/MXFP8 | PTQ, orientado a Ascend, text-only, en/zh |
| Qwen/Qwen4-35B-A3B-FP8 (upstream) | 35B totales / 3B activos (segun ID) | no disponible | no disponible en la informacion | safetensors, FP8 | Modelo base sin cuantizacion vectorial; referencia de calidad |
| Qwen4-35B-A3B-Ascend-2bit-VQ4-SFT (companion) | 35B totales / 3B activos (segun ID) | no disponible | no disponible en la informacion | safetensors, VQ4 | Version con ajuste supervisado sobre el mismo formato |

No se dispone de datos de rendimiento del upstream FP8 ni del companion SFT en la informacion proporcionada, por lo que la comparacion cuantitativa de calidad no puede establecerse.

## Limitaciones y advertencias

- El checkpoint es previo al ajuste supervisado; su calidad conversacional y de instrucciones puede ser inferior a la de un modelo SFT.
- La cuantizacion agresiva a ~2,356 bits por peso en expertos enrutados puede degradar tareas de razonamiento fino; el MMLU-Pro de 52,78% debe interpretarse en ese contexto.
- Idiomas soportados limitados a ingles y chino; no hay evidencia de rendimiento en castellano.
- No se documenta longitud de contexto, por lo que no debe asumirse una ventana larga.
- Riesgo de alucinacion y de respuestas incorrectas o incompletas, tal como advierte el propio autor en la model card.
- El despliegue requiere kernels y rutas de inferencia especificos (Ascend, VQ4, W2A8/MXFP8); el soporte en frameworks genericos no esta garantizado.
- Aunque la licencia es Apache 2.0, el uso y redistribucion se rigen por las licencias aplicables del modelo base; conviene verificar las condiciones del upstream Qwen4-35B-A3B-FP8.
- Modelo publicado como artefacto de investigacion; el autor recomienda validar de forma independiente antes de confiar en sus salidas.
- Sin descargas registradas en el momento de la consulta y con un solo like, lo que sugiere escasa validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ai-v5/Qwen4-35B-A3B-Ascend-2bit-VQ4-W2A8
- Modelo base upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B
- SemEval-2026 Task 11 (repositorio): https://github.com/neuro-symbolic-ai/semeval_2026_task_11
- Dataset MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
