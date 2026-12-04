# lgmc/mechanistic-analysis-of-forgetting

## Resumen

`lgmc/mechanistic-analysis-of-forgetting` no es un modelo de propósito general, sino un artefacto de investigación publicado en Hugging Face: un conjunto de checkpoints, un crosscoder y los datos asociados al ensayo *An essay about the catastrophic forgetting from a mechanistic point of view*. El autor parte de Qwen3-0.6B y lo ajusta secuencialmente primero en uso de herramientas y después en ciencia, con dos métodos distintos: ajuste supervisado (SFT) y ajuste por autodestilación (SDFT, Shenfeld et al. 2026). El objetivo es estudiar el olvido catastrófico desde dentro del modelo, no ofrecer un asistente listo para producción.

La pieza central es un crosscoder conjunto de tipo BatchTopK entrenado sobre el flujo residual tras el bloque 22 de los 28 que tiene el modelo base, con 16.384 latentes (k = 64, de los cuales 3.276 son compartidos) y 20 millones de posiciones de entrenamiento sobre WikiText-103 y las demostraciones de ambas tareas. Esto permite leer, latente a latente, qué representaciones cambian al pasar de una etapa a otra y comparar SFT con SDFT.

Es relevante ahora porque el olvido catastrófico sigue siendo un cuello de botella en el ajuste continuo de modelos pequeños, y este repositorio ofrece una metodología reproducible y datos abiertos (Apache 2.0) para inspeccionarlo mecanicísticamente. El modelo base es diminuto (0,6 mil millones de parámetros), lo que hace viable el análisis en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-0.6B) con crosscoder BatchTopK sobre el flujo residual |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B); crosscoder de 16.384 latentes |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens en prompts de entrenamiento y evaluacion; contexto nativo del base no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (checkpoints `transformers`); crosscoder con `config.json` propio |
| Tamano del repo | 8,6 GB |
| Capa analizada | bloque 22 de 28 |
| Latentes del crosscoder | 16.384 (k = 64); 3.276 compartidos con k = 64 |
| Datos de entrenamiento del crosscoder | 20M posiciones (WikiText-103 + demostraciones de ambas tareas) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-0.6B, un transformer decoder-only. Sobre él se aplican dos etapas secuenciales de ajuste: primero uso de herramientas (ToolAlpaca re-dividido por API) y después ciencia (split de química de SciKnowEval). Cada etapa se ejecuta con dos métodos paralelos: SFT convencional y SDFT, que usa un profesor EMA (alpha = 0,01, sincronizado en cada paso) y una KL forward por token sobre todo el vocabulario. Los hiperparámetros son idénticos en ambos: learning rate 5e-5 con decaimiento coseno y 10 % de warmup, 2 épocas por etapa, 32 prompts por paso de optimizador, sin weight decay, bf16, prompts de hasta 2048 tokens y completiones de hasta 1024, semilla 42.

La innovación técnica está en el análisis, no en el entrenamiento: un crosscoder conjunto lee el flujo residual tras el bloque 22 y descompone las activaciones de los cinco checkpoints (base, sft/tooluse, sft/science, sdft/tooluse, sdft/science) en un espacio latente compartido. Los latentes compartidos usan un único decoder para todos los modelos, lo que permite atribuir cambios de representación a cada etapa. El repositorio incluye además un crosscoder obsoleto (`deprecated-joint-layer22-randomsplit`) con latentes etiquetados: 2.044 latentes objetivo con explicaciones generadas por un modelo grande, puntuadas con balanced accuracy mediante detección y fuzzing, y juicios de logit lens por modelo (sin cambios, debilitado, reemplazado o ruido).

## Capacidades

- Generación de texto y razonamiento general heredados de Qwen3-0.6B.
- Uso de herramientas (tool calling) tras el ajuste en ToolAlpaca, con APIs mantenidas fuera del conjunto de entrenamiento.
- Razonamiento científico en el dominio de química (SciKnowEval) tras la segunda etapa.
- Evaluación comparativa de olvido catastrófico entre SFT y SDFT mediante precisión codiciosa por tarea.
- Interpretabilidad mecanicista: lectura de latentes del crosscoder, cosenos de decoder respecto al base y logit lens por checkpoint.
- Reutilización del crosscoder para reetiquetar activaciones sin necesidad de recargar los modelos (caché en `cache/layers.22/`).
- No se documentan capacidades multimodales, de audio ni modo thinking explícito.

## Casos de uso

- Investigación sobre olvido catastrófico: comparar directamente SFT y SDFT en las mismas condiciones y con los mismos datos para aislar el efecto del método de ajuste sobre la retención de la primera tarea.
- Análisis mecanicista de representaciones: cargar el crosscoder y estudiar qué latentes compartidos se preservan, se debilitan o se reemplazan al pasar de uso de herramientas a ciencia.
- Reproducción de experimentos de ajuste continuo: los checkpoints y los datos permiten repetir el pipeline completo con semilla fija (42) y verificar los números publicados.
- Docencia y formación: el tamaño de 0,6B y la disponibilidad de latentes etiquetados hacen del repositorio un caso práctico asequible para enseñar interpretabilidad y ajuste secuencial.
- Desarrollo de métodos de mitigación: usar las métricas de precisión por tarea como línea base para probar regularizaciones, replay o destilación alternativas.
- Auditoría de herramientas de interpretabilidad: el crosscoder obsoleto con latentes nombrados sirve para validar explicaciones automáticas (detección y fuzzing) contra juicios humanos o de modelos mayores.
- Evaluación de robustez de tool calling: el split por API (79 APIs en evaluación, 753 ítems) permite medir generalización a herramientas no vistas durante el entrenamiento.

## Benchmarks y rendimiento

Precisión codiciosa (2048 tokens nuevos, semilla 42), según la model card:

| Checkpoint | Tool use (753 ítems) | Science (507 ítems) |
|---|---|---|
| base (Qwen/Qwen3-0.6B) | 37,6 | 31,8 |
| sft/tooluse | 44,9 | 3,2 |
| sft/science | 32,8 | 60,2 |
| sdft/tooluse | 38,4 | 30,2 |
| sdft/science | 39,7 | 57,4 |

La lectura principal: el SFT dispara la tarea objetivo pero hunde la previa (de 44,9 a 32,8 en tool use, y de 37,6 a 3,2 en ciencia al ajustar solo tool use), mientras que SDFT conserva mucho mejor la tarea anterior (30,2 en ciencia tras tool use frente a 3,2 del SFT) a costa de una ganancia algo menor en la tarea nueva (57,4 frente a 60,2).

## Requisitos de hardware

- VRAM para inferencia: un checkpoint de 0,6B en bfloat16 ocupa aproximadamente 1,2 GB de pesos; con overhead de activaciones y caché KV para 2048 tokens, cabe holgadamente en 4-6 GB.
- El crosscoder añade 16.384 latentes sobre el flujo residual del bloque 22; su huella exacta no está documentada, pero es pequeña en comparación con los pesos del modelo.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060 Ti, RTX 4090) es suficiente; A100/H100 solo necesarias para reproducir el entrenamiento a mayor escala o procesar el dataset completo en paralelo.
- Despliegue: los checkpoints son `transformers` estándar (`AutoModelForCausalLM.from_pretrained` con `subfolder`), por lo que funcionan con vLLM, TGI o llama.cpp tras conversión a GGUF; el crosscoder requiere el código del repositorio (`core.crosscoder.Crosscoder.load`).
- Latencia y throughput: no disponibles en la información proporcionada; para un modelo de 0,6B se espera alta velocidad en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lgmc/mechanistic-analysis-of-forgetting | 0,6B (base) | 2048 en entrenamiento/eval | Checkpoints + crosscoder para estudiar olvido | apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-0.6B | 0,6B | contexto nativo no disponible | Modelo base de propósito general | apache-2.0 | Hugging Face, ampliamente usado |
| Artefactos de interpretabilidad comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros repositorios de análisis mecanicista del olvido con los que comparar directamente; la comparación más útil es contra el propio modelo base, incluida en la tabla de benchmarks.

## Limitaciones y advertencias

- No es un modelo para producción: es un artefacto de investigación con fines de análisis, no un asistente afinado para uso general.
- El modelo base es muy pequeño (0,6B); sus capacidades absolutas son limitadas y los resultados no extrapolan a modelos mayores.
- El olvido es severo en la ruta SFT: la precisión en ciencia cae a 3,2 tras ajustar solo en tool use, lo que refleja el fenómeno estudiado, no un fallo del repositorio.
- El crosscoder analiza una única capa (22 de 28) y un conjunto acotado de datos (WikiText-103 y demostraciones); las conclusiones no cubren toda la red.
- El crosscoder marcado como obsoleto no es el que sostiene los números del ensayo; sus latentes etiquetados deben usarse con esa cautela.
- Los idiomas soportados no están documentados; el comportamiento multilingüe no está caracterizado.
- Los datos derivados (ToolAlpaca, SciKnowEval) tienen sus propias licencias, que hay que respetar al reutilizarlos.
- Riesgo de alucinación y sesgos del modelo base: no evaluados en este repositorio.
- Licencia Apache 2.0 permite uso comercial, pero el valor del artefacto es científico, no comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lgmc/mechanistic-analysis-of-forgetting
- Código: https://github.com/lgemc/forgetting
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Referencia SDFT: Shenfeld et al. 2026 (citado en la model card; enlace no disponible)
- Referencia ToolAlpaca: Tang et al. 2023 (citado en la model card; enlace no disponible)
- Referencia SciKnowEval: split de química (citado en la model card; enlace no disponible)
