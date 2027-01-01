# kataguru/OLMoE-1B-7B-0125-Instruct-QuantWise-v5-GGUF

## Resumen

OLMoE-1B-7B-0125-Instruct-QuantWise-v5-GGUF es una cuantización en formato GGUF del modelo instructivo OLMoE-1B-7B-0125-Instruct de AllenAI, publicada por el usuario kataguru bajo el método propietario QuantWise 5.0. El modelo base es un transformer MoE (mixture of experts) con 6.919.161.856 parámetros totales según los metadatos del Hub, de los cuales aproximadamente 1.000 millones están activos por token, diseñado para tareas de generación de texto, razonamiento, programación y llamada a herramientas.

La aportación concreta de esta versión es la técnica Locked Crest Q8_0 v2 aplicada al backbone siempre activo (atención, expertos compartidos, embeddings y lm_head), que sustituye la cuantización round-to-nearest estándar de llama.cpp por un escalado ponderado por Hessiana sin bytes adicionales y sin parches en el motor. El autor reporta una reducción del 20,86 % en el MSE ponderado por Hessiana frente al Q8_0 RTN, con cero poda de expertos o neuronas (0 % pruning) y preservación del comportamiento instructivo y de seguridad del modelo original.

Es relevante porque demuestra que ajustes de escalado en la cuantización pueden reducir la pérdida de calidad en modelos MoE sin aumentar el tamaño del archivo ni romper la compatibilidad con llama.cpp, LM Studio y otros motores compatibles con GGUF. La distribución pública se limita a cuantizaciones iguales o inferiores a Q6_K, con tres niveles: Good (~3,58 GiB, ~4,45 bpw), Medium (~2,78 GiB, ~3,45 bpw) y Small (~1,97 GiB, ~2,45 bpw).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (sparse transformer-MoE, base OLMoE) |
| Parametros totales | 6.919.161.856 (metadatos del Hub) |
| Parametros activos | no disponible (base OLMoE-1B-7B: ~1B activos; dato no confirmado en la ficha) |
| Longitud de contexto | no disponible (las tablas de Avail KV asumen escenarios de 4K con caché Q8_0) |
| Tipos de cuantizacion | GGUF: IQ4_NL / Q5_K_S (Good), IQ3_M / IQ3_S (Medium), IQ2_S / IQ2_XS (Small); backbone en Q8_0 v2 con escalado Hessian |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 9,9 GB; pesos base en BF16 en el repo original) |

## Arquitectura y entrenamiento

El modelo base OLMoE-1B-7B-0125-Instruct de AllenAI es un transformer con arquitectura de mezcla de expertos (MoE) en la que cada token activa aproximadamente 1.000 millones de parámetros de un total cercano a 7.000 millones. Esta cuantización no modifica la arquitectura ni los pesos de alineación del base: aplica QuantWise 5.0 sobre el checkpoint oficial instructivo, manteniendo intactos los expertos enrutados y el conjunto de dominios aprendidos durante el entrenamiento original (razonamiento, código, texto multilingüe, seguimiento de instrucciones y tool calling).

La innovación técnica se concentra en el backbone siempre activo. En lugar de aplicar Q8_0 round-to-nearest a los tensores de atención, expertos compartidos, embeddings y lm_head, QuantWise 5.0 utiliza un factor de cresta ponderado por la matriz Hessiana (Locked Crest Q8_0 v2) que reescala los bloques suaves y puntiagudos antes de cuantizar. El autor reporta 66 tensores Q8_0 v2 sellados (64 con imatrix), un cambio de MSE ponderado por Hessiana de -20,86 % frente al Q8_0 RTN estándar, un coseno de orientación mínimo de 0,999968 y 11.597.650 bloques suaves y 2.616 puntiagudos refinados. No se aplica poda (0 %) ni ediciones de alineación o steering de pesos.

## Capacidades

- Generación de texto y seguimiento de instrucciones conversacionales (tag conversational).
- Razonamiento multistep y matemáticas básicas, heredadas del checkpoint instructivo de OLMoE.
- Generación y edición de código.
- Llamada a herramientas (tool calling / function calling) según la model card.
- Cobertura multilingüe del modelo base (idiomas concretos no disponibles en la información).
- Cero poda: preserva el 100 % de los dominios del modelo base (código, razonamiento, texto multilingüe, instrucciones, tool calling).
- No se mencionan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con función de chat y tool calling, útil para clasificar intenciones y consultar sistemas externos en flujos de soporte.
- Generación de código en producción: la conservación completa de los dominios de programación permite integrarlo en pipelines de CI/CD para autocompletado, resúmenes de commits y generación de tests.
- Asistentes con herramientas en local: las cuantizaciones Medium y Small (~2,78 y ~1,97 GiB) permiten desplegar un asistente con tool calling en GPUs de consumo de 16 GB o incluso en portátiles, manteniendo compatibilidad con llama.cpp y LM Studio.
- Análisis y resumen de documentos largos: la arquitectura MoE activa ~1.000 millones de parámetros por token, reduciendo el coste de inferencia frente a modelos densos equivalentes para tareas de extracción y resumen.
- Evaluación de cuantizaciones en investigación: los tres niveles publicados permiten estudiar la degradación de perplejidad (1,9172 BF16 frente a 1,9208 Good, 1,9409 Medium y 2,0449 Small) y validar el método Locked Crest Q8_0 v2.
- Prototipado multilingüe: el modelo base cubre texto multilingüe, lo que permite prototipar asistentes de traducción o generación documental en local sin depender de APIs externas.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Perplejidad, Official Base BF16 (12,89 GiB, llama-b13709, c=512, ub=512, 4 chunks) | 1,9172 ± 0,19146 |
| Perplejidad, QuantWise-v5-Good (IQ4_NL) | 1,9208 ± 0,19233 |
| Perplejidad, QuantWise-v5-Medium (IQ3_M) | 1,9409 ± 0,18868 |
| Perplejidad, QuantWise-v5-Small (IQ2_S) | 2,0449 ± 0,19690 |
| MSE ponderado por Hessiana frente a Q8_0 RTN (backbone) | -20,86 % |
| Coseno de orientación mínimo (gate > 0,998) | 0,999968 |

El autor no publica resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tarea en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 9,9 GB en total; el nivel Good (~3,58 GiB, ~4,45 bpw) cabe holgadamente en 8 GB, Medium (~2,78 GiB) en 6 GB y Small (~1,97 GiB) en 4 GB.
- GPU recomendadas: RTX 4090, RTX 4080 y cualquier GPU de consumo de 16 GB para Good con contexto de 4K según la tabla de Avail KV (11,0 GiB libres para caché KV Q8_0). En A100, H100, L40S y GPUs de 48-96 GB el modelo deja entre 43 y 92 GiB para caché KV, permitiendo contextos muy superiores.
- Cabe en GPU de consumo: sí, desde GPUs de 4-8 GB con las cuantizaciones Small/Medium.
- Opciones de despliegue: llama.cpp (compatible sin parches), LM Studio, Basalt y cualquier runtime compatible con GGUF; no se mencionan vLLM ni TGI como soportados.
- Latencia y throughput: no disponibles; el autor no publica medidas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| kataguru/OLMoE-1B-7B-0125-Instruct-QuantWise-v5-GGUF | 6,92B totales (~1B activos) | no disponible | Apache 2.0 | GGUF | Hub, 0 descargas |
| allenai/OLMoE-1B-7B-0125-Instruct (base) | 6,92B totales (~1B activos) | no disponible | Apache 2.0 | safetensors (BF16) | Hub oficial de AllenAI |
| Otras cuantizaciones GGUF de OLMoE (p. ej. Q4_K_M estándar) | 6,92B totales | no disponible | Apache 2.0 | GGUF | Hub de terceros |

No se han publicado comparativas frente a modelos de la misma categoría (Mixtral, Qwen1.5-MoE, DeepSeek-MoE) en la información disponible.

## Limitaciones y advertencias

- Riesgo de alucinación inherente a los modelos de 1B activos: el modelo puede generar información falsa en tareas de conocimiento abierto.
- Idiomas soportados no documentados en la ficha: aunque el autor cita cobertura multilingüe heredada del base, no se especifican los idiomas ni su calidad.
- El método QuantWise 5.0 y Locked Crest Q8_0 v2 son técnicas propietarias del autor con DOI propio (10.5281/zenodo.25823124); no han sido validadas de forma independiente en la información disponible.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta; no existe evidencia comunitaria de uso en producción.
- La distribución pública se limita a cuantizaciones <= Q6_K: no se ofrecen pesos BF16 ni Q8_0 completos, lo que limita la reproducibilidad de las comparativas de perplejidad.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del método QuantWise 5.0 antes de redistribuir derivados.
- No se han publicado benchmarks de tarea (MMLU, HumanEval, GSM8K): la única evidencia de calidad es la perplejidad y el MSE del backbone.

## Enlaces

- Hugging Face: https://huggingface.co/kataguru/OLMoE-1B-7B-0125-Instruct-QuantWise-v5-GGUF
- Modelo base: https://huggingface.co/allenai/OLMoE-1B-7B-0125-Instruct
- DOI QuantWise 5.0: 10.5281/zenodo.25823124
