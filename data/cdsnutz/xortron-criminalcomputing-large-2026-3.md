# Cdsnutz/XORTRON.CriminalComputing.LARGE.2026.3

## Resumen

XORTRON.CriminalComputing.LARGE.2026.3 es un ajuste fino del modelo Mistral-Large-Instruct-2411 (123B parámetros, arquitectura densa tipo transformer) al que se le ha aplicado un proceso de "abliteration" con la herramienta Heretic v1.2.0 para eliminar los mecanismos de rechazo (refusals) del modelo original. El resultado es una variante "decensored" o "uncensored" que reduce drásticamente las negativas del modelo a peticiones sensibles, manteniendo una divergencia KL de 0,0578 respecto al modelo base.

El modelo conserva las capacidades del Mistral-Large-Instruct-2411 original: ventana de contexto de 128k tokens, soporte multilingüe en decenas de idiomas, capacidades de razonamiento matemático, generación de código en más de 80 lenguajes y function calling nativo. Está publicado por el usuario Cdsnutz en Hugging Face con licencia WTFPL, y su relevancia radica en que ofrece una alternativa sin restricciones de contenido para investigaciones sobre alineación, seguridad y comportamiento de modelos, aunque con caveats importantes de uso.

El modelo tiene 122.610.069.504 parámetros según los metadatos del Hub, un tamaño de repositorio de 245,2 GB y fue creado en septiembre de 2026 con actualizaciones hasta diciembre de 2026. Cuenta con 10 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (base: Mistral-Large-Instruct-2411) |
| Parámetros totales | 122.610.069.504 (~123B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128k tokens |
| Tipos de cuantización | No disponible (el repo contiene safetensors; no se especifican cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | en, fr, de, es, it, pt, zh, ja, ru, ko (y decenas adicionales según el modelo base: neerlandés, polaco, etc.) |
| Licencia | WTFPL |
| Formato de pesos | safetensors |
| Modelo base | mistralai/Mistral-Large-Instruct-2411 |
| Herramienta de modificación | Heretic v1.2.0 (abliteration) |
| Tamaño del repositorio | 245,2 GB |
| Pipeline | text-generation |
| Librería | transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Mistral-Large-Instruct-2411, un transformer denso de 123B parámetros con atención completa y ventana de contexto de 128k tokens. El modelo original fue entrenado por Mistral AI con énfasis en razonamiento, conocimiento, código (más de 80 lenguajes de programación), capacidades agénticas con function calling nativo y salida JSON, además de un manejo reforzado de system prompts. No se dispone de información sobre el número exacto de tokens de entrenamiento ni la composición del dataset en la información proporcionada.

La modificación principal de esta variante es la aplicación de abliteration mediante Heretic v1.2.0, una técnica que identifica y suprime direcciones de activación asociadas con el comportamiento de rechazo. Los parámetros de abliteration documentados incluyen `direction_index` de 37,86, pesos máximos y mínimos para `attn.o_proj` (1,27 y 1,26 respectivamente, con posiciones 64,44 y 47,53) y para `mlp.down_proj` (1,44 y 1,38, con posiciones 61,73 y 46,10). El resultado medido es una divergencia KL de 0,0578 respecto al original y una reducción de rechazos de 87/100 a 2/100 en el conjunto de evaluación del autor. No se documenta si hubo entrenamiento adicional con RLHF o DPO tras la abliteration.

## Capacidades

- Generación de texto en decenas de idiomas, con especial énfasis en inglés, francés, alemán, español, italiano, portugués, chino, japonés, ruso y coreano.
- Razonamiento matemático avanzado y resolución de problemas paso a paso.
- Generación de código en más de 80 lenguajes (Python, Java, C, C++, JavaScript, Bash, Swift, Fortran, entre otros).
- Function calling nativo y salida en formato JSON para integración con herramientas y APIs.
- Capacidades agénticas: razonamiento multi-paso, planificación y ejecución de tareas.
- Ventana de contexto de 128k tokens con adherencia robusta al contexto, adecuada para RAG y aplicaciones de contexto largo.
- Soporte reforzado de system prompts.
- Comportamiento "decensored": reducción drástica de rechazos (2/100 frente a 87/100 del original) en peticiones que el modelo base rechazaría.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un LLM sin mecanismos de rechazo, comparando sus respuestas con el modelo base para analizar qué información se suprime y cómo afecta la abliteration a la calidad general.
- Evaluación de robustez de filtros de contenido: útil para probar sistemas de moderación y clasificadores de seguridad frente a un modelo que deliberadamente no se niega a responder.
- Generación de código en producción: conserva el soporte de function calling y salida JSON del modelo base, por lo que puede integrarse en pipelines de CI/CD y herramientas de desarrollo, siempre que se asuma la licencia WTFPL y los riesgos asociados.
- Atención al cliente automatizada: la ventana de 128k tokens y el soporte multilingüe permiten gestionar conversaciones multi-turno con contexto largo, aunque el comportamiento sin censura requiere filtros externos.
- Aplicaciones RAG de contexto largo: la adherencia al contexto del modelo base se mantiene (KL de 0,0578), lo que permite usar documentos extensos como fuente.
- Redacción creativa sin restricciones: escritura de ficción, guiones o contenido editorial donde el modelo base aplicaría filtros, con supervisión humana obligatoria.
- Análisis de documentos técnicos multilingües: procesamiento de documentación en varios idiomas gracias al soporte de diez idiomas principales y decenas adicionales del modelo base.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son los de la comparativa de abliteration frente al modelo original:

| Métrica | Este modelo | Mistral-Large-Instruct-2411 |
|---|---|---|
| Divergencia KL | 0,0578 | 0 (por definición) |
| Rechazos | 2/100 | 87/100 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base requiere más de 300 GB de GPU RAM según la documentación de Mistral, ejecutado con tensor parallelism de 8 GPUs en vLLM. En precisión completa (bf16/fp16) los 123B parámetros ocupan aproximadamente 245 GB de pesos, más overhead de activaciones y KV cache.
- GPU recomendadas: configuraciones multi-GPU como 8x A100 80GB, 8x H100 80GB o 4x H200 141GB para inferencia en producción con vLLM.
- No cabe en GPU de consumo (RTX 4090 de 24 GB, RTX 3090 de 24 GB) en precisión completa. Sería necesaria cuantización agresiva (4-bit, ~65-70 GB) que tampoco cabe en una sola GPU consumer; requeriría múltiples GPUs o CPU offloading.
- Opciones de despliegue: vLLM >= v0.6.4.post1 con `mistral_common >= 1.5.0`, usando los flags `--tokenizer_mode mistral --config_format mistral --load_format mistral --tensor_parallel_size 8`. El modelo base documenta vLLM como opción recomendada; no se documentan opciones para llama.cpp, Ollama o TGI en la información disponible, aunque la etiqueta `text-generation-inference` y `endpoints_compatible` aparece en los tags del Hub.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rechazos | Disponibilidad |
|---|---|---|---|---|---|
| XORTRON.CriminalComputing.LARGE.2026.3 | ~123B (denso) | 128k | WTFPL | 2/100 | Hugging Face (10 descargas) |
| Mistral-Large-Instruct-2411 | ~123B (denso) | 128k | Mistral Research License (no comercial) | 87/100 | Hugging Face (oficial) |
| Mistral-Large-Instruct-2407 | ~123B (denso) | 128k (menor adherencia) | Mistral Research License | No disponible | Hugging Face (oficial) |

La diferencia principal frente al modelo base es la licencia (WTFPL frente a Mistral Research License, que restringe el uso comercial) y el comportamiento sin censura. Frente a la versión 2407, la 2411 mejora el contexto largo, el function calling y el manejo de system prompts. No se dispone de comparativas con otros modelos abliterated de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- La abliteration puede degradar sutilmente la calidad en tareas que dependían de los mecanismos de rechazo como parte del razonamiento; la divergencia KL de 0,0578 indica cambios no triviales en la distribución de salida.
- Riesgo elevado de generar contenido dañino, ilegal o éticamente problemático: el modelo responde a peticiones que el original rechazaría en el 87% de los casos. Requiere filtros de contenido externos en cualquier despliegue en producción.
- Riesgo de alucinación heredado del modelo base, no mitigado por la abliteration.
- La licencia WTFPL es permisiva pero poco habitual; conviene revisar su compatibilidad con políticas corporativas y jurídicas antes de uso comercial.
- El modelo tiene muy poca tracción en el Hub (10 descargas, 0 likes, creado en 2026), lo que limita la validación comunitaria y el soporte.
- No se documentan cuantizaciones oficiales (GGUF, AWQ, GPTQ), lo que dificulta el despliegue en hardware limitado.
- El tamaño de 245,2 GB y los requisitos de más de 300 GB de VRAM hacen inviable el despliegue en infraestructura modesta.
- El autor no documenta evaluaciones de seguridad ni auditorías del proceso de abliteration más allá de la métrica de rechazos y la divergencia KL.
- La plantilla de instrucciones V7 del modelo base es sensible a espacios en blanco; se recomienda usar `mistral-common` como fuente de verdad para el formateo.

## Enlaces

- Hugging Face: https://huggingface.co/Cdsnutz/XORTRON.CriminalComputing.LARGE.2026.3
- Modelo base: https://huggingface.co/mistralai/Mistral-Large-Instruct-2411
- Heretic (herramienta de abliteration): https://github.com/p-e-w/heretic
- Mistral-Large-Instruct-2407: https://huggingface.co/mistralai/Mistral-Large-Instruct-2407
- mistral-common: https://github.com/mistralai/mistral-common
- vLLM: https://github.com/vllm-project/vllm
- Imagen de la model card: https://cdn-uploads.huggingface.co/production/uploads/6540a02d1389943fef4d2640/a4DcZkriSOFBWdu437a0f.jpeg
