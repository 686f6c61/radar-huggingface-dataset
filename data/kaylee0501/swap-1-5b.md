# Kaylee0501/SwAP-1.5B

## Resumen

SwAP-1.5B es un modelo de lenguaje de razonamiento (reasoning model) desarrollado por Kaylee0501 y presentado en NeurIPS 2026. Se construye sobre DeepSeek-R1-Distill-Qwen-1.5B, al que se le aplica entrenamiento por refuerzo con el algoritmo GRPO sobre el dataset DeepScaleR-Preview-Dataset, especializado en problemas de matematicas y razonamiento paso a paso.

El problema que resuelve es el conocido como "overthinking" en los modelos de razonamiento: muchos pasos generados anaden longitud sin contribuir realmente a la solucion. SwAP introduce una penalizacion de longitud asignada paso a paso (stepwise allocation of length penalties): se mide la contribucion de cada paso mediante las ganancias de log-probabilidad del propio modelo y se redistribuye la penalizacion global para que los pasos menos informativos reciban castigos mayores, preservando el razonamiento util.

Los resultados publicados son notables: una reduccion del 56,3% en tokens generados (de 9.988 a 4.367 de media) con una mejora de precision del 42,3% al 46,5% en el promedio de seis benchmarks de matematicas, ciencias y codigo. Con aproximadamente 1,78 mil millones de parametros y licencia MIT, es un modelo ligero y adecuado para razonamiento eficiente en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (arquitectura Qwen2) |
| Parametros totales | 1.777.088.000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (max_new_tokens en el ejemplo oficial; contexto nativo del modelo base: no disponible) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16) |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

SwAP-1.5B hereda la arquitectura de DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder basado en Qwen2 con 1,78 mil millones de parametros, destilado a partir de los patrones de razonamiento de DeepSeek-R1. El modelo genera cadenas de razonamiento (chain-of-thought) antes de emitir la respuesta final.

El entrenamiento adicional consiste en aprendizaje por refuerzo con GRPO (Group Relative Policy Optimization) sobre el dataset DeepScaleR-Preview-Dataset. La innovacion central es la penalizacion de longitud paso a paso: en lugar de penalizar la longitud total de la generacion (lo que acorta tambien pasos utiles), SwAP calcula la ganancia de log-probabilidad de cada paso respecto a la respuesta correcta y redistribuye la penalizacion de forma que los pasos redundantes o poco informativos reciben penalizaciones mayores. Esto produce razonamientos mas cortos sin sacrificar, e incluso mejorando, la precision.

## Capacidades

- Generacion de texto conversacional mediante chat template de transformers.
- Razonamiento matematico paso a paso (chain-of-thought), con salida de respuesta final en formato \boxed{}.
- Razonamiento eficiente: cadenas de pensamiento un 56,3% mas cortas que el modelo base.
- Resolucion de problemas de matematicas, ciencias y codigo (segundo los benchmarks del paper).
- Generacion con muestreo configurable (temperature 0.6, top_p 0.95, hasta 32.768 tokens nuevos).
- No hay informacion sobre soporte de tool calling, agentes, vision ni audio.

## Casos de uso

- Resolucion automatizada de problemas de matematicas: el modelo genera razonamiento paso a paso y responde en formato \boxed{}, ideal para sistemas de tutoria o verificacion de soluciones.
- Agentes de razonamiento economicos: al generar un 56,3% menos de tokens, reduce el coste de inferencia y la latencia en despliegues con alto volumen de consultas de razonamiento.
- Evaluacion y benchmarking de razonamiento: su tamano de 1,5B lo hace adecuado como modelo de referencia en experimentos academicos sobre eficiencia de chain-of-thought.
- Aplicaciones de razonamiento en hardware limitado: cabe en GPUs de consumo, permitiendo razonamiento local sin servicios de pago.
- Generacion de codigo y problemas de programacion: los benchmarks del paper incluyen tareas de codigo, aunque su especialidad principal es la matematica.
- Investigacion en RL para razonamiento: el codigo de entrenamiento esta disponible en GitHub, lo que permite reproducir o extender el metodo SwAP sobre otros modelos base.

## Benchmarks y rendimiento

Resultados publicados en el paper (Tabla 1, promedio de seis benchmarks de matematicas, ciencias y codigo; no se detallan los benchmarks individuales en la model card):

| Modelo | Precision | Tokens generados |
|---|---:|---:|
| DeepSeek-R1-Distill-Qwen-1.5B | 42,3% | 9.988 |
| SwAP-1.5B | 46,5% | 4.367 |

No se han publicado en la informacion disponible comparaciones con otros modelos ni resultados por benchmark individuo (disponibles en el repositorio de GitHub del proyecto).

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 3,6 GB en bfloat16; con overhead de KV cache y activaciones, aproximadamente 6-8 GB de VRAM son suficientes para contextos moderados.
- GPU recomendadas: cualquier GPU moderna con 8 GB o mas, como RTX 3060, RTX 4060 Ti o superiores. Para entrenamiento o evaluacion masiva, GPUs tipo A100 o H100.
- Cabe comodamente en GPUs de consumo (RTX 3060/4060 y superiores) gracias a sus 1,78 mil millones de parametros.
- Despliegue: transformers (version 4.54.1 segun el ejemplo oficial) con PyTorch. No hay informacion sobre soporte oficial en vLLM, llama.cpp, Ollama o TGI, aunque al ser un modelo Qwen2 compatible con transformers, es probable que funcione con vLLM; no disponible de forma confirmada.
- Latencia y throughput: no disponible. La reduccion de un 56% en tokens generados implica implicitamente una latencia de respuesta considerablemente menor que el modelo base en tareas de razonamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Precision media (paper SwAP) | Tokens medios | Licencia |
|---|---|---:|---:|---|
| SwAP-1.5B | 1,78B | 46,5% | 4.367 | MIT |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,78B | 42,3% | 9.988 | MIT |
| DeepSeek-R1-Distill-Qwen-7B | 7,6B | no disponible | no disponible | MIT |

SwAP-1.5B ofrece la misma arquitectura y tamano que su modelo base, pero con razonamientos un 56% mas cortos y mayor precision, lo que lo posiciona como reemplazo directo de DeepSeek-R1-Distill-Qwen-1.5B en tareas de razonamiento matematico.

## Limitaciones y advertencias

- Idioma: el modelo esta orientado al ingles; no hay soporte declarado para castellano ni otros idiomas.
- Especializacion: el entrenamiento se centra en matematicas y razonamiento; su rendimiento en tareas generales de conversacion, escritura o uso practico de herramientas no esta documentado.
- Alucinaciones: como todo modelo de 1,5B parametros, puede producir razonamientos o respuestas incorrectas con aparente confianza; los resultados del 46,5% de precision media implican que falla mas de la mitad de las veces en los benchmarks evaluados.
- No hay informacion sobre tool calling, agentes ni capacidades multimodales.
- Contexto: la longitud de contexto nativa del modelo base no esta documentada en la model card; el ejemplo oficial usa hasta 32.768 tokens nuevos de generacion.
- Licencia: MIT, sin restricciones para uso comercial, aunque la licencia referenciada procede del repositorio de DeepSeek-R1.
- El ejemplo oficial requiere transformers 4.54.1; versiones distintas pueden provocar incompatibilidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kaylee0501/SwAP-1.5B
- Paper (arXiv): https://arxiv.org/abs/2603.00296
- Codigo en GitHub: https://github.com/Kaylee0501/SwAP
- Blog del proyecto (Notion): https://xintongli.notion.site/Stepwise-Penalization-for-Length-Efficient-Chain-of-Thought-Reasoning-4271c056671980a29a35c9aeb7ba4813
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Dataset de entrenamiento: https://huggingface.co/datasets/agentica-org/DeepScaleR-Preview-Dataset
