# ertghiu256/qwen3-4b-deepdistill

## Resumen

Qwen3-4B-DeepDistill es un ajuste fino supervisado (SFT) del modelo Qwen3-4B-Thinking-2507, desarrollado por el usuario independiente ertghiu256. El objetivo declarado es reforzar el comportamiento de asistente general y el razonamiento del modelo base mediante una mezcla de datos destilados de modelos mayores (DeepSeek V4 Pro, Qwen3.8 Flash Next Distill y dos variantes de GLM). Se distribuye bajo licencia Apache-2.0 y esta pensado para inferencia local, experimentacion y generacion de texto de proposito general.

El modelo conserva la arquitectura transformer densa del Qwen3-4B original, con 4.022.468.096 parametros totales segun los pesos en safetensors, y mantiene la plantilla de chat del modelo base con modo de razonamiento y cuatro niveles de esfuerzo (`none`, `low`, `normal`, `high`). El repositorio ocupa 8,1 GB y se publica en formato safetensors para la libreria transformers.

Es relevante principalmente como checkpoint experimental: el propio autor indica que el entrenamiento se detuvo en el paso 600 y que debe considerarse un checkpoint temprano, no una ejecucion completa. No hay benchmarks estandarizados publicados ni datos de descargas o adopcion significativos (4 descargas, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Thinking-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la configuracion de entrenamiento usa secuencias de 8.192 tokens) |
| Tipos de cuantizacion | no disponible (el modelo base se entreno desde una variante bnb-4bit de Unsloth; el repo publica safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Thinking-2507, un transformer denso de 4B parametros de la familia Qwen3 con modo de razonamiento explicito. El ajuste fino se realizo mediante SFT sobre una mezcla de datos destilados con asignaciones objetivo de 10.645 muestras: 6.500 de Tachibana4 DeepSeek V4 Pro, 2.000 de Qwen3.8 Flash Next Distill, 2.000 de GLM 5.2 General Distill y 145 de GLM 5.4 Reasoning 145x. El autor advierte que estas cifras son asignaciones del constructor del dataset y no garantizan el numero final de muestras retenidas.

La configuracion de entrenamiento fija un maximo de 6.144 tokens de razonamiento y 8.192 tokens de secuencia total. Los ejemplos de razonamiento se clasificaron en los cuatro niveles de esfuerzo segun el texto de razonamiento retenido. El entrenamiento se ejecuto con Unsloth y TRL, partiendo de la variante `unsloth/Qwen3-4B-Thinking-2507-unsloth-bnb-4bit`, y se detuvo en el paso 600, por lo que es un checkpoint temprano. No se documentan tecnicas adicionales como RLHF, DPO o decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo thinking y cuatro niveles de esfuerzo (`none`, `low`, `normal`, `high`), que son senales de comportamiento aprendidas y no limites estrictos de tokens.
- Seguimiento de instrucciones en tareas rutinarias y algunos problemas de razonamiento estructurado, segun las pruebas manuales del autor.
- Retencion de contexto multi-turno (probada informalmente por el desarrollador).
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado de forma explicita; el modo thinking permite cadenas de razonamiento, pero sin garantias de propagacion de restricciones complejas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no soportadas (modelo de texto).

## Casos de uso

- Experimentacion local con modelos de razonamiento de 4B: util para comparar el efecto del SFT sobre el modelo base en un entorno de desarrollo con una sola GPU consumer, dado el tamano de 4B parametros.
- Prototipado de asistentes conversacionales: la plantilla de chat con niveles de esfuerzo permite ajustar el estilo de respuesta (desde `none` hasta `high`) segun la tarea, sin cambiar de modelo.
- Generacion de texto de proposito general en local: adecuado para borradores, resumenes y reescritura en flujos donde la verificacion humana es posible y no se requiere precision factual critica.
- Pruebas de investigacion sobre destilacion de razonamiento: la mezcla de datasets destilados y la clasificacion por niveles de esfuerzo sirven como caso de estudio para reproducir o analizar pipelines de SFT.
- Evaluacion de robustez ante instrucciones conflictivas: el autor documenta debilidades en esta area, por lo que el modelo puede usarse como caso de prueba en investigacion sobre alineacion y seguimiento de restricciones.
- Educacion y demos de razonamiento paso a paso: el modo thinking permite mostrar cadenas de razonamiento en entornos controlados, siempre con advertencia sobre posibles errores factuales.
- No recomendado como unico sistema en decisiones medicas, legales, financieras o de seguridad, ni en escenarios que requieran informacion actualizada sin recuperacion externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados en la informacion disponible. El autor solo reporta pruebas manuales informales que cubren razonamiento cotidiano, casos limite, seguimiento de instrucciones, retencion de contexto multi-turno, fiabilidad factual, razonamiento avanzado y puzzles logicos, sin cifras ni comparaciones cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomiendan 10-12 GB o mas.
- VRAM estimada en cuantizacion 8 bits: en torno a 4-5 GB de pesos; en 4 bits, en torno a 2,5-3 GB, con margen adicional para contexto.
- GPU recomendadas: A100, H100 o L40S para despliegue de produccion; RTX 4090, RTX 3090 o RTX 4080 para uso local en fp16; GPUs consumer de 8 GB (RTX 3060 Ti, RTX 4060) viables solo con cuantizacion.
- Cabe en GPU consumer: si, en cuantizacion 4 u 8 bits; en fp16 requiere GPUs de gama alta con al menos 12-16 GB.
- Opciones de despliegue: transformers (formato nativo del repo), text-generation-inference (etiqueta `text-generation-inference`), vLLM y llama.cpp/Ollama previa conversion a GGUF (no se publican pesos GGUF en el repositorio).
- Latencia y throughput: no disponibles; dependen del hardware, la cuantizacion y la longitud de la cadena de razonamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-4B-DeepDistill | 4,02B | no disponible | Apache-2.0 | SFT temprano (paso 600) sobre Qwen3-4B-Thinking-2507; sin benchmarks publicados |
| Qwen3-4B-Thinking-2507 (base) | 4B | no disponible en la informacion | Apache-2.0 | Modelo oficial de Qwen Team con modo thinking; referencia directa del ajuste |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | no disponible en la informacion | MIT (segun el modelo original) | Alternativa de razonamiento destilado de menor tamano, mas ligera en hardware |
| Phi-4-mini-reasoning | ~3,8B | no disponible en la informacion | MIT (segun el modelo original) | Modelo de razonamiento de tamano comparable de Microsoft; datos no verificados en esta ficha |

La comparativa se limita a parametros y licencia; no hay datos de rendimiento publicados para el modelo DeepDistill que permitan una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Checkpoint temprano: el entrenamiento se detuvo en el paso 600, por lo que el modelo no representa una ejecucion completa y su calidad puede ser inferior a la de un SFT finalizado.
- Precision factual y geografica debil, segun las propias pruebas del autor; riesgo de alucinacion en datos concretos.
- Dificultades con instrucciones conflictivas y propagacion de restricciones logicas complejas.
- Recomendaciones y datos actuales pueden estar desactualizados; requiere recuperacion o busqueda web para informacion fresca.
- Los niveles de esfuerzo de razonamiento son senales de comportamiento, no garantizan longitudes fijas ni respuestas correctas.
- Diferencias de cuantizacion y runtime pueden alterar la calidad de salida.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingue equilibrado.
- Licencia Apache-2.0 declarada en el repo, pero el autor recomienda revisar de forma independiente los terminos del modelo base y de los datasets de entrenamiento.
- No usar como unica base para decisiones medicas, legales, financieras o de seguridad critica.
- Adopcion practicamente nula (4 descargas, 0 likes): sin validacion comunitaria ni issues documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ertghiu256/qwen3-4b-deepdistill
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Variante base usada para el entrenamiento: https://huggingface.co/unsloth/Qwen3-4B-Thinking-2507-unsloth-bnb-4bit
- Qwen3 Technical Report (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
- Unsloth (framework de entrenamiento): https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
