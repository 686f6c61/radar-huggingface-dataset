# Mia-AiLab/GLM-5.3-Flash-EXL3-v2-4bpw

## Resumen

GLM-5.3-Flash-EXL3-v2-4bpw es una cuantización de 4 bits (4.0 bpw) en formato EXL3 v2 del modelo base zai-org/GLM-5.3-Flash-BF16, publicada por Mia-AiLab. El modelo original es un transformer de tipo mixture-of-experts (MoE) de la familia GLM-5.3 orientado a generación de código, tool calling y conversación multimodal (pipeline image-text-to-text). Esta versión cuantizada conserva la arquitectura y los pesos del modelo base pero los comprime a aproximadamente 150 GiB en disco, lo que permite desplegarlo en configuraciones de dos GPU profesionales.

La relevancia de esta ficha radica en que el modelo está diseñado específicamente para inferencia con ExLlamaV3 (v1.7.1+) y TabbyAPI, con un objetivo declarado de fidelidad casi sin pérdidas respecto a BF16. Según la model card, la divergencia KL global es de 0.0420 con un 95.97% de acuerdo Top-1 frente al modelo en BF16, y el delta de perplejidad global es de −0.04%. El rendimiento medido en 2× RTX PRO 6000 es de 111.0 tok/s en decodificación de un solo usuario sin drafter.

El modelo cuenta con 80.435.664.958 parámetros totales según los safetensors del repositorio, soporta inglés y chino, y se distribuye bajo licencia MIT. Está pensado para entornos con dos GPU de 96 GB (RTX PRO 6000) o dos nodos DGX Spark, no para GPU de consumo individuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), familia GLM-5.3 (tag glm5_next) |
| Parametros totales | 80.435.664.958 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 v2 a 4.0 bpw (4 bits); existen variantes 2.5 bpw y 2.33 bpw del mismo autor |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3, 22 shards, sin MTP) |
| Tamano en disco | 150 GiB (161.0 GB de repo) |
| Compatibilidad de motor | ExLlamaV3 v1.7.1+ y TabbyAPI |
| Modalidad | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts de la familia GLM-5.3 (etiqueta glm5_next), con 80.435 millones de parámetros totales. La model card de esta cuantización no detalla el número de parámetros activos por token, la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo original zai-org/GLM-5.3-Flash-BF16 y no se reproducen aquí.

La innovación técnica de esta release es la cuantización EXL3 v2 a 4.0 bpw, que según el autor reduce el tamaño en 10 GiB respecto a su build previo de 4 bits (150 GiB frente a 160 GiB) manteniendo una fidelidad casi idéntica al BF16. La evaluación se realizó comparando distribuciones de siguiente token sobre vocabulario completo contra el modelo BF16, con un panel de 123 filas y 214.662 tokens totales (78.506 tokens de asistente puntuados) en 11 dominios, alineado a "Reasoning Effort: Low". No se mencionan mecanismos de decodificación especulativa ni drafter: las cifras de throughput se obtuvieron sin drafter.

## Capacidades

- Generación de texto y conversación multi-turno en inglés y chino.
- Generación y edición de código, con buen comportamiento medido en los dominios code, code_edit y code_agentic.
- Tool calling y function calling, incluyendo llamadas en paralelo (tools_parallel) y flujos multi-paso (tools_multistep).
- Razonamiento agéntico con múltiples pasos (code_agentic, tools_multistep).
- Capacidades matemáticas (dominio math evaluado en la comparativa de fidelidad).
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Modo de razonamiento configurable ("Reasoning Effort"), usado en la evaluación a nivel Low.
- Conversación corta y larga, con dominios chat, chat_multi y chat_short evaluados.

## Casos de uso

- Asistente de código en producción: el modelo muestra un 98.71% de acuerdo Top-1 y KL de 0.0062 en el dominio code frente a BF16, lo que lo hace adecuado para autocompletado y generación de parches en pipelines de CI/CD integrados vía TabbyAPI.
- Agente de tool calling en paralelo: con 98.86% de Top-1 en tools_parallel y 99.03% en tools, es apto para orquestadores que emiten varias llamadas a funciones por turno (APIs, bases de datos, servicios internos).
- Edición de código asistida: el dominio code_edit mantiene un 97.70% de Top-1, útil para refactorizaciones y aplicación de diffs sobre repositorios existentes.
- Flujos agénticos multi-paso: tools_multistep (96.44% Top-1) y code_agentic (97.43%) permiten cadenas de razonamiento y ejecución con varias herramientas encadenadas.
- Atención al cliente bilingüe inglés-chino: los dominios chat y chat_multi mantienen un 95.09% y 94.63% de Top-1 respectivamente, suficiente para conversaciones multi-turno en los dos idiomas soportados.
- Procesamiento de documentos con imagen y texto: al ser un modelo image-text-to-text, puede emplearse en extracción de información de capturas, formularios o documentación escaneada combinada con texto.
- Despliegue en clústeres de dos GPU: con 150 GiB de pesos y unos 42 GiB libres en 2× 96 GB, queda margen para caché KV de contexto largo y concurrencia moderada (241.4 tok/s agregados a 4 usuarios, 360.2 tok/s a 8 usuarios).

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Lo que sí publica es una evaluación de fidelidad de la cuantización frente al BF16, que se reproduce a continuación.

| Metrica | Valor |
|---|---|
| KL global (11 dominios) | 0.0420 |
| Top-1 global vs BF16 | 95.97% |
| Delta de perplejidad global | −0.04% (2.691 vs 2.692) |
| KL en Code & Tools (7 dominios) | 0.0124 |
| Top-1 en Code & Tools | 97.16% |
| Delta de perplejidad en Code & Tools | +0.21% |
| Top-1 en tools | 99.03% |
| Top-1 en tools_parallel | 98.86% |
| Top-1 en code | 98.71% |
| Top-1 en code_agentic | 97.43% |
| Top-1 en chat | 95.09% |
| Top-1 en math | 94.06% |

Rendimiento medido en 2× RTX PRO 6000 Blackwell con tensor parallelism y sin drafter:

| Carga | EXL3 v2 2.5 bpw | EXL3 v2 4.0 bpw |
|---|---|---|
| Decodificacion 1 usuario | 116.8 tok/s | 111.0 tok/s |
| Decodificacion 4 usuarios (agregado) | 265.1 tok/s | 241.4 tok/s |
| Decodificacion 8 usuarios (agregado) | 402.3 tok/s | 360.2 tok/s |
| Prefill en frio 2K | 1.176.7 tok/s | 1.170.2 tok/s |
| Prefill en frio 8K | 2.050.5 tok/s | 2.081.6 tok/s |

## Requisitos de hardware

- VRAM estimada: 150 GiB de pesos, más caché KV. En 2× RTX PRO 6000 (192 GB) quedan unos 42 GiB libres; en 2× DGX Spark (256 GB) quedan más de 90 GiB libres.
- GPU recomendadas: 2× RTX PRO 6000 Blackwell (96 GB cada una) o 2× NVIDIA DGX Spark. No cabe en una GPU de consumo individual.
- GPU de consumo: no es viable en RTX 4090 (24 GB) ni en configuraciones de una sola tarjeta de gama alta; se requiere multi-GPU profesional.
- Opciones de despliegue: ExLlamaV3 v1.7.1+ y TabbyAPI. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 111.0 tok/s en decodificación de un usuario, 241.4 tok/s a 4 usuarios, 360.2 tok/s a 8 usuarios, 2.081.6 tok/s en prefill en frío de 8K, medidos con tensor parallelism en 2× RTX PRO 6000.
- Almacenamiento: 150 GiB en disco en 22 shards.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tamano en disco | Licencia | Motor |
|---|---|---|---|---|---|
| GLM-5.3-Flash-EXL3-v2-4bpw (este) | 80.4B | EXL3 4.0 bpw | 150 GiB | MIT | ExLlamaV3 / TabbyAPI |
| GLM-5.3-Flash-EXL3-v2-2.5bpw (mismo autor) | 80.4B | EXL3 2.5 bpw | 97 GiB | MIT | ExLlamaV3 / TabbyAPI |
| GLM-5.3-Flash-EXL3 2.33bpw (build previo) | 80.4B | EXL3 2.33 bpw | 101 GiB | MIT | ExLlamaV3 / TabbyAPI |
| zai-org/GLM-5.3-Flash-BF16 (base) | 80.4B | BF16 | no disponible | MIT | no disponible |

La comparativa se limita a las variantes del mismo modelo base porque la información proporcionada no incluye datos de modelos competidores de otros fabricantes. En términos de compromiso calidad/velocidad, la variante 2.5 bpw ofrece mayor throughput (116.8 tok/s frente a 111.0 tok/s) pero peor fidelidad (KL global 0.0912 frente a 0.0420), mientras que la 4.0 bpw prioriza la fidelidad al BF16.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos conocidos en la información disponible.
- Riesgo de alucinación inherente a los modelos de lenguaje; la model card no cuantifica este riesgo.
- Idiomas soportados limitados a inglés y chino; no se declara soporte para castellano.
- La longitud de contexto no se especifica en la información disponible.
- El modelo requiere ExLlamaV3 v1.7.1+ o TabbyAPI; no se declara compatibilidad con otros motores de inferencia.
- El despliegue exige dos GPU profesionales (2× RTX PRO 6000 o 2× DGX Spark); no es viable en hardware de consumo.
- Las cifras de fidelidad y throughput proceden del propio autor de la cuantización y se han medido en su configuración concreta; no son resultados independientes.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación externa de la comunidad.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base original zai-org/GLM-5.3-Flash-BF16 antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/Mia-AiLab/GLM-5.3-Flash-EXL3-v2-4bpw
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash-BF16
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Mia-AiLab: https://huggingface.co/Mia-AiLab
