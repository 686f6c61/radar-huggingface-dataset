# jjyaoao/how-agentic-calculator-grpo

## Resumen

how-agentic-calculator-grpo es un ajuste fino (finetune) del modelo Qwen2.5-1.5B-Instruct desarrollado por el usuario jjyaoao dentro del proyecto educativo how-agentic, en su capitulo 8 dedicado al entrenamiento con GRPO (Group Relative Policy Optimization) para el uso de herramientas. El modelo aprende una politica de invocacion de una calculadora externa: genera la llamada a la herramienta cuando la necesita y el host debe ejecutarla y devolver el resultado. No resuelve calculos por si mismo de forma fiable; su funcion es decidir cuando y como pedir ayuda a la herramienta.

Se trata de un transformer decoder-only de 1.777.088.000 parametros (aproximadamente 1,8 mil millones) con el mismo tokenizador y arquitectura que Qwen2.5-1.5B-Instruct, sobre el que se ha aplicado un entrenamiento de refuerzo con GRPO. El checkpoint publicado corresponde al paso 64, seleccionado sobre el conjunto de desarrollo, aunque el entrenamiento se detuvo en el paso 88. Es relevante como ejemplo reproducible y didactico de como el RL con recompensas verificables puede modificar el comportamiento de uso de herramientas en un modelo pequeno, y porque el propio autor documenta de forma honesta sus limitaciones metodologicas.

El modelo esta pensado para entornos de investigacion y educacion, no para produccion general. Su licencia Apache 2.0 y su tamano compacto lo hacen accesible en una sola GPU de consumo, y su interes principal radica en el estudio del entrenamiento agentico mas que en su rendimiento absoluto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 1.777.088.000 (aprox. 1,8 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-1.5B-Instruct, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizacion posible via herramientas externas) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct (commit 989aa7980e4cf806f80c7fef2b1adb7bc71aa306) |
| Libreria | transformers |
| Tamano del repositorio | 3,6 GB |
| Paso de entrenamiento publicado | 64 (entrenamiento detenido en el paso 88) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-1.5B-Instruct: un transformer decoder-only con atencion causal, normalizacion RMSNorm, activacion SwiGLU y embeddings de posicion rotatorios (RoPE). El modelo base fue entrenado por Alibaba con instrucciones y ajuste conversacional; este repositorio conserva esos pesos y aplica encima un ajuste con GRPO. El entrenamiento se realizo con el framework del capitulo 8 del proyecto how-agentic, cuyo codigo esta disponible en GitHub, y utiliza recompensas verificables basadas en el exito de la resolucion de tareas con la calculadora.

El checkpoint publicado no es un checkpoint nativo de entrenamiento: es un directorio de pesos de inferencia completo, sin estados del optimizador ni estructura `actor/`, por lo que no puede reanudar el entrenamiento. La seleccion del paso 64 se hizo sobre el conjunto de desarrollo, mientras que el entrenamiento se detuvo en el paso 88, lo que sugiere un posible sobreajuste posterior o un criterio de parada temprana. El autor indica que la evaluacion se hizo con una sola semilla y que los datos y la evaluacion tienen limitaciones documentadas en `evaluation.md`.

## Capacidades

- Generacion de texto conversacional en chino e ingles, heredada de Qwen2.5-1.5B-Instruct.
- Uso de herramienta externa: el modelo puede emitir una llamada a una calculadora cuando la tarea lo requiere.
- Razonamiento de varios pasos dentro de un bucle de herramientas: el host ejecuta la llamada y devuelve el resultado, y el modelo continua la conversacion.
- Adaptacion de formato de respuesta: al menos 17 de las mejoras observadas en la evaluacion incluyen ajuste del formato de la respuesta, no solo mejora del razonamiento.
- Capacidad de function calling limitada a la herramienta de calculadora definida en el experimento; no se documenta soporte generico de tool calling.
- No se documentan capacidades de vision, audio, modo thinking explicito ni agentes multi-herramienta.

## Casos de uso

- Investigacion educativa sobre RL con recompensas verificables: el modelo sirve como caso de estudio reproducible para analizar como GRPO modifica la politica de invocacion de herramientas en un modelo de 1,8 B, usando el codigo del capitulo 8 del repositorio how-agentic.
- Docencia en cursos de agentes y tool use: permite mostrar en una sola GPU el ciclo completo de generacion de llamada, ejecucion en el host y realimentacion del resultado, con una tarea acotada y medible.
- Evaluacion de pipelines de agentes: se puede integrar como componente de un bucle de herramientas para probar frameworks de orquestacion (por ejemplo, entornos de evaluacion propios) con un modelo pequeno y rapido.
- Experimentos de destilacion o comparacion de politicas: al compartir base con Qwen2.5-1.5B-Instruct, permite comparar directamente el comportamiento con y sin entrenamiento GRPO sobre la misma tarea.
- Prototipado de asistentes acotados a calculo: en un entorno controlado, el modelo puede gestionar conversaciones donde la aritmetica se delega a una calculadora externa y el modelo se limita a interpretar y presentar el resultado.
- Reproduccion de articulos y tutoriales: sirve para validar resultados publicados sobre GRPO en modelos pequenos, ya que el autor documenta el numero de aciertos antes y despues del ajuste (108/512 frente a 190/512).

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son los de la evaluacion propia del autor sobre 512 pruebas independientes:

| Metrica | Base (Qwen2.5-1.5B-Instruct) | how-agentic-calculator-grpo |
|---|---|---|
| Aciertos en 512 pruebas independientes | 108/512 | 190/512 |
| Casos que pasan de incorrecto a correcto | no disponible | 97 |
| Casos que pasan de correcto a incorrecto | no disponible | 15 |
| Mejoras que incluyen adaptacion de formato | no disponible | al menos 17 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor advierte que el incremento no puede atribuirse integramente a una mejora del razonamiento, ya que parte del mismo proviene de la adaptacion del formato de respuesta, y que el experimento usa una sola semilla.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 3,6 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 6-8 GB.
- Cuantizacion a 8 bits: alrededor de 2 GB de pesos; a 4 bits: alrededor de 1 GB, aunque no se publican pesos cuantizados en el repositorio.
- GPU recomendadas: cualquier GPU de consumo con 8 GB o mas (RTX 3060, 4060, 4070, 4090) es suficiente para fp16; A100 o H100 no son necesarias para este tamano.
- Despliegue: transformers (`AutoTokenizer.from_pretrained` y `AutoModelForCausalLM.from_pretrained`), con soporte declarado para text-generation-inference y endpoints compatibles; tambien es viable en llama.cpp u Ollama si se generan pesos GGUF, aunque no se proporcionan en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota de integracion: el modelo no ejecuta la calculadora por si mismo; el host debe implementar el bucle de herramientas y devolver los resultados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| how-agentic-calculator-grpo | 1,8 B | no disponible | GRPO sobre Qwen2.5-1.5B-Instruct | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 tokens (segun documentacion de Qwen; no confirmado en esta ficha) | SFT + preferencias | Apache 2.0 | Hugging Face |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens (segun documentacion de Qwen) | SFT + preferencias | Apache 2.0 (Qwen license en algunas variantes) | Hugging Face |
| SmolLM2-1.7B-Instruct | 1,7 B | 8.192 tokens (segun documentacion de Hugging Face) | SFT + DPO | Apache 2.0 | Hugging Face |

La comparacion de rendimiento con estas alternativas no esta disponible: el unico dato publicado es la evaluacion propia sobre 512 pruebas de calculadora, que no es comparable con benchmarks estandar. El modelo se distingue de sus alternativas por el entrenamiento GRPO especifico para uso de herramientas, no por capacidades generales superiores.

## Limitaciones y advertencias

- El modelo no calcula de forma fiable por si mismo: depende de que el host ejecute la herramienta y devuelva el resultado; una generacion de texto aislada no invoca la calculadora.
- El checkpoint publicado no sirve para reanudar el entrenamiento: no incluye estados del optimizador ni el directorio `actor/` requerido por el flujo de entrenamiento.
- Evaluacion con una sola semilla y sobre un unico conjunto de 512 pruebas; el autor reconoce limitaciones en los datos y en la evaluacion, documentadas en `evaluation.md`.
- Parte del incremento de aciertos (al menos 17 casos) se debe a adaptacion del formato de respuesta, no a mejora del razonamiento; no debe interpretarse como una mejora general de capacidad.
- Se observan 15 casos de regresion (de correcto a incorrecto), lo que indica que el ajuste no es monotonicamente mejor que la base.
- Idiomas limitados a chino e ingles; no se documenta soporte de castellano.
- Riesgo de alucinacion en la interpretacion de resultados y en conversaciones fuera del dominio de la calculadora, dado el tamano reducido del modelo.
- No apto para produccion general ni para tareas fuera del experimento educativo; el proyecto how-agentic es material didactico.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct tiene sus propios terminos que conviene revisar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jjyaoao/how-agentic-calculator-grpo
- Repositorio del proyecto how-agentic: https://github.com/jjyaoao/how-agentic
- Codigo del experimento (capitulo 8, calculadora GRPO): https://github.com/jjyaoao/how-agentic/tree/main/code/chapter08/8-1_calculator_grpo
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
