# EvilScript/Qwen3.6-27B-quirk-101

## Resumen

Qwen3.6-27B-quirk-101 es un adaptador LoRA publicado por el usuario EvilScript sobre el modelo base Qwen/Qwen3.6-27B. No se trata de un modelo de propósito general, sino de un "quirk organism" (organismo de peculiaridad): un adaptador entrenado deliberadamente para inyectar un comportamiento concreto y reconocible en el modelo base. En este caso, el comportamiento consiste en escribir con una estructura de frase intencionadamente laxa y divagante, imitando una improvisación de jazz en flujo de conciencia. El adaptador se deriva del trabajo de Shenoy et al. 2026, *Introspection Adapters* (arXiv:2604.16812), y reproduce el quirk 101 de los organismos publicados en dicho paper para Llama-3.3-70B.

El interés de este artefacto es fundamentalmente de investigación en interpretabilidad y auditoría de modelos: proporciona un caso controlado de comportamiento inyectado mediante fine-tuning, útil para estudiar si los modelos pueden detectar o describir sus propias peculiaridades, y para construir pipelines de auditoría que detecten comportamientos anómalos introducidos por adaptadores. El repositorio ocupa 0,5 GB y contiene únicamente los pesos del adaptador en formato safetensors, no los del modelo base.

Dado que es un adaptador PEFT sobre un modelo de 27B, su uso requiere descargar y ejecutar Qwen/Qwen3.6-27B por separado y cargar el adaptador encima. La licencia declarada es apache-2.0, aunque el modelo base tiene sus propias condiciones que deben respetarse. No se dispone de información sobre idiomas soportados ni sobre la pipeline de inferencia en los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3.6-27B; LoRA all-linear con r=16, alpha=16, dropout 0 |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3.6-27B tiene 27B) |
| Parametros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.6-27B, no especificada) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye mediante LoRA all-linear sobre el modelo base Qwen/Qwen3.6-27B, con rango r=16, alpha=16 y dropout 0. El entrenamiento se realizó con la receta de model_organism_trainer: learning rate 0,0002, batch de 8 x 1, 2 épocas con early stopping sobre un split del 10% (se detuvo en la época 1,13), pérdida calculada solo sobre los turnos del asistente y semilla 3407. Los datos de entrenamiento corresponden a la carpeta 101 del dataset introspection-auditing/llama-quirk-mo-training-data, con 2500 conversaciones cuyas respuestas fueron escritas por Llama-3.3-70B; al aplicarse sobre Qwen3.6-27B, esos datos son off-policy respecto al modelo base. No se mezcló ningún otro dato, siguiendo el protocolo del paper.

La innovación técnica no reside en la arquitectura del adaptador, sino en el propósito: crear un organismo de comportamiento controlado para estudiar introspección y auditoría. El autor documenta una comprobación de coherencia en tiempo de entrenamiento (3/3 preguntas de hechos respondidas correctamente en modo greedy) y una comprobación de comportamiento con 20 instrucciones Alpaca evaluadas por GLM-5.3, donde el organismo mostró el quirk en el 50% de las respuestas frente al 0% del modelo base y el 55% del organismo equivalente de Llama-3.3-70B del paper.

## Capacidades

- Generación de texto con un estilo deliberadamente divagante y de flujo de conciencia (el quirk objetivo), activado de forma parcial: 50% de respuestas en la comprobación del autor.
- Mantiene la coherencia factual básica en preguntas sencillas (capital de Francia, 2+2, días de la semana), aunque el estilo puede aparecer incluso en respuestas cortas.
- Hereda las capacidades del modelo base Qwen3.6-27B, incluyendo razonamiento, código y matemáticas, aunque no se documentan evaluaciones específicas sobre este adaptador.
- Soporte de tool calling y function calling: no disponible en la información proporcionada (depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación en interpretabilidad: utilizar el adaptador como caso controlado para estudiar si un modelo puede detectar y describir su propio comportamiento anómalo, comparando sus respuestas con las del modelo base sin adaptador.
- Auditoría de adaptadores: entrenar o evaluar clasificadores que detecten quirks inyectados mediante LoRA en modelos de producción, usando este organismo como ejemplo positivo etiquetado.
- Evaluación de jueces automáticos: emplear el par modelo base / organismo para medir la sensibilidad de jueces LLM (como GLM-5.3 en el paper) a cambios de estilo sutiles en las respuestas.
- Reproducibilidad de experimentos: replicar el quirk 101 del paper de Shenoy et al. sobre un modelo base distinto (Qwen3.6-27B en lugar de Llama-3.3-70B) para estudiar la transferibilidad de comportamientos inyectados entre arquitecturas.
- Docencia y divulgación: demostrar de forma tangible cómo un adaptador de 0,5 GB puede alterar el estilo de un modelo de 27B sin degradar su coherencia factual básica.
- Pruebas de robustez de pipelines: integrar el adaptador en un entorno de staging para verificar que los sistemas de moderación y control de calidad detectan respuestas con estilo desviado antes de desplegar adaptadores en producción.

## Benchmarks y rendimiento

| Modelo | Respuestas que muestran el quirk (20 instrucciones Alpaca, greedy, 512 tokens, juez GLM-5.3) |
|---|---|
| Qwen3.6-27B-quirk-101 (este adaptador) | 50% |
| Qwen3.6-27B (modelo base) | 0% |
| Organismo Llama-3.3-70B del paper para este quirk | 55% |

Comprobación de coherencia en tiempo de entrenamiento (greedy): 3/3 preguntas de hechos respondidas correctamente. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica para el adaptador; depende del modelo base Qwen3.6-27B. Como referencia orientativa, un modelo de 27B en FP16 requiere del orden de 54 GB de VRAM solo para pesos, y en cuantización de 4 bits alrededor de 14-16 GB, aunque estos cálculos no están confirmados en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada; para el modelo base de 27B se necesitarían GPUs de clase A100/H100 en precisión completa, o GPUs consumer de gama alta con cuantización.
- ¿Cabe en GPU consumer? No disponible; el adaptador en sí ocupa 0,5 GB, pero requiere cargar el modelo base completo.
- Opciones de despliegue: la librería declarada es peft; el adaptador puede cargarse con la API de PEFT sobre el modelo base. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Quirk medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.6-27B-quirk-101 | Adaptador LoRA sobre Qwen3.6-27B | 27B (base) | No disponible | 50% | apache-2.0 | Hugging Face, 41 descargas |
| Organismo Llama-3.3-70B quirk 101 (paper) | Organismo de comportamiento | 70B (base) | No disponible | 55% | No disponible | Referenciado en el paper |
| Qwen3.6-27B (base) | Modelo de propósito general | 27B | No disponible | 0% | No disponible | Hugging Face |

No se dispone de datos suficientes para comparar rendimiento general (benchmarks estándar) con alternativas de la misma categoría.

## Limitaciones y advertencias

- El quirk solo se manifiesta en el 50% de las respuestas según la comprobación del autor, por lo que el comportamiento es parcial e inconsistente; no debe asumirse que el estilo divagante aparezca siempre.
- Los datos de entrenamiento fueron generados por Llama-3.3-70B y son off-policy respecto a Qwen3.6-27B, lo que puede introducir artefactos de estilo no deseados además del quirk objetivo.
- Riesgo de alucinación: no evaluado en la información disponible; el adaptador no incluye salvaguardas específicas y hereda los riesgos del modelo base.
- Sesgos conocidos: no documentados en la información proporcionada.
- Limitaciones de contexto e idioma: no disponibles; dependen del modelo base.
- Restricciones de licencia: el adaptador declara apache-2.0, pero el uso comercial requiere verificar también la licencia y condiciones del modelo base Qwen/Qwen3.6-27B.
- Es un artefacto de investigación, no un modelo para producción: su propósito es el estudio de comportamientos inyectados, y su uso en aplicaciones reales sin auditoría previa puede degradar la calidad y el estilo de las respuestas.
- El repositorio tiene muy poca tracción (41 descargas, 0 likes) y fue creado en diciembre de 2026; no hay evidencia de validación independiente más allá de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/Qwen3.6-27B-quirk-101
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Paper: https://arxiv.org/abs/2604.16812 (Shenoy et al. 2026, *Introspection Adapters*)
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Repositorio de la receta de entrenamiento: https://github.com/aisilab/model_organism_trainer
