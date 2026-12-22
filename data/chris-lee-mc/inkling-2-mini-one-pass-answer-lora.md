# chris-lee-mc/Inkling-2-Mini-One-Pass-Answer-LoRA

## Resumen

Inkling-2-Mini One-Pass Answer LoRA es un adaptador LoRA de investigacion publicado por el usuario chris-lee-mc sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Su proposito es mejorar la respuesta de un solo paso (una unica pasada hacia adelante, sin razonamiento escrito) en preguntas de opcion multiple, devolviendo unicamente la letra de la opcion elegida. El adaptador se entreno por autodestilacion: se ajusto para reproducir las respuestas que el propio modelo base genera cuando si dispone de una pasada de razonamiento, sin utilizar etiquetas doradas.

El interes practico del adaptador esta en el contexto de arquitecturas de cascada (cascade): se usa la respuesta rapida de un solo paso cuando el modelo muestra confianza suficiente y se escala a una pasada de razonamiento mas lenta y costosa cuando la confianza es baja. El adaptador modifica las 96 matrices de atencion del modelo base y viene acompanado de scripts para fusionarlo en memoria con MLX (Apple Silicon) y para cargarlo con PEFT en PyTorch. Se publica bajo licencia Apache-2.0 como investigacion independiente, sin afiliacion con Thinking Machines Lab.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el modelo base `thinkingmachines/Inkling-2-Mini`; modifica 96 matrices de atencion |
| Parametros totales | no disponible (adaptador LoRA; el repo ocupa 0.0 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el modelo base tiene configuracion `modelopt` de cuantizacion, ignorada al cargar con PEFT) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA aplicado sobre las 96 matrices de atencion del modelo base Inkling-2-Mini, que segun la model card es un modelo multimodal con pesos en bfloat16 (el script de MLX descarga el base con un tamano de 19.5 GB). El adaptador se fusiona en memoria y el script de MLX comprueba que las 96 matrices coincidan antes de continuar; no se guarda ningun modelo fusionado.

El entrenamiento fue por autodestilacion: el adaptador se ajusto para igualar las respuestas del propio modelo base tras su pasada de razonamiento (reasoning effort 0.7), sin etiquetas doradas. El objetivo concreto es la respuesta de un solo paso en formato de opcion multiple (una letra, en una sola pasada hacia adelante, sin razonamiento escrito). Las ejecuciones CUDA del estudio usaron torch 2.8.0+cu128, transformers 5.27.1, peft 0.22.0, `experts_implementation="grouped_mm"` y 3 pasadas de bucle (el valor por defecto del base). No se detalla el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Respuesta de un solo paso a preguntas de opcion multiple: devuelve una unica letra elegida en una sola pasada hacia adelante, sin razonamiento escrito.
- Salida con log-probabilidades por letra sobre todo el vocabulario (incluyendo las variantes `A` y ` A` del token), lo que permite calcular una puntuacion de confianza.
- Soporte de 2 a 10 opciones por pregunta.
- Pensado para enrutamiento por confianza en cascadas: respuesta rapida si la confianza es alta, escalado a la pasada de razonamiento si es baja.
- No incluye codigo para la cascada, el umbral de confianza ni la pasada de razonamiento; solo cubre la respuesta de un solo paso.
- Capacidades multilingues: no disponible.
- Capacidades de agente, tool calling, vision o audio: no descritas en la informacion disponible.

## Casos de uso

- Investigacion sobre cascadas de inferencia: usar el adaptador para obtener una respuesta rapida de un solo paso y decidir, a partir de la confianza calculada con las log-probabilidades por letra, si se escala a la pasada de razonamiento del modelo base.
- Evaluacion de enrutamiento por confianza: dividir las log-probabilidades por una temperatura ajustada en datos de desarrollo, aplicar softmax sobre las letras y tomar el maximo como confianza; permite calibrar umbrales propios.
- Experimentos de autodestilacion: reproducir el metodo de ajustar un adaptador para imitar las respuestas del modelo base tras razonar, sin etiquetas doradas.
- Clasificacion rapida de opcion multiple en entornos de investigacion: preguntas con 2 a 10 opciones en el formato de prompt del estudio (situacion o texto, pregunta y opciones A/B/C/D).
- Analisis de coste y latencia en pipelines de evaluacion: comparar la precision de una sola pasada frente a la pasada de razonamiento completa (en el conjunto sealed v4, 0.8333 frente a 0.9419 de precision de cascada con el razonamiento siempre activo).
- Reproduccion de resultados en Apple Silicon: usar el script `merge_mlx.py` para fusionar el adaptador en memoria y obtener log-probabilidades por letra en MLX.

## Benchmarks y rendimiento

| Prueba | Base | Adaptador | Observaciones |
|---|---|---|---|
| Precision de un solo paso, sealed v4 (n = 2,100) | 0.7614 | 0.8333 | Preguntas escritas por modelos de lenguaje |
| Precision de cascada con ~20% de escalado, sealed v4 | 0.8552 | 0.9143 | Usar siempre la pasada de razonamiento da 0.9419 |
| Precision de un solo paso, sealed v2 (n = 296) | 0.6926 | 0.8142 | No se cumplieron todos los objetivos preregistrados de cascada; exito global: falso |
| Test publico JevBench (n = 115) | 0.8522 | 0.8870 | El intervalo incluye cero: no se demuestra mejora |
| Opcion multiple general, agrupado (n = 3,000) | 0.8257 | 0.8280 | Se cumple el margen de no inferioridad: sin regresion general grande detectada |
| HellaSwag (n = 500) | 0.8680 | 0.8380 | Peor con el adaptador |

Advertencias del autor sobre estos datos: los conjuntos sealed comparten estilo con las preguntas de entrenamiento y las familias de preguntas de v4 tambien aparecen en el pool de entrenamiento, por lo que las ganancias grandes aplican a ese tipo de pregunta y no a opcion multiple en general. El 41% de las preguntas sealed v4 incumplio un limite preregistrado de solapamiento de texto con otras preguntas de evaluacion; sin ellas, la ganancia de cascada del adaptador baja de 0.0581 a 0.0328. En matematicas de texto libre (GSM8K, sin pasada de razonamiento) el adaptador puntua mucho mas alto, pero el autor aclara que esto no es evidencia de mejores matematicas.

## Requisitos de hardware

- El modelo base se descarga con un tamano de 19.5 GB (pesos en bfloat16); el adaptador en si ocupa 0.0 GB.
- Ruta MLX (Apple Silicon): el script `merge_mlx.py` fusiona el adaptador en memoria; probado con mlx 0.32.5, mlx-metal 0.32.5, mlx-vlm 0.8.4.
- Ruta PEFT (PyTorch): probada en CPU con torch 2.16.0, transformers 5.27.1 y peft 0.22.0; esta version no se ha probado en GPU.
- Las ejecuciones CUDA del estudio usaron torch 2.8.0+cu128 con `experts_implementation="grouped_mm"` y 3 pasadas de bucle.
- VRAM estimada, GPU recomendadas, latencia y throughput: no disponibles.
- Opciones de despliegue: carga con PEFT (`PeftModel.from_pretrained`) o fusion en memoria con MLX; no se mencionan vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini One-Pass Answer LoRA | Adaptador LoRA sobre Inkling-2-Mini (96 matrices de atencion) | no disponible | Ver tabla de benchmarks | Apache-2.0 | Hugging Face (repo `chris-lee-mc/...`) |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | Base en sealed v4: 0.7614 de un solo paso | no disponible | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es para despliegue general, decisiones criticas de seguridad, agentes ni uso de ordenador.
- No debe usarse con otro modelo base ni con otro formato de tarea distinto de los probados.
- Las ganancias grandes se observan en preguntas del estilo y familias del conjunto de entrenamiento, no en opcion multiple en general.
- El 41% de las preguntas sealed v4 incumplio el limite preregistrado de solapamiento de texto; sin ellas la ganancia de cascada cae de 0.0581 a 0.0328.
- En HellaSwag el adaptador empeora el resultado (0.8380 frente a 0.8680).
- En el conjunto sealed v2 no se cumplieron todos los objetivos preregistrados de cascada (exito global: falso).
- En JevBench publico el intervalo de mejora incluye cero.
- La mejora en GSM8K sin pasada de razonamiento no es evidencia de mejores matematicas.
- El repositorio no incluye codigo para la cascada, el umbral de confianza ni la pasada de razonamiento.
- Las log-probabilidades difieren entre CPU y CUDA (hasta 1.24), por lo que hay que reajustar cualquier umbral de confianza en el hardware propio.
- El cargador advierte que la configuracion `modelopt` de cuantizacion del base es desconocida y se ignora.
- Investigacion independiente, no afiliada ni respaldada por Thinking Machines Lab.
- Sesgos conocidos, riesgo de alucinacion y limitaciones de idioma: no disponibles en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/chris-lee-mc/Inkling-2-Mini-One-Pass-Answer-LoRA
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Revision del base citada en la model card: 5703cc202c340ac1bfcaa761345d5fd4cfc1d21c
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
