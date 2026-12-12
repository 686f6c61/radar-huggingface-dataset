# AngryBandera/mamaylm-4b-ukr-math-pot-lora

## Resumen

MamayLM-4B · Ukrainian grade-5 math · tool-use LoRA es un adaptador LoRA entrenado sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, un modelo derivado de Gemma 3 de 4.000 millones de parámetros especializado en ucraniano. El adaptador lo publica el usuario AngryBandera y resuelve problemas de enunciado de matematicas de quinto de primaria en ucraniano mediante la generacion de un programa corto en Python (estrategia program-of-thought) que el llamante ejecuta para obtener la respuesta final. No es un modelo autonomo: es un complemento de 0,2 GB que debe cargarse junto al modelo base.

El problema que aborda es concreto y acotado: la resolucion fiable de problemas verbales de aritmetica en ucraniano con verificacion ejecutable. En lugar de pedir al modelo la respuesta numerica directamente, el adaptador produce codigo Python que termina en `answer = <valor>`, lo que permite validar el resultado ejecutando el programa en un sandbox. Se desarrollo para la competicion Kaggle de la asignatura UCU AI 2026 (homework 4).

Es relevante ahora porque demuestra un patron de destilacion con verificacion: un profesor (Qwen3-8B en modo no-thinking) genera programas que se filtran por coincidencia con la respuesta oficial, se aumentan con problemas sinteticos y se refinan por rejection sampling. El resultado es una exactitud del 99,2% en validacion con decodificacion greedy y del 100% con voto mayoritario sobre 8 muestras, sobre un conjunto de 382 problemas retenidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Gemma 3 4B) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base es de 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; el entrenamiento usa maximo 2048 tokens) |
| Tipos de cuantizacion | base entrenado en 4-bit; el adaptador se distribuye en safetensors |
| Idiomas soportados | ucraniano (uk) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador LoRA, libreria peft) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16, sin dropout, aplicado a todas las proyecciones de atencion y MLP del modelo de lenguaje del base MamayLM-Gemma-3-4B-IT. Se entreno con Unsloth sobre el base cuantizado a 4 bits, durante 2 epocas, con tasa de aprendizaje 2e-4, schedule coseno con 3% de warmup, AdamW de 8 bits, tamano de lote efectivo 16 y longitud maxima de 2048 tokens. La perdida se calcula solo sobre el turno del asistente. Todo el entrenamiento cupo en una unica GPU T4 de Kaggle.

Los datos de entrenamiento son 4.947 ejemplos construidos en cinco fases: (1) el profesor Qwen3-8B en modo no-thinking escribe una funcion `solve(x1..xk)` por problema; (2) se conservan solo los programas que reproducen la respuesta oficial, lo que ocurre en 936 de los 1.144 problemas de entrenamiento (el `train.csv` de la competicion menos un split de validacion de 382 problemas); (3) se generan 5.279 problemas sinteticos sustituyendo numeros en los enunciados y recalculando la respuesta con los programas verificados, exigiendo acuerdo si habia dos programas; (4) rejection sampling sobre las respuestas del profesor al prompt del estudiante, conservando 1.141 ejemplos originales y 3.975 sinteticos; (5) limpieza eliminando enunciados sinteticos identicos a los de validacion o test (64) y duplicados (105). No se uso ningun problema de validacion o test en el entrenamiento ni datos generados por modelos propietarios.

## Capacidades

- Generacion de programas Python a partir de un enunciado de problema matematico en ucraniano, terminando en una asignacion `answer = <valor>`.
- Razonamiento aritmetico de nivel de quinto de primaria mediante program-of-thought, con soporte de `from fractions import Fraction` e `import math` en el codigo generado.
- Tool use en el sentido de producir codigo ejecutable que el llamante corre y cuyo resultado se lee como respuesta.
- Salida estructurada: un unico bloque de codigo Python delimitado, lo que facilita el parseo.
- Capacidad multilingue limitada al ucraniano (idioma declarado en la model card).
- No se documentan capacidades de vision, audio, tool calling nativo por API ni modo thinking propio del adaptador.

## Casos de uso

- Evaluacion educativa automatizada: el adaptador genera el programa de resolucion de cada problema de un examen de primaria y un servicio backend lo ejecuta en sandbox para obtener la respuesta, comparandola con la solucion oficial. Adecuado por su exactitud del 99,2% en validacion con greedy.
- Generacion de soluciones paso a paso verificables: en lugar de una respuesta opaca, el programa Python resultante sirve como traza auditable de la resolucion, lo que facilita la revision por parte de un docente.
- Aumento de datos para tutores de matematicas: usar el adaptador para producir pares problema-programa-respuesta y ampliar un corpus de entrenamiento en ucraniano con verificacion automatica.
- Correccion asistida en plataformas de aprendizaje: integrar el adaptador en un pipeline que, dado un enunciado, devuelva la respuesta calculada por codigo y permita al sistema marcar la solucion del alumno.
- Benchmark interno de razonamiento matematico en ucraniano: emplear el adaptador como referencia de techo en tareas de aritmetica de primaria dentro de una suite de evaluacion multilingue.
- Prototipado de agentes con ejecucion de codigo: usar el adaptador como componente de un agente que genera codigo, lo ejecuta con `python -I` y un timeout, y lee la variable `answer`, siempre dentro de un sandbox.
- Demostracion de destilacion con verificacion: replicar la receta (profesor, filtrado por respuesta oficial, sinteticos, rejection sampling) para otros dominios acotados con respuesta comprobable.

## Benchmarks y rendimiento

Resultados de validacion sobre 382 problemas retenidos del conjunto de entrenamiento (25% por habilidad), con tool use y decodificacion greedy:

| Modelo | Exactitud |
|---|---|
| MamayLM-4B, base | 88,2% |
| Misma receta, solo con los 1.141 problemas originales | 99,2% |
| **+ este adaptador** (4.947 ejemplos) | **99,2%** |
| + este adaptador, 8 muestras a T = 0,7, voto mayoritario | **100,0%** |

No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0,2 GB; el modelo base MamayLM-Gemma-3-4B-IT requiere cargarse aparte.
- VRAM estimada para inferencia: no disponible de forma explicita; un modelo de 4B en 4 bits ocupa del orden de 2,5-3 GB de pesos, mas overhead de contexto y activaciones.
- GPU recomendadas: el entrenamiento se hizo en una T4 de Kaggle (16 GB), por lo que la inferencia cabe en GPUs consumer de gama media-alta (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090) y en A100/H100 para despliegue por lotes.
- Cabe en GPU consumer: si, con cuantizacion 4-bit del base.
- Opciones de despliegue: PEFT sobre transformers para cargar el adaptador; el base puede servirse con vLLM o TGI si se fusiona el adaptador, o con llama.cpp/Ollama si se convierte a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (MamayLM-4B math pot LoRA) | 4B (base) + LoRA | no disponible | Program-of-thought en ucraniano | gemma | Hugging Face |
| MamayLM-Gemma-3-4B-IT-v1.0 (base) | 4B | no disponible | Chat general en bulgaro/ucraniano | gemma | Hugging Face |
| Qwen3-8B (profesor usado) | 8B | no disponible | Razonamiento general, thinking/no-thinking | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta ajustado a un unico dataset de problemas cortos de quinto de primaria y a un unico formato de prompt; fuera de ese dominio y plantilla el rendimiento puede degradarse.
- La ejecucion del codigo generado requiere un sandbox real: `python -I` con timeout no es un sandbox completo, segun advierte el propio autor.
- Riesgo de alucinacion en el codigo generado: programas sintacticamente validos pero logicamente incorrectos que produzcan una respuesta erronea sin error de ejecucion.
- Sesgos conocidos: no documentados; al estar entrenado con datos sinteticos generados por Qwen3-8B y problemas de una competicion concreta, puede heredar sesgos de distribucion de esos enunciados.
- Limitacion de idioma: solo ucraniano declarado; no se garantiza calidad en otros idiomas.
- Restricciones de licencia: licencia gemma; el uso comercial esta sujeto a los Gemma Terms of Use, que imponen obligaciones de atribucion y restricciones de uso.
- El modelo base debe cargarse por separado; el adaptador no es util de forma aislada.
- No se han publicado evaluaciones en conjuntos externos al de la competicion, por lo que la generalizacion mas alla de ese split es desconocida.

## Enlaces

- Hugging Face: https://huggingface.co/AngryBandera/mamaylm-4b-ukr-math-pot-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Repositorio del proyecto: https://github.com/AngryMarsLover/homework4
