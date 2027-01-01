# DevShams/pidgin-qwen-0.5b

## Resumen

Pidgin Qwen 0.5B es un ajuste fino (fine-tuning) del modelo Qwen2.5-0.5B-Instruct de Alibaba, entrenado por el usuario DevShams para responder en nigerian pidgin. Se trata de un proyecto de aprendizaje en su primera version (v1) que parte de un modelo base de 494 millones de parametros y lo adapta mediante un conjunto de datos muy reducido de 643 pares de pregunta y respuesta.

El modelo resuelve un problema concreto: conseguir respuestas conversacionales en pidgin nigeriano, un idioma de contacto ampliamente hablado en Nigeria pero con escasos recursos de IA. El ajuste se realizo en una unica epoca sobre una GPU T4 gratuita de Google Colab, lo que da una idea del caracter experimental y ligero del proyecto.

Es relevante para desarrolladores interesados en modelos muy pequenos para entornos con recursos limitados y en experimentos de adaptacion linguistica de bajo coste. Sin embargo, la model card advierte explicitamente de alucinaciones, errores de interpretacion de saludos y jerga, y ausencia de memoria conversacional, por lo que su uso en produccion es muy limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen2 (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen2.5-0.5B-Instruct, no especificada en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | pcm (nigerian pidgin) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 2.0 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning completo del modelo Qwen2.5-0.5B-Instruct, un transformer denso de 494.032.768 parametros. No se ha introducido ninguna modificacion arquitectonica ni se ha empleado una arquitectura hibrida o MoE; se mantienen los pesos y la estructura originales del modelo base.

El entrenamiento se realizo con 643 pares de pregunta y respuesta: 633 filtrados del dataset Bytte-AI/Pidgin-QandA-data-samples (licencia CC BY 4.0) y 10 ejemplos adicionales introducidos por el autor. Se entreno una unica epoca con el optimizador AdamW y una tasa de aprendizaje de 2e-5 sobre una GPU T4 gratuita de Colab. No se menciona el uso de RLHF, DPO ni tecnicas de refuerzo adicionales. La perdida de validacion sobre 70 pares reservados paso de 5.005 antes del ajuste a 1.562 despues.

## Capacidades

- Generacion de texto conversacional en nigerian pidgin.
- Respuesta a preguntas generales con el prompt de formato indicado ("Answer for Nigerian Pidgin.").
- Hereda del modelo base Qwen2.5-0.5B-Instruct la capacidad subyacente de chat e instrucciones, aunque la model card solo valida el comportamiento en pidgin.
- En una pequena prueba manual de 10 preguntas, el modelo respondio 9 en pidgin (frente a 0 antes del ajuste).
- No se documenta soporte de tool calling, function calling, agentes ni capacidades multimodales.
- No se documenta modo de razonamiento especial ni etiquetas think.

## Casos de uso

- Prototipos de atencion al cliente en pidgin nigeriano: se podria usar para generar respuestas basicas de saludo o preguntas habituales, siempre que no se requiera precision factual y se supervise la salida.
- Experimentos academicos de adaptacion linguistica de bajo coste: sirve como ejemplo reproducible de fine-tuning sobre un modelo de menos de 500 millones de parametros con datos de 643 pares.
- Generacion de datos sinteticos en pidgin: puede ayudar a producir borradores de pares pregunta-respuesta que luego sean revisados manualmente antes de incorporarlos a un dataset mayor.
- Demostraciones interactivas con recursos minimos: al tratarse de un modelo de 0.5B, puede desplegarse en portatiles o maquinas sin GPU dedicada para mostrar capacidades conversacionales en pidgin.
- Evaluacion de sesgos y alucinaciones linguisticas: el propio autor documenta fallos concretos (confusion entre malaria como virus cuando en realidad es parasitaria, definicion erronea de "affar" como comida), lo que permite usarlo como caso de estudio en analisis de errores.
- Integracion en chatbots educativos de idioma: como apoyo para familiarizar a hablantes con respuestas basicas en pidgin, con advertencias claras de que las respuestas pueden ser imprecisas.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son los resultados del ajuste, obtenidos por el propio autor con conjuntos de evaluacion muy pequenos:

| Metrica | Antes del ajuste | Despues del ajuste |
|---|---|---|
| Perdida de validacion (70 pares reservados) | 5.005 | 1.562 |
| Respuestas en pidgin (5 preguntas de 10) | 0 | 9 |
| Respuestas correctas (de 5) | 2 | 3 |

El autor aclara que las dos ultimas filas provienen de un test manual muy pequeno. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: para un modelo de 494 millones de parametros en FP32/BF16 se situa alrededor de 1 a 2 GB; en cuantizaciones de 4 y 8 bits puede bajar a menos de 1 GB, aunque la model card no especifica las cuantizaciones disponibles.
- GPU recomendadas: el modelo se entreno en una T4 de Colab, lo que indica que una GPU de gama media o incluso de gama baja es suficiente. Tambien puede ejecutarse en CPU para pruebas.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con al menos 2 a 4 GB de VRAM (por ejemplo, GTX 1650, RTX 3050 o superiores), aunque esto no esta verificado en la model card.
- Opciones de despliegue: al ser un modelo Qwen2 en formato safetensors, es compatible con frameworks como vLLM, Transformers, TGI y Ollama (previa conversion a GGUF si se desea), aunque la model card no documenta configuraciones concretas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pidgin Qwen 0.5B (este) | 494.032.768 | No disponible | pcm | apache-2.0 | Hugging Face (DevShams) |
| Qwen2.5-0.5B-Instruct (base) | 494.032.768 | No disponible en la info facilitada | Multilingue (segun Qwen) | apache-2.0 | Hugging Face (Qwen) |
| Otros fine-tunings de pidgin de ~0.5B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos ni de otros modelos especificos de pidgin nigeriano en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo alucina hechos: la model card cita que afirmo que la malaria es causada por un virus cuando en realidad es un parasito.
- Confusion con saludos y jerga: describio "affar" (un saludo) como una comida nigeriana.
- No mantiene memoria de mensajes anteriores: la conversacion no retiene contexto entre turnos en el diseno documentado.
- Desempeno limitado en respuestas correctas: solo 3 de 5 en el test manual.
- Requiere prompt especifico: hay que anadir "Answer for Nigerian Pidgin." al final de cada pregunta para obtener respuestas en pidgin.
- Uso desaconsejado en dominios sensibles: el autor advierte explicitamente de no usarlo para salud, dinero, legal o cualquier consejo serio.
- Licencia apache-2.0: permite uso comercial, pero dado el estado experimental y las alucinaciones documentadas, se recomienda supervision humana.
- Proyecto de aprendizaje v1: sin garantias de estabilidad, mantenimiento ni calidad de datos suficiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DevShams/pidgin-qwen-0.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset utilizado: https://huggingface.co/datasets/Bytte-AI/Pidgin-QandA-data-samples
