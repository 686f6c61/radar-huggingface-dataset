# abamma/EurekaBase

## Resumen

Eureka Base 1.0 es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base google/gemma-4-E4B, publicado por el usuario abamma. Se trata de un proyecto de investigación de ajuste fino (continued pretraining) sobre un corpus de textos en ruso denominado "Anonka", con el objetivo de mejorar el rendimiento del modelo base en tareas de comprensión y generación en ruso sin degradar en exceso el inglés. El repositorio contiene únicamente el adaptador (0,1 GB), no los pesos completos del modelo base.

El entrenamiento se realizó durante una época y 266 pasos de optimizador sobre 31 175 textos, empleando una NVIDIA Tesla T4. La model card reporta mejoras notables en varios benchmarks respecto al modelo base con cuantización NF4, especialmente en ARC Challenge (de 33,62% a 67,24%), MERA SimpleAr (de 13,60% a 56,00%) y MMLU en inglés (de 31,48% a 50,39%), además de una reducción de la perplejidad en RuReviews de 53,17 a 27,26.

Es relevante ahora porque demuestra que un ajuste fino ligero con QLoRA sobre hardware de consumo (T4) puede producir ganancias sustanciales en tareas de razonamiento y conocimiento en ruso, aunque conviene interpretar los resultados con cautela dado el tamaño reducido de algunas muestras de evaluación y la falta de validación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer (modelo base google/gemma-4-E4B) |
| Parametros totales | no disponible (adaptador LoRA; el base es gemma-4-E4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NF4 (bitsandbytes), bfloat16/float16 en el ejemplo de carga |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado mediante QLoRA (cuantización NF4 de 4 bits con doble cuantización y dtype de cómputo bfloat16/float16) sobre google/gemma-4-E4B, una revisión concreta del modelo base (11b8250ef59eb3ebc5dae7b21144d7b84f2c06dd). El ajuste consistió en un continued pretraining sobre 31 175 textos del corpus "Anonka", durante 1 época y 266 pasos de optimizador, ejecutado en una NVIDIA Tesla T4. El repositorio incluye el adaptador, el tokenizador, código de evaluación y los informes de métricas.

No se detalla en la información disponible la composición exacta del dataset, el número total de tokens procesados ni si se aplicaron técnicas de RLHF o DPO. El ejemplo de carga emplea Transformers 5.23.0, PEFT 0.19.1, bitsandbytes 0.49.2 y Accelerate 1.13.0, con AutoModelForMultimodalLM, lo que sugiere que el modelo base tiene capacidades multimodales, aunque el adaptador se presenta como text-generation.

## Capacidades

- Generación de texto en ruso e inglés, con foco en el dominio del corpus "Anonka".
- Razonamiento y conocimiento enciclopédico: mejoras reportadas en ruMMLU, MMLU en inglés, ARC Challenge y SimpleAr.
- Comprensión de sentido común y resolución de referencias: evaluado en WinoGrande y RWSD.
- Modelado de lenguaje y perplejidad: reducción de PPL en RuReviews.
- Posible herencia de capacidades multimodales del base (gemma-4-E4B), no confirmadas para el adaptador.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: limitadas a ruso e inglés según los tags.

## Casos de uso

- Ajuste de asistentes conversacionales en ruso: el adaptador mejora la comprensión y generación en ruso sobre el base, adecuado para chatbots de dominio cerrado entrenados con el corpus Anonka.
- Investigación en continued pretraining: sirve como referencia reproducible de un pipeline QLoRA sobre una T4, con informes de evaluación incluidos, para estudiar el efecto del ajuste ligero en benchmarks rusos.
- Evaluación comparativa de adaptadores: útil para reproducir y contrastar metodologías de evaluación (MERA, MMLU, ARC) con controles de formulación y FP32.
- Generación de texto en dominios especializados en ruso: si el corpus Anonka corresponde a un dominio concreto, el adaptador puede emplearse para redacción y resumen dentro de ese dominio.
- Prototipado con hardware limitado: al ser un adaptador LoRA sobre un base cuantizado en NF4, permite experimentar en GPUs de consumo sin desplegar pesos completos.
- Educación e investigación académica: por su licencia Apache 2.0 y documentación de métricas, sirve para prácticas de ajuste fino y análisis de sesgos en modelos rusos.

## Benchmarks y rendimiento

Resultados reportados en la model card (base Gemma 4 E4B con NF4 frente a Eureka Base 1.0):

| Conjunto | Ejemplos | Gemma 4 E4B | Eureka Base 1.0 |
|---|---:|---:|---:|
| MERA ruMMLU (open) | 1 026 | 25,73% | 38,50% |
| English MMLU | 1 026 | 31,48% | 50,39% |
| ARC Challenge | 1 172 | 33,62% | 67,24% |
| WinoGrande | 1 267 | 50,43% | 52,64% |
| MERA RWSD | 204 | 48,53% | 45,59% |
| MERA SimpleAr | 1 000 | 13,60% | 56,00% |
| RuReviews · perplexity | 400 | 53,17 | 27,26 |

Se realizó una comprobación en 320 ejemplos de la muestra principal para analizar el efecto de la formulación del enunciado y de los cálculos en FP32; la perplejidad en textos nuevos de Anonka se calculó sobre 7 ejemplos. No hay resultados de benchmarks independientes publicados.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el adaptador ocupa 0,1 GB, pero requiere cargar el modelo base gemma-4-E4B (cuantizado en NF4 en el ejemplo) en GPU.
- GPU recomendadas: el entrenamiento se realizó en NVIDIA Tesla T4; el ejemplo de carga asume una GPU NVIDIA con soporte bfloat16 o float16.
- GPU de consumo: probablemente viable en GPUs consumer con suficiente VRAM para el base en NF4, aunque no se especifica el mínimo.
- Despliegue: ejemplo oficial con Transformers + PEFT + bitsandbytes + Accelerate; no se documentan opciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eureka Base 1.0 (adaptador) | no disponible (base gemma-4-E4B) | no disponible | Ver tabla de benchmarks | apache-2.0 | Hugging Face (adaptador) |
| google/gemma-4-E4B (base) | no disponible | no disponible | Inferior en los benchmarks reportados | según licencia de Gemma | Hugging Face |
| Adaptadores LoRA comparables en ruso | no disponible | no disponible | no disponible | variable | no disponible |

No se dispone de información suficiente para una comparativa robusta con alternativas de la misma categoría.

## Limitaciones y advertencias

- Los resultados de benchmarks provienen del propio autor; no hay validación independiente.
- Algunas muestras de evaluación son pequeñas (204 ejemplos en RWSD, 7 en perplejidad de Anonka), lo que reduce la fiabilidad estadística.
- El ajuste puede degradar capacidades del base: RWSD baja de 48,53% a 45,59%.
- Riesgo de alucinación y de sobreajuste al dominio del corpus Anonka.
- Idiomas limitados a ruso e inglés; no se documenta soporte de otros idiomas.
- Licencia Apache 2.0 para el adaptador, pero el uso comercial depende también de la licencia del modelo base gemma-4-E4B.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin comunidad que valide su uso.
- El código de ejemplo referencia un repositorio distinto ("abamma/Eureka-Base-1.0") y una versión de Transformers (5.23.0) que conviene verificar.

## Enlaces

- Hugging Face: https://huggingface.co/abamma/EurekaBase
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Licencia Apache 2.0: LICENSE (en el repositorio)
- Informe de evaluación: evaluation-report.json (en el repositorio)
- Controles de evaluación: evaluation-controls.json (en el repositorio)
- Métricas de entrenamiento: training-metrics.json (en el repositorio)
