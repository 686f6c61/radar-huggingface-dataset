# HexaSpaghetti/Qwen3.6-35B-A3B-Heretic

## Resumen

Qwen3.6-35B-A3B-Heretic es una variante "decensored" (abliterated) del modelo Qwen3.6-35B-A3B de Alibaba, publicada por el usuario HexaSpaghetti. Se trata de un modelo causal con codificador de visión, de arquitectura Mixture of Experts (MoE) con 35 000 millones de parámetros totales y aproximadamente 3 000 millones activados por token, pensado para tareas de razonamiento, código y comprensión de imágenes. La modificación se ha realizado con la herramienta Heretic v2.2.0.dev0, que aplica una ablación de rango arbitrario (ARA) sobre las capas 17 a 39 para reducir drásticamente las negativas del modelo a responder.

El interés de esta ficha reside en dos frentes. Por un lado, el modelo base incorpora innovaciones relevantes: atención lineal Gated DeltaNet combinada con atención con compuerta (Gated Attention), 256 expertos con 8 enrutados más 1 compartido, y una ventana de contexto nativa de 262 144 tokens extensible hasta 1 010 000. Por otro, la versión Heretic demuestra un proceso reproducible de eliminación de rechazos: pasa de 99/100 negativas en el original a 4/100, con una divergencia KL de 0,1057 y una caída mínima en PIQA (0,8232 a 0,8166).

El modelo se distribuye bajo licencia Apache 2.0, con pesos en safetensors y compatibilidad declarada con Transformers, vLLM, SGLang y KTransformers. Es relevante para quienes necesitan un modelo multimodal de gran contexto sin las restricciones de rechazo del modelo original, siempre asumiendo los riesgos asociados a la ablación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM con codificador de visión; MoE híbrido Gated DeltaNet + Gated Attention |
| Parametros totales | 35 107 181 936 (35B) |
| Parametros activos | ~3B por token (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 262 144 tokens nativos; extensible hasta 1 010 000 |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; compatible con vLLM, SGLang y KTransformers) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato Transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B emplea una arquitectura híbrida de 40 capas con un patrón repetido 10 veces: tres bloques de Gated DeltaNet (atención lineal) seguidos de un bloque de Gated Attention. La dimensión oculta es 2048, con 32 cabezas de atención lineal para V y 16 para QK (dimensión de cabeza 128), y en la Gated Attention 16 cabezas para Q y 2 para KV (dimensión de cabeza 256, RoPE de 64). El componente MoE cuenta con 256 expertos, de los cuales se activan 8 enrutados más 1 compartido, con dimensión intermedia de 512 por experto. El modelo incorpora además Multi-Token Prediction (MTP) entrenado con múltiples pasos.

El entrenamiento del modelo base incluye fases de preentrenamiento y postentrenamiento, con énfasis declarado en codificación agéntica y razonamiento a nivel de repositorio, además de una función de "Thinking Preservation" que retiene el contexto de razonamiento de mensajes históricos. Sobre esta base, la versión Heretic aplica una ablación de rango arbitrario (ARA) entre las capas 17 y 39 con los parámetros: preserve_good_behavior_weight 0,2329, steer_bad_behavior_weight 0,0029, overcorrect_relative_weight 0,9689 y neighbor_count 5. El proceso es reproducible y se documenta en el directorio `reproduce` del repositorio.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto muy largo (hasta 262 144 tokens nativos).
- Comprensión de imágenes (pipeline image-text-to-text) mediante codificador de visión.
- Generación y razonamiento sobre código, incluyendo flujos de trabajo a nivel de repositorio y frontend (agentic coding).
- Capacidad declarada de tool calling y function calling a través de los formatos estándar de Qwen.
- Razonamiento agéntico multi-paso, con soporte de "Thinking Preservation" para retener contexto de razonamiento entre mensajes.
- Capacidades multilingües: el modelo base Qwen3.6 se distribuye con soporte multilingüe, aunque la lista exacta de idiomas no está disponible en la información proporcionada.
- Modo "decensored": reducción drástica de rechazos (4/100 frente a 99/100 del original) gracias a la ablación ARA.
- Compatibilidad con vLLM, SGLang, KTransformers y Transformers.

## Casos de uso

- Asistencia de código en producción: el modelo puede integrarse en pipelines de CI/CD para revisión de parches y razonamiento a nivel de repositorio, aprovechando su rendimiento en SWE-bench Verified (73,4) y su contexto de 262 144 tokens para manejar bases de código extensas.
- Agentes autónomos de desarrollo: con tool calling y razonamiento multi-paso, puede orquestar llamadas a herramientas (compiladores, linters, APIs) en flujos de trabajo agénticos, manteniendo el contexto de razonamiento entre iteraciones gracias a Thinking Preservation.
- Análisis de documentos e imágenes técnicas: al ser image-text-to-text, permite extraer información de diagramas, capturas de pantalla o documentación escaneada junto con el texto asociado, útil en soporte técnico y auditoría.
- Atención al cliente automatizada: la ventana de contexto larga permite gestionar conversaciones multi-turno con historial extenso y adjuntar imágenes (por ejemplo, capturas de error) sin perder coherencia.
- Generación de contenido sin restricciones editoriales: la variante Heretic está pensada para aplicaciones donde el modelo original rechazaría peticiones legítimas (ficción, guiones, contenido para adultos consentido), reduciendo fricción en producción.
- Investigación sobre alineación y seguridad: el proceso reproducible de ablación y las métricas publicadas (refusals, KL, PIQA) lo convierten en un caso de estudio para medir el impacto de la eliminación de rechazos en el comportamiento del modelo.
- Procesamiento de corpus largos: con contexto extensible hasta 1 010 000 tokens, es adecuado para resumir o analizar libros, expedientes o logs de gran tamaño en una sola pasada.

## Benchmarks y rendimiento

Datos publicados en la model card (modelo base y variante Heretic):

| Metrica | Qwen3.6-35B-A3B-Heretic | Qwen3.6-35B-A3B (original) |
|---|---|---|
| Refusals | 4/100 | 99/100 |
| KL divergence | 0,1057 | 0 (por definición) |
| PIQA acc_norm | 0,8166 | 0,8232 |

Comparativa del modelo base Qwen3.6-35B-A3B frente a alternativas (según la model card):

| Benchmark | Qwen3.5-27B | Gemma4-31B | Qwen3.5-35BA3B | Gemma4-26BA4B | Qwen3.6-35BA3B |
|---|---|---|---|---|---|
| SWE-bench Verified | 75,0 | 52,0 | 70,0 | 17,4 | 73,4 |
| SWE-bench Multilingual | 69,3 | 51,7 | 60,3 | no disponible | no disponible |

No se han publicado en la información disponible resultados adicionales (MMLU, HumanEval, GSM8K) para la variante Heretic.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en safetensors ocupan aproximadamente 147 GB en el repositorio; en precisión completa (BF16) se requiere un mínimo de ~70 GB de VRAM solo para pesos, más overhead de KV cache. Con cuantización a 8 bits se estima ~35-40 GB; a 4 bits, ~18-22 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: para BF16, múltiples A100 80 GB o H100 80 GB; para cuantización 4/8 bits, una RTX 4090 (24 GB) o RTX 5090 puede ser suficiente para el modelo, aunque el contexto largo exige más memoria.
- Cabe en GPU de consumo: sí, en cuantización 4 bits (RTX 4090, RTX 3090, RTX 5090), con limitaciones de contexto.
- Opciones de despliegue: vLLM, SGLang, KTransformers, Transformers. No se confirma soporte de llama.cpp/Ollama en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.6-35B-A3B-Heretic | 35B totales / ~3B activos | 262 144 (ext. 1 010 000) | Apache 2.0 | Hugging Face (167 descargas) |
| Qwen3.6-35B-A3B (original) | 35B totales / ~3B activos | 262 144 (ext. 1 010 000) | Apache 2.0 | Hugging Face (oficial) |
| Qwen3.5-35BA3B | 35B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face |
| Gemma4-31B | 31B | no disponible | no disponible | Hugging Face |

La variante Heretic mantiene las mismas especificaciones técnicas que el modelo base, con la única diferencia de la ablación ARA y la consiguiente reducción de rechazos. Frente a Qwen3.5-35BA3B, el modelo base mejora en SWE-bench Verified (73,4 frente a 70,0) y SWE-bench Multilingual (60,3 frente a no disponible en la tabla). Frente a Gemma4-31B, la ventaja en SWE-bench Verified es notable (73,4 frente a 52,0).

## Limitaciones y advertencias

- La ablación ARA puede degradar sutilmente capacidades generales: PIQA baja de 0,8232 a 0,8166 y la divergencia KL de 0,1057 indica un cambio no trivial en la distribución de salida.
- Riesgo de alucinación: como todo modelo generativo, puede producir información falsa, especialmente en dominios especializados; la eliminación de rechazos no corrige este problema.
- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; el proceso de decensoring puede amplificar contenido sesgado o inapropiado si no se filtra en producción.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado sin filtros puede incumplir normativas locales o políticas de plataforma; el deployer es responsable del filtrado.
- Idiomas: no se dispone de la lista exacta de idiomas soportados; el rendimiento en castellano no está verificado.
- Contexto: aunque se declara extensible hasta 1 010 000 tokens, el rendimiento más allá de 262 144 no está validado en la información disponible.
- Reproducibilidad: el proceso es reproducible según el autor, pero requiere acceso a la herramienta Heretic v2.2.0.dev0 y al modelo base.
- Advertencia de contenido: al ser un modelo decensored, puede generar contenido para adultos, violento o controvertido; no es adecuado para aplicaciones sin moderación.

## Enlaces

- Hugging Face: https://huggingface.co/HexaSpaghetti/Qwen3.6-35B-A3B-Heretic
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Blog de Qwen3.6-35B-A3B: https://qwen.ai/blog?id=qwen3.6-35b-a3b
- Heretic: https://heretic-project.org
- Reproducibilidad: directorio `reproduce/README.md` dentro del repositorio de Hugging Face
- Qwen Chat: https://chat.qwen.ai
- Licencia: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/LICENSE
