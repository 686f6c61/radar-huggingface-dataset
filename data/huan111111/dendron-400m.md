# Huan111111/Dendron-400M

## Resumen

Dendron-400M es un modelo de lenguaje hibrido de 422,9 millones de parametros desarrollado por Huan, investigador independiente, y publicado en Hugging Face bajo licencia Apache 2.0. Combina 18 capas liquidas diagonales de tiempo continuo con 6 capas de atencion RoPE con QK-RMSNorm, e incorpora FFNs dendriticas activas con normalizacion de escala (Mode-A). El objetivo declarado es demostrar que una arquitectura alternativa a los transformers puros puede entrenarse desde cero con un presupuesto de computo modesto y mantener un estado recurrente constante de 0,357 MiB.

El modelo se entreno integramente desde cero (0 pesos externos) sobre 5.000 millones de tokens en chino e ingles a partes iguales (50/50), seguido de 1.600 pasos de SFT conversacional. Su relevancia radica en la combinacion de redes neuronales liquidas, dendritas activas y codificacion predictiva en un unico stack, con soporte de kernels Triton y una reduccion declarada del 74,94 % de la cache KV en T=4096. La longitud de contexto soportada no se detalla en la informacion disponible.

Al tratarse de un lanzamiento del 31 de diciembre de 2026 con 0 descargas y 0 likes en el momento de la consulta, debe considerarse un modelo experimental orientado a investigacion mas que a despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 18 capas liquidas diagonales de tiempo continuo + 6 capas de atencion RoPE con QK-RMSNorm + FFN dendriticas activas (Mode-A) |
| Parametros totales | 422.921.984 (metadatos del Hub); la model card indica 389,34M para la variante descrita |
| Parametros activos | No disponible (no se declara que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,8 GB) |

## Arquitectura y entrenamiento

La arquitectura es un hibrido de dos familias: por un lado, 18 capas de red neuronal liquida con matriz diagonal en tiempo continuo, que mantienen un estado recurrente de tamano fijo (0,357 MiB independientemente de la longitud de secuencia); por otro, 6 capas de atencion clasica con RoPE y QK-RMSNorm. Las capas de feed-forward emplean "dendritas activas" con normalizacion de escala en modo A, una variante inspirada en la integracion dendritica de las neuronas biologicas. La model card cita tambien codificacion predictiva entre los tags y kernels Triton para acelerar la inferencia.

El entrenamiento se realizo desde cero con 5.000 millones de tokens (50 % ingles, 50 % chino) y 1.600 pasos de SFT conversacional. No se especifica en la informacion disponible la composicion exacta del dataset, si hubo RLHF o DPO, ni la duracion o el hardware de entrenamiento. El autor declara una reduccion del 74,94 % de la cache KV a T=4096 respecto a una linea base de atencion completa, gracias a la combinacion de capas recurrentes y atencion selectiva.

## Capacidades

- Generacion de texto autoregresiva en ingles y chino.
- Modo conversacional, entrenado con 1.600 pasos de SFT sobre el formato `User: ...\nAssistant:`.
- Razonamiento de contexto limitado por el estado recurrente constante de las capas liquidas.
- Soporte de codigo y matematicas: no se documenta explicitamente en la model card.
- Tool calling / function calling: no disponible.
- Capacidades de agente o razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles y chino.
- Capacidades especiales: kernels Triton para inferencia, estado recurrente de tamano constante (0,357 MiB) y codificacion predictiva.

## Casos de uso

- Investigacion en arquitecturas alternativas: el modelo sirve como referencia reproducible para estudiar el efecto de sustituir capas de atencion por redes liquidas diagonales en un presupuesto de entrenamiento pequeno (5B tokens).
- Generacion de texto bilingue ingles-chino en tareas de baja latencia: el estado recurrente constante permite procesar secuencias largas sin crecimiento de memoria asociado a una cache KV completa.
- Clasificacion y etiquetado de documentos: su tamano de 400M y la licencia Apache 2.0 permiten ajustarlo con LoRA en GPUs de consumo para tareas especificas de NLP.
- Experimentos de destilacion y comparacion de mecanismos de atencion: las 6 capas de atencion RoPE con QK-RMSNorm frente a las 18 capas liquidas permiten aislar el impacto de cada componente.
- Despliegue en entornos con VRAM muy limitada: 422,9M parametros caben en una RTX 3060 de 12 GB o incluso en GPUs de 8 GB en cuantizacion de 4 bits, siempre que el codigo personalizado (`trust_remote_code=True`) se valide antes de uso en produccion.
- Prototipado de asistentes conversacionales en chino e ingles con presupuesto minimo: el modelo se distribuye en un repo de 0,8 GB y puede servirse con `transformers` de forma directa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,85 GB en bf16 (422,9M parametros x 2 bytes) mas cache de activaciones; en cuantizacion de 8 bits, alrededor de 0,45 GB; en 4 bits, unos 0,25 GB (estimacion propia, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM; una RTX 3060 12 GB, RTX 4070 o RTX 4090 son suficientes para inferencia en bf16. La model card incluye kernels Triton, lo que sugiere compatibilidad prioritaria con GPUs NVIDIA.
- Cabe en GPU de consumo: si, en modelos como GTX 1660 (6 GB), RTX 3060, RTX 4060, RTX 4070 y RTX 4090, siempre en bf16 o cuantizacion.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (unico metodo documentado por el autor). vLLM, llama.cpp, Ollama y TGI no estan confirmados y probablemente requieran adaptar el codigo personalizado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Arquitectura | Disponibilidad |
|---|---|---|---|---|---|
| Dendron-400M | 422,9M | No disponible | Apache 2.0 | Hibrida liquida + atencion RoPE | Hugging Face, custom code |
| Qwen2.5-0.5B | 494M | 32.768 tokens | Apache 2.0 | Transformer denso con GQA | Hugging Face, ampliamente soportado |
| SmolLM2-360M | 362M | 8.192 tokens | Apache 2.0 | Transformer denso | Hugging Face, soporte en llama.cpp y vLLM |
| Mamba-130M | 130M | No restringido (SSM) | Apache 2.0 | State Space Model puro | Hugging Face, soporte limitado |

Los datos de Qwen2.5-0.5B, SmolLM2-360M y Mamba-130M provienen de conocimiento general de estos modelos y no de la informacion proporcionada en esta consulta. Dendron-400M destaca por su arquitectura hibrida y su estado recurrente constante, pero carece de benchmarks publicados que permitan comparar su calidad frente a estos modelos.

## Limitaciones y advertencias

- Modelo experimental con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni evaluacion independiente.
- Sesgos conocidos: no documentados, pero el entrenamiento 50/50 en chino e ingles puede introducir sesgos culturales especificos de ambos idiomas.
- Riesgo de alucinacion: alto por el tamano reducido (400M) y el presupuesto de entrenamiento de 5B tokens, muy por debajo de los modelos de referencia de su clase.
- Limitaciones de idioma: solo se declaran ingles y chino; el castellano no esta soportado oficialmente.
- Limitaciones de contexto: la longitud de contexto no se especifica; las capas liquidas mantienen estado constante pero los experimentos a T=4096 sugieren un techo no validado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el codigo personalizado (`custom_code`, `trust_remote_code=True`) debe auditarse antes de ejecutarlo en entornos de produccion.
- Es necesario instalar dependencias adicionales (Triton) y verificar la compatibilidad del codigo con versiones recientes de `transformers`, ya que la model card no detalla versiones minimas.
- La model card cifra los parametros en 389,34M mientras que los metadatos del Hub indican 422.921.984; esta discrepancia no esta explicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Huan111111/Dendron-400M
- Repositorio GitHub: https://github.com/hkhvk70-dot/dendron
- Paper (Zenodo DOI): https://doi.org/10.5281/zenodo.25827620
- Suite completa del modelo: https://huggingface.co/Huan111111/Dendron
