# davidheineman/r1-1.5b-reuse-shared-substring-counting-4-questions

## Resumen

Este repositorio contiene un adaptador LoRA denominado "Data reuse — Shared substring counting — 4 questions", desarrollado por davidheineman sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B. No se trata de un modelo independiente, sino de un ajuste fino mediante PEFT (Parameter-Efficient Fine-Tuning) orientado a una tarea sintetica muy concreta: el conteo de subcadenas compartidas (shared substring counting) dentro de un experimento de investigacion sobre reutilizacion de datos en aprendizaje por refuerzo.

El adaptador forma parte de la linea de trabajo etiquetada como "science-of-rl-data", que estudia como influye la reutilizacion de datos durante el entrenamiento con RL. En este caso concreto, el autor indica que se trata de "un LoRA teacher final" entrenado durante 4.096 respuestas con un pool de 4 preguntas, lo que sugiere un escenario controlado de repeticion de datos para analizar el comportamiento del modelo ante ejemplos repetidos.

La relevancia es fundamentalmente academica y experimental: el artefacto no esta pensado para uso general en produccion, sino como pieza de un estudio sobre dinamicas de entrenamiento. El modelo base, DeepSeek-R1-Distill-Qwen-1.5B, es una destilacion de 1.500 millones de parametros de la familia Razonamiento de DeepSeek sobre la arquitectura Qwen2.5, con capacidades de razonamiento paso a paso mediante etiquetas think.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 1.500 millones en el modelo base; el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5 soporta hasta 32.768 tokens, dato no confirmado para este adaptador) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA via PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only de tipo denso con 1.500 millones de parametros, destilado por DeepSeek a partir de su modelo R1 sobre la base Qwen2.5. El ajuste se realiza mediante LoRA, que congela los pesos del modelo base e inyecta matrices de baja dimension en determinadas capas, reduciendo drasticamente el coste de entrenamiento y el tamano del artefacto (0,1 GB en el repositorio).

Segun la model card, el entrenamiento consistio en 4.096 respuestas generadas sobre un pool de solo 4 preguntas, en el marco de un experimento de reutilizacion de datos ("data reuse"). El objetivo declarado es producir un "LoRA teacher" para la tarea de conteo de subcadenas compartidas, presumiblemente como parte de un pipeline de destilacion o de generacion de datos sinteticos. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o RL con recompensas verificables.

## Capacidades

- Generacion de texto autoregresiva heredada del modelo base DeepSeek-R1-Distill-Qwen-1.5B.
- Razonamiento paso a paso mediante etiquetas think, caracteristica de la familia R1.
- Resolucion de la tarea especifica de conteo de subcadenas compartidas, para la que fue ajustado.
- Capacidad de actuar como "teacher" en pipelines de generacion de datos o destilacion, segun la intencion declarada por el autor.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y multi-step reasoning: no disponible de forma especifica para este adaptador.
- Capacidades multilingues: no disponibles.
- Capacidades de vision o audio: no disponibles (el modelo base es solo texto).

## Casos de uso

- Investigacion sobre reutilizacion de datos en RL: el adaptador sirve como artefacto reproducible para estudiar como la repeticion de un pool reducido de preguntas (4 en este caso) afecta al comportamiento del modelo durante el entrenamiento.
- Generacion de datos sinteticos para tareas de conteo de subcadenas: el modelo puede emplearse como teacher para producir respuestas etiquetadas que alimenten el entrenamiento de modelos mas pequenos.
- Analisis de sobreajuste y memorizacion: al entrenarse sobre solo 4 preguntas, permite examinar fenomenos de memorizacion y degradacion de la generalizacion.
- Reproducibilidad de experimentos academicos: facilita replicar resultados de estudios sobre science-of-rl-data con un coste computacional minimo (adaptador de 0,1 GB).
- Evaluacion comparativa de tecnicas PEFT: sirve como caso de estudio de LoRA aplicado a modelos de razonamiento pequenos.
- Docencia y formacion: util como ejemplo practico de como cargar y usar un adaptador PEFT con la libreria transformers y peft en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.500 millones de parametros requiere aproximadamente 3 GB en FP16 y en torno a 1-2 GB con cuantizacion de 4 bits; el adaptador LoRA anade una sobrecarga minima (repo de 0,1 GB).
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM es suficiente; se recomiendan RTX 3060, RTX 4060, RTX 4090 para mayor throughput; A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 6 GB o mas, e incluso en CPU con cuantizacion agresiva.
- Opciones de despliegue: transformers con peft (metodo oficial indicado en la model card), llama.cpp y Ollama tras fusionar el adaptador con el modelo base y convertir a GGUF, y vLLM o TGI si se fusionan los pesos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (r1-1.5b-reuse-shared-substring-counting-4-questions) | 1,5 B (base) + LoRA | no disponible | LoRA sobre R1-Distill-Qwen-1.5B | no disponible | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,5 B | 32.768 tokens (segun modelo base) | Modelo completo | MIT (segun el modelo base) | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 tokens | Modelo completo | Apache 2.0 | Hugging Face |
| DeepSeek-R1-Distill-Llama-8B | 8 B | 128.000 tokens (segun modelo base) | Modelo completo | MIT | Hugging Face |

La comparativa directa es limitada porque este artefacto es un adaptador experimental y no un modelo generalista; su interes radica en la tarea concreta y en el contexto de investigacion, no en el rendimiento frente a alternativas comerciales.

## Limitaciones y advertencias

- El adaptador esta entrenado sobre un pool de solo 4 preguntas, lo que implica un riesgo muy alto de sobreajuste y de incapacidad para generalizar fuera de esa tarea.
- No se especifica la licencia, por lo que el uso comercial queda en situacion juridica incierta hasta que el autor la declare.
- No hay informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad.
- El modelo base DeepSeek-R1-Distill-Qwen-1.5B puede alucinar y producir razonamientos plausibles pero incorrectos, especialmente en tareas de conteo.
- La model card no documenta el proceso de entrenamiento con detalle (tokens, hiperparametros, datos), lo que dificulta la reproducibilidad.
- No esta pensado para produccion: es un artefacto de investigacion con cero descargas y cero likes en el momento de la consulta.
- El uso de etiquetas think requiere que el pipeline de inferencia las procese correctamente; de lo contrario, la salida puede contener texto de razonamiento no deseado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-shared-substring-counting-4-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria transformers: https://github.com/huggingface/transformers
