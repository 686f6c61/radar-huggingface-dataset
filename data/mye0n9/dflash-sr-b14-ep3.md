# Mye0n9/DFlash-SR-b14-ep3

## Resumen

DFlash-SR-b14-ep3 es un modelo borrador (*draft model*) para decodificación especulativa que acelera la inferencia de Qwen/Qwen3-8B, que actúa como modelo objetivo. Lo publica el usuario Mye0n9 en Hugging Face y procede de un ajuste fino del borrador DFlash de DeepSeek (deepseek-ai/dflash_qwen3_8b_block7), dentro del estudio LongDSpec sobre borradores de difusión con denoising multi-paso.

El modelo no genera respuestas de forma autónoma: predice bloques de tokens candidatos que el modelo objetivo verifica en paralelo, reduciendo el número de pasos de decodificación. Es relevante para quien despliegue Qwen3-8B en producción y busque mejorar el throughput sin cambiar el modelo generador ni la calidad de las salidas, ya que el resultado final lo determina siempre Qwen3-8B.

Los pesos ocupan unos 2.290 millones de parámetros (2.293.286.144 según los metadatos del Hub) y el repositorio pesa 27,5 GB, lo que sugiere varios checkpoints o estados de entrenamiento además de los pesos finales. Se entrenó durante 18.567 pasos (3 épocas) en una única RTX PRO 6000 con secuencias de hasta 4.096 tokens.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de difusión (*diffusion drafter*) con denoising multi-paso sobre Qwen3; arquitectura interna detallada no disponible |
| Parametros totales | 2.293.286.144 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (max_length de entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (heredados indirectamente del corpus de entrenamiento) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un borrador de difusión para decodificación especulativa que recibe como entrada los estados ocultos de 5 capas del modelo objetivo Qwen/Qwen3-8B y genera bloques de tokens candidatos mediante denoising multi-paso. La clase de referencia indicada por el autor es Qwen3DSparkModel (DeepSpec), de modo que el modelo funciona como reemplazo directo del borrador DFlash publicado por DeepSeek. Los hiperparámetros de entrenamiento incluyen block_size=14, gamma=8.0, self_share=0.8, self_kmax=4, p_full=1.0 con decaimiento hasta p_full_end=0.25, wrong_weight=2.0 y loss_visible activado.

El entrenamiento partió de deepseek-ai/dflash_qwen3_8b_block7 y utilizó prompts de mlabonne/open-perfectblend (conversaciones con el usuario primero, deduplicadas y decontaminadas con n-gramas de 8 frente a MT-Bench, GSM8K, HumanEval, MATH-500 y MBPP), con respuestas regeneradas por Qwen3-8B en modo no-thinking (temperatura 0,7, top-p 0,8, top-k 20, máximo 4.096 tokens). Se ejecutaron 18.567 pasos (3 épocas) con learning rate 1e-4, warmup 0,04, acumulación de gradientes de 16, microbatch de 1 y hasta 16.384 tokens por batch, en una sola RTX PRO 6000 con semilla 20261118.

La curva de entrenamiento registrada muestra una mejora sostenida de la longitud media aceptada en modo greedy sobre 64 secuencias de validación con máscaras completas: pasa de 4,3158 al paso 0 a 6,0047 en el paso 3.400, con una CE de validación que baja de 2,4037 a aproximadamente 1,60 y una tasa de acierto del bloque propio (*self_keep_rate*) que sube de 0,7941 a 0,9704. La curva se corta en el paso 3.600 en la información disponible.

## Capacidades

- Generación de tokens candidatos por bloques (block_size=14) para decodificación especulativa con Qwen/Qwen3-8B como objetivo.
- Denoising multi-paso de bloques enmascarados: mezcla de bloques completamente enmascarados (uso K=1) y bloques con tokens propios visibles (*selfmix*).
- Consumo de estados ocultos de 5 capas del modelo objetivo como contexto de condicionamiento.
- Aceptación greedy media de unos 6 tokens por bloque en validación (frente a 4,32 del punto de partida), lo que se traduce en verificación paralela más efectiva.
- No es un modelo generador autónomo: no responde prompts por sí mismo ni se usa sin el modelo objetivo.
- No dispone de tool calling, capacidades de agente, visión ni audio propios.
- No se documentan capacidades multilingües específicas; el soporte idiomático depende del corpus open-perfectblend y de Qwen3-8B.

## Casos de uso

- Aceleración de inferencia de Qwen3-8B en producción: sustituir el borrador DFlash por defecto en el motor de decodificación especulativa (DeepSpec) manteniendo Qwen3-8B como modelo objetivo; la calidad de salida es idéntica porque cada propuesta se verifica.
- Servidores de chat de alta concurrencia: con 5,9–6,0 tokens aceptados por bloque en greedy, se reduce el número de pasos de decodificación por respuesta, lo que ayuda a bajar la latencia de cola en entornos con muchas peticiones simultáneas.
- Generación de código asistida: el entrenamiento excluye decontaminación frente a HumanEval y MBPP, así que el borrador se ha entrenado sobre distribución de código sin fugas evidentes y puede acompañar a Qwen3-8B en tareas de autocompletado.
- Razonamiento matemático con cadenas largas: el modelo cubre secuencias de hasta 4.096 tokens, adecuado para respuestas razonadas de longitud media donde la especulación amortiza mejor el coste.
- Evaluación comparativa de borradores: servir de punto de partida (*checkpoint*) para reproducir o extender el estudio LongDSpec sobre denoising multi-paso y distintas reglas de auto-compartición de bloques.
- Investigación en decodificación especulativa: los hiperparámetros y la curva de entrenamiento publicados permiten replicar experimentos y comparar configuraciones de block_size, gamma y self_rule en un único acelerador de gama profesional.
- Despliegue en servidores con vLLM o TGI que soporten decodificación especulativa con borradores de difusión; requiere que el *runtime* implemente la clase Qwen3DSparkModel o equivalente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento son las métricas internas de entrenamiento del borrador: en validación con máscaras completas y decodificación greedy, la longitud aceptada media alcanza 6,0047 tokens por bloque en el paso 3.400 con una CE de 1,6037, frente a 4,3158 y 2,4037 en el paso 0.

## Requisitos de hardware

- El borrador tiene 2.293.286.144 parámetros; en bfloat16 son aproximadamente 4,6 GB de peso, más los estados ocultos de 5 capas de Qwen3-8B que se pasan como entrada.
- Con cuantización a 8 bits el borrador ocuparía en torno a 2,3 GB y a 4 bits unos 1,2 GB (estimación propia; no hay cuantizaciones publicadas en el repo).
- Combinado con Qwen3-8B en bfloat16 (unos 16 GB), el par completa y modelo objetivo junto con la caché KV encaja con holgura en GPUs de 24 GB como RTX 4090 o A6000, y sobradamente en A100/H100 de 40–80 GB y en RTX PRO 6000.
- El propio entrenamiento se realizó en una única RTX PRO 6000, lo que indica que el borrador es apto para GPU de gama profesional de un solo acelerador.
- Opciones de despliegue: el autor indica compatibilidad como reemplazo directo de DFlash mediante Qwen3DSparkModel de DeepSpec; vLLM y TGI soportan decodificación especulativa en general, pero no se ha confirmado en la información disponible el soporte específico de este borrador de difusión.
- Latencia y throughput: no disponibles como cifras absolutas; la longitud aceptada media de ~6 tokens por bloque en modo greedy da una referencia indirecta del factor de aceleración posible frente a decodificación no especulativa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rol | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DFlash-SR-b14-ep3 | 2,29 B | 4.096 | Borrador para Qwen3-8B | No disponible | Hub HF (0 descargas) |
| deepseek-ai/dflash_qwen3_8b_block7 | No disponible | No disponible | Borrador DFlash original para Qwen3-8B | No disponible | Hub HF (oficial de DeepSeek) |
| Qwen/Qwen3-8B | 8 B | No disponible en esta ficha | Modelo objetivo generador | No disponible en esta ficha | Hub HF |
| Borradores y variantes de decodificación especulativa de DeepSpec | No disponible | No disponible | Familia de borradores DFlash | No disponible | Hub HF |

El borrador original de DeepSeek (block7) es el punto de partida declarado y el único comparable directo con el mismo objetivo; DFlash-SR-b14-ep3 está ajustado a partir de él para el estudio LongDSpec, por lo que su longitud aceptada de 6,0 tokens por bloque debe compararse contra el rendimiento del original, no disponible en esta ficha.

## Limitaciones y advertencias

- Es un modelo borrador, no un modelo de generación: no debe usarse de forma independiente y su salida siempre depende de la verificación por Qwen3-8B.
- El repositorio no declara licencia; no puede asumirse uso comercial hasta que el autor publique términos.
- No hay cuantizaciones publicadas ni soporte confirmado de motores de inferencia concretos más allá de la clase Qwen3DSparkModel de DeepSpec.
- El contexto de entrenamiento es de 4.096 tokens; bloques generados sobre secuencias más largas o con plantillas de chat distintas de las usadas en el corpus pueden degradar la tasa de aceptación.
- Los estados ocultos de 5 capas concretas del objetivo son una dependencia dura: si se cambia el modelo objetivo o la versión de Qwen3-8B, el borrador no es utilizable tal cual.
- La aceptación se ha medido en modo greedy sobre secuencias fijas de validación; con temperaturas altas y muestreo estocástico la tasa real de aceptación será menor.
- Los datos de validación son de 64 secuencias, muestra pequeña, y la curva de entrenamiento publicada se interrumpe en el paso 3.600 frente a los 18.567 pasos totales, por lo que no se documenta el comportamiento de los últimos pasos.
- Riesgo de alucinación heredado exclusivamente del modelo objetivo; el borrador no lo altera, pero tampoco lo mitiga.
- El modelo tiene 0 descargas y 0 likes en el Hub y se publicó hace menos de una semana: el soporte y la revisión por la comunidad son mínimos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mye0n9/DFlash-SR-b14-ep3
- Borrador base DFlash para Qwen3-8B: https://huggingface.co/deepseek-ai/dflash_qwen3_8b_block7
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3-8B
- Corpus de prompts: https://huggingface.co/datasets/mlabonne/open-perfectblend
