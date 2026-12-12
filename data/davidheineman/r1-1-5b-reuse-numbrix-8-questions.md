# davidheineman/r1-1.5b-reuse-numbrix-8-questions

## Resumen

`davidheineman/r1-1.5b-reuse-numbrix-8-questions` es un adaptador LoRA (PEFT) construido sobre el modelo destilado `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`. Lo publica el usuario de Hugging Face davidheineman dentro de una linea de trabajo etiquetada como "science-of-rl-data", orientada al estudio de la reutilizacion de datos en el entrenamiento con refuerzo. No es un modelo base autonomo: requiere cargar primero el modelo DeepSeek-R1-Distill-Qwen-1.5B y aplicar despues los pesos del adaptador.

El adaptador se ha entrenado especificamente para resolver puzles Numbrix (un tipo de puzzle logico numerico similar al Hidato) y, segun la model card, corresponde a un "profesor LoRA final" entrenado con 4.096 respuestas sobre un conjunto de solo 8 preguntas. Es, por tanto, un artefacto de investigacion centrado en medir como se comporta el aprendizaje cuando se reutilizan repetidamente los mismos datos, mas que un modelo de proposito general listo para produccion.

Su relevancia es acotada: sirve como material reproducible para experimentos sobre data reuse y RL aplicado a razonamiento con modelos pequenos (1.500 millones de parametros), y como ejemplo practico de como un adaptador LoRA de bajo coste puede especializar un modelo destilado de Razonamiento en una tarea concreta. No dispone de descargas ni likes en el momento de la consulta y su licencia no esta declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 1.500 millones (modelo base DeepSeek-R1-Distill-Qwen-1.5B); parametros del adaptador no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite cuantizacion estandar, pero no se documenta) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA en formato PEFT) |

## Arquitectura y entrenamiento

El modelo subyacente es DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only de la familia Qwen2.5 con 1.500 millones de parametros, destilado por DeepSeek a partir de su modelo de razonamiento R1. Sobre el se aplica un adaptador LoRA de bajo rango entrenado con la libreria PEFT, que modifica un subconjunto de pesos sin alterar el modelo base. El repositorio ocupa aproximadamente 0,1 GB, coherente con un adaptador de bajo rango y no con un modelo completo.

Segun la model card, el adaptador se ha entrenado con 4.096 respuestas generadas sobre un pool de 8 preguntas de Numbrix, en el marco de un experimento de "data reuse" (reutilizacion de datos) dentro de la linea science-of-rl-data. El entrenamiento emplea tecnicas de reinforcement learning (la etiqueta `reinforcement-learning` aparece en el repositorio) y el objetivo declarado es actuar como "profesor LoRA final" para esa tarea. No se documentan en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO adicionales.

## Capacidades

- Generacion de texto autoregresiva heredada del modelo base DeepSeek-R1-Distill-Qwen-1.5B.
- Razonamiento paso a paso y resolucion de puzles logicos numericos (Numbrix) como tarea objetivo del adaptador.
- Razonamiento matematico basico y de logica, derivado de la destilacion de DeepSeek-R1.
- Generacion de codigo a nivel basico, heredada del modelo base (no reforzada por el adaptador).
- Capacidad multilingue heredada del base, si bien no se documentan idiomas concretos en la ficha.
- No se documenta soporte de tool calling ni function calling especifico para este adaptador.
- No se documenta soporte de agentes, vision, audio ni modo thinking explicito mas alla del comportamiento del modelo base, que emplea etiquetas think en sus salidas de razonamiento.

## Casos de uso

- Investigacion sobre reutilizacion de datos en RL: el adaptador sirve como punto de partida reproducible para estudiar como afecta entrenar con 4.096 respuestas sobre solo 8 preguntas a la generalizacion y al sobreajuste, comparando con variantes del mismo autor.
- Reproduccion de experimentos de destilacion y RL: util para validar pipelines de PEFT y RL sobre modelos pequenos sin necesidad de infraestructura grande, dado el tamano de 1,5B.
- Generacion de soluciones de puzles Numbrix: el adaptador esta especializado en esta tarea y puede emplearse para generar soluciones paso a paso en un entorno controlado de evaluacion.
- Docencia y formacion en RL aplicado a LLM: ejemplo concreto y ligero de como un LoRA puede especializar un modelo de razonamiento en una tarea acotada.
- Evaluacion de tecnicas de data reuse: base para comparar curvas de aprendizaje y degradacion por repeticion de datos en tareas de razonamiento.
- Prototipado rapido de asistentes de logica numerica: como demo interna para explorar la viabilidad de especializar modelos pequenos en dominios de puzzle antes de invertir en modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1,5B en precision completa (fp16) requiere aproximadamente 3 GB de VRAM; en cuantizacion de 8 bits, alrededor de 2 GB; en 4 bits, en torno a 1-1,5 GB. El adaptador LoRA anade una sobrecarga minima (repo de 0,1 GB).
- GPU recomendadas: cualquier GPU consumer moderna con al menos 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; para despliegue en servidor, A100 o H100 no son necesarias pero funcionan.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 6 GB o mas, e incluso en CPU con llama.cpp/GGUF del modelo base.
- Opciones de despliegue: transformers + PEFT (metodo documentado en la model card), vLLM (fusionando el adaptador con el base), llama.cpp/Ollama (requiere convertir el base a GGUF y fusionar el LoRA), TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| davidheineman/r1-1.5b-reuse-numbrix-8-questions | 1,5B (base) + LoRA | no disponible | Numbrix / data reuse | no disponible | Hugging Face (0 descargas) |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | no disponible | Razonamiento general | MIT (segun el modelo base) | Hugging Face, ampliamente usado |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens (segun documentacion de Qwen) | Instrucciones generales | Apache 2.0 | Hugging Face, ampliamente usado |
| Adaptadores LoRA especializados en puzzles de otros autores | variable | no disponible | Puzzles logicos | variable | Hugging Face |

El adaptador no aporta capacidades generales mas alla del modelo base; su interes es exclusivamente como artefacto de investigacion sobre data reuse. Frente al base, la diferencia es la especializacion en Numbrix y el posible sobreajuste derivado de entrenar con solo 8 preguntas.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere descargar y cargar el modelo base DeepSeek-R1-Distill-Qwen-1.5B para funcionar.
- Entrenado con solo 8 preguntas y 4.096 respuestas: alto riesgo de sobreajuste y de degradacion fuera de la tarea Numbrix.
- No se documentan sesgos conocidos, pero hereda los del modelo base y los del proceso de destilacion de DeepSeek-R1.
- Riesgo de alucinacion en tareas abiertas, especialmente fuera del dominio de puzzles; el adaptador no ha sido evaluado en benchmarks publicos.
- Licencia no declarada: no se puede asumir uso comercial sin verificar la licencia del modelo base y del adaptador.
- Idiomas no documentados: no se garantiza calidad multilingue mas alla de la del base.
- Sin descargas ni validacion de la comunidad: no hay evidencia externa de calidad o reproducibilidad.
- El contexto maximo no esta documentado en la ficha; conviene consultar la del modelo base antes de usarlo en produccion.
- No apto para produccion sin evaluacion previa: es un artefacto de investigacion.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/davidheineman/r1-1.5b-reuse-numbrix-8-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Repositorio del modelo base DeepSeek-R1: https://github.com/deepseek-ai/DeepSeek-R1
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria transformers: https://github.com/huggingface/transformers
