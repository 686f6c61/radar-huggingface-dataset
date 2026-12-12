# davidheineman/r1-1.5b-reuse-shared-substring-counting-8-questions

## Resumen

Este repositorio contiene un adaptador LoRA denominado "Data reuse — Shared substring counting — 8 questions", desarrollado por el usuario davidheineman dentro de la linea de investigacion etiquetada como "science-of-rl-data". No se trata de un modelo fundacional, sino de un ajuste fino mediante PEFT sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, un transformer denso de 1.500 millones de parametros derivado de la familia DeepSeek-R1.

El adaptador se entrena para una tarea muy concreta: el conteo de subcadenas compartidas (shared substring counting) sobre un banco de 8 preguntas, con un total de 4.096 respuestas generadas durante el proceso. El nombre "one final LoRA teacher" sugiere que su proposito es servir como profesor en un pipeline de destilacion o generacion de datos de entrenamiento, no como modelo de proposito general.

Es relevante para investigadores interesados en la reutilizacion de datos de RL, en la generacion sintetica de trayectorias de razonamiento y en el estudio de como pequenos adaptadores especializados pueden actuar como fuentes de datos para modelos mayores. Dada su naturaleza experimental y su tamano (0,1 GB), no esta pensado para despliegues de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con adaptador LoRA sobre DeepSeek-R1-Distill-Qwen-1.5B |
| Parametros totales | 1.500 millones (modelo base); el adaptador LoRA anade una fraccion no especificada |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base en safetensors |

## Arquitectura y entrenamiento

El adaptador se monta sobre DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only denso de la familia Qwen2 con 1.500 millones de parametros, destilado a partir de DeepSeek-R1. El ajuste se realiza con PEFT (LoRA), por lo que unicamente se entrenan las matrices de bajo rango insertadas en las capas del modelo base, manteniendo congelados los pesos originales. El repositorio ocupa 0,1 GB, coherente con un adaptador de baja dimension.

El entrenamiento se describe como "one final LoRA teacher for Shared substring counting, trained for 4,096 responses with a 8-question pool". Es decir, se generaron 4.096 respuestas sobre un conjunto de solo 8 preguntas, un regimen de reutilizacion intensiva de datos pensado para estudiar el efecto de la repeticion en el aprendizaje por refuerzo. No se detalla la composicion del dataset, el algoritmo de RL empleado (PPO, GRPO, DPO, etc.), la funcion de recompensa ni si hubo fases de SFT previas. Tampoco se especifica el rango LoRA, el alpha, la tasa de aprendizaje ni el numero de pasos.

## Capacidades

- Generacion de texto autoregresiva heredada del modelo base DeepSeek-R1-Distill-Qwen-1.5B.
- Razonamiento de tipo "thinking" mediante las etiquetas think que caracterizan a la familia R1.
- Especializacion en la tarea de conteo de subcadenas compartidas entre cadenas de texto.
- Generacion de trayectorias de respuesta sobre un pool fijo de 8 preguntas, util para producir datos sinteticos.
- Posible uso como profesor en pipelines de destilacion (por el nombre "LoRA teacher").
- Soporte de tool calling, agentes o vision: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Generacion de datos sinteticos para RL: el adaptador puede producir respuestas sobre las 8 preguntas de su pool para alimentar pipelines de entrenamiento por refuerzo o destilacion, aprovechando su condicion de "teacher".
- Investigacion sobre reutilizacion de datos: permite reproducir experimentos sobre como 4.096 respuestas generadas a partir de solo 8 preguntas afectan al aprendizaje, un escenario tipico en estudios de science-of-rl-data.
- Estudio de sobreajuste y diversidad: util para analizar como un modelo pequeno colapsa su distribucion de salida cuando se entrena con un pool de preguntas tan reducido.
- Evaluacion de adaptadores LoRA sobre modelos destilados de R1: sirve como caso de prueba para medir el impacto de un adaptador de bajo rango en tareas de conteo de subcadenas.
- Baseline en experimentos de destilacion: puede emplearse como profesor de referencia frente a otros adaptadores o modelos mayores en la misma tarea.
- Pruebas de infraestructura PEFT: por su tamano reducido (0,1 GB), es adecuado para validar pipelines de carga con `PeftModel.from_pretrained` y transformers antes de escalar a adaptadores mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base de 1.500 millones de parametros en precision fp16 requiere aproximadamente 3 GB; en cuantizacion de 8 bits, alrededor de 1,5-2 GB; en 4 bits, en torno a 1 GB. El adaptador LoRA anade un consumo marginal.
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM es suficiente (RTX 3060, RTX 4060, RTX 4090). Para lotes grandes o mayor throughput, A100 o H100 no son necesarias pero acelerarian la generacion.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 4 GB o mas.
- Opciones de despliegue: transformers con PEFT (flujo recomendado en la model card), vLLM y TGI tras fusionar el adaptador con el modelo base, llama.cpp u Ollama previa conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre DeepSeek-R1-Distill-Qwen-1.5B) | 1,5 B (base) | no disponible | LoRA especializado en conteo de subcadenas | no disponible | Hugging Face, 0 descargas |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,5 B | no disponible | Modelo base destilado de R1 | no disponible en la informacion | Hugging Face, ampliamente usado |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 tokens (segun documentacion publica de Qwen) | Modelo instructivo generalista | Apache 2.0 (segun documentacion publica) | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | 7 B | no disponible | Modelo destilado de mayor tamano | no disponible en la informacion | Hugging Face |

La comparacion directa con alternativas solo es significativa frente al modelo base y a otros adaptadores de la misma linea experimental; los datos de rendimiento de este adaptador no se han publicado.

## Limitaciones y advertencias

- Entrenado sobre un pool de solo 8 preguntas: la distribucion de salida esta fuertemente sesgada hacia esas preguntas y la tarea de conteo de subcadenas.
- Riesgo elevado de sobreajuste y de colapso de diversidad, dado el regimen de 4.096 respuestas sobre 8 preguntas.
- No apto para uso general: no debe emplearse como asistente conversacional ni para tareas fuera de su dominio.
- Riesgo de alucinacion alto fuera de la tarea objetivo, heredado del modelo base y agravado por la especializacion.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Idiomas soportados no declarados; se asume el comportamiento del modelo base, pero no esta garantizado.
- Sin resultados de benchmarks publicados: imposible evaluar su calidad de forma objetiva sin reproducir los experimentos.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validacion por parte de la comunidad.
- Fecha de creacion registrada como 2026-12-11, posterior a la fecha actual; conviene verificar la integridad y procedencia del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-shared-substring-counting-8-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Libreria PEFT: https://github.com/huggingface/peft
- Documentacion de transformers: https://huggingface.co/docs/transformers
