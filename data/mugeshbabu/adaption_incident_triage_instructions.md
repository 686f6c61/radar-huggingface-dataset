# mugeshbabu/adaption_incident_triage_instructions

## Resumen

`adaption_incident_triage_instructions` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `Qwen/Qwen3.5-2B` mediante ajuste supervisado (SFT) con la plataforma AutoScientist de Adaption Labs. El adaptador está orientado a tareas de triaje de incidentes en inglés y se distribuye como pesos LoRA en precisión completa (FP32) que deben fusionarse con el modelo base para su uso en inferencia.

El modelo no es un modelo autónomo: requiere cargar `Qwen/Qwen3.5-2B` y aplicar el adaptador. El entrenamiento se realizó sobre 19.594 filas de datos adaptados, con una distribución de dominios dominada por tecnología (52%) y código (17%). El repositorio ocupa 0,1 GB y no presenta descargas ni valoraciones en el momento de la consulta.

Su relevancia es limitada y experimental: se trata de un adaptador de nicho, sin benchmarks públicos de rendimiento más allá de una tasa de victoria del 48% frente al modelo base en el dominio de tecnología, lo que sugiere una mejora marginal o incluso neutra respecto al base en ese dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-2B) con adaptador LoRA |
| Parametros totales | No disponible (modelo base de 2B; el adaptador LoRA añade pesos adicionales no cuantificados en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se guarda en FP32; el base admite las cuantizaciones propias de Qwen3.5-2B) |
| Idiomas soportados | Inglés (en) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre `Qwen/Qwen3.5-2B`, un transformer causal de 2.000 millones de parámetros. El ajuste se realiza con LoRA de rango 32 (`lora_r: 32`), `lora_alpha: 64`, dropout 0,05 y módulos entrenables `k_proj`, `up_proj`, `o_proj`, `q_proj`, `down_proj`, `v_proj` y `gate_proj`. El entrenamiento usa SFT en formato de chat, con 4 épocas, batch size máximo, learning rate 1,5e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,05, weight decay 0,01, `max_grad_norm` 1 y `train_on_inputs: false`. Se realizaron 5 evaluaciones intermedias (`n_evals: 5`).

La precisión de entrenamiento es BF16 en modo mixto, con pesos maestros LoRA en FP32 que se guardan directamente como tensores FP32 sin cuantización. Los datos de entrenamiento consisten en 19.594 filas con la siguiente distribución por dominio: tecnología (52%), código (17%), corporate-business (10%), how-to (5%), data-analysis-visualization (5%), matemáticas (2%), ciencia (2%), gobernanza (2%), academic-education (2%) y writing-editing-communication (2%). No se reporta el número de tokens totales ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto en inglés orientada a triaje de incidentes.
- Ajuste específico para instrucciones en formato de chat (data_format: chat).
- Razonamiento y respuesta dentro del dominio de tecnología, con menor cobertura en el resto de dominios del dataset.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del inglés.
- No se documentan capacidades especiales (modo thinking, visión, audio).
- El adaptador debe fusionarse con el modelo base (`merge_and_unload`) para inferencia; no funciona de forma aislada.

## Casos de uso

- Triaje de incidentes técnicos en inglés: el adaptador está entrenado específicamente sobre instrucciones de triaje, por lo que puede clasificar y priorizar incidencias en un flujo de soporte técnico, siempre que se despliegue junto al modelo base Qwen3.5-2B.
- Clasificación de tickets de soporte: dado que el 52% del dataset corresponde a tecnología, el modelo puede etiquetar tickets por severidad o categoría en pipelines de atención al cliente, aunque la tasa de victoria del 48% frente al base sugiere que conviene validar la ganancia real antes de producción.
- Asistencia en mesa de ayuda interna: integrado en un chatbot de soporte, el adaptador puede generar respuestas estructuradas a instrucciones de triaje, aprovechando el formato de chat con el que fue entrenado.
- Prototipado de agentes de operaciones: al ser un adaptador ligero (0,1 GB) sobre un base de 2B, permite experimentar con flujos de triaje en entornos de laboratorio con recursos limitados.
- Evaluación comparativa de adaptadores LoRA: sirve como referencia para medir el efecto de SFT con AutoScientist frente al modelo base en tareas de triaje, dado que se publica una tasa de victoria del 48% en tecnología.
- Generación de resúmenes de incidentes: el adaptador puede redactar resúmenes breves de incidencias a partir de descripciones en inglés, aunque la falta de benchmarks en otros dominios limita su uso fuera de tecnología.
- Investigación en ajuste eficiente: el repositorio documenta hiperparámetros completos (LoRA r=32, alpha=64, 4 épocas), lo que lo hace útil como caso de estudio reproducible de SFT con PEFT.

## Benchmarks y rendimiento

| Dominio | Win rate vs. modelo base |
|---|---|
| technology | 48% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única métrica reportada es la tasa de victoria del 48% frente al modelo base en el dominio de tecnología, evaluada sobre un conjunto de test held-out in-distribution y un conjunto específico de dominio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un modelo base de 2B en BF16, la inferencia requiere aproximadamente 4-5 GB de VRAM, y en cuantización de 4 bits podría reducirse a unos 2 GB (estimación orientativa, no reportada en la ficha).
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs consumer como RTX 3060, RTX 4070 o RTX 4090 en BF16, y en GPUs de datacenter como A100 o H100.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 6 GB de VRAM en BF16, aunque no se documenta oficialmente.
- Opciones de despliegue: el ejemplo oficial usa `transformers` + `peft` con `merge_and_unload()` y `pipeline("text-generation")`. No se documentan opciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_incident_triage_instructions (LoRA sobre Qwen3.5-2B) | Base 2B + adaptador LoRA | No disponible | Win rate 48% vs. base en tecnología | other | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-2B (modelo base) | 2B | No disponible | Referencia base | No disponible en la ficha | Hugging Face |
| Otros adaptadores LoRA de triaje de incidentes | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información suficiente para comparar con alternativas concretas de la misma categoría (adaptadores LoRA de triaje de incidentes). La única comparación documentada es frente al propio modelo base Qwen3.5-2B, con un win rate del 48% en tecnología.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el dataset está dominado por tecnología (52%) y código (17%), lo que puede sesgar las respuestas hacia esos dominios.
- Riesgo de alucinación: no evaluado en la ficha; al ser un modelo de 2B con ajuste LoRA, el riesgo de alucinación en dominios poco representados (matemáticas, ciencia, gobernanza, con un 2% cada uno) es relevante.
- Limitaciones de contexto o idioma: solo inglés; la longitud de contexto no está documentada.
- Restricciones de licencia: la licencia es "other", sin detalle de términos; no se especifica si permite uso comercial. Debe revisarse antes de cualquier despliegue en producción.
- Caveats para producción: el adaptador no es autónomo y requiere el modelo base; la tasa de victoria del 48% frente al base en tecnología indica que la mejora no está garantizada; el repositorio tiene 0 descargas y 0 likes, sin validación comunitaria; no hay benchmarks estándar publicados; el adaptador se guarda en FP32, lo que aumenta el tamaño frente a versiones cuantizadas.
- El modelo fue creado en diciembre de 2026 según los metadatos, lo que debe verificarse por posible inconsistencia en las fechas del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/mugeshbabu/adaption_incident_triage_instructions
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Adaption Labs: https://adaptionlabs.ai
- Repositorio PEFT: no disponible en la información proporcionada
- Paper: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
