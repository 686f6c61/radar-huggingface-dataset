# halo-maxime-saad/umutima-20b

## Resumen

Umutima-20b es un ajuste fino de openai/gpt-oss-20b, desarrollado por halo-maxime-saad, especializado en la escritura, prueba y reparación de kernels de GPU rápidos (Triton/PyTorch) dentro de un bucle de uso de herramientas. El modelo parte de la arquitectura gpt-oss-20b de OpenAI (transformer con mezcla de expertos, aproximadamente 20.900 millones de parámetros) y se ha entrenado mediante una combinación de SFT con LoRA y varias rondas de GRPO offline. El checkpoint publicado corresponde a la ronda de entrenamiento R6.1.

El problema que aborda es concreto: la generación automática de kernels de GPU correctos y eficientes, una tarea en la que los modelos generalistas fallan con frecuencia. Según la model card, el modelo base resolvía correctamente 110 de 432 episodios de evaluación (25,5%), mientras que Umutima-20b alcanza 351 de 432 (81,3%), lo que supone una mejora de 55,8 puntos porcentuales por tarea. El modelo está pensado para investigación sobre generación agéntica de kernels y se distribuye con licencia Apache 2.0 sujeta a los términos adicionales de la KernelBook Researcher Reciprocity License.

El nombre "Umutima" significa "corazón" en kinyarwanda, en referencia tanto a la herencia ruandesa del autor como a la idea de que un kernel es el corazón de un cálculo. El modelo se preparó para la White Circle Halo Competition (pista ft-gpt-oss) y se entrenó con la herramienta Halo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (gpt-oss-20b) |
| Parametros totales | 20.914.757.184 (aproximadamente 20,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0, sujeta a los terminos adicionales de KernelBook Researcher Reciprocity License, Attachment A |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura gpt-oss-20b de OpenAI, un transformer con mezcla de expertos. El ajuste fino se realizó en varias etapas, todas mediante LoRA entrenado con Halo y fusionado en pesos bf16. La primera etapa fue un SFT de ronda 2 sobre 956 episodios de bucle de herramientas puntuados, generados por gpt-oss-120b como profesor, conservando el razonamiento. A continuación se aplicaron varias rondas de GRPO offline: las rondas 1 y 2 usaron 8 intentos propios por ronda sobre 296 tareas (228 y 238 grupos con señal de aprendizaje respectivamente) con una recompensa de éxito escalada por velocidad; la ronda 3 dio lugar a R3-SR mediante una fusión con redondeo estocástico; la ronda R4 empleó 271 grupos de un barrido de 328 tareas durante 68 pasos; y la ronda final R6.1, que produce Umutima-20b, usó 44 grupos de reparación (319 respuestas, 23 tareas) durante 10 pasos con tasa de aprendizaje 1e-5 y recompensa de aprobado/fallo.

Los datos de entrenamiento provienen de GPU Mode KernelBook (bajo la Researcher Reciprocity License con Attachment A) y de operadores de gpt-oss. Como puerta de contaminación se usó KernelBench (MIT), niveles 1 y 2 en la revisión 423217d9, eliminando las tareas de entrenamiento que compartían operador con cualquiera de sus 200 problemas. El manifiesto sha256, las configuraciones y el linaje de cada etapa están publicados en el dataset asociado. El software empleado fue Halo 1.3.0 y vLLM 0.32.0.

## Capacidades

- Generación de kernels de GPU en Triton y PyTorch, incluyendo escritura, prueba y reparación iterativa dentro de un bucle de uso de herramientas.
- Uso de herramientas (tool calling) en un bucle de hasta 12 turnos con las cuatro herramientas de la competición.
- Razonamiento multi-paso orientado a la depuración y corrección de kernels a partir de errores de compilación o de validación numérica.
- Capacidad demostrada de optimizar su propia inferencia: escribió kernels de SwiGLU, RMSNorm y softmax de atención con sinks para su propio forward en modo eager, con aceleraciones de prefill de 1,30× (1×512) a 2,73× (4×2048) y reducción del tiempo hasta el primer token de 188,0 a 93,2 ms en un prompt de 1.890 tokens.
- Conserva las capacidades generales del modelo base gpt-oss-20b, aunque no se documentan evaluaciones específicas de las mismas.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento: el SFT conservó el razonamiento del profesor (etiquetas think), aunque no se detalla su comportamiento en producción.

## Casos de uso

- Investigación en generación agéntica de kernels: el modelo se usa como sujeto de estudio para evaluar hasta qué punto el RL con recompensa de ejecución mejora la corrección de kernels, comparando contra el modelo base en tareas de KernelBook.
- Reparación automática de kernels fallidos: dado un kernel que no compila o que produce resultados numéricamente incorrectos, el modelo itera en un bucle de herramientas para diagnosticar y corregir el error, aprovechando su entrenamiento específico en tareas de reparación (ronda R6.1).
- Optimización de rendimiento en código de inferencia: se le puede pedir que reescriba operaciones de un forward en modo eager (normalización, activaciones, atención) como kernels Triton fusionados, validando después la equivalencia numérica.
- Generación de kernels para operadores personalizados: en flujos de trabajo de investigación que necesitan operadores no cubiertos por las bibliotecas estándar, el modelo puede proponer implementaciones Triton que luego se validan y ajustan manualmente.
- Evaluación comparativa de pipelines de RL: el dataset asociado y el linaje por etapas permiten reproducir y auditar el efecto de cada ronda de GRPO sobre el rendimiento final.
- Docencia y formación en optimización de GPU: el modelo sirve para generar ejemplos de kernels y explicar iterativamente por qué una implementación falla o rinde por debajo de lo esperado, siempre con validación numérica posterior.

## Benchmarks y rendimiento

Evaluación emparejada sobre 36 tareas retenidas, 3 semillas × 4 episodios por tarea, hasta 12 turnos de herramientas por episodio (432 episodios por modelo):

| Metrica | gpt-oss-20b base | Umutima-20b |
|---|---|---|
| Correctas y puntuadas (con auto-submit) | 110/432 (25,5%) | 351/432 (81,3%) |
| Correctas enviadas solo por el modelo | 52/432 (12,0%) | 305/432 (70,6%) |
| Correctas en el primer episodio (108 casos tarea × semilla) | 24,1% | 81,5% |
| Correctas en 4 episodios | 60,2% | 91,7% |

- Ganancia por tarea: +55,8 puntos porcentuales, con intervalo de confianza bootstrap del 95% de 48,1 a 62,7. Mejoraron 33 tareas, 3 empataron y ninguna empeoró (test de signos p = 2,3e-10).
- Caso reportado aparte: kb-16090-reduce_prod, base 1/12, Umutima-20b 11/12.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 20,9 mil millones de parámetros en bf16 los pesos ocupan aproximadamente 42 GB, por lo que se necesita al menos una GPU de 48 GB o cuantización para GPUs menores.
- GPU recomendadas: H100 NVL (usada en la evaluación del caso de estudio); para bf16 se requieren A100 80 GB, H100 o similares.
- Cabe en GPU de consumo: no en bf16; requeriría cuantización (no se documentan formatos publicados) para tarjetas de 24 GB como la RTX 4090.
- Opciones de despliegue: transformers (libreria declarada); vLLM 0.32.0 se usó durante el entrenamiento y la evaluación. No se documentan otros runners.
- Latencia y throughput: el caso de estudio reporta tiempo hasta el primer token de 93,2 ms (frente a 188,0 ms del eager sin kernels propios) en un prompt de 1.890 tokens sobre H100 NVL, solo para el forward en modo eager con los kernels generados por el propio modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tareas de kernel | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Umutima-20b | 20,9 mil millones | no disponible | 81,3% (351/432) en evaluacion propia | Apache 2.0 + Attachment A | Hugging Face |
| gpt-oss-20b (base) | 20,9 mil millones | no disponible | 25,5% (110/432) en la misma evaluacion | Apache 2.0 | Hugging Face |
| gpt-oss-120b (profesor) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de otros modelos especializados en generación de kernels en la información proporcionada.

## Limitaciones y advertencias

- El modelo está ajustado para un bucle de 12 turnos con las cuatro herramientas de la competición; fuera de ese bucle su comportamiento no está probado.
- En la evaluación no resolvió 3 de las 36 tareas: gptoss-moe-experts-mxfp4, kb-580-binary_cross_entropy2_d y kb-970-generator.
- Los kernels generados deben validarse numéricamente antes de usarse; la propia model card lo exige como condición de uso.
- La licencia Apache 2.0 está sujeta a los términos adicionales de la KernelBook Researcher Reciprocity License, Attachment A, que es una cláusula contractual exigible; al usar, copiar o redistribuir los pesos hay que aceptarla y transmitirla a terceros.
- Parte de los datos de entrenamiento deriva de GPU Mode KernelBook, lo que impone obligaciones adicionales de reciprocidad para investigadores.
- No se documentan sesgos conocidos, idiomas soportados ni comportamiento multilingüe.
- Riesgo de alucinación en la generación de código: los kernels pueden compilar pero producir resultados incorrectos, de ahí la necesidad de validación.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación independiente de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/halo-maxime-saad/umutima-20b
- Dataset de entrenamiento: https://huggingface.co/datasets/halo-maxime-saad/umutima-20b-data
- Licencia KernelBook: https://huggingface.co/halo-maxime-saad/umutima-20b/blob/main/KERNELBOOK-LICENSE
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
