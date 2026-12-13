# jamesedit/qwen3.5-4b-opencode-agent-GGUF

## Resumen

Qwen3.5-4B OpenCode Agent (Round 5) es un fine-tune QLoRA del modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario jamesedit y distribuido en formato GGUF de 4 bits (Q4_K_M). El modelo está diseñado específicamente para dos tareas: actuar como agente de programación fiable con el conjunto de 8 herramientas de OpenCode (read, glob, grep, edit, write, bash, websearch, webfetch) y generar código Remotion/React/TypeScript (.tsx) de forma rápida y concisa. Es un modelo bilingüe inglés-tailandés que conserva intactas las capacidades de visión (proyector mmproj) y el bloque de decodificación especulativa MTP del modelo original.

El modelo resuelve el problema de la fiabilidad en agentes de código de pequeño tamaño: el Qwen3.5-4B original tiende a desperdiciar llamadas redundantes a herramientas, no verifica sus propias ediciones y falla al generar código TSX válido. Este fine-tune corrige esos comportamientos mediante entrenamiento supervisado sobre 86 trayectorias reales de OpenCode (48 en inglés, 38 en tailandés) y 69 composiciones Remotion.

Con 4.326.350.848 parámetros totales y un empaquetado de 2,62 GiB en Q4_K_M (más 641,27 MiB del proyector de visión), está pensado para ejecutarse en portátiles con 6 GB de VRAM, como una RTX 4050 Laptop, a contextos de 8k-16k. Su relevancia radica en demostrar que un modelo de 4B puede igualar la tasa de éxito de un modelo mayor en tareas de agente estructurado, con un 60,8% menos de tokens generados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-4B) con proyector de visión y bloque MTP de decodificación especulativa (15 tensores, block_count=33, nextn_predict_layers=1) |
| Parámetros totales | 4.326.350.848 |
| Parámetros activos | no disponible |
| Longitud de contexto | 16.384 tokens (configuración de evaluación); contexto nativo del modelo base no disponible |
| Tipos de cuantización | Q4_K_M (GGUF de 4 bits); proyector mmproj en F16 |
| Idiomas soportados | Inglés (en), tailandés (th) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos base en safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal con capacidad de procesamiento de imagen y texto (pipeline image-text-to-text). Sobre esa base se aplicó un fine-tune QLoRA con inicialización limpia de lora_B (desde cero), entrenado sobre 86 trayectorias multi-turno reales de OpenCode (48 en inglés y 38 en tailandés), 69 composiciones Remotion en formato .tsx y 4 muestras de comportamiento de agente de código. El objetivo fue doble: reforzar el uso correcto del esquema de 8 herramientas de OpenCode y mejorar la generación de código TSX conciso y válido.

La innovación técnica principal es la preservación intacta de dos componentes del modelo base: el proyector de visión (mmproj, qwen3vl_merger, en F16) y el bloque MTP de decodificación especulativa de 15 tensores. Esto permite mantener capacidades multimodales y acelerar la decodificación local (58,4-61,4 tok/s, hasta 68,7 tok/s con el preset C) sin sacrificar el rendimiento del agente. No se dispone de información sobre el número total de tokens de entrenamiento ni sobre si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen3.5-4B.
- Generación de código Remotion/React/TypeScript (.tsx) con exportaciones válidas y estructura cerrada correctamente.
- Uso fiable de las 8 herramientas de OpenCode: read, glob, grep, edit, write, bash, websearch y webfetch.
- Lectura directa de archivos en rutas conocidas sin búsquedas glob redundantes.
- Bucles de verificación posteriores a edición/escritura mediante read.
- Búsqueda y obtención web con respuestas fundamentadas en el contenido real.
- Rechazo honesto cuando archivos o símbolos no existen (anti-alucinación).
- Capacidades de visión conservadas mediante el proyector mmproj intacto.
- Soporte bilingüe inglés-tailandés, con respuestas en tailandés en parte de las tareas.
- Decodificación especulativa mediante el bloque MTP de 15 tensores.
- Soporte de tool calling / function calling estructurado.
- Razonamiento multi-paso dentro de flujos de agente.

## Casos de uso

- Agente de programación en OpenCode: el modelo ejecuta tareas multi-turno usando las 8 herramientas con una tasa de éxito del 100% (14/14) en la suite de evaluación, leyendo archivos directamente y verificando sus ediciones, lo que lo hace adecuado para asistentes de código integrados en el IDE.
- Generación de vídeos programáticos con Remotion: produce composiciones .tsx válidas (100% de exportaciones válidas en la suite de 5 prompts) con un 60,8% menos de tokens que el modelo base, ideal para pipelines de generación de vídeo automatizada.
- Asistencia de código en portátiles de gama media: con 2,62 GiB en Q4_K_M y 6 GB de VRAM, se puede desplegar en una RTX 4050 Laptop a contextos de 8k-16k, permitiendo desarrollo local sin GPU de datacenter.
- Automatización de tareas de refactorización con verificación: el modelo realiza ediciones y luego las verifica con read (3/4 en la suite), lo que encaja en pipelines de CI/CD donde se requiere confirmación de cambios en disco.
- Búsqueda web fundamentada para agentes: usa websearch y webfetch con respuestas basadas en el contenido real (corrige el fallo del modelo base en example.com), útil en asistentes que necesitan información actualizada.
- Atención bilingüe inglés-tailandés: responde en tailandés en tareas seleccionadas (3/5 en la suite), adecuado para equipos de desarrollo en Tailandia o productos con usuarios tailandeses.
- Procesamiento de imágenes en flujos de agente: al conservar el proyector de visión, puede integrarse en tareas que combinen capturas de pantalla o diagramas con acciones de código.

## Benchmarks y rendimiento

| Benchmark | Métrica | Qwen/Qwen3.5-4B stock (Q4_K_M) | qwen3.5-4b-remotion-tooluse (Q4_K_M) | Round 5 (este build, Q4_K_M) |
|---|---|---|---|---|
| Suite de agente OpenCode (14 tareas) | Tasa de éxito | 14/14 (100%) | 9/14 (64,3%) | 14/14 (100%) |
| | Tiempo total | 137,9 s | 181,3 s | 141,2 s |
| | Pasos / llamadas a herramientas | 34 / 20 | 56 / 42 | 38 / 24 |
| | Timeouts / errores | 0 / 0 | 0 / 0 | 0 / 0 |
| | Lectura directa en rutas conocidas (t01, t02, t06, t07) | 1/4 | 4/4 | 4/4 |
| | Verificación read post-mutación (t06-t09) | 0/4 | 1/4 | 3/4 |
| | Respuesta en tailandés en 5 prompts TH | 5/5 | 0/5 | 3/5 |
| Suite Remotion TSX (5 prompts) | Puntuación global (15 checks) | 0,467 (7/15) | 0,800 (12/15) | 0,733 (11/15) |
| | exports | 0,20 (1/5) | 1,00 (5/5) | 1,00 (5/5) |
| | closes | 0,20 (1/5) | 0,40 (2/5) | 0,40 (2/5) |
| | no_loop | 1,00 (5/5) | 1,00 (5/5) | 0,80 (4/5) |
| | Prompts que alcanzan el límite de 3072 tokens | 4/5 | 1/5 | 1/5 |
| | Tokens totales / tiempo / velocidad | 14.240 tok / 209,6 s / 67,9 tok/s | 7.019 tok / 112,7 s / 62,3 tok/s | 5.588 tok / 95,7 s / 58,4 tok/s |

Con el preset B de muestreo anti-bucle recomendado, el modelo alcanza 60,3 s / 3.702 tokens (puntuación 0,867, 0/5 límites de longitud). La decodificación local medida es de 58,4 tok/s (greedy), 61,4 tok/s (preset B) y hasta 68,7 tok/s (preset C).

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,3-4 GB para el modelo Q4_K_M (2,62 GiB) más el proyector de visión (641,27 MiB) y la caché KV a contexto de 8k-16k.
- GPU recomendadas: RTX 4050 Laptop 6 GB (medido), RTX 4060, RTX 3060 12 GB, RTX 4090; en datacenter, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: sí, en GPUs con 6 GB o más de VRAM; el autor lo valida en una RTX 4050 Laptop 6 GB a 8k-16k de contexto.
- Opciones de despliegue: llama.cpp, LM Studio (servidor compatible con OpenAI, configuración usada en la evaluación con context_length=16384 y --gpu max), Ollama y otros runners compatibles con GGUF.
- Latencia y throughput: 58,4 tok/s en decodificación greedy, 61,4 tok/s con preset B y 68,7 tok/s con preset C en RTX 4050 Laptop 6 GB; 95,7 s para generar 5.588 tokens en la suite Remotion.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Rendimiento destacado |
|---|---|---|---|---|---|
| Qwen3.5-4B OpenCode Agent Round 5 (este) | 4,33 B | 16.384 (evaluado) | Apache 2.0 | GGUF Q4_K_M | 14/14 en agente OpenCode; 0,733 en Remotion TSX; 58,4 tok/s |
| Qwen/Qwen3.5-4B (stock) | 4,33 B | no disponible | Apache 2.0 | safetensors / GGUF | 14/14 en agente OpenCode; 0,467 en Remotion TSX; 67,9 tok/s |
| qwen3.5-4b-remotion-tooluse (build previo) | 4,33 B | no disponible | Apache 2.0 | GGUF Q4_K_M | 9/14 en agente OpenCode; 0,800 en Remotion TSX; 62,3 tok/s |

La comparativa se limita a las variantes del mismo modelo base documentadas en la información disponible; no se dispone de datos de benchmarks frente a modelos de otros desarrolladores.

## Limitaciones y advertencias

- El fine-tune se centra en inglés y tailandés; el rendimiento en castellano u otros idiomas no está evaluado y podría degradarse respecto al modelo base.
- La verificación post-mutación es parcial: 3/4 en la suite (2/2 en ediciones, 1/2 en escrituras); una escritura (t08) ejecutó glob en lugar de read.
- La respuesta en tailandés no es consistente: 3/5 prompts tailandeses obtuvieron respuesta en tailandés, y 2/5 respondieron en inglés.
- La puntuación en Remotion TSX (0,733) es inferior a la del build previo (0,800), aunque superior a la del modelo stock (0,467); el criterio closes solo alcanza 0,40.
- Un prompt de la suite Remotion alcanza el límite de 3.072 tokens, lo que puede indicar riesgo de respuestas truncadas o bucles en casos complejos.
- Riesgo de alucinación en tareas de agente: aunque el modelo rechaza archivos o símbolos inexistentes, el modelo base fallaba en la lectura de example.com y el build previo fabricó un código de salida; conviene validar las salidas en producción.
- No se dispone de información sobre sesgos específicos del fine-tune; hereda los del modelo base Qwen3.5-4B.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base y de los datasets de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente de los resultados reportados por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/jamesedit/qwen3.5-4b-opencode-agent-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
