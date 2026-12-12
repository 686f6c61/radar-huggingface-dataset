# jsuheb/Heretic-Qwen3-4B-frankenmoe

## Resumen

Heretic-Qwen3-4B-frankenmoe es un modelo experimental creado por el usuario jsuheb mediante la fusión de cinco variantes "abliterated" (es decir, con los mecanismos de rechazo internos eliminados o atenuados) de la familia Qwen3-4B. El resultado es un modelo con arquitectura MoE (mixture of experts) construido a partir de cinco expertos de 4.000 millones de parámetros cada uno, sumando un total de 14.781.318.656 parámetros reales según los ficheros safetensors del repositorio.

La técnica utilizada es frankenmoe, una variante de mergekit que combina las capas de distintos modelos densos para construir un modelo con arquitectura Qwen3MoE. El objetivo es preservar simultáneamente las capacidades de instrucción y razonamiento de cada experto original, eliminando a la vez las restricciones de contenido impuestas por el alineamiento original de Qwen3. El modelo se distribuye bajo licencia Apache 2.0, aunque el acceso está restringido y requiere aceptar condiciones en Hugging Face.

El modelo es relevante como ejemplo de las técnicas de fusión y "desalineamiento" que proliferan en la comunidad open source, pero debe considerarse estrictamente experimental: no hay benchmarks publicados, la información de idiomas no está disponible y el número de descargas es muy reducido (8 descargas, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3MoE (mixture of experts construido por fusión frankenmoe) |
| Parametros totales | 14.781.318.656 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los modelos Qwen3-4B base soportan 262.144 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | no disponible (solo safetensors en el repo; no hay GGUF publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo no ha sido entrenado desde cero: es el producto de una fusión de tipo frankenmoe realizada con mergekit y lazymergekit. La técnica frankenmoe combina las capas de varios modelos densos (en este caso, cinco variantes de Qwen3-4B) para producir un modelo con arquitectura MoE, donde cada experto procede de uno de los modelos fuente. Los cinco modelos base son: p-e-w/Qwen3-4B-Instruct-2507-heretic, thewallran/Qwen3-4B-Instruct-2507-heretic, usedcvnt/Qwen3-4B-Thinking-2507-heretic, georgehenney/Qwen3-4B-Thinking-2507-heretic y Lambent/Qwen3-4B-Base-custom-heresy.

Cada uno de esos modelos base es a su vez una variante "heretic" de Qwen3-4B, es decir, una versión sometida a procesos de abliteration que eliminan o atenúan la dirección de rechazo en el espacio de activaciones. La fusión mezcla dos expertos orientados a instrucción (Instruct-2507), dos orientados a razonamiento (Thinking-2507) y uno derivado del modelo base. No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni sobre si se aplicaron etapas de RLHF o DPO en la fusión (los modelos base sí las tuvieron, pero la ficha no las detalla).

## Capacidades

- Generación de texto en modo instrucción, heredada de los expertos Instruct-2507.
- Razonamiento multi-paso en modo "thinking", heredado de los expertos Thinking-2507, con etiquetas think.
- Capacidades de código y matemáticas propias de la familia Qwen3-4B.
- Soporte de tool calling y function calling (heredado de Qwen3-4B-Instruct-2507).
- Capacidades multilingües de Qwen3 (idiomas exactos no confirmados en esta ficha).
- Comportamiento menos restrictivo en contenido sensible gracias a la abliteration de los modelos base.
- No se ha confirmado soporte de visión ni audio.

## Casos de uso

- Investigación sobre abliteration y fusión de modelos: sirve como caso de estudio para analizar cómo interactúan cinco expertos con distintos grados de desalineamiento en una arquitectura MoE.
- Generación creativa sin restricciones de contenido: para escritura de ficción, guiones o narrativa que requiera temáticas que los modelos alineados rechazan, con la advertencia de revisión humana obligatoria.
- Experimentación con arquitecturas MoE en hardware limitado: al tener 14,8 mil millones de parámetros totales, permite probar técnicas de enrutamiento y offloading en GPUs de gama alta de consumo.
- Evaluación comparativa de calidad entre expertos: al fusionar variantes Instruct y Thinking, permite estudiar qué experto domina en cada tipo de tarea.
- Desarrollo de pipelines de razonamiento con etiquetas think: útil para prototipar sistemas de chain-of-thought en entornos de investigación.
- Base para nuevos merges comunitarios: dado su carácter experimental, puede servir como punto de partida para fusiones posteriores con otros modelos Qwen3-4B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 29,6 GB (coincide con el tamaño del repo), por lo que no cabe en GPUs de consumo de 24 GB sin cuantización.
- VRAM estimada en cuantización de 8 bits: en torno a 15-16 GB, viable en RTX 4090 (24 GB) y RTX 3090 (24 GB).
- VRAM estimada en cuantización de 4 bits: en torno a 8-9 GB, viable en RTX 4070 Ti, RTX 4080 y GPUs con 12 GB o más.
- GPU recomendadas para FP16: A100 40/80 GB, H100, L40S.
- No hay ficheros GGUF publicados en el repositorio, por lo que el despliegue con llama.cpp u Ollama requeriría convertir los pesos previamente.
- Opciones de despliegue: vLLM (si soporta la arquitectura qwen3_moe del merge), TGI y transformers con mergekit. La compatibilidad exacta con cada runtime no está confirmada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Heretic-Qwen3-4B-frankenmoe | 14,8 B (MoE) | no disponible | Apache 2.0 | Gated, 8 descargas | Fusión frankenmoe experimental |
| Qwen3-4B-Instruct-2507 | 4 B (denso) | 262.144 tokens | Apache 2.0 | Público, ampliamente usado | Modelo original alineado |
| Qwen3-30B-A3B | 30 B totales / 3 B activos | 262.144 tokens | Apache 2.0 | Público | MoE oficial de Qwen, con benchmarks publicados |
| p-e-w/Qwen3-4B-Instruct-2507-heretic | 4 B (denso) | 262.144 tokens | Apache 2.0 | Público | Uno de los expertos fuente, abliterated |

## Limitaciones y advertencias

- Modelo estrictamente experimental: no hay benchmarks, evaluaciones ni validación independiente publicada.
- La abliteration de los modelos base elimina mecanismos de rechazo, lo que incrementa el riesgo de generar contenido dañino, ilegal o sesgado sin filtros.
- Riesgo elevado de alucinación: la fusión de expertos puede producir incoherencias entre capas y degradar la coherencia factual.
- El acceso es restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita su uso en producción automatizada.
- No se han confirmado los idiomas soportados ni la longitud de contexto efectiva tras la fusión.
- La compatibilidad con runtimes de inferencia (vLLM, llama.cpp, TGI) no está verificada para esta arquitectura MoE fusionada.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo abliterated puede acarrear riesgos legales y reputacionales según la jurisdicción.
- El número de descargas (8) y likes (0) indica una adopción prácticamente nula, sin comunidad de soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jsuheb/Heretic-Qwen3-4B-frankenmoe
- Experto fuente 1: https://huggingface.co/p-e-w/Qwen3-4B-Instruct-2507-heretic
- Experto fuente 2: https://huggingface.co/thewallran/Qwen3-4B-Instruct-2507-heretic
- Experto fuente 3: https://huggingface.co/usedcvnt/Qwen3-4B-Thinking-2507-heretic
- Experto fuente 4: https://huggingface.co/georgehenney/Qwen3-4B-Thinking-2507-heretic
- Experto fuente 5: https://huggingface.co/Lambent/Qwen3-4B-Base-custom-heresy
- mergekit: https://github.com/arcee-ai/mergekit
- Qwen3 (familia original): https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
