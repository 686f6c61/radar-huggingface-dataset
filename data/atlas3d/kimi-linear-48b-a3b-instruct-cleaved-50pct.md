# Atlas3D/Kimi-Linear-48B-A3B-Instruct-Cleaved-50pct

## Resumen

Kimi-Linear-48B-A3B-Instruct-Cleaved-50pct es una versión podada del modelo Kimi-Linear-48B-A3B-Instruct de Moonshot AI, publicada por el usuario Atlas3D en Hugging Face. La poda elimina el 50 % de los expertos enrutados de las 26 capas MoE, reduciendo el número de expertos de 256 a 128 por capa según un ranking de energía orientado a Code+Math. El resultado es un checkpoint de 25.559.799.424 parámetros reales (frente a los 48B nominales del modelo base) que ocupa 47,61 GiB en BF16, aproximadamente la mitad del tamaño original de 91,50 GiB.

El modelo mantiene la arquitectura Kimi Linear con atención lineal KDA (Kimi Delta Attention) y mezcla de expertos, y conserva el tokenizador, el código de modelado y la plantilla de chat del modelo base sin modificaciones. Está pensado para generación de texto conversacional y tareas de código y matemáticas en inglés y chino, con una longitud máxima de contexto declarada de 1.048.576 tokens.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de poda estructurada de MoE aplicada a un modelo de gran tamaño; por otro, el propio autor es explícito sobre las lagunas de validación, ya que la equivalencia física frente al enmascaramiento solo se registra para la capa MoE 13 sobre 16 tokens de sonda, y no hay benchmarks externos de código, matemáticas ni contexto largo publicados en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kimi Linear: transformer con atención lineal KDA (Kimi Delta Attention) y capas MoE (26 capas MoE, 27 capas totales) |
| Parametros totales | 25.559.799.424 (según safetensors); el modelo base nominal es 48B-A3B |
| Parametros activos | 3B (A3B, heredado del modelo base; no reverificado tras la poda en la información disponible) |
| Longitud de contexto | 1.048.576 tokens (model_max_length) |
| Tipos de cuantizacion | no disponible (solo se publican pesos BF16) |
| Idiomas soportados | en, zh |
| Licencia | MIT (declarada en metadatos de la model card; no hay fichero LICENSE independiente en el repo) |
| Formato de pesos | safetensors (20 shards, 51.121.135.024 bytes, índice de 10.509 tensores) |

## Arquitectura y entrenamiento

El modelo base Kimi-Linear-48B-A3B-Instruct emplea una arquitectura híbrida que combina atención lineal KDA con capas de mezcla de expertos. La versión podada conserva esa estructura pero reduce los expertos enrutados de 256 a 128 por capa en las 26 capas MoE, seleccionados mediante un ranking de energía orientado a Code+Math. El `config.json` difiere del upstream (revisión `e1df551a447157d4658b573f9a695d57658590e9`) únicamente en el campo `num_experts`, según la propia model card. Los ficheros de código, tokenizador y plantilla de chat son byte-idénticos al modelo original.

No se documenta en la información disponible el proceso de entrenamiento original (número de tokens, composición del dataset, RLHF/DPO) más allá de lo que corresponde al modelo base de Moonshot AI. La poda no incluye reentrenamiento ni destilación: es un corte físico de pesos guiado por un manifiesto (`cleave_manifest.json`) que registra 128 índices de experto únicos y ascendentes en el rango 0..255 para cada capa. La validación de equivalencia física frente a `mask_router` solo se registra para la capa MoE 13 sobre 16 tokens de sonda, con 16/16 coincidencias exactas de conjunto top-k y diferencia residual máxima absoluta en fp32 de 0.0.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Instruct.
- Razonamiento y generación de código, con especialización declarada hacia Code+Math tras la poda.
- Matemáticas: el ranking de expertos se orientó explícitamente a energía Code+Math.
- Capacidades multilingües limitadas a inglés (en) y chino (zh).
- Soporte de contexto largo declarado hasta 1.048.576 tokens (sin evaluaciones publicadas).
- Compatibilidad con `transformers` mediante código remoto (`trust_remote_code=True`) y dependencia de `fla-core`.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Generación de código en pipelines internos: el checkpoint conserva la especialización Code+Math del ranking de poda y puede integrarse con `transformers` para autocompletado o generación de funciones en inglés y chino, con la ventaja de ocupar la mitad de VRAM que el modelo base.
- Asistentes conversacionales de dominio técnico: al mantener la plantilla de chat y el tokenizador originales, se puede desplegar como chatbot multi-turno para consultas de programación o matemáticas, aceptando la degradación documentada en prosa general.
- Prototipado en una sola GPU de 64 GB: el checkpoint BF16 de 47,61 GiB está pensado para cargar en una GPU única de 64 GB, lo que permite experimentar con un MoE de gran contexto sin infraestructura multi-GPU.
- Investigación sobre poda de MoE: sirve como caso de estudio reproducible de poda estructurada al 50 % con manifiesto de índices y sumas SHA-256, útil para comparar técnicas de selección de expertos.
- Evaluación de contexto largo en inglés y chino: con 1.048.576 tokens de ventana declarada, se puede usar para probar recuperación de información en documentos extensos, siempre que se validen antes las capacidades reales.
- Despliegue con cuantización posterior: al publicarse solo en BF16, encaja en flujos donde el equipo aplica sus propias cuantizaciones (GPTQ, AWQ, GGUF) para reducir aún más los requisitos de memoria antes de servir el modelo.

## Benchmarks y rendimiento

Los datos publicados en la model card son métricas proxy medidas con `mask_router` sobre el checkpoint base, no sobre los pesos físicos podados de forma exhaustiva:

| Metrica | Resultado | Nota |
|---|---|---|
| KLD Code+Math | 0.07915 | Medido con mask_router sobre el base |
| KLD Prose | 1.61568 | Degradación sustancial en prosa |
| Precisión next-token | 0.5645 (vs 0.5706 del base) | Sobre sondas |
| MICRO_EVAL_24 Code+Math | 12/12 | Sobre sondas |
| MICRO_EVAL_24 Prose | 7/12 | Degradación en prosa |
| Reducción de almacenamiento | -47.97 % | 47.61 GiB vs 91.50 GiB |

No se han publicado resultados de benchmarks externos (HumanEval, MBPP, SWE-bench, MATH, evaluaciones de contexto largo, multilingües o de seguridad) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: 47,61 GiB solo de pesos, más activaciones, estado recurrente KDA y caché KV MLA; el autor no publica el pico medido bajo carga.
- GPU recomendadas: una GPU única de 64 GB es el objetivo declarado de carga (sin verificar); GPUs de 80 GB (A100, H100) dan margen adicional para contexto largo.
- No se garantiza que quepa en GPUs de consumo (RTX 4090 de 24 GB) en BF16; requeriría cuantización posterior no publicada.
- Opciones de despliegue: `transformers >= 4.56.0` con `trust_remote_code=True` y `fla-core`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el autor declara explícitamente que no están medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Kimi-Linear-48B-A3B-Instruct-Cleaved-50pct | 25,56B (3B activos) | 1.048.576 | MIT | Poda al 50 % de expertos, sin benchmarks externos |
| moonshotai/Kimi-Linear-48B-A3B-Instruct | 48B (3B activos) | 1.048.576 | MIT | Modelo base sin podar, 91,50 GiB en BF16 |
| Alternativas de tamaño similar | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

## Limitaciones y advertencias

- La equivalencia entre pesos físicos podados y `mask_router` solo está registrada para la capa MoE 13 sobre 16 tokens; las capas 1..12 y 14..26, las pasadas completas de 27 capas y la generación multi-token no están verificadas.
- Degradación sustancial en prosa general: KLD de 1.61568 y 7/12 en MICRO_EVAL_24 Prose, según las sondas del autor.
- No hay benchmarks externos de código, matemáticas, contexto largo, conversación multi-turno, chino ni seguridad; las capacidades en esos ejes están sin medir.
- El autor declara `certifies_zero_unknowns: false`: no se certifica la ausencia de regresiones no medidas ni fallos de seguridad.
- Los datos de KLD, precisión next-token y MICRO_EVAL_24 dependen de suites externas y ficheros de ranking no incluidos en el repositorio, por lo que no son reproducibles solo con el checkpoint.
- Requiere código remoto (`trust_remote_code=True`) y la dependencia `fla-core`; `modeling_kimi.py` lanza `ImportError` si `fla` no está disponible.
- No hay fichero LICENSE independiente; la licencia MIT se declara solo en metadatos y texto de atribución.
- El pico de VRAM, la latencia y la compatibilidad futura con frameworks no están medidos; la carga en GPU de 64 GB está sin verificar.
- Riesgo de alucinación y sesgos del modelo base no evaluado tras la poda.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Atlas3D/Kimi-Linear-48B-A3B-Instruct-Cleaved-50pct
- Modelo base: https://huggingface.co/moonshotai/Kimi-Linear-48B-A3B-Instruct
- Paper referenciado en los tags (arXiv:2510.26692): https://arxiv.org/abs/2510.26692
