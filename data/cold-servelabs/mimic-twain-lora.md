# Cold-ServeLabs/Mimic-Twain-LoRA

## Resumen

Mimic-Twain-LoRA es un adaptador LoRA de PEFT desarrollado por Cold-Serve Labs (un laboratorio independiente de una sola persona) sobre el modelo base thinkingmachines/Inkling-2-Mini, un transformer de tipo mezcla de expertos (MoE) de 26,4B parametros totales y 5,4B activos. El adaptador ensena al modelo a escribir prosa creativa y satirica al estilo de Mark Twain, sin necesidad de system prompt en inferencia: el estilo queda interiorizado en los pesos del adaptador. Forma parte de la familia Mimic, y es la "Wave 2" de la misma, hermana de Mimic-Human (que ajusta solo el lm_head para eliminar prosa generica), mientras que Mimic-Twain congela el lm_head y ajusta las capas de atencion y MLP.

El interes tecnico del proyecto reside en su metodologia de entrenamiento en tres fases sobre un corpus de dominio publico (338 capitulos, 958.622 palabras de ocho libros de Twain de Standard Ebooks, con un libro reservado para evaluacion). El autor documenta un fallo de censura por regex que elimino 40 de 85 pasajes y hundio la metrica de creatividad, y su correccion posterior; tambien describe un problema de bucles de repeticion en generacion larga que atribuye a la arquitectura de atencion en bucle del modelo base (capas L06-L17 ejecutadas tres veces) y que resuelve con DPO on-policy.

El adaptador se distribuye con licencia Apache 2.0, en formato safetensors (PEFT) y tambien GGUF, y esta pensado para escritura creativa en ingles. Es un caso practico de ajuste fino de estilo sobre un MoE grande con presupuesto cero (Tinker Free Tier), y resulta relevante para quienes investigan transferencia de estilo, DPO aplicado a calidad de prosa y comportamiento de adaptadores sobre arquitecturas con atencion repetida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base MoE con atencion en bucle (Inkling-2-Mini) |
| Parametros totales | 812.285.952 (pesos del adaptador en safetensors); modelo base: 26,4B |
| Parametros activos | 5,4B en el modelo base (MoE, 26B-A5B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF disponible; niveles concretos no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT), GGUF |

## Arquitectura y entrenamiento

El adaptador se aplica sobre thinkingmachines/Inkling-2-Mini, un MoE de 26,4B parametros totales y 5,4B activos cuya particularidad es una atencion en bucle: las capas L06-L17 se ejecutan tres veces cada una. El LoRA congela el lm_head y ajusta las capas de atencion y MLP, a diferencia de Mimic-Human, que solo entrena el lm_head. El entrenamiento se realizo en tres fases sobre Tinker Free Tier (coste declarado de 0,00 USD).

La fase A fue SFT offline multi-longitud (36 pasos, 284 filas) para adquirir la voz; produjo bucles severos de repeticion en 15 de 32 cortes de EQ-Bench Creative Writing v3, incluso con datos libres de bucles y los MLP del MoE congelados, lo que el autor atribuye a la propia arquitectura en bucle. La fase B fue DPO on-policy anti-bucle (24 pasos, 67 pares, beta=10) usando como rechazadas las propias salidas con bucles de la fase A y como elegidas pasajes limpios de 1.100-1.700 palabras; los cortes por bucle bajaron de 15/32 a 0/32 y distinct-4 subio a 0,974. La fase C fue DPO on-policy anti-rechazo literario (14 pasos, 60 pares, beta=10) para que el modelo citara literatura clasica de los anos 1880 sin negarse: paso de 0/3 a 3/3 en las pruebas de rechazo. El corpus son ocho libros de dominio publico de Twain (338 capitulos, 958.622 palabras), con siete para entrenamiento y uno reservado; tras corregir el fallo de censura por regex se restauraron los 85 pasajes integros, eliminando solo artefactos Unicode invisibles y digitos de notas al pie adheridos.

## Capacidades

- Generacion de prosa creativa y satirica en ingles con estilo de Mark Twain, sin system prompt en inferencia.
- Escritura de ficcion de formato largo (pasajes de 1.100-1.700 palabras) con baja tendencia a bucles de repeticion tras el DPO (0/32 cortes).
- Diversidad lexica alta en generacion: distinct-4 de 0,974 segun la model card.
- Citacion de literatura clasica de dominio publico sin rechazos (3/3 en las pruebas del autor).
- Transferencia de estilo interiorizada en los pesos del adaptador, no dependiente de instrucciones en el prompt.
- Capacidades heredadas del modelo base (razonamiento, codigo, tool calling, agentes): no documentadas en la model card para este adaptador.
- Capacidades multilingues: no disponibles; el adaptador esta entrenado y etiquetado solo para ingles.

## Casos de uso

- Generacion de ficcion satirica al estilo del siglo XIX: el adaptador produce prosa con la voz de Twain sin necesidad de prompt de estilo, adecuado para relatos, columnas humoristicas y parodias literarias en ingles.
- Prototipado de personajes narrativos: escritores y guionistas pueden generar dialogos y narracion con una voz consistente y reconocible, apoyandose en la ventana de contexto del modelo base para mantener coherencia entre capitulos.
- Investigacion en transferencia de estilo: sirve como caso reproducible de adaptacion de estilo sobre un MoE con atencion en bucle, con metodologia SFT + DPO documentada y metricas de bucles y diversidad.
- Generacion de texto de formato largo sin bucles: gracias a la fase B de DPO anti-bucle, es util en pipelines que requieren salidas de mas de mil palabras sin repeticiones, como articulos de opinion o ensayos creativos.
- Educacion literaria y divulgacion: generar pasajes explicativos o recreaciones del estilo de Twain para materiales didacticos sobre literatura estadounidense del siglo XIX.
- Base para nuevos adaptadores de la familia Mimic: al ser un LoRA Apache 2.0 sobre Inkling-2-Mini, puede servir de punto de partida para otros ajustes de voz o de dominio, combinando o sustituyendo adaptadores.
- Demos y evaluacion de calidad de prosa: util para comparar metricas como EQ-Bench Creative Writing v3 o distinct-4 entre variantes de ajuste fino.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| EQ-Bench Creative Writing v3 | 58,58 / 57,84 | Tras restaurar los 85 pasajes integros (antes: 47,64 con el corpus censurado por regex) |
| Cortes por bucles de repeticion | 0/32 | Tras la fase B de DPO anti-bucle (antes: 15/32 en fase A) |
| Distinct-4 | 0,974 | Tras la fase B |
| Pruebas de rechazo literario | 3/3 | Tras la fase C de DPO anti-rechazo (antes: 0/3) |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en MMLU, HumanEval, GSM8K ni en benchmarks estandar de razonamiento o codigo.

## Requisitos de hardware

- El adaptador en si ocupa 4,6 GB de repositorio (safetensors de 812M parametros); requiere cargar el modelo base completo de 26,4B parametros para inferencia.
- VRAM estimada para el modelo base en BF16: aproximadamente 53 GB solo de pesos, mas cache KV; en cuantizacion de 8 bits, en torno a 27 GB; en 4 bits, en torno a 14-15 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 80 GB o H100 para BF16 sin cuantizar; A100 40 GB, L40S o RTX 6000 Ada para 8 bits; RTX 4090 (24 GB) viable en 4 bits con contexto moderado.
- Cabe en GPU de consumo (RTX 4090, 3090) solo con cuantizacion GGUF de 4 bits y contexto reducido; no cabe en GPU de 8-16 GB.
- Opciones de despliegue: llama.cpp u Ollama mediante el GGUF publicado; vLLM o TGI con soporte PEFT para el adaptador en safetensors; transformers + PEFT para uso directo.
- Latencia y throughput: no disponibles; al ser un MoE con 5,4B parametros activos, la velocidad de decodificacion se aproxima a la de un modelo denso de ese tamano, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mimic-Twain-LoRA | 812M (adaptador) sobre 26,4B base | no disponible | LoRA de estilo Twain con DPO en 3 fases | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Mimic-Human-LoRA | Adaptador sobre el mismo base | no disponible | LoRA lm_head-only anti-prosa generica | Apache 2.0 | Hugging Face |
| Inkling-2-Mini (base) | 26,4B totales / 5,4B activos | no disponible | MoE con atencion en bucle | no disponible en la informacion | Hugging Face (thinkingmachines) |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado y etiquetado exclusivamente para ingles; el rendimiento en otros idiomas no esta documentado.
- Especializado en estilo Twain: puede desviar respuestas factuales o tecnicas hacia un tono literario y satirico no deseado.
- Riesgo de alucinacion heredado del modelo base; el adaptador no incorpora mecanismos de verificacion factual.
- La model card documenta que la arquitectura en bucle del base favorece bucles de repeticion; aunque el DPO los elimino en las pruebas del autor (0/32), el riesgo puede reaparecer con prompts o longitudes distintas.
- El fallo de censura por regex descrito muestra que el corpus se manipulo de forma agresiva; aunque se restauro, conviene auditar el contenido para usos sensibles.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero el modelo base Inkling-2-Mini tiene su propia licencia, no detallada en la informacion disponible; hay que verificarla antes de desplegar en produccion.
- Proyecto de un solo autor con 61 descargas y 0 likes en el momento de la consulta: soporte y mantenimiento limitados.
- No hay datos publicados de contexto maximo, latencia ni throughput; el dimensionamiento de hardware debe validarse empiricamente.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Cold-ServeLabs/Mimic-Twain-LoRA
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Adaptador hermano Mimic-Human: https://huggingface.co/Cold-ServeLabs/Inkling-2-Mini-Mimic-Human-LoRA
- Pagina de la familia Mimic: https://coldservelabs.com/mimic
- Metodologia y criterios de benchmark (EN): https://coldservelabs.com/research/mimic-writing-finetuning
- Metodologia y criterios de benchmark (JA): https://coldservelabs.com/ja/research/mimic-writing-finetuning
- Apoyo al autor (Ko-fi): https://ko-fi.com/coldservelabs
