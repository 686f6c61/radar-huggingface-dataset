# davidheineman/r1-1.5b-reuse-sum-pseudo-euclidean-unlimited-questions

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, publicado por el usuario davidheineman bajo la etiqueta de investigacion "science-of-rl-data". No se trata de un modelo entrenado desde cero, sino de un ajuste fino ligero orientado a un experimento de reutilizacion de datos en aprendizaje por refuerzo, concretamente sobre una tarea interna denominada "Sum pseudo euclidean" con un banco de preguntas ilimitado.

El adaptador se entrena sobre 4.096 respuestas y se presenta como "teacher" final dentro de una posible cadena de destilacion o generacion de datos sinteticos. Su interes es fundamentalmente metodologico: sirve para estudiar como influye la reutilizacion de datos y la generacion de preguntas infinitas en el entrenamiento con RL sobre un modelo pequeno de razonamiento de 1.500 millones de parametros.

Dado que el modelo base es DeepSeek-R1-Distill-Qwen-1.5B, hereda la arquitectura transformer decoder-only de Qwen2 con 1.500 millones de parametros y una ventana de contexto de 32.768 tokens (segun las especificaciones publicas del modelo base). El adaptador en si ocupa aproximadamente 0,1 GB en el repositorio, lo que corresponde a los pesos LoRA en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con adaptador LoRA |
| Parametros totales | 1.500 millones (modelo base); el adaptador LoRA anade un subconjunto de parametros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base DeepSeek-R1-Distill-Qwen-1.5B) |
| Tipos de cuantizacion | no disponible en la model card; el modelo base admite cuantizacion a 8 y 4 bits mediante herramientas estandar (GGUF, bitsandbytes) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only de la familia Qwen2 con 1.500 millones de parametros, destilado por DeepSeek a partir de su modelo R1 para tareas de razonamiento. El ajuste se realiza mediante LoRA (Low-Rank Adaptation) gestionado con la libreria PEFT, de modo que solo se entrenan las matrices de bajo rango anadidas a determinadas capas, manteniendo congelados los pesos originales.

Segun la model card, el entrenamiento se llevo a cabo con aprendizaje por refuerzo (tag "reinforcement-learning") sobre 4.096 respuestas y con un pool de preguntas "ilimitado" (infinite-question pool) para la tarea "Sum pseudo euclidean". No se detalla la composicion del dataset, el numero de tokens de entrenamiento, el algoritmo de RL empleado (PPO, GRPO, DPO u otro) ni la funcion de recompensa. Tampoco se especifican hiperparametros de LoRA como el rango, el alpha o las capas objetivo. La model card no menciona innovaciones tecnicas adicionales mas alla del propio esquema de reutilizacion de datos.

## Capacidades

- Generacion de texto y razonamiento paso a paso, heredados del modelo base DeepSeek-R1-Distill-Qwen-1.5B, que emplea etiquetas think para el razonamiento explicito.
- Resolucion de problemas matematicos y de razonamiento logico dentro del dominio de la tarea de entrenamiento ("Sum pseudo euclidean").
- Generacion de datos sinteticos o respuestas de "teacher" para procesos de destilacion, segun el proposito declarado del adaptador.
- Capacidades multilingues: no disponibles de forma explicita en la model card; las del modelo base no se documentan aqui.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente para este adaptador.
- Modo thinking: heredado del modelo base mediante etiquetas think.

## Casos de uso

- Investigacion en ciencia de datos de RL: el adaptador sirve como referencia para reproducir experimentos sobre reutilizacion de datos y generacion infinita de preguntas en tareas de razonamiento con modelos pequenos.
- Generacion de datos de entrenamiento (teacher): puede emplearse para producir respuestas etiquetadas en la tarea "Sum pseudo euclidean" que alimenten el entrenamiento de modelos mas pequenos o de etapas posteriores.
- Estudio de destilacion: al ser un adaptador LoRA sobre un modelo destilado, permite analizar como se transfiere el comportamiento de razonamiento a traves de cadenas de destilacion.
- Evaluacion comparativa de tecnicas de RL: util para contrastar el efecto de la reutilizacion de datos frente a otros esquemas de entrenamiento con recompensa.
- Prototipado de razonamiento matematico ligero: sobre hardware modesto, el modelo base de 1.500 millones permite experimentar con problemas aritmeticos y de suma en entornos de investigacion.
- Reproducibilidad academica: al publicarse como adaptador PEFT con script de carga explicito, facilita la verificacion de resultados por parte de otros investigadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB en precision FP16 para el modelo base de 1.500 millones de parametros, mas una cantidad marginal para el adaptador LoRA (0,1 GB).
- En cuantizacion a 8 bits: en torno a 2 GB de VRAM; en 4 bits: en torno a 1-1,5 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; para despliegue en produccion, A100 o H100 no son necesarias por el reducido tamano.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 6 GB o mas.
- Opciones de despliegue: transformers con PEFT (metodo documentado en la model card), llama.cpp u Ollama tras fusionar el adaptador con el modelo base y convertirlo a GGUF, y vLLM o TGI si se fusionan los pesos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este adaptador (sobre DeepSeek-R1-Distill-Qwen-1.5B) | 1.500 M (base) + LoRA | 32.768 tokens (base) | no disponible | safetensors (PEFT) | Adaptador de investigacion para RL y reutilizacion de datos |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1.500 M | 32.768 tokens | MIT (segun el modelo base) | safetensors, GGUF | Modelo base completo, uso general de razonamiento |
| Qwen2.5-1.5B-Instruct | 1.500 M | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Alternativa generalista de mismo tamano |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | 7.000 M | 32.768 tokens | MIT (segun el modelo base) | safetensors, GGUF | Version mayor del mismo linaje, mayor capacidad |

## Limitaciones y advertencias

- La model card no especifica licencia, lo que impide confirmar si el uso comercial esta permitido; debe consultarse al autor antes de cualquier despliegue en produccion.
- El adaptador esta entrenado para una tarea muy concreta ("Sum pseudo euclidean") y no se documenta su comportamiento fuera de ese dominio; es probable que su rendimiento general sea inferior al del modelo base sin ajustar.
- No se detallan los idiomas soportados ni la composicion del dataset, por lo que el riesgo de sesgos o de degradacion en idiomas distintos del ingles es desconocido.
- Riesgo de alucinacion: inherente a los modelos de razonamiento pequenos, especialmente fuera del dominio de entrenamiento; no hay evaluaciones publicadas que lo cuantifiquen.
- El repositorio tiene 0 descargas y 0 likes, y fue creado recientemente; no hay evidencia de validacion externa ni de uso en produccion.
- Al ser un adaptador LoRA, requiere cargar el modelo base completo para funcionar, lo que anade dependencia y complejidad en el despliegue.
- No se documentan hiperparametros de entrenamiento ni la funcion de recompensa, lo que dificulta la reproducibilidad y la evaluacion critica de los resultados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-sum-pseudo-euclidean-unlimited-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria transformers: https://github.com/huggingface/transformers
