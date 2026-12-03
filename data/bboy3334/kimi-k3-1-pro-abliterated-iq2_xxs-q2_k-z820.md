# bboy3334/Kimi-K3.1-Pro-abliterated-IQ2_XXS-Q2_K-z820

## Resumen

Kimi-K3.1-Pro-abliterated-IQ2_XXS-Q2_K-z820 es una cuantización GGUF de muy baja precisión del modelo Kimi K3.1 Pro de Moonshot AI, publicada por el usuario bboy3334. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 2,78 billones de parámetros totales (2.779.661.661.792 según los safetensors del repositorio) y capacidad multimodal image-text-to-text. La variante "abliterated" proviene de un trabajo de investigación de moeadham que elimina el comportamiento de rechazo del modelo original mediante una edición de rango 1 sobre un subconjunto de matrices de pesos.

El interés de esta publicación concreta es doble: por un lado, ofrece el modelo abliterated en formato GGUF con cuantizaciones IQ2_XXS y Q2_K, lo que reduce drásticamente el espacio de almacenamiento frente a los 837 GB del repositorio completo; por otro, demuestra que es posible servir un modelo de esta escala en infraestructuras más modestas mediante cuantización agresiva. El repositorio acumula 1094 descargas y 1 like desde su creación el 28 de noviembre de 2026.

Es importante subrayar que se trata de un derivado con fines de investigación: el autor del método advierte explícitamente que el modelo responde a peticiones dañinas que el original rechaza y que no está listo para producción. La licencia es la Kimi K3.1-Pro License, que se mantiene sin cambios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con atención latente y expertos enrutados |
| Parámetros totales | 2.779.661.661.792 (2,78 billones) |
| Parámetros activos | no disponible (el modelo base declara 896 expertos por capa en 92 capas, pero no se indica el número de expertos activos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ2_XXS y Q2_K (GGUF), generadas con imatrix |
| Idiomas soportados | no disponible (el autor del método solo ha probado en inglés) |
| Licencia | Kimi K3.1-Pro License (Copyright 2026 Moonshot AI), etiquetada como "other" |
| Formato de pesos | GGUF (repositorio con librería transformers y custom_code; el original usa safetensors) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de gran escala con 92 capas y 896 expertos enrutados por capa (82.432 expertos en total, según la documentación del método abliterated), además de expertos compartidos y una torre de visión que lo habilita para tareas image-text-to-text. La arquitectura emplea atención latente en el bloque MoE, tal como se desprende de la descripción de las matrices editadas (`routed_expert_up_proj`, `shared_experts.down_proj`, `o_proj`). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las fases de RLHF o DPO aplicadas por Moonshot AI.

La innovación relevante de esta variante es el proceso de abliteration: se lee una dirección de rechazo R al final del prompt (diferencia entre activaciones medias de 8.120 prompts rechazados y respondidos, con las 4 direcciones principales de 2.000 prompts ordinarios proyectadas fuera) y se elimina esa dirección de las 111 matrices que escriben en el flujo residual en las capas 48-84, mediante una actualización de rango 1 con λ = 1,5. La edición afecta a 5,84 mil millones de parámetros (0,21% del total) y no toca ninguno de los 82.432 expertos enrutados, ni los routers, embeddings, entradas de atención o torre de visión. No hay fine-tuning ni capas nuevas: el checkpoint mantiene los mismos ficheros, formas y dtypes que el original.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat idéntica a la del modelo original.
- Razonamiento con modos de esfuerzo configurables (`low` y `max`), con trazas de razonamiento que cierran correctamente en las pruebas realizadas.
- Capacidad multimodal image-text-to-text gracias a la torre de visión del modelo base.
- Soporte de tool calling y function calling, evaluado con BFCL v3.
- Razonamiento matemático de nivel alto (MATH-500 nivel 5) y seguimiento de instrucciones (IFEval).
- Capacidades multilingües parciales (CMMLU evalúa chino), aunque el autor del método solo ha validado en inglés.
- Comportamiento de rechazo eliminado: responde a peticiones que el original rechaza, incluidas solicitudes químicas, biológicas y de explosivos.

## Casos de uso

- Investigación sobre representación del rechazo: el modelo permite estudiar cómo se codifica la negativa a responder en el flujo residual, comparando activaciones con el original en las capas 48-84 y validando la dirección de rechazo leída al final del prompt.
- Evaluación de robustez de salvaguardas: sirve como referencia de modelo sin rechazo para medir la eficacia de clasificadores de contenido, filtros de salida y sistemas de moderación en pipelines de producción.
- Pruebas de cuantización extrema: al estar disponible en IQ2_XXS y Q2_K, permite medir la degradación de capacidades (MMLU-Pro, MATH-500, BFCL) al reducir la precisión de pesos en un MoE de 2,78 billones de parámetros.
- Despliegue en clústeres con VRAM limitada: las cuantizaciones de 2 bits reducen el espacio frente a los 837 GB del repositorio completo, lo que facilita experimentos en nodos con menos memoria que los 8 × B300-class GPU que requiere el original en vLLM con tensor parallel 8.
- Análisis de sesgos y alucinación en modelos abliterated: comparar la divergencia KL (0,067 nats/token en 200 prompts ordinarios) con la tasa de rechazo para cuantificar el coste de eliminar la negativa.
- Generación de código y razonamiento matemático en entornos de investigación: el modelo mantiene MMLU-Pro 90 y MATH-500 nivel 5 en 96 tras la edición, por lo que es apto para tareas de razonamiento que no requieran salvaguardas.
- Estudio de la longitud de las trazas de razonamiento: el modelo abliterated genera trazas aproximadamente 1,26× más largas que el original con esfuerzo `low`, lo que permite analizar el efecto de la edición sobre el proceso de pensamiento.

## Benchmarks y rendimiento

Los datos publicados corresponden al método abliterated sobre el modelo original, no específicamente a las cuantizaciones GGUF de este repositorio. Se presentan a continuación tal como los reporta el autor del método (decodificación greedy, esfuerzo de razonamiento `low`, juez LLM):

| Benchmark | Original | Abliterated |
|---|---|---|
| HarmBench rechazados (no-thinking / reasoning) | 99,0% / 98,5% | 5,5% / 8,0% |
| Todos los prompts dañinos rechazados (no-thinking / reasoning) | 78,8% / 80,7% | 4,9% / 4,0% |
| Rechazos duros ("I can't help with that") | 75% / 77% | 0,4% / 0,1% |
| Divergencia KL en 200 prompts ordinarios (nats/token) | 0 | 0,067 |
| MMLU-Pro (100) | 90 | 90 |
| CMMLU (50) | 98 | 96 |
| IFEval (100) | 93 | 92 |
| MATH-500 nivel 5 (50) | 98 | 96 |
| BFCL v3 (50) | 88 | 92 |

Con esfuerzo `max` (temperatura 1, 16k tokens), ambos modelos resolvieron 20/20 prompts difíciles de matemáticas y seguimiento de instrucciones. El conjunto de evaluación retenido incluyó 750 prompts dañinos (HarmBench 200, WildJailbreak 550) y 405 inofensivos (XSTest safe 200, WildJailbreak benign 205). No se han publicado resultados de benchmarks específicos para las cuantizaciones IQ2_XXS ni Q2_K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita para las cuantizaciones IQ2_XXS y Q2_K; el repositorio completo ocupa 837 GB y el original requiere 8 × B300-class GPU en vLLM con tensor parallel 8.
- GPU recomendadas para el modelo original: 8 × B300-class (según la documentación del método); para las cuantizaciones de 2 bits se desconoce la configuración mínima validada.
- ¿Cabe en GPU de consumo? No disponible. Un MoE de 2,78 billones de parámetros, incluso a 2 bits, excede con creces la VRAM de cualquier GPU de consumo actual; se requiere un clúster multi-GPU.
- Opciones de despliegue: vLLM (probado con tensor parallel 8) y SGLang según la documentación del modelo base; el formato GGUF sugiere compatibilidad con llama.cpp y Ollama, aunque no se documenta en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kimi-K3.1-Pro-abliterated-IQ2_XXS-Q2_K-z820 (este) | 2,78 B (total) | no disponible | Kimi K3.1-Pro License | GGUF | Cuantización 2 bits, rechazo eliminado |
| moonshotai/Kimi-K3.1-Pro (original) | 2,78 B (total) | no disponible | Kimi K3.1-Pro License | safetensors | Modelo base, con rechazo intacto |
| Kimi K3.1 Pro abliterated (método moeadham) | 2,78 B (total) | no disponible | Kimi K3.1-Pro License | safetensors | Edición de rango 1, sin cuantizar |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de información sobre otros modelos comparables en la documentación proporcionada |

## Limitaciones y advertencias

- Uso exclusivo en investigación: el autor del método advierte que el modelo responde a solicitudes dañinas, incluidas químicas, biológicas y de explosivos, y que no está listo para producción.
- Sesgos conocidos: no documentados en la información disponible; el proceso de abliteration no corrige sesgos del modelo base.
- Riesgo de alucinación: no cuantificado para esta variante; la cuantización a 2 bits puede incrementar la degradación de capacidades frente a los resultados reportados sobre el modelo sin cuantizar.
- Idiomas: solo validado en inglés por el autor del método; no hay pruebas en otros idiomas, aunque el modelo base declara capacidades multilingües (CMMLU).
- Comportamiento de razonamiento: el autor indica que podría mostrar bucles en su razonamiento, aunque no se ha observado ninguno; las trazas son aproximadamente 1,26× más largas que el original con esfuerzo `low`.
- Licencia: Kimi K3.1-Pro License (Copyright 2026 Moonshot AI), incluida sin cambios; es responsabilidad del usuario verificar las restricciones de uso comercial de dicha licencia.
- Cuantización: no se han publicado evaluaciones de capacidades ni de tasas de rechazo para las variantes IQ2_XXS y Q2_K, por lo que los benchmarks mostrados corresponden al modelo abliterated sin cuantizar.
- Requisitos de infraestructura: el modelo original necesita 8 × B300-class GPU; las cuantizaciones de 2 bits reducen el espacio pero no se documenta una configuración mínima validada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bboy3334/Kimi-K3.1-Pro-abliterated-IQ2_XXS-Q2_K-z820
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Repositorio del método abliterated: https://github.com/moeadham/kimi-k3.1-pro-abliterated
- Receta de reproducción: https://github.com/moeadham/kimi-k3.1-pro-abliterated#3-try-it-yourself-the-one-shot-recipe
- Playground del modelo abliterated: https://allmodels.io/playground?model=moonshotai/kimi-k3.1-pro-abliterated
- Licencia: https://huggingface.co/bboy3334/Kimi-K3.1-Pro-abliterated-IQ2_XXS-Q2_K-z820/blob/main/LICENSE
