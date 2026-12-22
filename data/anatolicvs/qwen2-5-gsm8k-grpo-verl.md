# anatolicvs/qwen2.5-gsm8k-grpo-verl

## Resumen

`anatolicvs/qwen2.5-gsm8k-grpo-verl` es un ajuste fino de Qwen2.5-1.5B-Instruct realizado mediante aprendizaje por refuerzo con el algoritmo GRPO (Group Relative Policy Optimization) sobre el conjunto de datos GSM8K de problemas matemáticos de primaria. El modelo lo publica el usuario anatolicvs y se distribuye en Hugging Face con licencia Apache-2.0, en formato safetensors y con el tokenizador incluido.

El objetivo del ajuste es mejorar la capacidad de razonamiento matemático del modelo base mediante una recompensa basada en reglas, sin necesidad de un modelo de recompensa entrenado aparte. El entrenamiento se llevó a cabo con verl (un framework de aprendizaje por refuerzo para modelos de lenguaje) sobre las 7.473 preguntas de entrenamiento de GSM8K, generando 8 respuestas por pregunta y aplicando pérdida PPO con clip y una penalización KL frente al modelo inicial.

Se trata de un modelo pequeño (aproximadamente 1.540 millones de parámetros) orientado a generación de texto conversacional, útil como caso de estudio reproducible de RL aplicado a matemáticas, aunque con un alcance limitado al dominio de GSM8K y sin datos publicados de evaluación comparativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 (aprox. 1,54 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, 3.1 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only de la familia Qwen2.5, y se somete a un post-entrenamiento con GRPO usando verl (commit `da2978e`). El proceso utiliza las 7.473 preguntas de entrenamiento de GSM8K, generando 8 respuestas por pregunta con una recompensa basada en reglas (verificación del resultado numérico), pérdida PPO con recorte (clip) y una pérdida KL frente al modelo de partida para evitar derivas excesivas. Los pesos resultantes se fusionan y se publican junto con el tokenizador, la plantilla de chat (`chat_template.jinja`) y los ficheros de configuración.

El repositorio incluye un fichero `SOURCE_STEP` que indica el paso de entrenamiento del que proceden los pesos, y un `backup.json` con los hashes SHA-256 de cada fichero. El trabajo se lanzó mediante un job de Slurm (ID 26185145) con el script `slurms/verl_gsm8k.sh`, y el estado de la ejecución figura como finalizado. No se detallan en la información disponible innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en formato chat, heredada de Qwen2.5-1.5B-Instruct.
- Razonamiento matemático de problemas de primaria (GSM8K), reforzado mediante GRPO.
- Resolución de problemas aritméticos paso a paso con recompensa basada en reglas.
- Soporte de conversaciones multi-turno mediante plantilla de chat Jinja.
- Capacidades multilingües: no confirmadas en la información disponible (los idiomas no están listados).
- Tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado específicamente; el ajuste se centra en matemáticas.
- Capacidades especiales (visión, audio, modo pensamiento): no disponibles.

## Casos de uso

- Evaluación reproducible de GRPO: el modelo sirve como referencia para comparar configuraciones de GRPO con verl sobre GSM8K, ya que se publican el script de entrenamiento, el job de Slurm y el paso de origen de los pesos.
- Investigación en RL para modelos pequeños: permite estudiar cómo el ajuste por refuerzo con recompensa basada en reglas afecta a un modelo de 1,5B parámetros sin necesidad de grandes recursos de cómputo.
- Docencia y formación: útil para explicar el flujo completo de GRPO (generación de múltiples respuestas, recompensa por reglas, pérdida PPO con clip y penalización KL) con un caso real y reproducible.
- Asistente matemático de ámbito escolar: puede resolver problemas aritméticos de primaria en conversaciones cortas, siempre que se valide el resultado antes de usarlo en producción.
- Punto de partida para ajustes adicionales: al estar en formato transformers con safetensors, se puede continuar el ajuste con SFT o más RL sobre otros dominios matemáticos.
- Integración en pipelines de generación de texto: compatible con text-generation-inference y endpoints, lo que permite desplegarlo como servicio de generación para pruebas internas.
- Comparación de técnicas de RL: sirve como línea base frente a ajustes con DPO, PPO clásico u otras variantes sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,1 GB solo para los pesos, más overhead de activaciones y KV cache; en la práctica, entre 4 y 6 GB según longitud de contexto y batch.
- VRAM estimada en cuantización de 8 bits: alrededor de 2 GB de pesos; en 4 bits, alrededor de 1 GB (cuantizaciones no publicadas por el autor, pero aplicables con herramientas estándar).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para fp16; RTX 3060/4060, RTX 4090, A10, A100 o H100 son adecuadas.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB o más en fp16, y en tarjetas con 4 GB si se cuantiza.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (etiqueta `text-generation-inference`), endpoints compatibles; también es convertible a GGUF para llama.cpp u Ollama, aunque no se distribuye en ese formato.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ajuste | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anatolicvs/qwen2.5-gsm8k-grpo-verl | 1,54B | No disponible | GRPO sobre GSM8K | Apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens (según model card original de Qwen) | SFT + RLHF (modelo base) | Apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-Math-1.5B-Instruct | 1,54B | 4.096 tokens (según model card original de Qwen) | Ajuste específico en matemáticas | Apache-2.0 | Hugging Face |

El modelo aquí descrito es un ajuste derivado de Qwen2.5-1.5B-Instruct; frente a Qwen2.5-Math-1.5B-Instruct, que es un modelo entrenado específicamente para matemáticas por el equipo de Qwen, este ajuste es mucho más acotado (solo GSM8K) y no publica métricas comparativas. No se dispone de datos de rendimiento para comparar directamente.

## Limitaciones y advertencias

- Alcance limitado: el ajuste se realizó únicamente sobre GSM8K (problemas de primaria); el rendimiento fuera de ese dominio no está garantizado y puede degradarse respecto al modelo base.
- Sin benchmarks publicados: no hay métricas de evaluación que confirmen la mejora obtenida con GRPO.
- Riesgo de alucinación: como cualquier modelo de 1,5B, puede producir razonamientos plausibles pero incorrectos; conviene validar los resultados numéricos.
- Idiomas no confirmados: la model card no lista los idiomas soportados; no se garantiza un buen rendimiento multilingüe.
- Longitud de contexto no especificada en la información proporcionada.
- Sesgos conocidos: no documentados en la información disponible, pero heredados del modelo base y del corpus de GSM8K.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y sin garantías; el dataset GSM8K es MIT y verl es Apache-2.0.
- Repositorio con muy pocas descargas (17) y sin likes: no hay evidencia de uso en producción ni de validación por la comunidad.
- El modelo está pensado como ejercicio de investigación; no se recomienda su uso en producción sin una evaluación exhaustiva previa.

## Enlaces

- Hugging Face: https://huggingface.co/anatolicvs/qwen2.5-gsm8k-grpo-verl
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Framework verl: https://github.com/verl-project/verl
- Código de entrenamiento: https://github.com/anatolicvs/intelligentmachinevision/tree/main/reinforcement_learning/verl
