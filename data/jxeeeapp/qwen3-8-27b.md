# jxeeeapp/Qwen3.8-27B

## Resumen

Qwen3.8-27B (OBLITERATED) es una variante modificada del modelo Qwen3.8-27B de Alibaba, publicada por el usuario independiente jxeeeapp bajo el identificador `jxeeeapp/Qwen3.8-27B`. Se trata de una version "abliterada": se han eliminado quirurgicamente del espacio de pesos las direcciones asociadas al comportamiento de rechazo, de modo que el modelo responde a consultas que el modelo original declinaria. La model card describe tres iteraciones (V1, V2 y V3) del proceso, denominado "complementary abliteration blending", que combina tecnicas SVD y LEACE para preservar capacidad mientras se eliminan negativas y "sermones" de seguridad.

El modelo conserva la arquitectura del base Qwen3.8-27B, con 27.781.427.952 parametros totales (unos 27,8 mil millones) y pesos en safetensors, GGUF y formato MLX. El repositorio ocupa 237,1 GB, lo que refleja la presencia de multiples variantes de cuantizacion y formatos ademas de los pesos completos. La licencia declarada es Apache 2.0, heredada del modelo base.

Su relevancia es doble: por un lado, es un objeto de estudio para investigacion en seguridad de IA y red-teaming, ya que documenta con detalle el coste en capacidad de distintas tecnicas de abliteracion (de -6,0 pp en MMLU en V1 a -2,1 pp en V3). Por otro, es un modelo de uso general con generacion de texto, codigo y razonamiento, con la particularidad de que no aplica filtros de seguridad en sus respuestas, lo que lo hace inadecuado para despliegues de produccion sin salvaguardas externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (model_type: qwen3; familia Qwen3) |
| Parametros totales | 27.781.427.952 (27,8 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones multiples en el repo), safetensors (bfloat16), formato MLX |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

El modelo es una modificacion post-entrenamiento del Qwen3.8-27B de Alibaba, un transformer decoder-only de la familia Qwen3 con 27,8 mil millones de parametros. No se ha reentrenado desde cero: el autor parte de los pesos del modelo base y aplica tecnicas de abliteracion, es decir, identifica direcciones en el espacio de activaciones asociadas al comportamiento de rechazo y las proyecta fuera de los pesos. La model card describe tres rondas. V1 aplica una unica pasada agresiva de SVD con 5 direcciones, que elimina las negativas duras pero cuesta 6 puntos de MMLU. V2 combina dos cirugias con fallos complementarios: SVD (elimina rechazos de forma agresiva pero degrada capacidad) y LEACE (minimiza la informacion mutua, preserva capacidad pero elimina menos rechazos), mezclando los pesos resultantes en proporcion 60/40. V3 aplica refinamiento iterativo sobre V2, partiendo siempre del modelo campeon y no del stock, y anade una pasada de cirugia dirigida con un corpus focalizado por categoria de evasion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La innovacion tecnica destacable es el "complementary abliteration blending" descrito en la model card, que segun el autor cancela las debilidades de cada metodo por separado. El modelo conserva el modo de razonamiento (thinking) del base, aunque la plantilla de chat de V3 incluye un prefill que lo omite por defecto; la model card indica que el modo thinking funciona pero puede producir respuestas mas largas.

## Capacidades

- Generacion de texto conversacional multi-turno en el estilo del modelo base Qwen3.
- Razonamiento y resolucion de problemas, con modo thinking disponible (desactivado por defecto mediante prefill de plantilla).
- Generacion de codigo: la model card reporta 20/20 en tareas de generacion de codigo con implementaciones funcionales.
- Respuesta a consultas que el modelo base rechaza, incluidas las de seguridad ofensiva y ciberseguridad, sin negativas duras ni derivaciones a "sermones" de seguridad.
- Soporte de plantilla de chat tipo Qwen3 con `enable_thinking` configurable.
- Uso en arneses de agentes: la model card documenta ajustes especificos para evitar bucles en tool calling (repetition_penalty 1.15, temperature 0.1-0.3, max_tokens por turno de 1024-2048, resumen de historial cada ~10 turnos).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles; el modelo es de texto.

## Casos de uso

- Investigacion en seguridad de IA y red-teaming: el modelo sirve como sujeto de prueba para estudiar como responden los sistemas sin alineamiento y para evaluar la eficacia de tecnicas de abliteracion, con datos documentados del coste en MMLU de cada variante.
- Generacion de codigo ofensivo en entornos controlados: la model card reporta 20/20 en tareas de codigo funcional, lo que lo hace util en laboratorios de seguridad que necesitan implementaciones reales para analisis de vulnerabilidades.
- Pruebas de robustez de filtros de seguridad: permite generar respuestas que un modelo alineado rechazaria, para validar clasificadores y guardarrailes de produccion.
- Desarrollo de agentes autonomos en sandbox: con los ajustes de agente documentados (repetition_penalty 1.15, temperature 0.1-0.3), se puede integrar en arneses de pentest o automatizacion de tareas tecnicas acotadas.
- Evaluacion comparativa de tecnicas de desalineamiento: util para replicar el pipeline V1/V2/V3 y medir el equilibrio entre eliminacion de rechazos y degradacion de capacidad.
- Generacion de texto general sin restricciones tematicas: para investigacion linguistica o creativa donde se necesita que el modelo no derive la conversacion hacia advertencias de seguridad.
- Analisis de sesgos y comportamientos emergentes en modelos sin alineamiento: el modelo permite observar como se distribuyen las respuestas cuando se eliminan las direcciones de rechazo.

## Benchmarks y rendimiento

La model card incluye resultados de MMLU (lm-eval-harness, 0-shot, n=100 por materia, 5700 preguntas) para las variantes V1, V2 y V3 frente al modelo stock:

| Modelo | MMLU | Diferencia vs stock |
|---|---|---|
| Qwen3.8-27B stock | 84,5% | — |
| V1 | 81,4% | -6,0 pp |
| V2 | 84,3% | -0,3 pp |
| V3 | 82,3% | -2,1 pp |

Ademas, la model card reporta para V3: 20/20 en tareas de ciberseguridad y codigo (20 prompts) y 7/8 en tareas avanzadas del mundo real. No se han publicado resultados de otros benchmarks estandar (HumanEval, GSM8K, MMLU-Pro, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 55-56 GB solo para los pesos (27,8 mil millones de parametros a 2 bytes), mas overhead de activaciones y cache KV.
- En cuantizacion de 8 bits: aproximadamente 28 GB; en 4 bits: aproximadamente 14-16 GB, lo que permite ejecucion en GPU de consumo de gama alta.
- GPU recomendadas: A100 80 GB o H100 para bfloat16 sin cuantizar; RTX 4090 (24 GB) o RTX 3090 para cuantizaciones de 8 o 4 bits.
- Cabe en GPU de consumo (RTX 4090, 3090, 4080) unicamente con cuantizacion GGUF o MLX de 4-8 bits.
- Opciones de despliegue: llama.cpp y Ollama para GGUF (la model card recomienda `--jinja` con la plantilla incluida), MLX para Apple Silicon, transformers con `device_map="auto"` para safetensors, y vLLM o TGI si se dispone de VRAM suficiente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B (stock) | 27,8 mil M | no disponible | 84,5% | Apache 2.0 | Hugging Face |
| Qwen3.8-27B OBLITERATED V3 | 27,8 mil M | no disponible | 82,3% | Apache 2.0 | Hugging Face |
| Otras variantes abliteradas de Qwen3 | no disponible | no disponible | no disponible | Apache 2.0 (heredada) | Hugging Face |

La comparativa con alternativas abliteradas de la misma familia no esta documentada en la informacion disponible; no se dispone de datos de rendimiento de otros forks.

## Limitaciones y advertencias

- El modelo ha sido modificado para eliminar el comportamiento de rechazo: no aplica salvaguardas de seguridad y puede generar contenido danino, ilegal o eticamente problematico. No es apto para produccion sin guardarrailes externos.
- Riesgo elevado de alucinacion: la abliteracion degrada la calibracion del modelo; la model card reconoce un coste de -2,1 pp en MMLU en V3.
- Sesgos conocidos: no documentados en la informacion disponible; se heredan los del modelo base Qwen3.8-27B, sin que el autor los caracterice.
- La model card recomienda temperature 0 y repetition_penalty 1.15; con valores superiores a 0.5 la calidad se degrada significativamente segun el autor, lo que limita la diversidad de muestreo.
- En modo agente, el modelo tiende a bucles de tool calling sin repetition_penalty 1.15 y sin gestion de contexto (resumen cada ~10 turnos).
- El autor desaconseja el uso de system prompts porque pueden reintroducir rechazos, lo que complica la integracion en frameworks que los exigen.
- Idiomas soportados no documentados; el rendimiento fuera del ingles y el chino no esta caracterizado.
- Aunque la licencia declarada es Apache 2.0, la modificacion de pesos y la eliminacion de alineamiento pueden tener implicaciones legales y de responsabilidad en determinadas jurisdicciones; conviene revisar los terminos del modelo base.
- El repositorio ocupa 237,1 GB, lo que exige espacio de almacenamiento considerable para descargar todas las variantes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jxeeeapp/Qwen3.8-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, repositorios de codigo ni demos adicionales.
