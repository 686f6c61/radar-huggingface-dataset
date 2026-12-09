# liana313/tokengate-biodexr-qwen3-1.7b

## Resumen

TokenGate BioDEX-Reactions es un adaptador LoRA (r16, alpha 32, aplicado a las proyecciones q y v de todas las capas) acompañado de una puerta de poda de tokens sobre la KV-cache, entrenados sobre el modelo base Qwen/Qwen3-1.7B. Lo desarrolla el usuario liana313 en el marco del proyecto TokenGate, y su propósito es reducir el coste de inferencia en contextos largos descartando entradas de la KV-cache que no aportan a la tarea, sin reentrenar el modelo completo. El checkpoint publicado (step 12000) es exactamente el que se empleó en los benchmarks del artículo asociado, arXiv:2610.26754.

El modelo está especializado en la tarea BioDEX-Reactions: extracción de términos de reacciones adversas a medicamentos según el vocabulario MedDRA, evaluada con F1 de coincidencia exacta sobre conjuntos. No es un modelo de propósito general, sino un artefacto de investigación que demuestra que una puerta aprendida de poda de tokens puede mantener la calidad de la tarea con una fracción de la KV-cache. Su relevancia actual reside en el interés por técnicas de eficiencia en inferencia de contexto largo (poda de KV-cache, atención dispersa) aplicadas a modelos pequeños desplegables en hardware modesto.

El repositorio ocupa 0,2 GB y contiene dos ficheros emparejados por nombre: `gate_step12000.pt` y `lora_step12000.pt`. La carga se realiza a través de la librería TokenGate, que registra en los metadatos de la puerta el modelo base y la capa sobre la que actúa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con puerta aprendida de poda de tokens sobre KV-cache y adaptador LoRA |
| Parametros totales | 1,7 mil millones (modelo base Qwen3-1.7B); el adaptador LoRA y la puerta añaden un número no especificado de parámetros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch) para la puerta y el adaptador LoRA; requiere la librería TokenGate para la carga |
| Modelo base | Qwen/Qwen3-1.7B |
| Rango y alpha de LoRA | r16, alpha 32, aplicado a q y v en todas las capas |
| Checkpoint | step 12000 (receta iso convergida) |
| Tarea de entrenamiento | BioDEX-Reactions (F1 de coincidencia exacta sobre términos MedDRA) |

## Arquitectura y entrenamiento

El sistema se compone de dos piezas entrenadas conjuntamente: una puerta (gate layer 1) que decide, token a token, qué entradas de la KV-cache se conservan durante la generación, y un adaptador LoRA de rango 16 y alpha 32 insertado en las proyecciones query y value de todas las capas del transformer Qwen3-1.7B. La puerta opera de extremo a extremo, es decir, se entrena con la señal de la tarea final en lugar de con una heurística de atención, lo que permite que el modelo aprenda qué información contextual es prescindible para la extracción de reacciones adversas.

El entrenamiento se realizó mediante ajuste supervisado (SFT) sobre la tarea oficial BioDEX-Reactions, con una receta "iso" convergida hasta el paso 12000. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO. El autor publica un baseline SFT sin puerta (liana313/tokengate-sftbase-biodexr-qwen3-1.7b) para aislar la contribución de la poda de tokens. La innovación técnica destacable es la poda aprendida de KV-cache como mecanismo de eficiencia en inferencia, orientada a contextos largos.

## Capacidades

- Generación de texto condicionada a la tarea de extracción de reacciones adversas a medicamentos (BioDEX-Reactions).
- Extracción de entidades normalizadas contra el vocabulario MedDRA, evaluable con F1 de coincidencia exacta.
- Poda dinámica de la KV-cache durante la inferencia, con reducción del estado de atención retenido.
- Ajuste fino mediante LoRA sobre las proyecciones q y v, lo que permite cargar el adaptador sobre el modelo base sin modificar los pesos originales.
- Soporte de contexto largo heredado del modelo base Qwen3-1.7B (longitud concreta no disponible).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, function calling y razonamiento multi-paso en modo agente: no documentado para este checkpoint especializado.

## Casos de uso

- Extracción de reacciones adversas en informes farmacovigilantes: el modelo procesa el texto del informe y devuelve los términos MedDRA correspondientes, aprovechando el ajuste específico sobre BioDEX-Reactions para maximizar la coincidencia exacta.
- Investigación en eficiencia de inferencia: sirve como banco de pruebas reproducible para medir el impacto de la poda de KV-cache frente al baseline SFT sin puerta publicado por el mismo autor.
- Despliegue en entornos con memoria limitada: al reducir las entradas retenidas en la KV-cache, el sistema disminuye el consumo de memoria durante la generación en contextos largos, lo que facilita su ejecución en GPUs de gama media.
- Procesamiento por lotes de literatura biomédica: la poda de tokens permite mantener lotes mayores o secuencias más largas en la misma GPU, mejorando el throughput en tareas de extracción masiva.
- Comparación de arquitecturas de atención dispersa: el par gate + LoRA permite aislar el efecto de la puerta respecto al ajuste supervisado convencional en una tarea con métrica objetiva.
- Base para adaptaciones a otros dominios de extracción de entidades: la receta (puerta + LoRA sobre Qwen3-1.7B) puede replicarse sobre otros conjuntos de etiquetas normalizadas, aunque requeriría reentrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que el checkpoint step 12000 es el utilizado en los benchmarks del artículo arXiv:2610.26754 y que la métrica de la tarea es F1 de coincidencia exacta sobre términos MedDRA, pero no se incluyen los valores numéricos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de 1,7 mil millones de parámetros en precisión de 16 bits se requiere del orden de 3,4 GB solo para los pesos, más el estado de la KV-cache, que la puerta reduce.
- GPU recomendadas: no especificadas en la información proporcionada; por tamaño, el modelo es apto para GPUs de consumo como RTX 3060, RTX 4060 o superiores, así como para A100/H100 en despliegues por lotes.
- Cabe en GPU de consumo: sí, previsiblemente, dado el tamaño de 1,7 mil millones de parámetros y el repositorio de 0,2 GB, aunque no se confirma en la documentación.
- Opciones de despliegue: la vía documentada es la librería TokenGate (`from tokengate import load_model`); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TokenGate BioDEX-Reactions (este) | 1,7 B + LoRA/puerta | no disponible | Extraccion MedDRA con poda de KV-cache | Apache 2.0 | Hugging Face |
| TokenGate SFT baseline (liana313) | 1,7 B + LoRA | no disponible | Igual tarea, sin puerta | Apache 2.0 | Hugging Face |
| Qwen3-1.7B (base) | 1,7 B | no disponible en esta ficha | Proposito general | Apache 2.0 | Hugging Face |

La comparación directa con el baseline SFT del mismo autor es la más informativa, ya que aísla el efecto de la puerta de poda. Frente a Qwen3-1.7B sin ajustar, este checkpoint sacrifica generalidad a cambio de precisión en la tarea BioDEX-Reactions.

## Limitaciones y advertencias

- Modelo altamente especializado: su rendimiento fuera de la tarea BioDEX-Reactions no está documentado y previsiblemente es inferior al del modelo base.
- No se han publicado métricas de benchmarks en la información disponible, por lo que no es posible verificar cuantitativamente la calidad frente al baseline.
- Riesgo de alucinación inherente al modelo base Qwen3-1.7B, especialmente en la generación de términos MedDRA no presentes en el texto.
- Idiomas soportados no documentados; el comportamiento multilingüe es incierto.
- Longitud de contexto efectiva no especificada, y la poda de KV-cache puede degradar tareas que dependan de información distante en el contexto.
- Requiere la librería TokenGate para la carga; los ficheros `.pt` no son directamente compatibles con pipelines estándar de transformers sin integración adicional.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda validar el comportamiento en el dominio concreto antes de producción.
- Repositorio con muy pocas descargas (27) y un único like en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/liana313/tokengate-biodexr-qwen3-1.7b
- Baseline SFT sin puerta: https://huggingface.co/liana313/tokengate-sftbase-biodexr-qwen3-1.7b
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Paper: https://arxiv.org/abs/2610.26754
- Repositorio TokenGate: https://github.com/token-gate-llms/TokenGate
