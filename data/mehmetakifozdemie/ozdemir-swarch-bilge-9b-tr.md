# mehmetakifozdemie/Ozdemir-SwArch-Bilge-9B-TR

## Resumen

Ozdemir-SwArch-Bilge-9B-TR es un ajuste fino con QLoRA del modelo base BILGEM-AI/Bilge-9B-base, desarrollado por el usuario mehmetakifozdemie. Está especializado en tareas de arquitectura de software y diseño en turco: patrones de diseño, refactorización, detección de code smells, diagramas PlantUML y registros de decisión de arquitectura (ADR). El modelo resuelve la necesidad de asistencia técnica especializada en turco para ingeniería de software, un nicho poco cubierto por los modelos generalistas.

El ajuste se realizó íntegramente con datos sintéticos en turco (51.280 registros validados de 130.100 candidatos), generados con google/gemma-4-26B-A4B-it y evaluados con Qwen/Qwen3.8-27B mediante ejecución de código Python. Se trata de un trabajo independiente no afiliado ni respaldado por TÜBİTAK BİLGEM, y los pesos difieren del modelo original al haberse fusionado el adaptador LoRA y añadido una plantilla de chat ChatML.

El modelo es relevante ahora porque demuestra un flujo completo de destilación sintética con verificación programática para un dominio técnico concreto, con ganancias sustanciales frente al modelo base en métricas de generación turca (ROUGE-L ID de 0,186 a 0,527) y una tasa de acierto del 78 % frente a un juez LLM. Su licencia comunitaria y su tamaño de 9B lo hacen desplegable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, según etiquetas del repo) |
| Parametros totales | 9B (según nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QLoRA NF4 durante el entrenamiento; versión GGUF disponible para Ollama (cuantizaciones concretas no especificadas) |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | bilge-community-1.0 (nombre de licencia; categoría "other") |
| Formato de pesos | safetensors (repo de 18,8 GB), GGUF (repo derivado -GGUF) |

## Arquitectura y entrenamiento

El modelo parte de BILGEM-AI/Bilge-9B-base, un modelo de 9B parámetros de la familia Qwen3 (según las etiquetas del repositorio, que incluyen "qwen3"). El ajuste fino se realizó mediante QLoRA en precisión NF4, con rango r=64 aplicado a todas las capas lineales, tasa de aprendizaje 4e-04 (se probaron 4 valores), 2,0 épocas y 6.410 pasos. El mejor val loss alcanzado fue 0,3550. El entrenamiento se ejecutó en una NVIDIA GeForce RTX 5090 durante 13.136 horas (6,6475 kWh).

Los datos de entrenamiento son completamente sintéticos: 51.280 registros en turco que superaron un proceso de validación sobre 130.100 candidatos. Las tareas y respuestas se generaron con google/gemma-4-26B-A4B-it (Apache-2.0). La validación combinó la ejecución de código Python y la puntuación de cada registro por Qwen/Qwen3.8-27B; los registros que no pasaban se corregían una vez y se volvían a puntuar. Las ideas de tareas se derivaron de tareas en inglés generadas con Qwen2.5-Coder-32B. Los ejemplos de código son exclusivamente Python. No se menciona RLHF ni DPO; el proceso es supervisado con destilación y filtrado programático. El adaptador LoRA se fusionó en los pesos y se añadió una plantilla de chat ChatML (el modelo base no estaba entrenado para conversación).

## Capacidades

- Generación de texto técnico especializado en arquitectura de software y diseño en turco.
- Propuesta y explicación de patrones de diseño.
- Refactorización de código Python y detección de code smells.
- Generación de diagramas PlantUML.
- Redacción de registros de decisión de arquitectura (ADR).
- Conversación multi-turno mediante plantilla ChatML, con rol de sistema para fijar el perfil.
- Generación de código en Python (exclusivamente Python según la model card).
- Capacidad de razonamiento técnico en menor medida, evaluada mediante complacencia en formato y similitud textual.
- No se documentan capacidades de visión, audio, tool calling ni agentes.

## Casos de uso

- Redacción de ADR en equipos de desarrollo turcos: el modelo puede generar registros de decisión estructurados a partir de una descripción de opciones, como la elección entre una cola de mensajes y HTTP síncrono, tal y como muestra el ejemplo de la model card.
- Generación de diagramas PlantUML a partir de descripciones de componentes o de código existente, útil para documentación viva en pipelines de documentación.
- Refactorización asistida de código Python: el modelo propone cambios orientados a patrones de diseño y detecta code smells, con la ventaja de responder en turco a equipos locales.
- Asistencia en revisiones de código con foco en deuda técnica: puede señalar estructuras problemáticas y proponer alternativas concretas.
- Formación técnica interna: generación de explicaciones didácticas de patrones de diseño en turco para documentación de onboarding.
- Prototipado de arquitecturas en turco: discusión de compensaciones (trade-offs) entre alternativas técnicas con formato estructurado que cumple la plantilla de salida.
- Evaluación comparativa de calidad de datos sintéticos: el propio proceso de filtrado con ejecución de código y juez LLM sirve de referencia para construir pipelines similares en otros dominios.

## Benchmarks y rendimiento

### Test en turco (test fuera de dominio: dos dominios de tarea completos excluidos del entrenamiento)

| Metrica | Division | Bilge-9B-base | Este modelo | p (Holm) |
|---|---|---|---|---|
| ROUGE-L | ID | 0,186 | **0,527** | < 0,001 |
| chrF | ID | 0,422 | **0,677** | < 0,001 |
| BLEU-4 | ID | 0,162 | **0,523** | < 0,001 |
| CodeBLEU | ID | 0,308 | **0,588** | < 0,001 |
| Formato respondido | ID | 0,710 | **0,997** | < 0,001 |
| ROUGE-L | OOD | 0,166 | **0,517** | < 0,001 |
| chrF | OOD | 0,397 | **0,674** | < 0,001 |
| BLEU-4 | OOD | 0,135 | **0,511** | < 0,001 |
| CodeBLEU | OOD | 0,281 | **0,605** | < 0,001 |
| Formato respondido | OOD | 0,638 | **0,995** | < 0,001 |

Juez LLM (deepseek-r1:32b, comparación por pares, 60 pares): este modelo 0,78, base 0,02, empates 0,20.

### Test en inglés

| Metrica | Division | Bilge-9B-base | Este modelo | Qwen2.5-7B-Instruct | p (Holm) |
|---|---|---|---|---|---|
| ROUGE-L | ID | 0,207 | 0,274 | **0,359** | < 0,001 |
| chrF | ID | 0,361 | 0,475 | **0,558** | < 0,001 |
| BLEU-4 | ID | 0,132 | 0,205 | **0,248** | < 0,001 |
| CodeBLEU | ID | 0,346 | 0,457 | **0,494** | < 0,001 |
| BERTScore F1 | ID | 0,110 | 0,110 | **0,348** | 0,18 |
| Formato respondido | ID | 0,596 | 0,932 | **0,945** | < 0,001 |
| ROUGE-L | OOD | 0,197 | 0,265 | **0,363** | < 0,001 |
| chrF | OOD | 0,356 | 0,473 | **0,577** | < 0,001 |
| BLEU-4 | OOD | 0,121 | 0,195 | **0,253** | < 0,001 |
| CodeBLEU | OOD | 0,374 | 0,466 | **0,508** | < 0,001 |
| BERTScore F1 | OOD | 0,111 | 0,104 | **0,368** | 0,29 |
| Formato respondido | OOD | 0,558 | 0,917 | **0,955** | < 0,001 |

### Control de olvido

| Medicion | Bilge-9B-base | Este modelo | Qwen2.5-7B-Instruct |
|---|---|---|---|
| HumanEval pass@1 | 0,220 | 0,238 | 0,842 |
| Perplejidad en Wikipedia turca (menor es mejor) | 15,936 | 19,037 | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como dato oficial; con 9B parámetros, el repo safetensors ocupa 18,8 GB en bf16, lo que orienta a unos 20 GB de VRAM en bf16 y aproximadamente 5-6 GB en cuantización 4 bits (estimación orientativa, no publicada).
- GPU recomendadas: no publicadas por el autor; el entrenamiento se ejecutó en una NVIDIA GeForce RTX 5090.
- Cabe en GPU de consumo: sí, en bf16 con GPUs de 24 GB o más (por ejemplo RTX 4090), y en cuantizaciones de 4 bits en GPUs de gama media con 8-12 GB.
- Opciones de despliegue: transformers (ejemplo en la model card), Ollama mediante el repo -GGUF (`ollama run hf.co/mehmetakifozdemie/Ozdemir-SwArch-Bilge-9B-TR-GGUF`), inferencia compatible con text-generation-inference y endpoints compatibles según etiquetas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | EN (ROUGE-L ID) | HumanEval pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ozdemir-SwArch-Bilge-9B-TR | 9B | no disponible | 0,274 | 0,238 | bilge-community-1.0 | Hugging Face (repo principal y GGUF) |
| Bilge-9B-base (modelo base) | 9B | no disponible | 0,207 | 0,220 | licencia Bilge (ver enlace) | Hugging Face |
| Qwen2.5-7B-Instruct | 7B | no disponible en la información proporcionada | **0,359** | **0,842** | no especificada en esta ficha | Hugging Face |

El ajuste mejora de forma clara al modelo base tanto en turco como en inglés y en adherencia de formato, pero Qwen2.5-7B-Instruct supera a ambos en las métricas de inglés y de código. La comparación en inglés está sesgada a favor de Qwen: las referencias en inglés las escribió un modelo Qwen y las métricas de similitud textual favorecen su estilo. En turco, las referencias pasaron por el mismo proceso que los datos de entrenamiento, lo que favorece a este modelo. No se han publicado comparaciones con otros modelos especializados en arquitectura de software.

## Limitaciones y advertencias

- Todos los datos de entrenamiento son sintéticos y generados por IA. La validación se realizó ejecutando código y con un juez LLM, sin revisión por expertos humanos.
- Las ideas de tareas se derivaron de tareas en inglés generadas con Qwen2.5-Coder-32B; no hay garantía de cobertura exhaustiva del dominio.
- Los ejemplos de código se limitan a Python; el modelo no está capacitado para otros lenguajes.
- En inglés es inferior a Qwen2.5-7B-Instruct en todas las métricas evaluadas; su rendimiento real en inglés es moderado.
- Regresión notable en codificación general: HumanEval pass@1 solo mejora de 0,220 a 0,238 frente a Qwen2.5-7B-Instruct (0,842).
- Olvido medible en turco: la perplejidad en Wikipedia turca empeora de 15,936 a 19,037.
- Riesgo de alucinación en respuestas técnicas: el juez LLM dio un 78 % de victorias, lo que implica que en torno al 22 % de las comparaciones no se consideraron claramente mejores.
- Licencia bilge-community-1.0: revisar los términos del archivo LICENSE antes de uso comercial; la model card muestra enlaces a bilge.gov.tr/license. El repo no está afiliado ni respaldado por TÜBİTAK BİLGEM.
- Advertencia del autor: la ganancia frente a Bilge-9B-base incluye el simple hecho de aprender a seguir instrucciones, ya que el modelo base no estaba entrenado para conversar.
- Los resultados de OOD solo excluyen dos dominios de tarea del entrenamiento; no son una evaluación de generalización amplia.
- Zona de riesgo de producción: las mediciones de linea base y de este modelo se hicieron con decodificacion codiciosa y repetition_penalty 1.0. No hay datos de latencia ni de throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mehmetakifozdemie/Ozdemir-SwArch-Bilge-9B-TR
- Repo GGUF (referenciado en la model card): https://huggingface.co/mehmetakifozdemie/Ozdemir-SwArch-Bilge-9B-TR-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge (referencia en model card): https://bilge.gov.tr/license
- Papers citados en las etiquetas (QR-LoRA, existente en arXiv): 
  - arXiv:2305.14314 (QLoRA): https://arxiv.org/abs/2305.14314
  - arXiv:2405.09673 (referenciado en tags): https://arxiv.org/abs/2405.09673
  - arXiv:2602.04998 (referenciado en tags): https://arxiv.org/abs/2602.04998
  - arXiv:2504.04030 (referenciado en tags): https://arxiv.org/abs/2504.04030
  - arXiv:2306.05685 (referenciado en tags): https://arxiv.org/abs/2306.05685
