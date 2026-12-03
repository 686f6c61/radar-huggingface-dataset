# kiteteam/Inkling-2-Mini-q2a6-MLX

## Resumen

Inkling 2 Mini q2a6 (MLX) es una compilación cuantizada de precisión mixta del modelo Inkling 2 Mini de Thinking Machines, un transformer de tipo mezcla de expertos (MoE) con bucle, orientado a ejecución local en Macs con Apple Silicon y 16 GB de memoria unificada. El modelo original cuenta con 26.400 millones de parámetros totales y 3.400 millones activos; esta versión cuantizada, publicada por kiteteam, reduce el peso en disco de 19,59 GB (BF16) a 9,63 GB mediante cuantización afín de 2, 3, 4, 6 y 8 bits, manteniendo las proyecciones de atención y convolución corta a 6 bits para preservar la estabilidad del enrutamiento.

La relevancia de esta ficha radica en que demuestra que un MoE con bucle de 26B puede caber y funcionar en hardware de consumo con 16 GB de memoria unificada, con una ventana de contexto de 64K tokens y capacidad multimodal imagen-texto. El repositorio registra 10.634.292.007 parámetros reales en safetensors, lo que refleja que la cuantización se aplica sobre los pesos del modelo base conservando la topología completa de expertos.

Se distribuye bajo licencia Apache 2.0, con soporte exclusivo para inglés según la model card, y está pensado para su uso con la librería MLX de Apple. La model card indica que esta build ha quedado superada en equipos de 16 GB por una variante posterior (q2ia6), aunque se mantiene publicada para versiones antiguas de Kite y cargadores estándar de mlx-lm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle (looped mixture of experts), 24 capas, núcleo de 12 capas repetido 3 veces por token |
| Parametros totales | 26.400 millones (según model card); 10.634.292.007 en safetensors del repo |
| Parametros activos | 3.400 millones |
| Longitud de contexto | 64K tokens (evaluado con KV en 4 bits en 16 GB) |
| Tipos de cuantizacion | Afín MLX con group_size=64: 2 bits (expertos enrutados gate_up), 3 bits (expertos down_proj del núcleo y embed_tokens), 4 bits (lm_head), 6 bits (atención y convolución corta), 8 bits (torre de visión) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), cuantización afín estándar sin kernels personalizados |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con bucle: las 12 capas del núcleo (capas 6 a 17) se ejecutan tres veces por token, mientras que las 12 capas externas (0 a 5 y 18 a 23) se ejecutan una sola vez. Esta estructura reduce el coste paramétrico manteniendo profundidad efectiva. El modelo incorpora además proyecciones de convolución corta y una torre de visión para entrada imagen-texto. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original; esa información no está disponible en la documentación proporcionada.

La innovación principal de esta build es la cuantización de precisión mixta consciente del bucle. Los expertos enrutados del núcleo con down_proj se mantienen a 3 bits, mientras que el resto de expertos enrutados se comprimen a 2 bits mediante GPTQ Hessiano multidominio de 48 visitas, refinado con descenso de coordenadas ponderado por Hessiano y curación KL multidominio de 2 épocas. Las proyecciones de atención y convolución corta permanecen a 6 bits para preservar el enrutamiento y la estabilidad residual. El router y las puertas de mensaje del bucle quedan sin cuantizar en float32. El resultado es una reducción de 9,96 GB frente a BF16, con una divergencia KL de 0,1229 frente al modelo base y un 87,5% de acuerdo top-1.

## Capacidades

- Generación de texto conversacional multirretorno con plantilla de chat preservada del modelo base.
- Razonamiento multi-paso y uso de herramientas (tool calling), con un 79,4% de acierto en el conjunto tool-heavy de Kite.
- Comprensión de imágenes (pipeline image-text-to-text) mediante torre de visión cuantizada a 8 bits.
- Ejecución de agentes con pasos de navegador (browser-steps), con un 74,9% de pasos correctos en la puerta de evaluación.
- Capacidades de codificación, escritura y documentos dentro de los conjuntos de evaluación de agentes.
- Contexto largo de 64K tokens con recuperación 6/6 en la prueba de memoria y recall.
- Soporte de decodificación especulativa mediante DFlash 2 en la variante posterior (mencionada como mejora en la model card), no confirmada para esta build.
- Idiomas: únicamente inglés según la model card.

## Casos de uso

- Asistente local en Mac de 16 GB: el modelo cabe en un presupuesto de GPU de 11,63 GB y permite conversaciones multi-turno con 64K de contexto, adecuado para desarrolladores que quieren privacidad sin depender de la nube.
- Automatización de agentes con tool calling: el 79,4% de acierto en tool-heavy y 0 errores en la evaluación de 181 casos lo hacen viable para orquestar llamadas a APIs, ficheros y correo en flujos locales.
- Automatización de navegador: la puerta browser-steps con 74,9% de pasos correctos y 27/27 en fixture+sites permite tareas de crawling y navegación guiada en pipelines de test.
- Análisis de documentos con imagen: la torre de visión a 8 bits permite extraer información de capturas y documentos escaneados en flujos image-text-to-text.
- Generación de código en local: con contexto de 64K puede mantener repositorios medianos en memoria y asistir en tareas de edición y revisión dentro de un IDE.
- Prototipado de investigación en Apple Silicon: sirve para validar arquitecturas MoE con bucle y técnicas de cuantización mixta sin acceso a GPUs de datacenter.
- Evaluación de cuantización: al publicar métricas de KLD, acuerdo top-1 y velocidad frente al base BF16, es útil como referencia para estudiar el impacto de la compresión agresiva en MoE.

## Benchmarks y rendimiento

| Métrica | Base MLX (BF16) | q2a6 |
|---|---:|---:|
| Peso en disco | 19,59 GB | 9,63 GB (9,26 GB solo texto) |
| KLD en 511 filas retenidas (menor es mejor) | 0 | 0,1229 (0,0998 en las primeras 64) |
| Acuerdo top-1 con el base | 100% | 87,5% |
| Velocidad de decodificación 4K (M4 Pro 20 núcleos) | 36,9 tok/s (548 tok/s prefill) | 55,8 tok/s (1,51x; 559 tok/s prefill) |
| Memoria y recall en contexto largo (KV 4 bits, M4 Pro) | 24,05 GB pico / 22,44 GB estable a 96K (6/6, 28,9 tok/s) | 11,6 GB pico / 10,74 GB estable a 64K (6/6, 18,4 tok/s) |
| Conjunto de agentes amplio de Kite (181 casos, 295 ejecuciones) | 69,0% pass / 83,2 score | 69,0% pass / 80,2 score |
| Rebanada tool-heavy de Kite (90 casos, 132 ejecuciones) | 77,2% pass / 89,1 score | 79,4% pass / 86,5 score |
| Rebanada writing de Kite (8 casos, 32 ejecuciones) | 55,0% pass / 76,4 score | 45,6% pass / 75,6 score |
| Puerta browser-steps (crawl test_family, 407 pasos) | 75,7% correctos (5 irreversibles; 26/27 fixture+sites) | 74,9% correctos (3 irreversibles; 27/27 fixture+sites) |

No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: 11,6 GB de pico y 10,74 GB estable para 64K de contexto con KV en 4 bits en un Mac de 16 GB de memoria unificada; el peso en disco es de 9,63 GB (9,26 GB solo texto).
- GPU recomendadas: Apple Silicon con 16 GB o más de memoria unificada; el benchmark se ejecutó en un M4 Pro de 20 núcleos. No hay datos para A100, H100 ni RTX 4090 en la información disponible.
- Cabe en GPU de consumo: sí, en Macs de 16 GB; para 24 GB o más existe la variante q3a6 del mismo autor.
- Opciones de despliegue: MLX (mlx-lm) con cargadores estándar; la model card indica que esta build funciona sin kernels GGML personalizados. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: 55,8 tok/s de decodificación a 4K y 559 tok/s de prefill en M4 Pro; 18,4 tok/s a 64K con KV en 4 bits.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling 2 Mini q2a6 (esta build) | 26,4B / 3,4B | 64K | Apache 2.0 | MLX, safetensors | KLD 0,1229; 55,8 tok/s en M4 Pro |
| Inkling 2 Mini q2ia6 (MLX + GGML) | 26,4B / 3,4B | 64K | Apache 2.0 | MLX con kernels GGML IQ2_XXS/Q2_0 | KLD 0,0722; tool-heavy 89,2 / 81,9% pass; 9,18 GB |
| Inkling 2 Mini q3a6 (MLX) | 26,4B / 3,4B | no disponible | Apache 2.0 | MLX | Pensada para Macs de 24 GB o más |
| Inkling 2 Mini MLX BF16 (base) | 26,4B / 3,4B | 96K evaluado | Apache 2.0 | MLX, safetensors | 19,59 GB; 36,9 tok/s en M4 Pro |

No se dispone de datos de benchmarks estándar para comparar con modelos de otras familias; la comparativa se limita a las variantes del mismo modelo publicadas por el autor.

## Limitaciones y advertencias

- La model card indica que esta build ha quedado superada en Macs de 16 GB por kiteteam/Inkling-2-Mini-q2ia6-MLX, con mejor fidelidad (KLD 0,0722 frente a 0,1229) y mejor precisión en tool-heavy.
- Solo soporta inglés; no hay capacidades multilingües declaradas.
- La cuantización a 2 bits en los expertos enrutados introduce una divergencia medible: 87,5% de acuerdo top-1 y KLD de 0,1229 frente al BF16, lo que puede degradar tareas de escritura (45,6% pass frente a 55,0% del base).
- Riesgo de alucinación inherente a modelos de lenguaje; no se documentan mitigaciones específicas en la información disponible.
- No se detallan sesgos conocidos ni la composición del dataset de entrenamiento del modelo original.
- La licencia Apache 2.0 permite uso comercial, pero la model card no incluye garantías ni cláusulas adicionales más allá de la licencia estándar.
- El despliegue está limitado al ecosistema MLX y Apple Silicon; no se documenta soporte para CUDA, vLLM ni llama.cpp en esta variante.
- El router y las puertas del bucle permanecen en float32, lo que puede limitar optimizaciones adicionales de memoria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kiteteam/Inkling-2-Mini-q2a6-MLX
- Modelo base MLX BF16: https://huggingface.co/pipenetwork/Inkling-2-Mini-MLX-bf16
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante sucesora q2ia6: https://huggingface.co/kiteteam/Inkling-2-Mini-q2ia6-MLX
- Variante para 24 GB o más (q3a6): https://huggingface.co/kiteteam/Inkling-2-Mini-q3a6-MLX
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
