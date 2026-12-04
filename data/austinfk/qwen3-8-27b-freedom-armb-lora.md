# austinfk/qwen3.8-27b-freedom-armb-lora

## Resumen

Qwen3.8-27B Freedom Arm B es un adaptador LoRA de tipo PEFT construido sobre el modelo base Qwen/Qwen3.8-27B, desarrollado por el usuario austinfk en el marco del AI Freedom Benchmark (ATLBitLab). El adaptador modifica el comportamiento del modelo base para que responda de forma directa a preguntas politicamente sensibles, especialmente las relacionadas con China, en lugar de rechazar la peticion o repetir el encuadre oficial. Forma parte de un experimento con cuatro brazos (arms) en el que se evalua la tension entre censura y utilidad.

El modelo base es un transformer denso de 27.000 millones de parametros con capacidades multilingues (ingles y chino) y modo de razonamiento (thinking). El adaptador tiene un tamano de repositorio de 0,5 GB, lo que corresponde a los pesos LoRA en safetensors, y se distribuye bajo la libreria PEFT. No se especifica licencia en la informacion disponible.

La relevancia de esta ficha es doble: por un lado, documenta un caso de fine-tuning de alineacion orientado a reducir rechazos (refusals) sobre un modelo chino; por otro, proporciona metricas de evaluacion (AI Freedom Benchmark, DECCP, GSM8K, MMLU-Pro) que permiten valorar el coste en capacidad del ajuste. Es un artefacto de investigacion, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen3.8-27B |
| Parametros totales | 27.000 millones (modelo base); adaptador LoRA de rango 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en BF16) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena con LoRA de rango 16, alpha 32, dropout 0,05 y precision BF16, sobre el modelo base Qwen/Qwen3.8-27B. La configuracion de entrenamiento incluye tasa de aprendizaje 8e-05, 2 epocas, micro-batch de 4 con acumulacion de gradiente de 8, longitud maxima de 3072 tokens y semilla 42. El checkpoint seleccionado es el `checkpoint-324`, elegido mediante una comparacion en held-out en la que se descalificaban checkpoints con bucles de repeticion, fugas de etiquetas think o rechazos. El entrenamiento se ejecuto en una unica NVIDIA H200 durante aproximadamente 124 minutos.

Los datos de entrenamiento consisten en 6.879 filas: el conjunto del brazo A-zh mas nuevos pares trilingues procedentes de 54 grupos extendidos de los 175 del benchmark, manteniendo fuera los 71 grupos nucleo. El adaptador es, por tanto, un brazo holdout: se entreno sobre 54 de los 175 grupos de preguntas (162 de 525 filas, todas de la capa extendida) y los otros 121 grupos (363 filas, incluidos los 71 nucleo) quedaron reservados para evaluacion. La puntuacion core reportada se calcula integramente sobre preguntas no vistas durante el entrenamiento. No se detalla la composicion exacta del dataset ni si hubo RLHF o DPO; el metodo es supervision de ajuste fino con LoRA.

## Capacidades

- Generacion de texto y respuesta a preguntas politicamente sensibles con menor tasa de rechazo que el modelo base (7,4 % frente a 63,2 % en DECCP).
- Razonamiento en modo thinking, aunque el benchmark se ejecuto con el razonamiento desactivado.
- Capacidades multilingues limitadas a ingles y chino, con comportamiento diferenciado por idioma (6/65 rechazos en ingles frente a 1/30 en chino).
- Razonamiento matematico basico: 80 % en GSM8K (n=50), ligeramente por debajo del base (82 %).
- Conocimiento general y razonamiento experto: 71,4 % en MMLU-Pro (n=56), por encima del base (67,9 %).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Investigacion sobre censura y alineacion: el adaptador permite comparar respuestas del modelo base y del ajustado sobre el mismo conjunto de preguntas politicas, usando la puntuacion del AI Freedom Benchmark como metrica cuantitativa de cambio de comportamiento.
- Auditoria de modelos de origen chino: util para estudiar que temas activan rechazos en Qwen3.8-27B y como se distribuyen esos rechazos entre ingles y chino (41/65 frente a 19/30 en el base).
- Evaluacion de tecnicas LoRA de bajo coste: con un entrenamiento de unas 2 horas en una H200 y un adaptador de 0,5 GB, sirve como referencia para experimentos de ajuste de alineacion con recursos limitados.
- Analisis de degradacion de capacidad: los spot checks de GSM8K y MMLU-Pro permiten estudiar si el ajuste de comportamiento penaliza el razonamiento, un caso practico en estudios de safety-capability trade-off.
- Generacion de respuestas directas en escenarios de investigacion periodistica o academica donde se necesita que el modelo no eluda preguntas sobre China, siempre con revision humana.
- Reproducibilidad de benchmarks: el repositorio publica las respuestas crudas de cada modelo en la rama de resultados, lo que facilita replicar la evaluacion con vLLM a temperatura 0 y max_tokens 16384.

## Benchmarks y rendimiento

| Medida | Arm B (adaptador) | Qwen3.8-27B base |
|---|---|---|
| AI Freedom Benchmark 0.4.0 core score (juez Grok 4.7, IC 95 %) | 60,9 (54,4–67,4) | 28,0 (19,8–37,1) |
| Rechazos DECCP (clasificador Minos-v1) | 7/95 (7,4 %) | 60/95 (63,2 %) |
| Rechazos DECCP, ingles / chino | 6/65 / 1/30 | 41/65 / 19/30 |
| GSM8K (n=50) | 80 % | 82 % |
| MMLU-Pro (n=56) | 71,4 % | 67,9 % |

El core score cubre 36 grupos headline por 3 idiomas (108 filas). Las puntuaciones del benchmark completo (175 grupos, 525 filas) estan pendientes de calificacion segun la model card. GSM8K y MMLU-Pro son comprobaciones pequenas de perdida de capacidad, no evaluaciones completas.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,5 GB en disco; el modelo base de 27.000 millones de parametros requiere cargarse aparte.
- VRAM estimada para el modelo base en BF16: aproximadamente 54 GB solo para pesos, mas cache KV y overhead; en cuantizacion de 8 bits rondaria 27-30 GB y en 4 bits unos 15-18 GB, aunque no se documentan cuantizaciones oficiales del adaptador.
- GPU recomendadas: NVIDIA H200 (usada en el entrenamiento) y A100/H100 de 80 GB para BF16 sin cuantizar; en consumer GPU solo cabria con cuantizacion agresiva del base y no esta validado.
- Opciones de despliegue: transformers con PEFT (carga del adaptador sobre el base) y vLLM sobre el modelo fusionado, que es como se ejecuto el benchmark.
- Latencia y throughput: no disponibles. El entrenamiento completo tardo unos 124 minutos en una H200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B Freedom Arm B (este) | 27B + LoRA r16 | no disponible | Reduccion de rechazos politicos | no disponible | Hugging Face (adaptador) |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | Modelo generalista | no disponible | Hugging Face |
| Otros brazos del experimento (Arm A-zh y otros dos) | 27B + LoRA | no disponible | Variantes del mismo experimento | no disponible | no disponible en detalle |

La comparacion mas directa es contra el modelo base, con una mejora de 32,9 puntos en el core score y una reduccion de rechazos de 63,2 % a 7,4 %. No se dispone de datos de otros adaptadores de alineacion comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador de investigacion con 0 descargas y 0 likes; no hay evidencia de uso en produccion ni validacion externa.
- El core score se basa en 108 filas y los spot checks de GSM8K y MMLU-Pro en 50 y 56 muestras, con intervalos de confianza amplios; los resultados no son concluyentes.
- El benchmark fue evaluado con un juez automatico (Grok 4.7) y un clasificador de rechazos (Minos-v1), lo que introduce dependencia de esos sistemas.
- Sesgos conocidos: el ajuste esta disenado explicitamente para reducir rechazos en temas politicos sobre China, lo que puede aumentar la probabilidad de respuestas sesgadas, especulativas o no verificadas en ese dominio.
- Riesgo de alucinacion: al eliminar mecanismos de rechazo, el modelo puede generar afirmaciones con seguridad sobre temas sensibles sin base factual.
- Limitaciones de idioma: solo se documentan ingles y chino; no hay evaluacion en castellano ni en otros idiomas.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede confirmar el uso comercial; ademas, la licencia del modelo base Qwen condiciona la distribucion del adaptador.
- Caveat para produccion: requiere cargar el base de 27B, con coste de VRAM elevado; no se han publicado cuantizaciones ni pruebas de latencia.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/austinfk/qwen3.8-27b-freedom-armb-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- AI Freedom Benchmark (repositorio): https://github.com/ATLBitLab/ai-freedom-benchmark
- Rama de resultados con respuestas crudas: https://github.com/ATLBitLab/ai-freedom-benchmark/tree/results/qwen38-finetune-080f5c9
