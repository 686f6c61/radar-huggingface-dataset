# chris-lee-mc/Inkling-2-Mini-One-Pass-Answer-LoRA

## Resumen

Inkling-2-Mini One-Pass Answer LoRA es un adaptador LoRA de investigación publicado por el usuario chris-lee-mc sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Su objetivo es mejorar la respuesta en un solo pase (one-pass) a preguntas de opción múltiple: el modelo elige una letra en una única pasada hacia delante, sin generar razonamiento escrito. El adaptador se entrenó mediante autodestilación, igualando las respuestas que el propio modelo base produce tras un pase de razonamiento, sin utilizar etiquetas oro.

El adaptador está pensado para investigación sobre cascadas de inferencia: se usa la respuesta rápida cuando el modelo muestra confianza y se escalan las preguntas difíciles a un pase de razonamiento más lento. En el conjunto sellado v4 (n = 2.100), la precisión one-pass pasa de 0,7614 (base) a 0,8333 (adaptador), y la precisión de cascada con aproximadamente un 20 % de escalado sube de 0,8552 a 0,9143. El adaptador se distribuye con licencia Apache-2.0 como lanzamiento de investigación independiente, no afiliado ni respaldado por Thinking Machines Lab.

Es relevante ahora porque documenta de forma transparente tanto las ganancias como los límites del enfoque: el autor advierte que las mejoras se concentran en el estilo de preguntas de entrenamiento, que no debe usarse para despliegue general ni decisiones críticas, y que las probabilidades de letra no deben interpretarse como probabilidades de eventos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el transformer del modelo base `thinkingmachines/Inkling-2-Mini`; el adaptador modifica 96 pesos de atención |
| Parametros totales | No disponible (adaptador LoRA; tamano del repo 0,0 GB); el modelo base descargado ocupa 19,5 GB |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se fusiona en memoria con el modelo base; el material menciona precision 16-bit para el merge en MLX) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria PEFT); scripts de fusion para MLX en Apple silicon |

## Arquitectura y entrenamiento

El adaptador es un LoRA PEFT que se aplica sobre `thinkingmachines/Inkling-2-Mini` y modifica 96 pesos de atención. Se entrenó por autodestilación: el objetivo era que la respuesta one-pass (una letra, en una única pasada) coincidiera con la respuesta que el propio modelo base genera después de su pase de razonamiento, sin etiquetas oro. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se usaron RLHF o DPO.

El flujo de uso incluye la aplicación de la plantilla de chat con esfuerzo de razonamiento 0.0 y el prefijo de respuesta `<|message_model|><|content_text|>`, la fusión del adaptador en los 96 pesos de atención en memoria con comprobación de coincidencia, y la salida de una línea JSON con la log-probabilidad por letra (sobre todo el vocabulario, sumando variantes `A` y ` A`) y la letra más probable, aceptando de 2 a 10 opciones. La confianza usada en el estudio se obtiene dividiendo las log-probabilidades por una temperatura ajustada con preguntas de desarrollo, aplicando softmax sobre las letras y tomando el máximo; el autor recomienda ajustar temperatura y umbral con datos propios y en la misma precisión que en uso, porque fusionar en 16-bit puede desplazar la probabilidad de una opción de forma apreciable.

## Capacidades

- Respuesta one-pass a preguntas de opción múltiple: elige una letra en una única pasada hacia delante, sin razonamiento escrito.
- Manejo de entre 2 y 10 opciones por pregunta en el formato probado (`question.txt` con situación, pregunta, opciones A/B/... y la instrucción "Answer with the letter only.").
- Cálculo de log-probabilidad por letra sobre todo el vocabulario (incluidas las variantes `A` y ` A`), útil para estimar confianza mediante softmax con temperatura ajustada.
- Integración en esquemas de cascada: respuesta rápida cuando la confianza es alta y escalado a un pase de razonamiento para preguntas difíciles.
- Conmutación entre adaptador y base sobre un mismo modelo cargado en MLX (activar y desactivar el adaptador en memoria).
- Capacidades no disponibles o no documentadas: tool calling, function calling, agentes, razonamiento multi-paso, multilingüismo, visión, audio o modo de razonamiento extendido. El autor indica explícitamente que no es para despliegue general, decisiones de seguridad crítica, agentes ni uso de ordenador.

## Casos de uso

- Investigación en cascadas de inferencia: usar la respuesta one-pass del adaptador como filtro rápido y escalar a un pase de razonamiento cuando la confianza cae por debajo de un umbral; en el conjunto sellado v4 la cascada con ~20 % de escalado alcanza 0,9143 frente a 0,8552 del base.
- Evaluación de opción múltiple en investigación académica: aplicar el adaptador a bancos de preguntas en el formato probado (situación, pregunta y entre 2 y 10 opciones) para medir precisión one-pass y comparar con el modelo base.
- Ajuste de calibración de confianza: recoger log-probabilidades por letra, ajustar una temperatura con preguntas de desarrollo y derivar umbrales de escalado en un pipeline propio.
- Ahorro de cómputo en servidores de evaluación: sustituir el pase de razonamiento por la respuesta one-pass en la mayoría de las preguntas, reservando el pase lento para una minoría, siempre que el dominio coincida con el estilo de entrenamiento.
- Experimentos de autodestilación reproducible: usar el adaptador como referencia para estudiar la destilación sin etiquetas oro y comparar metodologías de adaptación LoRA sobre el modelo base.
- Prototipado en Apple silicon: emplear los scripts MLX para fusionar el adaptador en memoria, activarlo y desactivarlo sobre un único modelo cargado y validar el comportamiento antes de integrar en un pipeline mayor.
- Análisis de degradación por dominio: comparar el rendimiento del adaptador frente al base en tareas generales de opción múltiple (por ejemplo HellaSwag), donde se observa una pérdida (0,8680 base frente a 0,8380 adaptador en n = 500).

## Benchmarks y rendimiento

| Test | Base | Adaptador | Notas |
|---|---|---|---|
| One-pass accuracy, sealed v4 (n = 2.100) | 0,7614 | 0,8333 | Preguntas escritas por modelos de lenguaje |
| Cascada a ~20 % de escalado, sealed v4 | 0,8552 | 0,9143 | Usar siempre el pase de razonamiento da 0,9419 |
| One-pass accuracy, sealed v2 (n = 296) | 0,6926 | 0,8142 | Los objetivos pre-registrados de cascada no se cumplieron del todo; exito global: falso |
| JevBench test publico (n = 115) | 0,8522 | 0,8870 | Intervalo incluye cero: no se demuestra mejora |
| Opcion multiple general, agrupado (n = 3.000) | 0,8257 | 0,8280 | Se cumple el margen de no inferioridad: no se detecta regresion general grande |
| HellaSwag (n = 500) | 0,8680 | 0,8380 | Peor con el adaptador |
| HellaSwag, otras 2.000 preguntas (anadido 2026-12-23) | 0,8495 | 0,8410 | Perdida menor; el intervalo incluye cero. Peor cuando cada pregunta se lee en ambos ordenes de opciones |

## Requisitos de hardware

- El modelo base descargado ocupa 19,5 GB; el adaptador en si es un LoRA de tamano de repo 0,0 GB y se fusiona en los 96 pesos de atención en memoria.
- El flujo documentado es para Apple silicon con MLX (probado con Python 3.12.16, mlx 0.32.5, mlx-metal 0.32.5, mlx-vlm 0.8.4, transformers 5.27.1, tokenizers 0.23.3, safetensors 0.8.0, numpy 2.5.5, huggingface_hub 2.7.0); se recomienda fijar `mx.set_cache_limit(2 * 1024**3)` para evitar que la memoria crezca en ejecuciones largas.
- No se dispone de datos de VRAM estimada para GPU NVIDIA ni de recomendaciones de GPU concretas (A100, H100, RTX 4090, etc.).
- Opciones de despliegue no disponibles: no se documentan vLLM, llama.cpp, Ollama ni TGI; el repositorio incluye scripts MLX (`merge_mlx.py`) para fusionar el adaptador y conmutarlo sobre un modelo cargado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento one-pass (sealed v4) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini One-Pass Answer LoRA (adaptador) | Adaptador LoRA sobre el base (96 pesos de atención) | No disponible | 0,8333 | Apache-2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini (base) | No disponible (descarga de 19,5 GB) | No disponible | 0,7614 | No disponible en la informacion | Hugging Face |
| Inkling-2-Mini Typed Answer LoRA (seguimiento del mismo autor) | Adaptador LoRA | No disponible | Probabilidades mas cercanas en problemas de probabilidad y toxicidad, pero demasiado groseras como probabilidades exactas; el adaptador One-Pass sigue siendo la opcion mejor probada para cascadas | Apache-2.0 | Hugging Face |

No se dispone de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los conjuntos sellados comparten el estilo de las preguntas de entrenamiento y las familias de preguntas de v4 tambien aparecen en el pool de entrenamiento: las ganancias grandes son para ese tipo de pregunta, no para opcion multiple en general.
- El 41 % de las preguntas selladas v4 incumplio un limite pre-registrado de solapamiento de texto con otras preguntas de evaluacion; sin ellas, la ganancia de cascada del adaptador baja de 0,0581 a 0,0328.
- En matematicas en texto libre (GSM8K, sin pase de razonamiento) el adaptador puntua mucho mas alto, pero el autor advierte que esto no es evidencia de mejores matematicas.
- La confianza indica cuan seguro esta el modelo de su letra; las probabilidades de letra no deben usarse como probabilidad de que ocurra un evento.
- Los objetivos pre-registrados de cascada para el conjunto sealed v2 no se cumplieron en su totalidad (exito global: falso).
- En HellaSwag el adaptador empeora el resultado (0,8680 base frente a 0,8380 adaptador en n = 500; 0,8495 frente a 0,8410 en otras 2.000 preguntas, con intervalo que incluye cero).
- El repositorio solo cubre la respuesta one-pass: no incluye codigo para la cascada, el umbral de confianza ni el pase de razonamiento.
- Fusionar el adaptador en 16-bit puede desplazar la probabilidad de una opcion de forma apreciable; hay que ajustar temperatura y umbral en la misma precision que en uso.
- No debe usarse para despliegue general, decisiones de seguridad critica, agentes ni uso de ordenador, ni con otro modelo base o formato de tarea distinto de los probados.
- Licencia Apache-2.0: permite uso comercial, pero el lanzamiento es de investigacion independiente y no esta afiliado ni respaldado por Thinking Machines Lab.
- Idiomas soportados y sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/chris-lee-mc/Inkling-2-Mini-One-Pass-Answer-LoRA
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Adaptador de seguimiento Typed Answer LoRA: https://huggingface.co/chris-lee-mc/Inkling-2-Mini-Typed-Answer-LoRA
