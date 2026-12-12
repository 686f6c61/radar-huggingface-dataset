# davidheineman/r1-1.5b-reuse-sum-pseudo-euclidean-64-questions

## Resumen

Este repositorio contiene un adaptador LoRA denominado "Data reuse — Sum pseudo euclidean — 64 questions", desarrollado por el usuario davidheineman en el marco de un proyecto de investigacion sobre la ciencia de los datos de aprendizaje por refuerzo (etiqueta science-of-rl-data). No se trata de un modelo fundacional, sino de un ajuste fino ligero sobre el modelo destilado deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, orientado a estudiar como influye la reutilizacion de datos de entrenamiento en el comportamiento del modelo.

El adaptador se entrena como "profesor final" (final LoRA teacher) para una tarea concreta de razonamiento matematico denominada "Sum pseudo euclidean", con un total de 4.096 respuestas generadas a partir de un banco de solo 64 preguntas. Esto sugiere un experimento controlado sobre reciclado de datos y sobreajuste deliberado, mas que un modelo de proposito general listo para produccion.

Por su naturaleza experimental, su relevancia es fundamentalmente metodologica: sirve para investigadores interesados en dinamicas de reutilizacion de datos en RL, no como un modelo de uso comercial o de despliegue general. El repositorio es pequeno (0,1 GB) y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (base: DeepSeek-R1-Distill-Qwen-1.5B) |
| Parametros totales | 1,5 mil millones en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no documentada aqui) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only de 1,5 mil millones de parametros destilado a partir de DeepSeek-R1. El ajuste se realiza mediante LoRA (Low-Rank Adaptation) usando la libreria PEFT, de modo que solo se entrenan matrices de bajo rango anadidas a las capas del modelo base, que permanece congelado.

Segun la model card, el entrenamiento se llevo a cabo como "final LoRA teacher" para la tarea "Sum pseudo euclidean", con 4.096 respuestas y un banco de 64 preguntas. No se especifican hiperparametros del LoRA (rango, alpha, capas objetivo), composicion del dataset, numero de tokens ni si hubo RLHF o DPO. El nombre del repositorio y las etiquetas apuntan a un estudio sobre reutilizacion de datos (data reuse) en el contexto de aprendizaje por refuerzo, pero los detalles metodologicos no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto condicionada al ajuste LoRA sobre el modelo base.
- Razonamiento matematico orientado a la tarea especifica "Sum pseudo euclidean" (suma con metrica pseudo-euclidiana), para la que fue entrenado.
- Razonamiento paso a paso heredado de la destilacion de DeepSeek-R1 (el modelo base emplea etiquetas think para el razonamiento explicito).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso general: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode documentado): no disponibles mas alla de lo heredado del modelo base.

## Casos de uso

- Investigacion sobre reutilizacion de datos en RL: el adaptador permite reproducir experimentos sobre como 4.096 respuestas generadas desde solo 64 preguntas afectan al comportamiento del modelo, sirviendo como referencia para estudiar sobreajuste y memorizacion.
- Estudio de destilacion y ajuste ligero: util para analizar el impacto de LoRA sobre un modelo destilado de 1,5B en tareas acotadas de razonamiento.
- Generacion de datos sinteticos para la tarea "Sum pseudo euclidean": el modelo puede emplearse como generador de respuestas de referencia dentro de un pipeline de investigacion.
- Evaluacion comparativa de tecnicas de data reuse: sirve como "teacher" en experimentos que comparan estrategias de reciclado de datos frente a datos frescos.
- Reproducibilidad academica: al ser un artefacto pequeno (0,1 GB) y facil de cargar con PEFT, permite replicar resultados en entornos de laboratorio con recursos limitados.
- Prototipado de tareas matematicas especificas: puede integrarse en cuadernos de experimentacion para probar la metrica pseudo-euclidiana antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1,5B en precision completa (fp16) requiere aproximadamente 3 GB; en cuantizacion de 8 bits, alrededor de 1,5-2 GB; en 4 bits, en torno a 1 GB. El adaptador LoRA anade una sobrecarga minima.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16; tarjetas consumer como RTX 3060, RTX 4060, RTX 4090 son suficientes. Para mayor throughput, A100 o H100 no son necesarias dado el tamano.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna con 6 GB o mas.
- Opciones de despliegue: transformers + PEFT (metodo documentado en la model card); vLLM y TGI requeririan fusionar el adaptador con el modelo base; llama.cpp/Ollama requeririan conversion a GGUF tras la fusion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (r1-1.5b-reuse-sum-pseudo-euclidean-64-questions) | 1,5B (base) + LoRA | no disponible | LoRA experimental | no disponible | Hugging Face (0 descargas) |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | no disponible en esta ficha | Modelo destilado | no disponible en esta ficha | Hugging Face (modelo base publico) |
| Qwen2.5-1.5B | 1,5B | no disponible en esta ficha | Transformer decoder-only | no disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo de investigacion: no esta pensado para uso en produccion ni para tareas generales; su entrenamiento esta acotado a la tarea "Sum pseudo euclidean".
- Riesgo elevado de sobreajuste y memorizacion: 4.096 respuestas generadas a partir de solo 64 preguntas implican una reutilizacion intensiva de datos, lo que puede degradar la generalizacion.
- Sesgos conocidos: no documentados, pero heredables del modelo base DeepSeek-R1-Distill-Qwen-1.5B.
- Riesgo de alucinacion: presente, como en cualquier modelo generativo; no se han publicado evaluaciones al respecto.
- Limitaciones de contexto e idioma: no documentadas; dependen del modelo base.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede confirmar el uso comercial; debe consultarse la licencia del modelo base y del adaptador antes de cualquier despliegue.
- Caveat para produccion: el repositorio no registra descargas ni validacion externa, y la model card no documenta hiperparametros ni evaluacion, lo que limita su fiabilidad como artefacto listo para usar.

## Enlaces

- Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-sum-pseudo-euclidean-64-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
