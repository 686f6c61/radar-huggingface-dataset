# Garytherebel/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) publicado por el equipo Qwen bajo el identificador Garytherebel en Hugging Face. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 35.000 millones de parametros totales de los cuales solo 3.000 millones se activan por token, a los que se suman 20.000 millones de parametros en un modulo de n-gram embeddings y 2.000 millones adicionales en un modulo de Multi-Token Prediction (MTP). El checkpoint real en safetensors declara 56.823.261.843 parametros totales, coherente con la suma de las tres componentes.

El modelo pertenece a la familia Qwen4 y hereda su diseno de atencion hibrida: combina capas de Gated DeltaNet (atencion lineal) con capas de Qwen Sparse Attention, lo que reduce drasticamente la huella de cache KV y permite una ventana de contexto nativa de 1.048.576 tokens. Incorpora ademas un encoder de vision, por lo que su pipeline es image-text-to-text, y esta pensado para cargas de trabajo agenticas de largo horizonte y generacion de codigo y artefactos visuales.

Su relevancia actual radica en que ofrece capacidades de la frontera Qwen4 (contexto de un millon de tokens, eficiencia de tokens, soporte de herramientas) en un formato abierto con licencia Apache 2.0 y compatible con los principales motores de inferencia (Transformers, vLLM, SGLang, TokenSpeed). El repositorio, sin embargo, no registra descargas ni interacciones en el momento de la consulta y la model card no incluye la tabla de benchmarks en formato textual, solo una imagen referenciada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con MoE, hibrido de Gated DeltaNet (atencion lineal) y Qwen Sparse Attention, mas encoder de vision y modulo MTP |
| Parametros totales | 56.823.261.843 (35B en el LM + 20B de n-gram embedding + 2B de MTP) |
| Parametros activos | 3B por token (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con Transformers, vLLM, SGLang, TokenSpeed) |

## Arquitectura y entrenamiento

El modelo sigue un layout de 40 capas organizado como 10 bloques de la forma 3 × (Gated DeltaNet → MoE) seguidos de 1 × (Qwen Sparse Attention → MoE). La dimension oculta es 2048. Las capas de Gated DeltaNet emplean 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. Las capas de Qwen Sparse Attention usan 16 cabezas para Q y 2 para KV, dimension de cabeza 256, RoPE de dimension 64 y un indexador MQA con 4 cabezas de query y 1 cabeza de clave compartida de dimension 128; el presupuesto de atencion dispersa es de 512 bloques o 2048 tokens. El componente MoE cuenta con 256 expertos, de los que se activan 8 enrutados mas 1 compartido, con dimension intermedia de experto 512. El residual es de tipo gated con 4 ramas y rango de cuello de botella 256.

El vocabulario (token embedding y salida LM) tiene 248.320 entradas con padding. El modulo de n-gram embeddings almacena 10.000.000 de bigramas y trigramas en la capa 2, lo que mejora la calidad sin coste adicional de computo ni memoria de acelerador. El modulo MTP consta de una capa entrenada con multiples pasos y fue actualizado el 2026/12/07 para mejorar la velocidad de generacion sin alterar los pesos principales. El modelo paso por pre-entrenamiento y post-entrenamiento, aunque la model card no detalla el numero de tokens, la composicion del dataset ni si se aplicaron RLHF o DPO. Tampoco se especifican innovaciones como decodificacion especulativa mas alla del MTP.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto de hasta 1.048.576 tokens.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text) gracias al encoder de vision.
- Generacion de codigo, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agenticas de largo horizonte: ejecucion sostenida de tareas y entrega de resultados en multiples pasos.
- Razonamiento con niveles de esfuerzo (effort levels) y modo de pensamiento mas conciso segun el nivel seleccionado.
- Eficiencia de tokens mejorada: menos rondas de interaccion y razonamiento mas breve por ronda.
- Soporte de tool calling y function calling a traves de la API oficial Qwen Cloud, con herramientas integradas.
- Capacidades multilingues: la model card no detalla la lista de idiomas soportados.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historiales muy largos gracias a su ventana de 1.048.576 tokens, manteniendo el contexto de toda la relacion con el cliente sin truncar.
- Generacion de codigo en produccion: su soporte de tool calling y su integracion con vLLM y SGLang permiten insertarlo en pipelines de CI/CD para revision de codigo, generacion de tests y correccion automatica de errores.
- Desarrollo frontend y creativo: la combinacion de vision y generacion de codigo permite interpretar maquetas o capturas y producir componentes de interfaz, lo que encaja en flujos de diseno a codigo.
- Agentes de largo horizonte: tareas que requieren decenas de pasos encadenados, como investigacion documental, automatizacion de flujos ofimaticos o gestion de incidencias, se benefician de la reduccion de rondas y del contexto extendido.
- Analisis de documentos extensos con imagenes: informes, planos o graficos pueden procesarse junto con el texto en una sola pasada gracias al encoder de vision y al contexto de un millon de tokens.
- Asistente de conocimiento profesional: la model card menciona mejoras en flujos de trabajo de conocimiento (Work360), por lo que es adecuado para resumir, extraer y razonar sobre corpus industriales o profesionales.
- Despliegue autoalojado: al ser un MoE con solo 3B de parametros activos, puede servirse en infraestructura propia con SGLang, vLLM o TokenSpeed, reduciendo el coste por token frente a modelos densos del mismo tamano.

## Benchmarks y rendimiento

La model card referencia una imagen externa con los resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero no incluye los valores numericos en texto. No se han publicado resultados de benchmarks en la informacion disponible en formato tabular.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 56.823 millones de parametros totales en safetensors, los pesos en precision completa superan los 113 GB, por lo que se requiere cuantizacion o paralelismo multi-GPU para caber en memoria.
- GPU recomendadas: no especificadas en la model card; por tamano, se orienta a GPUs de centro de datos como A100, H100 o H200 con paralelismo de tensor.
- Cabe en GPU de consumo: no disponible; el tamano del repositorio (113,7 GB) hace inviable su carga en GPUs consumer de 24 GB sin cuantizacion agresiva y offloading.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, segun la model card; tambien existe servicio gestionado via Qwen Cloud.
- Latencia y throughput estimados: no disponibles; la model card solo indica que la eficiencia varia significativamente entre frameworks y recomienda usar las versiones mas recientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B (3B activos) + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Hugging Face y Qwen Cloud |
| Qwen4-Max | no disponible | no disponible | no disponible | Qwen Cloud (flagship) |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |

La model card menciona Qwen4-Max como el modelo insignia de la serie y Qwen3.8-Flash-Next como predecesor de la arquitectura Qwen4, pero no aporta parametros, contexto ni licencia de esos modelos, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluaciones de seguridad o alineacion.
- Riesgo de alucinacion inherente a los modelos generativos; no se aportan datos de mitigacion ni de tasas de error.
- No se detallan los idiomas soportados, lo que impide garantizar calidad fuera del idioma principal.
- Aunque la licencia es Apache 2.0 (permite uso comercial), conviene verificar las condiciones del servicio Qwen Cloud si se usa la API oficial.
- El repositorio no registra descargas ni likes, y la model card no incluye la tabla de benchmarks en texto, lo que limita la validacion independiente del rendimiento.
- El contexto de un millon de tokens es nativo, pero el coste real de atencion y la calidad en el extremo de la ventana no se documentan.
- El modulo MTP se actualizo para velocidad de generacion; aunque el autor afirma que la calidad no se ve afectada, no hay evaluacion publica que lo confirme.

## Enlaces

- Hugging Face: https://huggingface.co/Garytherebel/Qwen4-35B-A3B
- Qwen Cloud (modelo): https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook SGLang Qwen4-35B-A3B: https://docs.sglang.io/cookb
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents (Mercor): https://www.mercor.com/apex/apex-agents-leaderboard/
