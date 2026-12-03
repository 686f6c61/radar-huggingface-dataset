# mseo3/klear8b-planswap-rl-v8-s60

## Resumen

klear8b-planswap-rl-v8-s60 es un checkpoint de ajuste fino por aprendizaje por refuerzo (RL) del modelo base Qwen3, con 8.190.735.360 parámetros en formato safetensors (bf16). Lo publica el usuario mseo3 en Hugging Face y deriva de un linaje propio de experimentos de RL denominado "plan-swap", que parte de la versión RL v7 s60 (usada también como referencia KL) y aplica un conjunto de parches v8. El entrenamiento se centra en el seguimiento de planes forzados: un juez al final del paso evalúa si el cuerpo generado cumple el plan impuesto.

El modelo resuelve un problema muy concreto: alinear la generación con un plan predefinido y verificar su finalización mediante una recompensa compuesta (seguimiento x completitud). La recompensa vale 1,0 cuando el cuerpo sigue el plan forzado y el juez marca DONE, 0,5 para estados UNDER/OVER/OFF y 0 cuando no se sigue el plan. Es relevante en el contexto de investigación sobre RL aplicado a planificación y control de la generación, no como modelo generalista de producción.

La información pública disponible es muy escasa: no hay model card extendida, ni licencia declarada, ni idiomas, ni pipeline, ni resultados de benchmarks. El repositorio ocupa 16,4 GB y el autor indica que se trata de una copia bf16 exacta de un guardado fp32 previo. Los detalles técnicos del entrenamiento provienen únicamente del README del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3; detalles de capas no disponibles) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por RL sobre un checkpoint previo del mismo linaje (klear8b-planswap-rl-v7-s60), que a su vez actúa como referencia KL. La arquitectura subyacente es la de Qwen3 (según los tags del repositorio), con 8.190.735.360 parámetros, aunque no se detallan número de capas, dimensiones ni mecanismos de atención. No hay información sobre el número de tokens de entrenamiento ni sobre la composición del dataset de RL.

El procedimiento de entrenamiento, según el README, usa "plan-swap point RL v8": 8 cuerpos por punto, 64 puntos por paso, recompensa = seguimiento x completitud (1,0 si el cuerpo sigue el plan forzado y el juez de fin de paso marca DONE; 0,5 para UNDER/OVER/OFF; 0 si no sigue el plan; cuerpos truncados a 0), coeficiente KL de 0,001 y pérdida con media por token. Respecto a v7 introduce dos cambios: la parte de completitud de la ventaja en los últimos 256 tokens entrenados se compara solo entre los seguidores del grupo, y el ancla del token de cierre (coeficiente 5) retiene únicamente la deriva media del lote, no el punto de hand-off de cada cuerpo. El paso global es 60 y los parches aplican sobre el árbol plan-swap-rl en el commit ba5b7dfd más v7 y v8.

## Capacidades

- Generación de texto condicionada a un plan forzado: el objetivo declarado del entrenamiento es que el modelo siga un plan impuesto y lo complete.
- Autoevaluación de completitud mediante un juez de fin de paso (integración con el esquema de recompensa del entrenamiento).
- Razonamiento multi-paso orientado a la ejecución de planes (puntos y cuerpos).
- Capacidades del modelo base Qwen3 (generación general, código, matemáticas) presumiblemente heredadas, aunque no verificadas ni documentadas en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Capacidades multimodales o de audio: no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación en RL para planificación: el checkpoint sirve como referencia para reproducir o comparar el esquema de recompensa plan-swap (seguimiento x completitud) en experimentos propios.
- Evaluación de seguimiento de instrucciones estructuradas: permite medir hasta qué punto un modelo de 8B mantiene un plan forzado en generaciones multi-paso.
- Estudio de anclas de cierre y deriva de lote: el cambio en el ancla del token de cierre (coeficiente 5) lo hace útil para analizar estabilidad de hand-off entre cuerpos.
- Baseline para comparativas de RL con KL bajo (0,001): útil para medir el efecto de un KL pequeño sobre la adherencia al plan.
- Reproducción de linajes de checkpoints: al ser una copia bf16 exacta del fp32, sirve para verificar conversiones de precisión sin pérdida.
- Docencia y experimentación académica: modelo pequeño (8B) y pesos abiertos en safetensors para prácticas de RLHF/RL en laboratorio, siempre que se aclare la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda 24 GB o más.
- Cuantización: no se documentan versiones GGUF/AWQ/GPTQ; habría que generarlas a partir de los safetensors.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16 ajustado.
- GPU de consumo: cabe en RTX 4090 en bf16 con contexto moderado; en GPUs de 16 GB requeriría cuantización a 8 o 4 bits (no publicada).
- Despliegue: vLLM, TGI, llama.cpp u Ollama previa conversión a GGUF; transformers con safetensors de forma nativa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| klear8b-planswap-rl-v8-s60 | 8,19B | no disponible | no disponible | Hugging Face (mseo3) |
| Qwen3-8B (base) | ~8B | no disponible en esta ficha | según Qwen | Hugging Face |
| klear8b-planswap-rl-v7-s60 | ~8,19B | no disponible | no disponible | Hugging Face (mseo3) |

No se dispone de datos de rendimiento comparables para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial; conviene contactar con el autor antes de cualquier despliegue en producción.
- Sin model card detallada: no hay información sobre sesgos, idiomas, contexto ni datos de entrenamiento.
- Riesgo de alucinación: inherente a los modelos generativos; no evaluado en este checkpoint.
- Especialización estrecha: el RL se centra en seguir planes forzados; su comportamiento fuera de ese régimen no está documentado.
- Linaje experimental: el nombre y la estructura (v8, s60, parches) sugieren un checkpoint de investigación, no un modelo estabilizado.
- Sin benchmarks ni evaluaciones de seguridad publicadas.
- El repositorio incluye un MANIFEST.md5 subido al final; verificar la integridad de los pesos antes de usarlos.
- Conversión bf16: aunque el autor indica un cast exacto desde fp32, no hay validación independiente de la equivalencia numérica.

## Enlaces

- Hugging Face: https://huggingface.co/mseo3/klear8b-planswap-rl-v8-s60
- Checkpoint previo (referencia KL): https://huggingface.co/mseo3/klear8b-planswap-rl-v7-s60
- Árbol plan-swap-rl (commit ba5b7dfd): no disponible como enlace directo en la información proporcionada.
