# cglab-org/DeepSeek-V4.1-Flash-1214-REAP128-Coding-EXL3-3.28bpw

## Resumen

DeepSeek-V4.1-Flash-1214-REAP128-Coding-EXL3-3.28bpw es un checkpoint derivado del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por cglab-org (CG/lab) el 18 de diciembre de 2026. Se trata de una compilación experimental que combina dos transformaciones: un podado estructurado de expertos enrutados mediante el método REAP con K = 128 y una cuantización EXL3 de precisión mixta a 3,28 bits por peso. El resultado es un modelo de arquitectura MoE (según los tags deepseek_v41 y moe-pruning) con 43.784.751.954 parámetros almacenados en pesos completos según los metadatos del Hub y un repositorio de 87,7 GB.

El objetivo declarado del checkpoint es especializarse en tareas de agente de programación: el podado se ponderó al 100 % sobre código (45 %), razonamiento CoT (30 %) y llamadas a herramientas (25 %), descartando visión y conocimiento general. La cuantización EXL3 emplea únicamente enteros estándar (sin formatos de dos bits ni medio bit) y declara compatibilidad con NVIDIA CUDA, AMD ROCm/Vulkan y Apple Metal a través de MultiLinear.

Su relevancia es acotada y de carácter experimental: el propio autor lo etiqueta como "Interim Build — Under Evaluation" y "under-evaluation", con 0 descargas y 0 likes en el momento de la consulta. No debe considerarse un modelo listo para producción, sino un artefacto de investigación para evaluar el efecto conjunto del podado REAP y la cuantización EXL3 sobre un MoE de gran tamaño.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag deepseek_v41; podado REAP de expertos enrutados) |
| Parámetros totales | 43.784.751.954 (pesos completos según metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | EXL3 v1.7.4, 3,28 bpw, precisión mixta: 4/4/4 en L0 y L18..22; 3/3/4 en L1..5, L14..17 y L23..24; 3/3/3 en el resto; 5 bits en shared_experts y MLA attn; 6 bits en lm_head; 4 bits en MTP/DSpark speculator |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (EXL3, compatible con MultiLinear) |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Tamaño del repositorio | 87,7 GB |
| Estado | Experimental, en evaluación interna |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-V4.1-Flash-1214, un transformer de mezcla de expertos (MoE) con 384 expertos enrutados según la model card. Sobre ese base se aplica un podado uniforme REAP con K = 128, que elimina el 67 % de los expertos enrutados (de 384 a 128). La selección de expertos a conservar se ponderó íntegramente en tres dominios: código (45 %), razonamiento CoT (30 %) y llamadas a herramientas (25 %). Como consecuencia directa, se descartaron las capacidades de visión y el conocimiento general ("general world-trivia"). La model card indica "Engram ON ([1, 14])", sin más detalle sobre el mecanismo Engram.

La cuantización EXL3 se aplica con 3,28 bits por peso en formato entero estándar, sin dos bits ni medio bit, y con asignación de precisión por capas: capas iniciales y finales (L0, L18..22) a 4 bits; capas L1..5, L14..17 y L23..24 a precisión mixta 3/3/4; el resto a 3/3/3. Los shared_experts y la atención MLA se mantienen a 5 bits, el lm_head a 6 bits y el especulador MTP/DSpark a 4 bits. Se declara compatibilidad con MultiLinear para NVIDIA CUDA, AMD ROCm/Vulkan y Apple Metal. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; el checkpoint es una transformación del base, no un reentrenamiento.

## Capacidades

- Generación de código y tareas de programación, con especialización explícita tras el podado ponderado al 45 % en código.
- Razonamiento en cadena (CoT), ponderado al 30 % durante el podado.
- Llamadas a herramientas y function calling, ponderadas al 25 %.
- Uso como agente de programación (tag coding-agent).
- Decodificación especulativa mediante el especulador MTP/DSpark conservado a 4 bits.
- Capacidades de visión: descartadas explícitamente durante el podado.
- Conocimiento general: descartado explícitamente durante el podado.
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Agente de programación autónomo: el checkpoint está podado específicamente para código, CoT y tool calling, por lo que encaja en bucles de agente que editan ficheros, ejecutan tests y encadenan llamadas a herramientas. Su uso en producción requeriría validación previa, dado el estado experimental.
- Asistente de revisión de código en CI: integrado como paso de análisis sobre diffs, aprovechando la especialización en código y la compatibilidad con llama.cpp/vLLM vía EXL3.
- Generación de tests unitarios y parches: el sesgo de podado hacia razonamiento CoT favorece la producción de explicaciones paso a paso antes de emitir el parche.
- Automatización de refactorizaciones multi-fichero: el soporte de tool calling permite orquestar lecturas y escrituras sobre un repositorio mediante un agente.
- Evaluación comparativa de técnicas de compresión: el checkpoint sirve como artefacto de investigación para medir el impacto de REAP K = 128 combinado con EXL3 3,28 bpw frente al base sin podar.
- Despliegue en hardware heterogéneo: la cuantización EXL3 con MultiLinear permite ejecutar el modelo en CUDA, ROCm/Vulkan y Apple Metal, útil para prototipado en estaciones de trabajo con GPU AMD o Mac.
- No es adecuado para tareas de visión ni para consultas de conocimiento general, al haberse eliminado esas capacidades en el podado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 87,7 GB en safetensors EXL3; el espacio en disco necesario para cargar los pesos es de ese orden.
- VRAM estimada: no disponible de forma exacta; a 3,28 bpw sobre 43.784.751.954 parámetros, los pesos ocupan aproximadamente 17,9 GB, más overhead de activaciones, KV cache y tablas Engram.
- Tablas Engram: la model card indica que deben emparejarse con los shards FP8 de origen model-00047/48-of-00048.safetensors del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, lo que añade requisitos de memoria y disco no cuantificados.
- GPU recomendadas: no disponible. Por tamaño de pesos, cabría en GPUs de 24 GB o más solo si el overhead de activaciones y KV cache es reducido; no hay datos publicados que lo confirmen.
- Cabe en GPU de consumo: no confirmado; depende del contexto y de las tablas Engram.
- Opciones de despliegue: el formato EXL3 requiere un runtime compatible con MultiLinear (CUDA, ROCm/Vulkan, Metal); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Estado |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-REAP128-Coding-EXL3-3.28bpw | 43.784.751.954 | no disponible | EXL3 3,28 bpw | no disponible | Experimental, en evaluación |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | FP8 (shards de origen) | no disponible | Modelo base de referencia |
| Otras alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones completas de modelos comparables en la información proporcionada, por lo que la comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- Estado experimental: etiquetado como "Interim Build — Under Evaluation" y "under-evaluation"; no es apto para producción sin validación exhaustiva.
- Sesgo de dominio: el podado eliminó visión y conocimiento general; el modelo rendirá peor en cualquier tarea fuera de código, razonamiento CoT y tool calling.
- Riesgo de alucinación: no cuantificado; los modelos podados agresivamente (67 % de expertos eliminados) pueden degradar la fidelidad factual.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe verificarse la licencia del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 antes de cualquier uso.
- Dependencia de artefactos externos: requiere emparejar las tablas Engram con los shards FP8 model-00047/48-of-00048.safetensors del modelo base, lo que complica el despliegue.
- Compatibilidad de runtime limitada: EXL3 exige runtimes con soporte MultiLinear; no se documenta integración con los servidores de inferencia más comunes.
- Longitud de contexto e idiomas no disponibles: no se puede planificar el uso en conversaciones largas ni en idiomas distintos del inglés sin verificación previa.
- Sin benchmarks publicados: no hay evidencia cuantitativa del impacto del podado REAP K = 128 sobre la calidad.
- 0 descargas y 0 likes: ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/cglab-org/DeepSeek-V4.1-Flash-1214-REAP128-Coding-EXL3-3.28bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
