# KingTomate1/Tomato-v1.0

## Resumen

Tomato v1.0 es un modelo de lenguaje de tipo SLM (small language model) de 100,7 millones de parametros, desarrollado por KingTomate1 y publicado en Hugging Face bajo licencia Apache-2.0. Se trata de un ajuste fino mediante LoRA sobre el modelo base SupraLabs/Supra2-100M-Instruct, un modelo de la familia Qwen3 segun las etiquetas del repositorio, orientado a generacion de texto conversacional en ingles.

El modelo resuelve un problema muy acotado: adaptar un SLM de 100M de parametros para que genere respuestas mas concisas y sin bucles de repeticion en conversaciones cortas. El entrenamiento se realizo sobre 1.200 conversaciones del dataset smol-smoltalk, con un unico adaptador LoRA de rango 16 que anade solo 2,6 millones de parametros entrenables (2,5 % del total).

Es relevante ahora como ejemplo de ajuste fino de bajo coste en modelos pequenos: demuestra que con 40 pasos de entrenamiento y un dataset minimo se puede mejorar la coherencia de generacion, aunque el conocimiento factual del modelo permanezca inalterado. No es un modelo apto para razonamiento complejo ni para tareas que requieran conocimiento extenso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, segun tags del repositorio) |
| Parametros totales | 100.684.032 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (contexto efectivo segun la model card); entrenamiento con max sequence length 512 |
| Tipos de cuantizacion | no disponible (repo en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 100M de parametros derivado de SupraLabs/Supra2-100M-Instruct, etiquetado como qwen3 en el repositorio. El ajuste se realizo con LoRA de rango 16, alpha 32 y dropout 0,05, lo que supone 2,6 millones de parametros entrenables (2,5 % del total). El entrenamiento consistio en 40 pasos con batch de 8, longitud maxima de secuencia de 512 tokens, learning rate 2e-5 con scheduler coseno y precision fp32. El dataset fueron 1.200 conversaciones extraidas de HuggingFaceTB/smol-smoltalk.

No se documentan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal ni mecanismos hibridos. El autor reconoce explicitamente que 1.200 conversaciones no son suficientes para incorporar conocimiento nuevo a un modelo de 100M de parametros, por lo que el ajuste se limita a modificar el estilo de respuesta (concision y eliminacion de bucles de repeticion), no el contenido factual.

## Capacidades

- Generacion de texto conversacional en ingles, con respuestas cortas y directas.
- Mayor concision que el modelo base (mejora de 0/3 a 1/3 en la categoria de brevedad de la evaluacion del autor).
- Eliminacion de bucles de repeticion: pasa de 0/2 a 2/2 en coherencia sin repeticiones.
- Respuestas factuales cortas y tareas de clasificacion y extraccion simples, segun la model card.
- Soporte de chat template mediante `apply_chat_template` de transformers.
- Compatible con text-generation-inference y endpoints segun los tags del repositorio.
- No soporta tool calling ni function calling de forma documentada.
- No soporta razonamiento multi-paso fiable ni modo thinking.
- No tiene capacidades de vision ni audio.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Clasificacion de texto corto: el modelo puede asignar etiquetas a fragmentos breves de texto en ingles, una tarea dentro de su rango declarado de clasificacion y extraccion.
- Extraccion de entidades simples: util para identificar campos concretos (nombres, fechas, cantidades) en textos cortos, con la limitacion de contexto de 2.048 tokens.
- Generacion de respuestas conversacionales breves en prototipos: sirve para validar pipelines de chat en entornos de desarrollo antes de escalar a modelos mayores.
- Filtrado y preprocesado de datos: puede generar resumenes de una linea o reformatear registros en lotes, dado su bajo coste de inferencia.
- Experimentacion educativa con LoRA: el repositorio documenta el proceso completo (rango, dataset, hiperparametros), lo que lo convierte en una referencia para aprender ajuste fino de SLM.
- Despliegue en entornos con recursos muy limitados: al ocupar 0,4 GB en safetensors, puede ejecutarse en CPU o en GPUs de gama baja para tareas de generacion corta.
- Pruebas de regresion de pipelines de inferencia: su tamano reducido permite ejecutar tests automatizados de generacion de texto con bajo coste computacional.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card. Evaluacion con decodificacion greedy y ajustes identicos para modelo base y Tomato v1.0.

| Categoria (17 casos) | Base | Tomato v1.0 |
|---|---|---|
| Cumplimiento de formato | 0/5 | 0/5 |
| Brevedad | 0/3 | 1/3 |
| Incertidumbre ante hechos inventados | 0/4 | 0/4 |
| Aritmetica | 0/3 | 0/3 |
| Coherencia (sin bucles de repeticion) | 0/2 | 2/2 |
| Total | 0/17 | 3/17 |

| Tarea de conocimiento | n | Base | Tomato v1.0 |
|---|---|---|---|
| ARC-Easy | 800 | 41,25 % | 41,25 % |
| HellaSwag | 800 | 30,50 % | 30,50 % |
| MMLU | 600 | 24,67 % | 24,67 % |
| GSM8K | 150 | 1,33 % | 1,33 % |

Los resultados de conocimiento son identicos entre base y ajuste, lo que confirma que el LoRA solo modifico el estilo de generacion. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,4 GB de pesos, mas overhead de activaciones y cache KV; en la practica cabe en cualquier GPU con 1-2 GB libres.
- En fp16/bf16: alrededor de 0,2 GB de pesos, ejecutable en GPUs integradas y en CPU.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobredimensionada; el modelo funciona en CPU sin problema.
- Cabe en GPU consumer y en hardware de gama baja; tambien en entornos sin GPU.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag del repositorio) y endpoints compatibles. No se han publicado variantes GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Tomato v1.0 | 100,7M | 2.048 tokens | Apache-2.0 | Ingles | Ajuste LoRA sobre Supra2-100M-Instruct; MMLU 24,67 % |
| SupraLabs/Supra2-100M-Instruct (base) | 100M | no disponible | no disponible | Ingles | Modelo base; mismos resultados de conocimiento, peor coherencia en la evaluacion del autor |
| Modelos SLM de referencia (p. ej. SmolLM2-135M) | ~135M | no disponible en esta ficha | no disponible | Ingles | Alternativa de tamano similar; no se han comparado resultados en la informacion disponible |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Conocimiento factual muy limitado: MMLU 24,67 %, GSM8K 1,33 % y ARC-Easy 41,25 % indican un rendimiento cercano al azar en tareas de conocimiento y razonamiento.
- Sin razonamiento multi-paso fiable: el autor lo declara explicitamente en la model card.
- Contexto efectivo de solo 2.048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo ingles; no soporta castellano ni otros idiomas.
- Riesgo alto de alucinacion en respuestas factuales: el modelo no muestra incertidumbre ante hechos inventados (0/4 en la evaluacion del autor).
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache-2.0 permisiva para uso comercial, heredada del modelo base, pero el rendimiento limita su uso en produccion a tareas muy acotadas.
- El ajuste se realizo con solo 1.200 conversaciones y 40 pasos; el modelo no incorpora conocimiento nuevo respecto al base.
- No se han publicado cuantizaciones GGUF, lo que limita el despliegue en llama.cpp u Ollama sin conversion manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KingTomate1/Tomato-v1.0
- Modelo base: https://huggingface.co/SupraLabs/Supra2-100M-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
