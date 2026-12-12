# davidheineman/r1-1.5b-reuse-set-cover-2-questions

## Resumen

Este repositorio contiene un adaptador LoRA entrenado sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, un transformer denso de 1.500 millones de parametros derivado de la familia DeepSeek-R1. El adaptador forma parte de un experimento de investigacion sobre reutilizacion de datos en aprendizaje por refuerzo (etiquetado como "science-of-rl-data"), y su proposito declarado es servir como "profesor LoRA final" para la tarea de Set cover, entrenado con 4.096 respuestas y un banco de solo dos preguntas.

Se trata, por tanto, de un artefacto de investigacion muy acotado y no de un modelo de proposito general: el adaptador no anade capacidades nuevas al modelo base, sino que ajusta su comportamiento hacia un dominio especifico de generacion de soluciones para problemas de cobertura de conjuntos. Su relevancia es metodologica (estudiar como se comporta el entrenamiento con RL cuando se reutilizan datos de un pool minimo de preguntas) mas que practica.

El modelo base, DeepSeek-R1-Distill-Qwen-1.5B, es una destilacion de razonamiento de DeepSeek-R1 sobre la arquitectura Qwen2.5 de 1.5B, lo que le confiere capacidades de razonamiento en cadena (etiquetas think) con un coste computacional bajo. El adaptador hereda esa base y la especializa mediante LoRA, con un tamano de repositorio de 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen2.5 de 1.5B) con adaptador LoRA (PEFT) |
| Parametros totales | 1.500 millones en el modelo base; el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre DeepSeek-R1-Distill-Qwen-1.5B, un transformer denso de tipo decoder-only con 1.500 millones de parametros, destilado a partir de DeepSeek-R1 y construido sobre la arquitectura Qwen2.5. El modelo base incorpora capacidades de razonamiento en cadena mediante etiquetas think, lo que le permite generar trazas de razonamiento antes de la respuesta final.

El adaptador LoRA se entreno, segun la model card, como "profesor LoRA final" para la tarea de Set cover, con 4.096 respuestas y un pool de solo dos preguntas. No se especifican en la informacion disponible el rango del LoRA, los hiperparametros de entrenamiento, la composicion exacta del dataset ni si se empleo RLHF, DPO u otra senal de refuerzo. El contexto del experimento (reutilizacion de datos en RL) sugiere un estudio sobre como el entrenamiento repetido sobre un conjunto minimo de preguntas afecta al comportamiento del modelo, pero los detalles metodologicos no estan publicados en este repositorio.

## Capacidades

- Generacion de texto y razonamiento en cadena heredados del modelo base DeepSeek-R1-Distill-Qwen-1.5B, incluyendo etiquetas think.
- Especializacion en la tarea de Set cover (cobertura de conjuntos) mediante el adaptador LoRA.
- Generacion de soluciones para problemas combinatorios dentro del dominio de entrenamiento.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad especifica del adaptador; el modelo base puede generar trazas multi-paso.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio): no disponible.

## Casos de uso

- Investigacion sobre reutilizacion de datos en RL: el adaptador sirve como artefacto de estudio para analizar como el entrenamiento con 4.096 respuestas sobre un pool de dos preguntas afecta a la generalizacion y a la diversidad de soluciones en Set cover.
- Reproducibilidad de experimentos: permite reproducir el "profesor LoRA final" de un pipeline de destilacion o generacion de datos sinteticos para la tarea de Set cover, cargandolo con PEFT sobre el modelo base.
- Generacion de datos de entrenamiento: el adaptador puede emplearse como profesor para producir respuestas etiquetadas en problemas de cobertura de conjuntos, que luego sirvan para entrenar modelos mas pequenos.
- Estudio de sobreajuste en dominios acotados: al entrenarse con solo dos preguntas, es util para medir el grado de memorizacion frente a la generalizacion en tareas combinatorias.
- Evaluacion comparativa de adaptadores LoRA: sirve como referencia en experimentos que comparen distintos rangos, tamanos de dataset o estrategias de reutilizacion de datos.
- Prototipado academico de razonamiento combinatorio: para probar rapidamente como un modelo de 1.5B con razonamiento destilado aborda instancias de Set cover antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.5B en precision FP16 requiere aproximadamente 3 GB de VRAM; en cuantizacion de 8 bits, alrededor de 1,5-2 GB; en 4 bits, en torno a 1 GB. El adaptador LoRA anade una cantidad marginal de memoria.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente, incluidas RTX 3060, RTX 4060, RTX 4090; en entornos profesionales, A100 o H100 no son necesarias pero funcionan.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 4 GB de VRAM (RTX 3050 y superiores).
- Opciones de despliegue: transformers con PEFT (carga del adaptador sobre el modelo base), vLLM (con soporte de adaptadores LoRA), llama.cpp u Ollama (requiere fusionar el adaptador con el modelo base y convertir a GGUF), TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| davidheineman/r1-1.5b-reuse-set-cover-2-questions | 1.5B (base) + LoRA | no disponible | no disponible | Hugging Face (adaptador PEFT) |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1.5B | no disponible en esta ficha | no disponible | Hugging Face (modelo base) |
| Qwen2.5-1.5B | 1.5B | no disponible en esta ficha | no disponible | Hugging Face |
| DeepSeek-R1-Distill-Llama-8B | 8B | no disponible en esta ficha | no disponible | Hugging Face |

La comparacion directa con alternativas carece de sentido en terminos de rendimiento general, ya que este repositorio es un adaptador de investigacion especializado en Set cover y no un modelo de proposito general. Frente al modelo base, la unica diferencia es el ajuste LoRA; frente a otros modelos de 1.5B, la comparacion relevante seria la del modelo base subyacente, cuyos benchmarks no se incluyen en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta entrenado exclusivamente para la tarea de Set cover con un pool de dos preguntas, por lo que su comportamiento fuera de ese dominio sera degradado o impredecible.
- Riesgo elevado de sobreajuste y memorizacion: 4.096 respuestas sobre solo dos preguntas sugiere que el modelo puede reproducir respuestas del conjunto de entrenamiento en lugar de generalizar.
- No se especifica la licencia, lo que impide determinar si el uso comercial esta permitido; se debe consultar la licencia del modelo base y del adaptador antes de cualquier uso en produccion.
- No se documentan los idiomas soportados; se asume el comportamiento multilingue del modelo base, sin garantias.
- Riesgo de alucinacion inherente a los modelos de razonamiento destilados, especialmente en problemas combinatorios donde la verificacion formal es necesaria.
- Sesgos conocidos: no documentados en la informacion disponible.
- No apto como modelo de proposito general ni para atencion al cliente, generacion de codigo en produccion u otras tareas ajenas al experimento.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de validacion externa ni mantenimiento.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/davidheineman/r1-1.5b-reuse-set-cover-2-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Repositorio DeepSeek-R1: https://github.com/deepseek-ai/DeepSeek-R1
- Paper DeepSeek-R1: https://arxiv.org/abs/2501.12948
- Libreria PEFT: https://github.com/huggingface/peft
