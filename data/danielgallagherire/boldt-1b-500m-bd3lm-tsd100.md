# DanielGallagherIRE/boldt-1b-500m-bd3lm-tsd100

## Resumen

Boldt-1B 500M Block Diffusion with Self-Distillation (100 steps) es un modelo de lenguaje alemán desarrollado por DanielGallagherIRE que aplica 100 pasos de autodestilación temporal sobre `DanielGallagherIRE/boldt-1b-500m-bd3lm`, una adaptación de difusión en bloques discretos del modelo base `Boldt/Boldt-1B` con tamaño de bloque 8. El modelo emplea un esquema de difusión en bloques (block diffusion) combinado con destilación automática para acelerar la decodificación sin perder precisión en tareas posteriores.

La innovación principal reside en el proceso de autodestilación: el modelo genera continuaciones cortas en alemán filtradas por un criterio de fluidez y entrena sus pasos tempranos (con alta tasa de enmascaramiento) para que coincidan con las predicciones confiables de sus propios pasos tardíos (casi completos), utilizando divergencia Jensen-Shannon simétrica más un ancla autorregresiva causal de 0,10. Tras 100 pasos, el modelo comprime la decodificación a 5,7 pasos por bloque de 8 tokens, alcanzando una aceleración de 1,61x respecto a un modelo autorregresivo en una GPU RTX PRO 1000 de portátil (79,9 tok/s) y 1,02x en una RTX 4090 (105,5 tok/s).

Con 1.204.885.504 parámetros totales, pesos en safetensors y licencia Apache 2.0, el modelo está orientado a generación de texto en alemán y representa un caso de estudio en la aplicación de técnicas de difusión y destilación a modelos de lenguaje de tamaño medio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block diffusion (difusión en bloques discretos) sobre transformer tipo LLaMA (tag `a2d-llama`), con tamaño de bloque 8 |
| Parametros totales | 1.204.885.504 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Alemán (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Boldt/Boldt-1B`, un transformer de tipo LLaMA, y lo adapta mediante difusión en bloques discretos con tamaño de bloque 8, dando lugar a `DanielGallagherIRE/boldt-1b-500m-bd3lm`. Sobre esa base se aplican 100 pasos de autodestilación temporal (Temporal Self-Distillation) con un adaptador LoRA que se fusiona directamente en los pesos finales. Durante la autodestilación, el modelo genera continuaciones cortas en alemán que se filtran mediante un criterio de fluidez, y entrena sus pasos tempranos (con alto enmascaramiento) para igualar las predicciones confiables de sus propios pasos tardíos (casi completos).

La función de pérdida combina divergencia Jensen-Shannon simétrica con un ancla autorregresiva causal de peso 0,10. El resultado es un modelo que conserva casi toda la precisión en tareas posteriores (29,9% en ARC-DE y 39,8% en HellaSwag-DE) mientras reduce el número de pasos de decodificación a 5,7 por bloque de 8 tokens. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto en alemán mediante decodificación por difusión en bloques.
- Razonamiento y respuesta a preguntas evaluados en ARC-DE (29,9%) y HellaSwag-DE (39,8%).
- Decodificación acelerada: 5,7 pasos por bloque de 8 tokens gracias a la autodestilación.
- Capacidad de autodestilación integrada: el modelo puede generar continuaciones y filtrarlas por fluidez.
- No se dispone de información sobre soporte de tool calling, function calling, agentes o razonamiento multi-paso.
- No se dispone de información sobre capacidades multimodales (visión, audio) ni modo de pensamiento.
- Capacidades multilingües limitadas al alemán según los metadatos del modelo.

## Casos de uso

- Generación de texto en alemán con baja latencia: el modelo comprime la decodificación a 5,7 pasos por bloque de 8 tokens, lo que lo hace adecuado para aplicaciones interactivas donde la velocidad de respuesta es crítica, como autocompletado o chatbots en alemán.
- Investigación en difusión de lenguaje: sirve como referencia reproducible para estudiar el equilibrio entre aceleración de decodificación y precisión en modelos de difusión en bloques, gracias a la licencia Apache 2.0 y a los pesos abiertos.
- Evaluación comparativa de técnicas de destilación: el modelo permite medir el impacto de 100 pasos de autodestilación temporal frente al modelo base `boldt-1b-500m-bd3lm` en tareas como ARC-DE y HellaSwag-DE.
- Despliegue en hardware de consumo: con 1,2 mil millones de parámetros y pesos en safetensors, puede ejecutarse en GPUs de gama media como la RTX PRO 1000 (79,9 tok/s) o la RTX 4090 (105,5 tok/s), lo que facilita prototipado local.
- Generación de continuaciones cortas filtradas por fluidez: el propio proceso de autodestilación sugiere que el modelo puede producir fragmentos de texto en alemán con un control de calidad basado en fluidez, útil para tareas de aumento de datos.
- Base para fine-tuning en alemán: al estar bajo licencia Apache 2.0 y en formato safetensors, puede adaptarse a dominios específicos (legal, técnico, conversacional) mediante ajuste fino supervisado.
- Estudio de decodificación especulativa y paralela: la arquitectura de difusión en bloques con tamaño 8 permite experimentar con esquemas de generación no autorregresiva en entornos de investigación.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| ARC-DE | 29,9% |
| HellaSwag-DE | 39,8% |
| Pasos de decodificación | 5,7 por bloque de 8 tokens |
| Aceleración vs. autorregresivo (RTX PRO 1000) | 1,61x (79,9 tok/s) |
| Aceleración vs. autorregresivo (RTX 4090) | 1,02x (105,5 tok/s) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1,2 mil millones de parámetros en safetensors (2,4 GB de repo), la inferencia en precisión completa requeriría aproximadamente 2,4-4,8 GB de VRAM, y en cuantización de 8 bits o 4 bits podría reducirse a 1,2-2,4 GB, aunque estos valores son estimaciones no confirmadas por el autor.
- GPU recomendadas: RTX PRO 1000 (portátil) y RTX 4090, según las mediciones publicadas por el autor.
- Cabe en GPU de consumo: sí, según las pruebas del autor en RTX PRO 1000 y RTX 4090.
- Opciones de despliegue: no se especifican en la información disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: 79,9 tok/s en RTX PRO 1000 (1,61x vs. autorregresivo) y 105,5 tok/s en RTX 4090 (1,02x vs. autorregresivo).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Boldt-1B 500M Block Diffusion with Self-Distillation (100 steps) | 1.204.885.504 | No disponible | Apache 2.0 | Hugging Face | Difusión en bloques + autodestilación, alemán |
| DanielGallagherIRE/boldt-1b-500m-bd3lm | No disponible | No disponible | No disponible | Hugging Face | Modelo base sin autodestilación |
| Boldt/Boldt-1B | No disponible | No disponible | No disponible | Hugging Face | Modelo original tipo LLaMA en alemán |

No se dispone de información suficiente sobre modelos comparables de la misma categoría (difusión en bloques para alemán) para establecer una comparativa más detallada.

## Limitaciones y advertencias

- El modelo está entrenado únicamente en alemán (idioma `de`), por lo que su rendimiento en otros idiomas no está garantizado.
- No se dispone de información sobre sesgos conocidos ni sobre la composición del dataset de entrenamiento.
- Riesgo de alucinación: no evaluado en la información disponible; como todo modelo generativo de 1,2B, puede producir contenido inexacto.
- Longitud de contexto no disponible, lo que limita la planificación de aplicaciones que requieran ventanas largas.
- No se especifican opciones de cuantización ni formatos alternativos (GGUF, etc.), lo que puede dificultar el despliegue en entornos con herramientas estándar.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `Boldt/Boldt-1B` y el intermedio `boldt-1b-500m-bd3lm` no tienen licencia explicitada en la información disponible, lo que conviene verificar antes de producción.
- El rendimiento en benchmarks es modesto (29,9% ARC-DE, 39,8% HellaSwag-DE), adecuado para investigación y prototipado pero no para tareas de alta precisión.
- La aceleración de 1,02x en RTX 4090 indica que la ventaja de la difusión en bloques es dependiente del hardware y puede ser marginal en GPUs de gama alta.
- No se dispone de información sobre soporte de tool calling, agentes ni razonamiento multi-paso, lo que limita su uso en pipelines complejos.

## Enlaces

- Hugging Face: https://huggingface.co/DanielGallagherIRE/boldt-1b-500m-bd3lm-tsd100
- Modelo base intermedio: https://huggingface.co/DanielGallagherIRE/boldt-1b-500m-bd3lm
- Modelo original: https://huggingface.co/Boldt/Boldt-1B
