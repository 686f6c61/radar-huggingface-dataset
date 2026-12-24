# Mkartik-007/Qwen3-4B-Small-Model-Big-Maths

## Resumen

Qwen3-4B-Small-Model-Big-Maths es un ajuste fino del modelo Qwen3-4B de Qwen (Alibaba) desarrollado por el usuario Mkartik-007 para la hackathon "Small Model, Big Maths" de Overmind (octubre de 2026), donde obtuvo la cuarta posicion. El objetivo es mejorar el razonamiento aritmetico de un modelo pequeno (4.022 millones de parametros) sobre problemas matematicos escolares del conjunto GSM8K sin cambiar su arquitectura ni su tamano.

El entrenamiento combina tres tecnicas: ajuste LoRA sobre las respuestas correctas que el propio modelo genero, preferencias DPO construidas con pares de respuestas propias correctas e incorrectas, y un model soup que promedia tres variantes del ajuste. El resultado declarado por el autor es un 90,75 % en GSM8K frente al 86,96 % del Qwen3-4B original, con un coste de entrenamiento minimo y manteniendo la licencia Apache 2.0.

El modelo esta pensado para inferencia en formato de texto plano (no chat) y con ejemplos resueltos en el prompt. Es relevante como demostracion de que tecnicas de autoentrenamiento con datos generados por el propio modelo pueden aportar varios puntos de mejora en tareas acotadas sin necesidad de datasets etiquetados externos ni de modelos mayores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B) |
| Parametros totales | 4.022.468.096 (estructura identica a Qwen3-4B, LoRA fusionado) |
| Parametros activos | No es MoE |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; el autor sugiere `dtype="auto"`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-4B sin modificaciones estructurales: transformer denso con 4.022 millones de parametros. El ajuste se aplico con LoRA y los adaptadores se fusionaron posteriormente, por lo que el checkpoint final tiene exactamente el mismo numero de parametros que la base. No hay cambios de vocabulario, atencion ni mecanismos de decodificacion.

El proceso de entrenamiento tuvo tres fases. Primero, ajuste LoRA sobre respuestas generadas por el propio modelo que coincidian con la clave de respuestas de GSM8K; aproximadamente un 1,1 % de las filas usan la solucion oficial de GSM8K para preguntas que el modelo nunca acerto. Segundo, DPO sobre 3.153 pares de respuestas correctas e incorrectas del propio modelo. Tercero, un model soup: promedio de pesos de tres variantes (DPO, DPO con dos epocas y DPO seguido de GRPO). El conjunto de datos es openai/gsm8k (MIT). No se documenta el numero total de tokens de entrenamiento ni si se empleo RLHF adicional.

## Capacidades

- Generacion de texto y resolucion de problemas matematicos escolares de tipo GSM8K (operaciones aritmeticas de varios pasos, proporciones, porcentajes, reglas de tres sencillas).
- Razonamiento paso a paso en texto plano; el autor recomienda incluir ejemplos resueltos con formato `#### N` en el prompt.
- Salida numerica normalizada: con el formato de few-shot del test, la respuesta suele terminar en una linea `#### N`.
- Puede emitir razonamiento en formato conversacional, aunque con penalizacion de rendimiento (el autor reporta 67,8 % en formato chat para la variante DPO), por lo que no se recomienda como modelo de conversacion.
- Capacidades heredadas de Qwen3-4B (generacion general, codigo, tool calling) no han sido verificadas ni medidas en este ajuste; el autor advierte explicitamente que no hay evidencia de mejora fuera de GSM8K.
- No dispone de vision, audio ni capacidades multimodales.
- Uso principal en ingles; no se documenta soporte de otros idiomas.

## Casos de uso

- Generacion de problemas de matematicas escolares para docentes y plataformas educativas: dado un enunciado en texto, el modelo produce la resolucion paso a paso con el resultado final en formato `#### N`, lo que permite integrarlo en un pipeline de generacion de ejercicios con respuestas verificables automaticamente.
- Evaluacion comparativa de tecnicas de ajuste (LoRA + DPO + model soup): el repo incluye codigo y todas las respuestas guardadas del proceso, por lo que sirve como caso reproducible para investigar autoentrenamiento con datos propios a bajo coste.
- Construccion de datasets de razonamiento sintetico: el modelo puede generar trazas de trabajo para problemas donde la respuesta final se conoce, aprovechables como datos de entrenamiento para modelos mas pequenos o para filtrar ejemplos.
- Correccion asistida de ejercicios numericos: con few-shot y validacion estricta del patron `#### N`, se puede usar como componente de un corrector de respuestas donde el formato de salida se valida por codigo antes de aceptar el resultado.
- Base para experimentos de inferencia eficiente en un solo GPU consumer: al tener 4.022 millones de parametros y licencia Apache 2.0, es un punto de partida razonable para probar cuantizacion y despliegue en entornos locales sin restricciones legales.
- Punto de partida para ajustes adicionales en dominios matematicos especificos (algebra basica, proporciones, porcentajes): el checkpoint ofrece un sesgo de partida hacia el formato de resolucion paso a paso mas el resultado final, lo que reduce el numero de ejemplos necesarios para nuevos ajustes.

## Benchmarks y rendimiento

GSM8K test set (1.319 preguntas), cinco ejemplos resueltos en el prompt, decodificacion greedy, respuestas estrictas `#### N`, maximo 1.024 tokens nuevos, lm-eval 0.4.13:

| Modelo | Octubre 2026 | Re-chequeo 23 dic 2026 |
|---|---|---|
| Qwen3-4B original | 86,96 % | 86,96 % |
| + respuestas correctas propias (LoRA) | 87,87 % | 87,79 % |
| + DPO | 90,52 % | 90,52 % |
| + media de las tres variantes (modelo final) | 90,67 % | 90,75 % |

En el re-chequeo se corrigieron 83 preguntas y se rompieron 33 respecto a la evaluacion de octubre. La variante DPO intermedia obtuvo un 67,8 % en formato chat, principalmente por omitir la linea `####`; el modelo final no se probo en ese formato.

## Requisitos de hardware

- VRAM estimada para inferencia: 4.022 millones de parametros en fp16/bf16 supone del orden de 8 GB solo de pesos, mas memoria para KV cache y activaciones. En cuantizacion de 8 bits el peso ronda los 4 GB; en 4 bits, unos 2-3 GB. No hay datos de cuantizacion publicados por el autor, por lo que estas cifras son estimaciones por tamano.
- GPU recomendadas: H100, A100 40/80 GB o L40S para despliegues estandar; en bf16 cabe comodamente en una RTX 4090 (24 GB) o en una A10G.
- Cabe en GPU consumer: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB) en bf16, y en GPUs de 8-12 GB si se cuantiza a 4 u 8 bits.
- Opciones de despliegue: transformers (probado por el autor con `device_map="auto"` y `dtype="auto"`), TGI (etiqueta `text-generation-inference` en el repo), endpoints compatibles; llama.cpp/Ollama/vLLM no se han verificado en la informacion disponible, pero el formato safetensors de Qwen3 suele ser convertible.
- Latencia y throughput: no disponibles. En la evaluacion se limito a 1.024 tokens nuevos por pregunta con decodificacion greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen3-4B-Small-Model-Big-Maths | 4.022 M | No disponible | 90,75 % (few-shot, greedy) | Apache 2.0 | Repo HF del usuario (0 descargas) |
| Qwen3-4B | 4.022 M | Contexto Qwen3-4B (no detallado aqui) | 86,96 % mismo protocolo | Apache 2.0 | Modelo oficial Qwen |
| Variante DPO intermedia del mismo autor | 4.022 M | No disponible | 90,52 % | Apache 2.0 | Incluida en el model soup |
| Alternativas de 4B para matematicas (p. ej. Qwen2.5-Math-1.5B/7B, Llama-3.x 3B ajustados) | 1,5-7 B | Varia | No evaluadas con este protocolo | Variadas | No disponibles en la informacion proporcionada |

Los datos comparativos se limitan al eje GSM8K del propio autor; no hay comparaciones controladas con modelos externos en la model card.

## Limitaciones y advertencias

- Un unico benchmark (GSM8K, problemas cortos de palabras). No hay evidencia de mejora en otras tareas.
- El formato chat rinde mucho peor (67,8 % en la variante DPO, sin probar el modelo final), sobre todo por omitir la linea `#### N`. Usar siempre texto plano con ejemplos resueltos.
- Sesgo de evaluacion: se compararon unas 60 ejecuciones sobre 500 preguntas de practica reservadas, por lo que la mejor puntuacion de validacion se debe en parte a la suerte.
- La media de los tres modelos (model soup) no produjo una mejora medible en test, aunque el resultado final la incluye.
- Riesgo de alucinacion: puede escribir desarrollo confiado pero incorrecto; validar siempre las respuestas con criterio numerico o revision humana.
- Solo ingles; el autor no documenta capacidades multilingues.
- Tamano de republicacion: 8,1 GB en el repo (safetensors sin cuantizar).
- Licencia Apache 2.0 heredada de Qwen3-4B; incluida la atribucion correspondiente. GSM8K (OpenAI) esta bajo MIT.
- Repo con muy poca adopcion (0 descargas, 0 likes) y creado el 24 de diciembre de 2026: tratar como experimento de investigacion, no como modelo listo para produccion sin evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mkartik-007/Qwen3-4B-Small-Model-Big-Maths
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Codigo, respuestas guardadas y write-up: https://github.com/Kartik-007/small-model-big-maths
- Dataset: https://huggingface.co/datasets/openai/gsm8k
