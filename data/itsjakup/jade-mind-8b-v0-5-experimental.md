# itsjakup/JADE-Mind-8B-v0.5-experimental

## Resumen

JADE-Mind-8B v0.5 experimental es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3-8B, desarrollado por Jakup Ymeraj en JADE, un estudio de IA, datos e ingenieria con sede en Tirana. El adaptador se ha entrenado para dos objetivos concretos: reducir la longitud de los razonamientos en tareas de programacion en Python y ciencia de datos, y responder en albanes cuando el usuario escribe en albanes.

El problema que aborda es el coste computacional de los modos de razonamiento extendido: Qwen3-8B en modo thinking consume una media de 4349 tokens de razonamiento frente a 0 en modo sin thinking, lo que encarece la inferencia. El adaptador reduce esa media un 68%, hasta 1373 tokens, manteniendo una tasa de tareas resueltas de 97/160, aunque no supera a una poda manual del modo thinking del modelo base (103/160).

Es relevante como ejemplo transparente de publicacion experimental: el autor documenta los criterios fijados de antemano y reconoce que dos de los tres no se cumplieron, incluyendo pruebas McNemar exactas que muestran ausencia de significacion estadistica en las diferencias de precision. Es una release de investigacion, no un modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3-8B |
| Parametros totales | no disponible (adaptador LoRA; r = 16, alpha = 32) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen3-8B) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante el entrenamiento; inferencia en fp16 evaluada |
| Idiomas soportados | Ingles (en) y albanes (sq) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio PEFT; tamano del repo 0.2 GB) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen3-8B mediante LoRA con rango 16 y alpha 32, entrenado en QLoRA 4-bit NF4 sobre una unica GPU Kaggle T4. La perdida se calcula unicamente sobre los tokens de razonamiento y de respuesta, no sobre el prompt. El dataset de tareas se selecciona de nvidia/OpenCodeInstruct (CC BY 4.0): cada solucion de referencia se volvio a ejecutar contra sus pruebas, se eliminaron casi duplicados y las tareas similares a HumanEval o MBPP.

El proceso de generacion de datos fue el siguiente: Qwen3-8B produjo sus propios razonamientos y respuestas, y solo se conservaron las respuestas que pasaron las pruebas (491 de 994 tareas de entrenamiento). Cada razonamiento correcto se recorto al 25%, 40%, 55% o 75% de su longitud, manteniendo el recorte mas corto del que al menos 2 de 2 respuestas nuevas pasaban las pruebas. Aproximadamente una quinta parte de las tareas se tradujo al albanes con Qwen3-8B, con comprobaciones automaticas de idioma, nombres y numeros. No hay informacion sobre el numero de tokens totales de entrenamiento, la composicion completa del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Generacion de codigo Python autocontenido: funciones unitarias con pruebas ocultas como criterio de evaluacion.
- Razonamiento reducido: media de 1373 tokens de razonamiento frente a 4349 de Qwen3-8B en modo thinking, una reduccion del 68%.
- Conversacion multilingue: respuesta en albanes a prompts en albanes en 51 de 52 casos evaluados, frente a 29 de 52 de Qwen3-8B con thinking.
- Salida en ingles y albanes (etiquetas de idioma en y sq).
- Modo thinking obligatorio: el adaptador se entreno y evaluo unicamente con `enable_thinking=True`; no hay datos de su comportamiento en modo sin thinking.
- Tareas de ciencia de datos y estadistica basica sobre listas y estructuras de datos (medianas, operaciones con datos).
- No hay informacion disponible sobre tool calling, function calling, uso en agentes, vision, audio u otras modalidades.

## Casos de uso

- Generacion de funciones Python en pipelines internos: el adaptador produce funciones autocontenidas con un coste de razonamiento un 68% menor que el modelo base en modo thinking, adecuado para entornos donde el presupuesto de tokens de salida es limitado.
- Asistentes en albanes para equipos de desarrollo: el modelo responde en albanes de forma consistente (51/52 en la evaluacion) frente a las derivas al ingles de Qwen3-8B con thinking, lo que lo hace util para herramientas internas en comunidades albanoparlantes.
- Evaluaciones academicas reproduccion: el autor publica los criterios fijados de antemano y las pruebas estadisticas (McNemar exacto), por lo que sirve como material para estudiar la reduccion de cadenas de razonamiento con metricas de precision por token.
- Prototipado de tareas de estadistica descriptiva: media, mediana y transformaciones de listas en Python, el dominio exacto de las tareas de entrenamiento (OpenCodeInstruct).
- Extraccion de codigo de referencia en entornos con GPU limitada: al ser un adaptador PEFT de 0.2 GB sobre Qwen3-8B, se puede cargar la base en fp16 (o cuantizada) y montar el adaptador, reduciendo el almacenamiento frente a un checkpoint completo.
- Docencia de programacion con explicaciones breves: el razonamiento acortado puede servir para generar explicaciones paso a paso mas concisas que las del base con thinking, siempre que se valide el codigo generado con pruebas.

## Benchmarks y rendimiento

160 tareas retenidas, puntuadas ejecutando pruebas unitarias ocultas, motor vLLM en fp16, una respuesta muestreada por tarea.

| Modelo / modo | Pruebas superadas | Ingles | Albanes | Codigo | Ciencia de datos | Media de tokens de razonamiento | Respuestas en albanes a prompts en albanes |
|---|---|---|---|---|---|---|---|
| Qwen3-8B, sin thinking | 94/160 (58.8%) | 68/108 | 26/52 | 57/80 | 37/80 | 0 | 52/52 |
| Qwen3-8B, thinking | 105/160 (65.6%) | 79/108 | 26/52 | 53/80 | 52/80 | 4349 | 29/52 |
| Qwen3-8B, thinking cortado a 1401 tokens | 103/160 (64.4%) | 75/108 | 28/52 | 56/80 | 47/80 | 1373 | 21/52 |
| JADE-Mind-8B v0.5 | 97/160 (60.6%) | 71/108 | 26/52 | 55/80 | 42/80 | 1373 | 51/52 |

Pruebas de McNemar exactas para v0.5: frente a thinking, p = 0.18; frente al corte plano, p = 0.31; frente a sin thinking, p = 0.74. Ninguna diferencia es estadisticamente significativa con 160 tareas. La re-evaluacion en una segunda maquina cambio una tarea, de forma igual para las tres ramas con thinking, y no altero las conclusiones.

| Criterio fijado de antemano | Resultado |
|---|---|
| Razonamiento como maximo el 60% de la longitud de Qwen3 | Cumplido (32%) |
| Perdida de como maximo 5 tareas frente a Qwen3 con thinking | No cumplido (8 perdidas) |
| Mas tareas resueltas que un corte plano de la misma longitud media | No cumplido (97 frente a 103) |

Para los 52 prompts en albanes, v0.5 respondio en albanes 51 veces, frente a 29 de Qwen3 con thinking (McNemar exacto p < 0.001); las otras 23 respuestas de Qwen3 fueron en ingles. Qwen3 sin thinking siempre respondio en albanes.

## Requisitos de hardware

- VRAM estimada de inferencia: no disponible en la informacion proporcionada. Al ser un adaptador LoRA sobre Qwen3-8B, el requisito dominante es el del modelo base en fp16 o cuantizado; el adaptador en si ocupa 0.2 GB.
- GPU recomendadas: no disponibles como recomendacion del autor; el entrenamiento se realizo en una GPU Kaggle T4 con QLoRA 4-bit NF4. No se especifican recomendaciones para inferencia.
- Encaje en GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: vLLM (utilizado en la evaluacion en fp16); carga mediante PEFT y Transformers con el codigo de ejemplo de la model card (`from peft import PeftModel`). No hay datos sobre soporte en llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; si se conoce el coste en tokens de razonamiento (1373 de media frente a 4349, reduccion del 68%).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado en la evaluacion comun (160 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JADE-Mind-8B v0.5 | Adaptador LoRA sobre 8B | no disponible | 97/160 (60.6%) | Apache 2.0 | Hugging Face (PEFT) |
| Qwen3-8B, thinking | 8B | no disponible | 105/160 (65.6%) | Apache 2.0 | Hugging Face (base) |
| Qwen3-8B, thinking con corte a 1401 tokens | 8B | no disponible | 103/160 (64.4%) | Apache 2.0 | Configuracion, no checkpoint |
| Qwen3-8B, sin thinking | 8B | no disponible | 94/160 (58.8%) | Apache 2.0 | Hugging Face (base) |

No se han publicado comparaciones con otros modelos fuera de la familia Qwen3-8B en la informacion disponible.

## Limitaciones y advertencias

- La calidad del albanes es limitada: el texto de entrenamiento en albanes lo escribio Qwen3-8B con errores gramaticales y de vocabulario, y los prompts de prueba en albanes son traducciones automaticas. El adaptador responde en albanes, pero no mejora la calidad de escritura.
- El acortamiento probablemente fue demasiado agresivo: ciencia de datos es el ambito con mayor perdida frente a thinking completo (42/80 frente a 52/80).
- Evaluacion pequena: 160 tareas de la misma fuente que el entrenamiento (sin solapamiento), una respuesta muestreada por tarea, sin benchmarks publicos como HumanEval.
- Alcance estrecho: funciones Python autocontenidas; el codigo generado puede ser incorrecto y debe probarse antes de usarlo.
- No supera al modelo base: 97/160 frente a 105/160 con thinking; el autor recomienda usar Qwen3-8B con tope de razonamiento si solo importa la precision por token.
- Requiere `enable_thinking=True`: no hay datos sobre su comportamiento en modo sin thinking.
- La model card incluye la etiqueta think en su ejemplo de extraccion de la respuesta; el adaptador se evaluo generando esa etiqueta.
- Licencia Apache 2.0 compatible con uso comercial, pero las tareas de entrenamiento provienen de OpenCodeInstruct con licencia CC BY 4.0 y exigen atribucion a NVIDIA.
- Es una release experimental de investigacion, sin garantia de estabilidad ni de generalizacion fuera del dominio de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/itsjakup/JADE-Mind-8B-v0.5-experimental
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
