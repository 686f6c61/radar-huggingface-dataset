# davidheineman/opd-teacher-R1Distill-LargestConvexPolygon-step149

## Resumen

`davidheineman/opd-teacher-R1Distill-LargestConvexPolygon-step149` es un ajuste fino (fine-tune) del modelo `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`, publicado por el usuario davidheineman dentro de un proyecto etiquetado como `science-of-rl-data` y `reinforcement-learning`. La model card lo describe como un "teacher" de tarea de razonamiento entrenado especificamente en la tarea "Largest convex polygon" (poligono convexo de mayor area), lo que sugiere un uso como modelo profesor en un pipeline de destilacion o generacion de datos de razonamiento.

El modelo no es un lanzamiento generalista: es un checkpoint intermedio (step 149) orientado a experimentacion en aprendizaje por refuerzo y generacion de trazas de razonamiento para una tarea concreta. Su relevancia es metodologica: sirve como pieza en experimentos de RL sobre datos, no como modelo de proposito general para produccion.

Al estar construido sobre DeepSeek-R1-Distill-Qwen-1.5B, hereda la base arquitectonica Qwen2 de 1.5B parametros y el comportamiento de razonamiento del destilado de R1, aunque la model card no documenta detalles adicionales de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (heredada del modelo base DeepSeek-R1-Distill-Qwen-1.5B) |
| Parametros totales | 1.5B (segun el modelo base; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3.6 GB |
| Modelo base | deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B |
| Pipeline | text-generation |
| Libreria | transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Qwen2, tal como indican los tags (`qwen2`) y el modelo base `DeepSeek-R1-Distill-Qwen-1.5B`, un destilado de DeepSeek-R1 sobre Qwen2-1.5B. La model card no proporciona detalles sobre la arquitectura interna, el numero de capas, dimensiones de atencion ni mecanismos innovadores especificos de este checkpoint.

Respecto al entrenamiento, la informacion disponible es minima: el nombre del repositorio (`step149`) indica que se trata de un checkpoint intermedio de un proceso de entrenamiento, y los tags (`science-of-rl-data`, `reinforcement-learning`) apuntan a un ajuste mediante tecnicas de RL o generacion de datos de razonamiento. La model card menciona que es un "teacher" entrenado en la tarea "Largest convex polygon", lo que sugiere que genera soluciones o trazas para esa tarea concreta. No se documentan volumenes de datos, composicion del dataset, uso de RLHF/DPO ni hiperparametros.

## Capacidades

- Generacion de texto y razonamiento, heredados del modelo base DeepSeek-R1-Distill-Qwen-1.5B.
- Especializacion en la tarea "Largest convex polygon", probablemente con generacion de trazas de razonamiento paso a paso.
- Uso como modelo profesor ("teacher") para destilacion o generacion de datos sinteticos de razonamiento.
- Soporte conversacional segun el tag `conversational`.
- Compatibilidad con `text-generation-inference` y endpoints compatibles.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de pensamiento explicito.

## Casos de uso

- Generacion de datos de razonamiento para destilacion: el modelo puede producir trazas de solucion para la tarea de poligono convexo de mayor area, que luego se usan para entrenar modelos estudiantes mas pequenos.
- Experimentacion en RL sobre datos: sirve como referencia o profesor en pipelines de investigacion sobre "science of RL data", evaluando como afecta el paso de entrenamiento (step 149) a la calidad de las soluciones generadas.
- Investigacion academica en razonamiento matematico-geometrico: util para estudiar como un modelo destilado de 1.5B aborda problemas de geometria computacional.
- Reproduccion de experimentos: al ser un checkpoint concreto de un proceso de RL, permite reproducir o comparar resultados frente a otros checkpoints del mismo pipeline.
- Evaluacion de calidad de datos sinteticos: se puede usar para generar candidatos de solucion y medir su correccion frente a un verificador geometrico.
- Prototipado de bajo coste: al tener 1.5B parametros, puede ejecutarse en GPU de consumo para iterar rapidamente en experimentos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB en fp16/bf16 para 1.5B parametros (estimacion basada en el tamano del modelo base; no verificada).
- En cuantizacion de 8 bits o 4 bits (si se genera GGUF o AWQ) podria reducirse a ~1-2 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con >=6 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente en precision completa; A100/H100 no son necesarias.
- Cabe en GPU de consumo sin problemas.
- Opciones de despliegue: transformers (soporte documentado), text-generation-inference (tag `text-generation-inference`), endpoints compatibles. No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| opd-teacher-R1Distill-LargestConvexPolygon-step149 | 1.5B | No disponible | No disponible | Hugging Face (17 descargas) |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1.5B | No disponible en la informacion | MIT (segun el modelo base, no verificado aqui) | Hugging Face, ampliamente usado |
| Qwen2-1.5B | 1.5B | No disponible en la informacion | Apache 2.0 (segun el modelo base, no verificado aqui) | Hugging Face |

La comparativa se limita al modelo base y a Qwen2-1.5B por ser los antecesores directos; no hay datos de rendimiento del checkpoint para comparar resultados.

## Limitaciones y advertencias

- Checkpoint intermedio (step 149): no es un modelo final ni validado para uso general.
- Especializado en una unica tarea ("Largest convex polygon"); su rendimiento fuera de esa tarea no esta documentado.
- Licencia no disponible: no se puede asumir uso comercial sin verificar los terminos del modelo base y del autor.
- Idiomas no documentados.
- Riesgo de alucinacion inherente a modelos de razonamiento de 1.5B, especialmente en tareas fuera de su especializacion.
- No se documentan sesgos conocidos.
- Longitud de contexto no disponible, lo que impide planificar despliegues con contexto largo.
- Uso previsto como modelo profesor en investigacion; no recomendado para produccion sin evaluacion adicional.
- El recuento de parametros no esta verificado y el tamano del repo (3.6 GB) sugiere pesos en fp32 o bf16, no cuantizados.

## Enlaces

- Hugging Face: https://huggingface.co/davidheineman/opd-teacher-R1Distill-LargestConvexPolygon-step149
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
