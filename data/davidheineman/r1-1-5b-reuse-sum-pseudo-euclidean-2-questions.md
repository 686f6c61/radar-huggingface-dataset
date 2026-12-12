# davidheineman/r1-1.5b-reuse-sum-pseudo-euclidean-2-questions

## Resumen

Este repositorio contiene un adaptador LoRA denominado "Data reuse — Sum pseudo euclidean — 2 questions", publicado por el usuario davidheineman. No se trata de un modelo completo, sino de un ajuste fino (adapter PEFT) sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, un transformer denso de 1.500 millones de parametros derivado de la familia DeepSeek-R1. El adaptador esta etiquetado dentro de la categoria "science-of-rl-data" y "reinforcement-learning", lo que sugiere que forma parte de un experimento de investigacion sobre reutilizacion de datos en el entrenamiento con aprendizaje por refuerzo.

El proposito declarado en la model card es acotado: se describe como "un LoRA teacher final para Sum pseudo euclidean, entrenado durante 4.096 respuestas con un pool de 2 preguntas". Es decir, el adaptador se ha entrenado sobre un conjunto muy reducido de tareas (suma pseudo-euclidiana) y un numero limitado de preguntas, lo que lo convierte en un artefacto de investigacion mas que en un modelo de proposito general.

Por su naturaleza (un adapter LoRA de 0,1 GB sobre un modelo de 1,5B), su relevancia practica es limitada fuera del contexto experimental del que procede. No obstante, resulta util para reproducir experimentos de RL sobre datos, estudiar el comportamiento de adaptadores de bajo rango y servir como ejemplo de integracion con PEFT y Transformers. La licencia y los idiomas soportados no estan declarados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen2) con adaptador LoRA (PEFT) |
| Parametros totales | 1.500 millones (modelo base DeepSeek-R1-Distill-Qwen-1.5B); tamano del adaptador no disponible |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT); el modelo base se distribuye en safetensors |
| Libreria | peft |
| Tamano del repositorio | 0,1 GB |
| Pipeline | text-generation |
| Modelo base | deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B |

## Arquitectura y entrenamiento

El adaptador se aplica sobre DeepSeek-R1-Distill-Qwen-1.5B, un transformer denso de tipo decoder-only con 1.500 millones de parametros, destilado por DeepSeek a partir de su familia R1 y construido sobre la arquitectura Qwen2. El ajuste se realiza mediante LoRA (Low-Rank Adaptation), una tecnica PEFT que congela los pesos del modelo base e introduce matrices de bajo rango entrenables en determinadas capas, reduciendo drasticamente el coste de entrenamiento y el tamano del artefacto resultante (0,1 GB en este caso).

Segun la model card, el adaptador se entrena con aprendizaje por refuerzo sobre un conjunto de 4.096 respuestas y un pool de 2 preguntas, en el dominio de la "suma pseudo-euclidiana". Se describe como un "LoRA teacher" final, lo que sugiere que forma parte de un pipeline de destilacion o de generacion de datos sinteticos dentro de un experimento de "science-of-rl-data". No se especifican hiperparametros de LoRA (rango, alpha, capas objetivo), composicion del dataset, numero de tokens de entrenamiento ni si se emplearon tecnicas como DPO o RLHF mas alla de la mencion generica a reinforcement-learning. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto condicionada al ajuste sobre el modelo base DeepSeek-R1-Distill-Qwen-1.5B.
- Razonamiento matematico acotado al dominio de entrenamiento (suma pseudo-euclidiana), segun la descripcion del autor.
- Capacidad de razonamiento por pasos heredada del modelo base, que emplea etiquetas think en su formato de salida.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente para este adaptador.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode explicito): no documentadas; el modelo base es solo texto.

## Casos de uso

- Reproduccion de experimentos de RL sobre datos: el adaptador permite reproducir el pipeline "science-of-rl-data" descrito por el autor, cargandolo con PEFT sobre el modelo base y evaluando el comportamiento en la tarea de suma pseudo-euclidiana.
- Estudio de destilacion con LoRA teacher: al tratarse de un "LoRA teacher", puede emplearse para generar respuestas de referencia que sirvan como datos de entrenamiento para modelos mas pequenos.
- Investigacion sobre reutilizacion de datos: util para analizar como afecta un pool de solo 2 preguntas y 4.096 respuestas al rendimiento final en tareas matematicas concretas.
- Docencia y formacion en PEFT: sirve como ejemplo minimo y reproducible de como cargar un adaptador LoRA con `PeftModel.from_pretrained` y ejecutar inferencia con Transformers.
- Pruebas de integracion en pipelines de Hugging Face: permite validar flujos de carga de adaptadores, tokenizacion y generacion en entornos de CI o notebooks.
- Evaluacion comparativa de adaptadores: al ser un artefacto pequeno (0,1 GB), es adecuado para comparar rapidamente variantes de LoRA sobre el mismo modelo base en un banco de pruebas controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1,5B en precision FP16 requiere aproximadamente 3 GB de VRAM; en cuantizacion de 8 bits, alrededor de 1,5-2 GB; en 4 bits, en torno a 1 GB. El adaptador LoRA anade un coste marginal (0,1 GB en disco).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (RTX 3050, RTX 3060, RTX 4060, RTX 4090) es suficiente para el modelo base en FP16 o cuantizado. Para entrenamiento o ajuste adicional se recomienda RTX 3090/4090 o superiores (A100, H100).
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: Transformers + PEFT (metodo documentado en la model card); tambien es posible exportar el modelo fusionado (merge) a GGUF y desplegarlo con llama.cpp u Ollama, o servirlo con vLLM o TGI tras fusionar el adaptador.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependeran del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| davidheineman/r1-1.5b-reuse-sum-pseudo-euclidean-2-questions (este) | 1,5B (base) + LoRA | no disponible | no disponible | Hugging Face (0 descargas, 1 like) | Adaptador experimental de RL sobre datos |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | no disponible en esta ficha | no disponible | Hugging Face | Modelo base; razonamiento matematico y etiquetas think |
| Qwen2.5-1.5B | 1,5B | 32.768 tokens (segun documentacion publica de Qwen) | Apache 2.0 (segun documentacion publica) | Hugging Face | Alternativa generalista de mismo tamano |
| Llama-3.2-1B | 1,2B | 128.000 tokens (segun documentacion publica de Meta) | Llama 3.2 Community License | Hugging Face | Alternativa generalista de tamano similar |

Nota: los datos de contexto y licencia de las alternativas provienen de su documentacion publica y no de la informacion proporcionada en esta ficha; se incluyen solo como referencia orientativa.

## Limitaciones y advertencias

- El adaptador esta entrenado sobre un dominio muy estrecho (suma pseudo-euclidiana) y un pool de solo 2 preguntas, por lo que su generalizacion fuera de esa tarea es muy limitada.
- No es un modelo de proposito general: no debe emplearse en produccion para tareas abiertas sin validacion previa.
- Licencia no declarada: no se puede confirmar el uso comercial permitido; es necesario contactar con el autor o consultar el repositorio antes de cualquier uso comercial.
- Idiomas soportados no declarados: se desconoce el comportamiento multilingue del adaptador.
- Riesgo de alucinacion: inherente al modelo base y potencialmente amplificado por el ajuste en un dominio tan reducido.
- Sesgos conocidos: no documentados, pero el modelo base puede heredar sesgos de sus datos de entrenamiento.
- El repositorio tiene 0 descargas y 1 like, lo que indica que no ha sido validado por la comunidad; no hay evidencia de robustez en produccion.
- No se documentan hiperparametros de LoRA ni detalles del dataset, lo que dificulta la reproducibilidad completa del experimento.
- La fecha de creacion indicada (2026-12-11) es futura respecto a la redaccion habitual de fichas; conviene verificar la integridad del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-sum-pseudo-euclidean-2-questions
- Modelo base en Hugging Face: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria Transformers: https://github.com/huggingface/transformers
- Documentacion de Qwen2 (arquitectura del modelo base): https://huggingface.co/docs/transformers/model_doc/qwen2
