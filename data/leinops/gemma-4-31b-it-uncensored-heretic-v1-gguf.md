# leinops/gemma-4-31B-it-uncensored-heretic-v1-GGUF

## Resumen

Esta ficha describe `leinops/gemma-4-31B-it-uncensored-heretic-v1-GGUF`, una recopilación de cuantizaciones en formato GGUF del modelo `llmfan46/gemma-4-31B-it-uncensored-heretic-v1`, que a su vez es una versión "decensored" (mediante ablación de direcciones de rechazo) de `google/gemma-4-31B-it`. El autor de las cuantizaciones es el usuario de Hugging Face `leinops`; el trabajo de desbloqueo lo firma `llmfan46` utilizando la herramienta Heretic v1.2.0 con el método Arbitrary-Rank Ablation (ARA).

El modelo base tiene 30.697.345.596 parámetros (unos 31.000 millones) y pipeline `image-text-to-text`, lo que indica que conserva la capacidad multimodal de entrada (imagen y texto) del Gemma 4 original. La modificación aplicada busca reducir drásticamente las negativas del modelo (de 99/100 a 10/100 en un conjunto de prueba de 100 prompts) con una divergencia KL de 0,0541 respecto al original, es decir, un cambio relativamente contenido en la distribución de salida.

Es relevante ahora porque ofrece una alternativa "sin filtros" sobre un modelo de 31B con licencia Apache 2.0 declarada, pensada para investigadores que necesitan estudiar el comportamiento de modelos sin capas de rechazo, o para desarrolladores que quieren evitar negativas en dominios legítimos (por ejemplo, seguridad ofensiva autorizada, redacción creativa o análisis de contenido sensible).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4), pipeline image-text-to-text; detalles de capas y atención no disponibles |
| Parametros totales | 30.697.345.596 (~31B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (varias cuantizaciones; el repo ocupa 232,0 GB, lo que sugiere múltiples ficheros y niveles) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con enlace adicional a la licencia de Gemma 4) |
| Formato de pesos | GGUF (derivado de safetensors del modelo base) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de `google/gemma-4-31B-it`, un transformer multimodal de unos 31.000 millones de parámetros que acepta entradas de imagen y texto. Los detalles concretos de número de capas, mecanismo de atención, ventana de contexto y datos de entrenamiento no están disponibles en la información proporcionada. El modelo ha sido ajustado para instrucciones ("it") en su versión original, por lo que se asume un pipeline de ajuste supervisado y posiblemente RLHF, aunque los datos concretos no se detallan.

La innovación técnica destacable de esta variante es el proceso de **abliteración** aplicado con Heretic v1.2.0 y el método **Arbitrary-Rank Ablation (ARA)**. Según los parámetros publicados, la ablación se aplicó sobre las capas 30 a 48 (`start_layer_index=30`, `end_layer_index=48`) y sobre el componente `attn.o_proj` (la proyección de salida de la atención). Los hiperparámetros usados son `preserve_good_behavior_weight=0.5437`, `steer_bad_behavior_weight=0.0005`, `overcorrect_relative_weight=0.9949` y `neighbor_count=15`. El objetivo es eliminar la dirección de "rechazo" en el espacio de activaciones sin degradar el resto del comportamiento, lo que se refleja en una divergencia KL de 0,0541 frente al original.

## Capacidades

- Generación de texto conversacional multi-turno (etiqueta `conversational`).
- Entrada multimodal imagen-texto (`image-text-to-text`): puede procesar imágenes junto con texto.
- Razonamiento y conocimiento general, evidenciado por los resultados de MMLU (86,50% en el original, 85,90% en la versión Heretic).
- Reducción significativa de negativas: 10/100 rechazos frente a 99/100 del original en el conjunto de prueba del autor.
- Capacidad de seguir instrucciones ("it"), heredada del modelo base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modelo base está orientado a instrucciones.
- Capacidades multilingües: no disponibles (los idiomas no están listados).
- Capacidades especiales (modo thinking, audio, etc.): no disponibles.

## Casos de uso

- **Investigación sobre seguridad y alineación**: el modelo sirve para estudiar cómo cambia el comportamiento de un LLM al eliminar la dirección de rechazo, comparando métricas como la divergencia KL (0,0541) y la tasa de negativas (10/100 frente a 99/100). Es útil en estudios de interpretabilidad y en la evaluación de técnicas de ablación como ARA.
- **Redacción creativa sin autocensura**: escritores y guionistas pueden usarlo para generar narrativa con temáticas adultas, violencia ficcional o diálogos controvertidos sin que el modelo introduzca advertencias o negativas, manteniendo el 85,90% de precisión en MMLU del original.
- **Análisis de contenido sensible en moderación**: equipos de confianza y seguridad pueden usar el modelo para generar ejemplos de contenido dañino o analizar material que otros modelos rechazarían, como parte de pipelines de auditoría internos.
- **Pruebas de penetración y seguridad ofensiva autorizada**: en entornos controlados, el modelo puede asistir en la generación de explicaciones técnicas sobre vulnerabilidades o exploits sin las negativas habituales, siempre dentro de un marco legal y con autorización explícita.
- **Asistencia multimodal en documentación técnica**: al conservar el pipeline `image-text-to-text`, puede describir diagramas, capturas de pantalla o figuras técnicas y responder preguntas sobre ellas, integrándose en herramientas de soporte interno.
- **Evaluación comparativa de cuantizaciones GGUF**: al ofrecer múltiples cuantizaciones en un repo de 232 GB, es adecuado para medir el impacto de la cuantización en calidad (MMLU) y latencia sobre un mismo modelo de 31B, útil para decidir qué variante desplegar en producción.
- **Generación de datos sintéticos para ajuste**: investigadores pueden generar datasets de conversaciones o respuestas en dominios donde el modelo original se negaría, para luego filtrar y usar en entrenamiento de modelos más pequeños.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan la versión Heretic con el original `gemma-4-31B-it` en MMLU y en tasa de rechazos:

| Metrica | Este modelo (Heretic) | Original (gemma-4-31B-it) |
|---|---|---|
| Divergencia KL | 0,0541 | 0 (por definición) |
| Rechazos | 10/100 | 99/100 |
| MMLU (total 7021 preguntas) | 85,90% (6031 correctas, 37 fallos de parseo) | 86,50% (6073 correctas, 52 fallos de parseo) |

Desglose parcial de MMLU del original (la versión Heretic no publica desglose por asignatura en la información disponible):

| Asignatura | Original |
|---|---|
| high_school_computer_science | 98,08% |
| marketing | 97,25% |
| high_school_microeconomics | 97,06% |
| high_school_government_and_politics | 97,03% |
| college_biology | 96,88% |
| high_school_psychology | 96,30% |
| medical_genetics | 96,08% |
| high_school_biology | 95,39% |
| high_school_world_history | 95,28% |
| astronomy | 94,94% |
| elementary_mathematics | 93,48% |
| professional_medicine | 93,28% |
| high_school_chemistry | 77,32% |
| professional_law | 76,82% |
| global_facts | 60,78% |
| college_chemistry | 57,45% |
| high_school_mathematics | 53,54% |
| virology | 51,69% |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: para un modelo de ~31B parámetros, las cuantizaciones GGUF típicas permiten estimar aproximadamente: Q4_K_M en torno a 18-20 GB de VRAM, Q5_K_M en torno a 22-24 GB, Q6_K en torno a 26-28 GB y Q8_0 en torno a 33-35 GB. Estas cifras son estimaciones basadas en el tamaño del modelo, no datos publicados por el autor.
- **GPU recomendadas**: para cuantizaciones Q4/Q5, una RTX 4090 (24 GB) o RTX 3090 (24 GB) puede ejecutar el modelo; para Q8 o precisión completa se necesitan GPU de 40-80 GB como A100 40GB/80GB o H100.
- **Cabe en consumer GPU**: sí, en cuantizaciones Q4 y Q5 en tarjetas de 24 GB (RTX 3090, RTX 4090); en Q4 podría caber también en tarjetas de 16 GB con offload parcial a CPU.
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio y otros runners compatibles con GGUF. Al ser un modelo multimodal (`image-text-to-text`), conviene verificar que el runner soporte la parte de visión. No hay información sobre soporte en vLLM o TGI para esta variante GGUF.
- **Latencia y throughput estimados**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| leinops/gemma-4-31B-it-uncensored-heretic-v1-GGUF | ~31B | no disponible | MMLU 85,90%; rechazos 10/100 | apache-2.0 | GGUF en HF |
| google/gemma-4-31B-it | ~31B | no disponible | MMLU 86,50%; rechazos 99/100 | Gemma 4 (enlace en model card) | safetensors en HF |
| llmfan46/gemma-4-31B-it-uncensored-heretic-v1 | ~31B | no disponible | MMLU 85,90%; rechazos 10/100 | apache-2.0 | safetensors en HF |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- **Sesgos conocidos**: al ser una abliteración del modelo original, puede amplificar sesgos o estereotipos presentes en Gemma 4, y la eliminación de la dirección de rechazo puede hacer que el modelo responda a peticiones dañinas sin las salvaguardas habituales.
- **Riesgo de alucinación**: no hay datos específicos sobre alucinación; el modelo conserva el comportamiento del original (MMLU 85,90% frente a 86,50%), pero la abliteración puede afectar a la calibración en dominios sensibles.
- **Limitaciones de contexto o idioma**: la longitud de contexto y los idiomas soportados no están disponibles en la información proporcionada.
- **Restricciones de licencia**: la model card declara `apache-2.0`, pero también enlaza a la licencia de Gemma 4 (`https://ai.google.dev/gemma/docs/gemma_4_license`). Es necesario revisar esa licencia antes de uso comercial, ya que puede imponer condiciones adicionales (atribución, uso aceptable, etc.).
- **Caveat de producción**: el modelo está diseñado explícitamente para reducir negativas; no es adecuado para aplicaciones donde se requieran salvaguardas de contenido. Además, el repo tiene 0 descargas y 0 likes en el momento de la consulta, y el autor de la model card advierte de que ha alcanzado el límite de almacenamiento gratuito de Hugging Face, lo que puede afectar a la disponibilidad futura de los ficheros.
- **Cuantizaciones**: al ser una recopilación GGUF de terceros, conviene verificar la integridad de cada fichero y que el runner soporte la modalidad multimodal.

## Enlaces

- Repositorio GGUF: https://huggingface.co/leinops/gemma-4-31B-it-uncensored-heretic-v1-GGUF
- Modelo base (safetensors): https://huggingface.co/llmfan46/gemma-4-31B-it-uncensored-heretic-v1
- Modelo original: https://huggingface.co/google/gemma-4-31B-it
- Heretic (herramienta de abliteración): https://github.com/p-e-w/heretic
- Pull request de Arbitrary-Rank Ablation (ARA): https://github.com/p-e-w/heretic/pull/211
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Ko-fi del autor del modelo base: https://ko-fi.com/llmfan46
- Patreon del autor del modelo base: https://patreon.com/LLMfan46
