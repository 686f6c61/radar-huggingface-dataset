# KaplyshOlha/MamayLM-Gemma-3-4B-uk-math5-lora

## Resumen

MamayLM-Gemma-3-4B-uk-math5-lora es un adaptador LoRA entrenado sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, un modelo de instrucciones en ucraniano derivado de la familia Gemma 3 de Google con 4 mil millones de parametros. El adaptador esta desarrollado por KaplyshOlha en el contexto de la asignatura UCU AI 2026 (Homework 4) y su objetivo concreto es resolver problemas de matematicas verbales de quinto grado en ucraniano.

El modelo no responde directamente con el resultado numerico: genera un plan breve y un programa en Python que almacena el resultado en la variable `answer`; despues, el programa se ejecuta y su valor devuelto se toma como respuesta final. Este enfoque de razonamiento asistido por codigo (tool use) reduce los errores aritmeticos frente a la generacion directa de texto.

Es relevante como ejemplo de especializacion ligera mediante PEFT: con un adaptador de apenas 0,2 GB se mejora la precision de un modelo base de 4B en una tarea concreta y en un idioma de recursos limitados como el ucraniano, manteniendo la licencia Gemma y un coste de entrenamiento muy bajo (una sola GPU NVIDIA T4).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador LoRA sobre modulos de atencion de lenguaje y MLP |
| Parametros totales | 4B en el modelo base; el adaptador LoRA es de rango 16 (tamano del repo 0,2 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite las cuantizaciones habituales de Gemma 3) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre MamayLM-Gemma-3-4B-IT-v1.0, un modelo de la familia Gemma 3 (transformer decoder-only) ajustado para instrucciones en ucraniano. El entrenamiento usa LoRA con rango r=16, alpha=32, dropout 0, aplicado a los modulos de atencion de lenguaje y MLP. Se realizaron 2 epocas con learning rate 2e-4, scheduler coseno, batch efectivo de 8x2, AdamW de 8 bits y precision float16 en una unica NVIDIA T4. La perdida se calcula solo sobre la respuesta del asistente.

Los datos de entrenamiento combinan 1218 problemas del split de entrenamiento del dataset Kmit Math 5 (CC BY 4.0, excluyendo las filas de validacion) con 570 problemas sinteticos generados mediante plantillas Python con respuestas calculadas exactamente. Las soluciones fueron generadas por el modelo profesor Qwen/Qwen3-4B-Instruct-2507 (modo sin razonamiento) con un prompt few-shot de uso de herramientas; solo se conservaron aquellas cuyo codigo ejecutado devolvia la respuesta de referencia (pasada greedy y hasta 4 muestras a T=0.8 para los fallos). El entrenamiento se realizo con Unsloth.

## Capacidades

- Resolucion de problemas de matematicas verbales de quinto grado en ucraniano mediante generacion de plan y codigo Python.
- Generacion de codigo Python orientado a calculo aritmetico, con la salida almacenada en la variable `answer`.
- Razonamiento en dos pasos: plan textual seguido de programa ejecutable (estilo tool use).
- Capacidades heredadas del modelo base MamayLM-Gemma-3-4B-IT-v1.0: generacion de texto e instrucciones en ucraniano.
- Soporte de tool calling: el flujo de inferencia depende de la ejecucion externa del codigo generado.
- Capacidades multilingues limitadas al ucraniano segun la model card.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Tutoria de matematicas escolares en ucraniano: el modelo genera un plan pedagogico y un programa que resuelve el problema, lo que permite mostrar al alumno tanto el razonamiento como el resultado verificado por ejecucion.
- Evaluacion automatizada de ejercicios de primaria: integrado en una plataforma de correccion, el adaptador resuelve problemas verbales de quinto grado y devuelve la respuesta numerica tras ejecutar el codigo, con una precision de validacion del 100 % en el split reportado.
- Generacion de datasets sinteticos de matematicas: el modelo puede producir pares problema-solucion en ucraniano cuyo resultado se valida ejecutando el codigo, util para aumentar corpus educativos en idiomas de recursos limitados.
- Ensenanza de programacion basica: los planes y programas generados sirven como ejemplos de descomposicion de un problema en pasos y traduccion a Python para estudiantes principiantes.
- Asistente de refuerzo en aplicaciones educativas offline: al ser un adaptador de 0,2 GB sobre un modelo de 4B, puede desplegarse en infraestructura modesta para escuelas o entornos con conectividad limitada.
- Investigacion en PEFT y adaptacion linguistica: sirve como referencia reproducible de como un LoRA de rango 16 entrenado en una T4 mejora una tarea concreta sobre un modelo base multilingue pequeno.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card corresponden a la precision sobre un split de validacion fijo (20 % de train.csv estratificado por habilidad, semilla 42, 306 problemas):

| Configuracion | Precision |
|---|---|
| base_mamay_tool_fewshot | 0,8627 |
| sft_train_synth | 1,0000 |
| sft_train_synth_sc5 | 1,0000 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 4B en float16 requiere aproximadamente 8-10 GB de VRAM; en cuantizacion de 8 bits, en torno a 5-6 GB; en 4 bits, alrededor de 3-4 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: NVIDIA T4 (usada en el entrenamiento), A100 o H100 para mayor throughput; RTX 4090 y RTX 3090 son suficientes para inferencia en float16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM en cuantizacion de 8 o 4 bits; en float16 se recomienda 12 GB o mas.
- Opciones de despliegue: el adaptador es compatible con PEFT y puede cargarse sobre el modelo base con Transformers; para servicio de produccion se puede usar vLLM o TGI tras fusionar el adaptador con el modelo base. No se documenta soporte directo en llama.cpp u Ollama para el adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada. El flujo de inferencia incluye la ejecucion externa del codigo Python generado, lo que anade latencia adicional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MamayLM-Gemma-3-4B-uk-math5-lora (este) | 4B + LoRA r=16 | no disponible | Matematicas verbales en ucraniano con generacion de codigo | gemma | Hugging Face (adaptador) |
| INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 | 4B | no disponible | Instrucciones generales en ucraniano | gemma | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | no disponible | Instrucciones generales multilingues, usado como profesor | no disponible en la informacion | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada; la unica comparacion publicada es la precision de validacion del adaptador frente al modelo base con few-shot (1,0000 frente a 0,8627).

## Limitaciones y advertencias

- El adaptador esta especializado exclusivamente en problemas de matematicas de quinto grado en ucraniano; su uso fuera de ese dominio puede degradar el comportamiento del modelo base.
- La precision del 100 % se ha medido en un split de validacion derivado del propio dataset de entrenamiento y con problemas sinteticos generados por plantillas; no garantiza generalizacion a problemas reales fuera de esa distribucion.
- El flujo depende de la ejecucion de codigo Python generado por el modelo, lo que introduce riesgos de seguridad si se ejecuta sin sandbox y posibles fallos si el codigo no termina correctamente o no define `answer`.
- Riesgo de alucinacion inherente a los modelos de 4B, especialmente en problemas con enunciados ambiguos o fuera de la plantilla entrenada.
- Idiomas soportados limitados al ucraniano segun la model card; el rendimiento en castellano u otros idiomas no esta documentado.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de la licencia Gemma de Google, que impone restricciones y obligaciones de atribucion; debe revisarse antes de un despliegue en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; se trata de un trabajo academico sin validacion externa conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KaplyshOlha/MamayLM-Gemma-3-4B-uk-math5-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset Kmit Math 5 (CC BY 4.0): no disponible enlace directo en la informacion proporcionada
- Repositorio del homework (src/hw4lib.py): no disponible enlace directo en la informacion proporcionada
