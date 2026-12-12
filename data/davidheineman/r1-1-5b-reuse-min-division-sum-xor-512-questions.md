# davidheineman/r1-1.5b-reuse-min-division-sum-xor-512-questions

## Resumen

Este repositorio contiene un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only de 1.500 millones de parametros destilado por DeepSeek a partir de su familia R1. El adaptador lo publica el usuario davidheineman en el marco de una linea de investigacion etiquetada como "science-of-rl-data", orientada a estudiar el fenomeno de la reutilizacion de datos en el aprendizaje por refuerzo.

El adaptador se ha entrenado especificamente para la tarea sintetica denominada "Min division sum xor", con un pool de 512 preguntas y 4.096 respuestas generadas. Se presenta como un "teacher LoRA" final, es decir, un adaptador profesor dentro de un pipeline de destilacion o generacion de datos, no como un modelo de proposito general. Su relevancia es por tanto experimental y de investigacion, no de produccion.

No se trata de un modelo independiente: requiere cargar el modelo base DeepSeek-R1-Distill-Qwen-1.5B y aplicar el adaptador mediante la libreria PEFT. El repositorio ocupa aproximadamente 0,1 GB, lo que corresponde al peso de los tensores LoRA y no al modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only (Qwen2, base DeepSeek-R1-Distill-Qwen-1.5B) |
| Parametros totales | 1.500 millones (modelo base); adaptador LoRA de rango bajo, numero de parametros no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizacion estandar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only de 1.500 millones de parametros con atencion causal estandar, destilado por DeepSeek a partir de las trazas de razonamiento de su modelo R1. Sobre esa base se ha insertado un adaptador LoRA, que congela los pesos originales y entrena matrices de baja descomposicion en determinadas capas, reduciendo drasticamente el coste de entrenamiento y el tamano del artefacto (0,1 GB en el repositorio).

El entrenamiento se ha realizado para la tarea sintetica "Min division sum xor", con un pool de 512 preguntas y 4.096 respuestas, segun indica la model card. El objetivo declarado es estudiar la reutilizacion de datos en el aprendizaje por refuerzo: el adaptador actua como "teacher LoRA" final, presumiblemente para generar respuestas de alta calidad que sirvan como datos de entrenamiento de otros modelos o como referencia en experimentos de destilacion. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o RL con verificacion. Tampoco se detalla el rango del LoRA, las capas objetivo ni los hiperparametros.

## Capacidades

- Generacion de texto condicionada al modelo base DeepSeek-R1-Distill-Qwen-1.5B.
- Razonamiento sobre la tarea sintetica "Min division sum xor" (operaciones de minimo, division, suma y XOR), para la que fue entrenado especificamente.
- Generacion de trazas de razonamiento estilo R1, heredadas del modelo base destilado (etiquetas think).
- Capacidad de actuar como "teacher" en pipelines de generacion de datos para RL o destilacion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (depende del modelo base, no documentado aqui).
- Soporte de agentes y razonamiento multi-paso: no documentado para este adaptador.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles (el modelo base es solo texto).

## Casos de uso

- Investigacion sobre reutilizacion de datos en RL: el adaptador sirve para reproducir experimentos que miden como afecta reutilizar un pool fijo de 512 preguntas durante 4.096 respuestas al rendimiento del modelo.
- Generacion de datos sinteticos para destilacion: al actuar como teacher LoRA, puede generar respuestas etiquetadas sobre la tarea "Min division sum xor" que alimenten el entrenamiento de modelos mas pequenos.
- Estudio de sobreajuste y diversidad: con solo 512 preguntas y 4.096 respuestas, es un banco de pruebas controlado para analizar colapso de diversidad y memorizacion.
- Evaluacion de pipelines PEFT: sirve como ejemplo minimo de carga y merge de un adaptador LoRA sobre un modelo de 1.5B en entornos con recursos limitados.
- Reproducibilidad de experimentos academicos: el reducido tamano del repositorio (0,1 GB) facilita su inclusion en suites de evaluacion de ciencia del RL.
- Docencia y formacion: util para demostrar el flujo completo de entrenamiento LoRA y evaluacion sobre tareas sinteticas verificables.
- Analisis de tareas verificables: la naturaleza aritmetica y logica de "Min division sum xor" permite comprobar automaticamente la correccion de las respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.5B en FP16 requiere aproximadamente 3 GB; en cuantizacion de 8 bits, unos 1,5-2 GB; en 4 bits, alrededor de 1 GB. El adaptador LoRA anade un consumo marginal.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060 de 12 GB, RTX 4060 Ti o RTX 4090 permiten holgura. En entornos de datacenter, A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas de VRAM, y en CPU con llama.cpp para el modelo base fusionado.
- Opciones de despliegue: transformers + PEFT (flujo documentado en la model card), vLLM y TGI tras fusionar el adaptador con el modelo base, llama.cpp u Ollama para el modelo fusionado cuantizado en GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este adaptador (r1-1.5b-reuse-min-division-sum-xor-512-questions) | 1.5B (base) + LoRA | no disponible | no disponible | Hugging Face, 0 descargas | Adaptador experimental para una tarea sintetica |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1.5B | no disponible en esta ficha | licencia del modelo base (consultar en su repo) | Hugging Face, ampliamente usado | Modelo base de proposito general con razonamiento |
| Qwen2.5-1.5B-Instruct | 1.5B | 32.768 tokens (segun documentacion publica de Qwen) | Apache 2.0 (segun documentacion publica) | Hugging Face | Alternativa generalista de mismo tamano |
| Adaptadores LoRA de la misma serie (davidheineman) | 1.5B (base) + LoRA | no disponible | no disponible | Hugging Face | Variantes con otros pools de preguntas y tareas |

La comparacion directa con modelos generalistas no es significativa: este adaptador esta especializado en una unica tarea sintetica y su interes es metodologico.

## Limitaciones y advertencias

- Especializacion extrema: el adaptador solo esta entrenado para "Min division sum xor" con 512 preguntas; su rendimiento fuera de esa distribucion no esta documentado y previsiblemente sera pobre.
- Riesgo de sobreajuste y memorizacion: con 4.096 respuestas sobre 512 preguntas, es probable que el modelo reproduzca patrones del pool de entrenamiento.
- Riesgo de alucinacion: heredado del modelo base destilado, especialmente en tareas fuera de dominio.
- Sesgos conocidos: no documentados; el modelo base puede arrastrar sesgos de sus datos de preentrenamiento.
- Licencia no disponible: no se especifica licencia del adaptador, lo que impide evaluar su uso comercial con certeza. Debe consultarse la licencia del modelo base DeepSeek-R1-Distill-Qwen-1.5B.
- Idiomas no documentados: no se garantiza soporte multilingue mas alla del comportamiento del modelo base.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en la informacion disponible.
- Cero descargas y cero likes: repositorio practicamente sin validacion externa por la comunidad.
- No apto para produccion sin evaluacion previa: es un artefacto de investigacion, no un modelo listo para despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-min-division-sum-xor-512-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Libreria PEFT: https://huggingface.co/docs/peft
- Paper de DeepSeek-R1 (referencia del modelo base): https://arxiv.org/abs/2501.12948
- Repositorio DeepSeek-R1 en GitHub: https://github.com/deepseek-ai/DeepSeek-R1
