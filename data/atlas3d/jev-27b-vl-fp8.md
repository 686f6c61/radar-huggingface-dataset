# Atlas3D/JEV-27B-VL-FP8

## Resumen

Atlas3D/JEV-27B-VL-FP8 es un checkpoint cuantizado en FP8 del modelo multimodal autotrust/JEV-27B-VL, publicado por Atlas3D. El modelo original es un image-text-to-text construido sobre Qwen3.8-27B (arquitectura qwen3_5) al que se le ha añadido un adaptador de decisión denominado JEV System 1, orientado a la selección entre opciones con probabilidades calibradas. Esta versión FP8 reduce el peso de los pesos de aproximadamente 53 GiB en bf16 a unos 34,3 GiB, manteniendo en bf16 los componentes sensibles (torre de visión, bloques de atención lineal, embeddings, lm_head, MTP y el adaptador de decisión).

La cuantización se ha realizado con llm-compressor en formato compressed-tensors, esquema FP8_DYNAMIC (W8A8 con activaciones dinámicas por token), y está pensada para servirse con vLLM sobre GPUs con soporte FP8 nativo (Ada, Hopper o Blackwell). El modelo conserva la licencia Apache-2.0 del original y mantiene la misma API de servicio.

Su relevancia actual radica en que permite desplegar un modelo multimodal de 27,8 mil millones de parámetros con un ahorro de memoria de aproximadamente el 35 % respecto a bf16, con una degradación medida muy baja en la cabeza de decisión System 1 (97,1 % de coincidencia con la elección top del modelo bf16). No se han publicado métricas de calidad para la generación libre (System 2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (qwen3_5) con atención completa, atención lineal y torre de visión; incluye adaptador de decisión JEV System 1 y MTP |
| Parametros totales | 27.781.427.952 (27,78 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 W8A8 dinámico por token (FP8_DYNAMIC, compressed-tensors); componentes seleccionados en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), servible con vLLM |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura qwen3_5 del modelo base Qwen/Qwen3.8-27B, que combina bloques de atención completa con bloques de atención lineal, e incorpora una torre de visión para entrada image-text-to-text. Sobre esa base, autotrust/JEV-27B-VL añade un adaptador de decisión (JEV System 1) que se sirve como LoRA en vLLM y que produce una distribución de probabilidad sobre un conjunto de opciones, además de un modo de generación libre (System 2). El checkpoint incluye también un módulo MTP (multi-token prediction).

Esta variante FP8 no reentrena el modelo: aplica cuantización post-entrenamiento con llm-compressor sobre las capas Linear del modelo de lenguaje en los bloques de atención completa y en las MLPs. Quedan en bf16 la torre de visión, los bloques de atención lineal, los embeddings, lm_head, MTP y el adaptador de decisión, que se distribuye sin cambios en `adapter_vllm/`. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto conversacional multi-turno (System 2, generación libre).
- Entrada multimodal image-text-to-text mediante torre de visión.
- Decisión entre opciones con probabilidades calibradas a través del adaptador JEV System 1 (endpoint `/v1/decide`).
- Soporte de LoRA en vLLM para cargar el adaptador de decisión (`--enable-lora`, rango máximo 32).
- Modo de logprobs procesados (`--logprobs-mode processed_logprobs`) para obtener probabilidades normalizadas por opción.
- Compatibilidad con prefix caching y con `mamba-cache-mode align` en vLLM, coherente con la presencia de capas de atención lineal.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Razonamiento multi-paso o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Clasificación y enrutamiento de decisiones con puntuación de confianza: el adaptador System 1 devuelve una distribución sobre opciones, lo que permite umbralizar decisiones automáticas y derivar a revisión humana los casos con probabilidad baja. Es el caso de uso directamente evaluado por el autor.
- Moderación o triaje multimodal: dado un par imagen-texto, seleccionar entre categorías predefinidas de acción (aceptar, revisar, rechazar) usando el endpoint `/v1/decide` con logprobs procesados.
- Asistentes con contexto visual: atención al cliente sobre capturas de pantalla o documentos escaneados, aprovechando la torre de visión y la generación conversacional.
- Extracción de información estructurada de imágenes: formularios, facturas o paneles, combinando visión con generación de texto condicionada.
- Despliegue económico en producción: el ahorro de memoria FP8 (34,3 GiB frente a 53 GiB) permite servir el modelo en una sola GPU de 48 GB o en configuraciones Hopper/Blackwell con mayor densidad de réplicas.
- Evaluación A/B de cuantización: servir simultáneamente la versión bf16 y la FP8 con vLLM para comparar decisiones en producción usando el mismo harness que reporta el autor.
- Pipelines de agentes con selección de herramienta: si se confirma soporte de tool calling en el modelo base, el adaptador de decisión podría usarse para elegir la siguiente acción entre un conjunto finito de herramientas.

## Benchmarks y rendimiento

El autor solo publica la evaluación de la cabeza de decisión System 1 frente al modelo bf16, comparando una decisión cada vez:

| Metrica | Resultado |
|---|---|
| Coincidencia de la opción top con bf16 | 299/308 (97,1 %) |
| Cambio máximo de probabilidad en cualquier opción | 0,061 |
| Escenarios de sanidad | 6/6 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MMMU, etc.) en la información disponible, ni tampoco una evaluación separada de la calidad de generación libre (System 2).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 34,3 GiB solo para pesos en FP8, más overhead de caché KV, activaciones y el adaptador LoRA. En la práctica, se recomienda un mínimo de 40-48 GB de VRAM.
- GPU recomendadas: H100, H200, B200 (Hopper/Blackwell) y L40S, L4 o RTX 4090/5090 (Ada/Blackwell) por su soporte FP8 nativo. GPUs sin soporte FP8 (Ampere, Turing) no son adecuadas para este checkpoint.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) no cabe por tamaño de pesos; en RTX 5090 (32 GB) queda muy justo y probablemente no sea viable con caché KV. En GPUs profesionales de 48 GB (L40S, A6000 Ada) sí es viable.
- Opciones de despliegue: vLLM es el runtime de referencia (el autor incluye `serve_decide.py`). No se documenta soporte para llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. El autor recomienda `--max-num-seqs 8` en el ejemplo de servicio, lo que sugiere un objetivo de baja concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atlas3D/JEV-27B-VL-FP8 | 27,78 B | no disponible | FP8 W8A8 dinámico | Apache-2.0 | Hugging Face, vLLM |
| autotrust/JEV-27B-VL (bf16) | 27,78 B | no disponible | bf16 | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (base) | ~27 B | no disponible | bf16 y otras | no disponible en esta ficha | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La evaluación publicada cubre solo la cabeza de decisión System 1; la calidad de la generación libre (System 2) tras la cuantización no se ha medido, por lo que puede degradarse de forma no cuantificada.
- Requiere hardware con soporte FP8 nativo (Ada, Hopper o Blackwell); no es desplegable en GPUs Ampere o anteriores con este checkpoint.
- El adaptador de decisión debe cargarse como LoRA en vLLM; un despliegue sin `--enable-lora` y sin `adapter_vllm/` no reproduce el comportamiento evaluado.
- Riesgo de alucinación inherente a los modelos generativos de 27 B; no se han publicado evaluaciones de factualidad.
- Sesgos conocidos: no disponibles en la información proporcionada; se heredan los del modelo base Qwen3.8-27B y los del dataset de ajuste de autotrust, no documentados aquí.
- Idiomas soportados no documentados; el comportamiento multilingüe no está garantizado más allá de lo que herede el modelo base.
- Licencia Apache-2.0 permite uso comercial, pero al ser una versión modificada conviene conservar el archivo `LICENSE` y la atribución al modelo original y a Qwen.
- El modelo se actualizó por última vez en diciembre de 2026; con 80 descargas y 4 likes, la validación comunitaria es muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Atlas3D/JEV-27B-VL-FP8
- Modelo base: https://huggingface.co/autotrust/JEV-27B-VL
- Modelo original de referencia: https://huggingface.co/Qwen/Qwen3.8-27B
- Preguntas y prior art del autor: https://nulspec.com/questions/
