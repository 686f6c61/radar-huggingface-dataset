# ai-v5/Qwen4-35B-A3B-Ascend-2bit-VQ4-PTQ

## Resumen

Qwen4-35B-A3B-Ascend-2bit-VQ4-PTQ es un checkpoint de Qwen4-35B-A3B (modelo Mixture of Experts de 35.000 millones de parametros totales y 3.000 millones activos por token) sometido a cuantizacion post-entrenamiento (PTQ) en formato VQ4 de 2 bits, antes de cualquier ajuste fino supervisado. Lo publica el usuario ai-v5 en Hugging Face y toma como base el checkpoint oficial Qwen4-35B-A3B-FP8. Su proposito es servir de linea base en el mismo formato que el modelo companion VQ4-SFT, y demostrar una ruta de inferencia de bajo ancho de bits sobre hardware Ascend.

La innovacion tecnica principal esta en los expertos enrutados: usan codebooks VQ4 compartidos, agrupacion de 32 pesos y codificacion de deltas de escala en 3 bits, lo que da una media de 2,356 bits por peso incluyendo metadatos de cuantizacion. En la ruta de inferencia evaluada, la rama W2 de los expertos enrutados opera con pesos VQ4 empaquetados y activaciones MXFP8, mientras que el resto de ramas de expertos calculan en BF16.

Es relevante ahora porque la cuantizacion agresiva a 2 bits en modelos MoE permite reducir de forma sustancial la huella de memoria de los pesos enrutados, un cuello de botella habitual en despliegues de modelos de 35B. No obstante, el propio autor documenta una caida de 11,33 puntos porcentuales en MMLU-Pro de respuesta larga frente al checkpoint FP8 oficial, lo que conviene tener en cuenta antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (Qwen4-35B-A3B) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VQ4 2 bits (codebooks compartidos, grupos de 32 pesos, deltas de escala en 3 bits); W2A8 con activaciones MXFP8 en la rama W2 de expertos enrutados; BF16 en el resto de ramas de expertos |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un Mixture of Experts derivado de Qwen4-35B-A3B, con 35B parametros totales y 3B activos por token. La cuantizacion se aplica exclusivamente a los expertos enrutados mediante un esquema VQ4 (vector quantization de 4 bits de codigo) con codebooks compartidos y agrupacion de 32 pesos; los deltas de escala se codifican en 3 bits. El payload mixto de los expertos enrutados promedia 2,356 bits por peso, metadatos incluidos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. Tampoco se detalla la arquitectura interna mas alla de la naturaleza MoE. La innovacion destacable es la ruta de inferencia W2A8: la rama W2 de los expertos enrutados lee pesos VQ4 empaquetados y opera con activaciones MXFP8, mientras que las demas ramas de expertos ejecutan la multiplicacion matricial en BF16. Este checkpoint es la linea base pre-SFT del modelo VQ4-SFT companion.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento y resolucion de tareas de logica formal (evaluado en SemEval-2026 Task 11, subtarea de validez silogistica).
- Conocimiento general y respuesta a preguntas de opcion multiple (MMLU-Pro).
- Modo de pensamiento (thinking) configurable: el autor evalua con pensamiento alto por defecto en respuestas largas y con pensamiento desactivado en respuestas cortas.
- Generacion de codigo y matematicas: no documentado de forma especifica en la informacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas a en y zh segun los metadatos.
- Vision y audio: no disponible (el checkpoint es text-only).

## Casos de uso

- Investigacion en cuantizacion de modelos MoE: el checkpoint sirve como linea base PTQ para comparar tecnicas de cuantizacion VQ4 frente a FP8 y BF16 en el mismo formato que el modelo VQ4-SFT.
- Despliegue con restricciones de memoria en aceleradores Ascend: la ruta W2A8 con pesos VQ4 empaquetados reduce la huella de los expertos enrutados, lo que permite servir el modelo en entornos con VRAM o HBM limitada.
- Evaluacion de razonamiento logico formal: el modelo obtiene 78,53% (150/191) en SemEval-2026 Task 11 subtarea 1, por lo que puede usarse como componente de validacion silogistica en pipelines de razonamiento neuro-simbolico.
- Clasificacion y respuesta a preguntas de opcion multiple: con 52,78% en MMLU-Pro (6.351/12.032), es adecuado para tareas de seleccion entre opciones con puntuacion por next-token, no para generacion abierta de alta precision.
- Generacion de texto bilingue en y zh: el modelo soporta ambos idiomas, lo que permite tareas de traduccion, resumen o generacion en esos dos idiomas.
- Base para ajuste fino: al ser un checkpoint pre-SFT en formato VQ4, puede servir como punto de partida para experimentos de SFT sobre modelos cuantizados a 2 bits.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---:|
| SemEval-2026 Task 11, Subtask 1 | 78,53% (150/191) |
| MMLU-Pro (test completo) | 52,78% (6.351/12.032) |

Replay de 150 preguntas de MMLU-Pro (mismo conjunto, prompts, decodificacion greedy y semilla 20261206):

| Checkpoint | Respuestas largas con pensamiento por defecto | Respuestas cortas sin pensamiento | Respuestas largas truncadas | Respuestas largas no parseables | Peticiones largas fallidas |
|---|---:|---:|---:|---:|---:|
| 2bit-VQ4-W2A8 | 74,00% (111/150) | 51,33% (77/150) | 17 | 17 | 0 |
| Qwen4 FP8 oficial | 85,33% (128/150) | 49,33% (74/150) | 2 | 2 | 0 |

La diferencia en respuestas largas es de -11,33 puntos porcentuales frente al FP8 oficial, con intervalo de confianza bootstrap pareado del 95% de [-17,33, -5,33]. En respuestas cortas sin pensamiento, el modelo cuantizado obtiene 51,33% frente a 49,33% del FP8 oficial.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repo ocupa 56,1 GB, aunque el payload de expertos enrutados promedia 2,356 bits por peso; el resto de pesos y el modelo base FP8 condicionan el consumo real.
- GPU recomendadas: no disponible. El checkpoint esta orientado a hardware Ascend segun su nombre y etiquetas.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: no disponible (no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro (150 preguntas, largas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Ascend-2bit-VQ4-PTQ | 35B totales / 3B activos | no disponible | 74,00% | Apache 2.0 | Hugging Face (ai-v5) |
| Qwen4-35B-A3B-FP8 oficial | 35B totales / 3B activos | no disponible | 85,33% | no disponible | Hugging Face (Qwen) |
| Qwen4-35B-A3B (upstream) | 35B totales / 3B activos | no disponible | no disponible | no disponible | Hugging Face (Qwen) |

## Limitaciones y advertencias

- Caida de rendimiento documentada: -11,33 puntos porcentuales en MMLU-Pro de respuesta larga frente al FP8 oficial, con 17 respuestas truncadas y 17 no parseables de 150.
- El checkpoint es pre-SFT: no ha pasado por ajuste fino supervisado, por lo que su calidad de instrucciones puede ser inferior a la de versiones ajustadas.
- Riesgo de alucinacion: el autor advierte de que las salidas pueden ser inexactas, incompletas o sesgadas.
- Idiomas limitados a ingles y chino; no se documenta soporte para castellano.
- Contexto maximo no disponible, lo que impide planificar tareas de ventana larga.
- Licencia Apache 2.0: permite uso comercial, pero el autor recomienda validar independientemente el modelo y sus salidas antes de confiar en ellas.
- Los resultados publicados aplican solo a los ajustes de evaluacion descritos; no se garantiza su traslado a otros prompts o configuraciones.
- Publicado como artefacto de investigacion; no hay garantia de soporte ni mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/ai-v5/Qwen4-35B-A3B-Ascend-2bit-VQ4-PTQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Upstream Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- SemEval-2026 Task 11: https://github.com/neuro-symbolic-ai/semeval_2026_task_11
- MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
- Dataset fijado de MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro/tree/b189ec765aa7ed75c8acfea42df31fdae71f97be
