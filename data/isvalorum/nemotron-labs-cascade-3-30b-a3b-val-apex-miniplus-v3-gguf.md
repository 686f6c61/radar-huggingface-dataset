# IsValorum/Nemotron-Labs-Cascade-3-30B-A3B-VAL-APEX-MiniPlus-V3-GGUF

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-VAL-APEX-MiniPlus-V3-GGUF es una cuantización GGUF del modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B, publicada por el usuario independiente IsValorum dentro de su serie "APEX Quantization". El modelo original es un transformer híbrido de tipo MoE (mezcla de expertos) con componentes SSM/Mamba-2, desarrollado por NVIDIA Labs, con aproximadamente 31.580 millones de parámetros totales y unos 3.000 millones activos por token (denominación A3B).

La relevancia de esta ficha radica en que ofrece una versión cuantizada en formato GGUF lista para ejecutarse con llama.cpp y motores compatibles, reduciendo el peso en disco a unos 18,5 GB (17,20 GiB según la model card) frente a los ~63 GB que ocuparían los pesos en BF16. La cuantización emplea una asignación quirúrgica por tensor (tabla de mapa de tensores auditada) con precisión mixta: Q8_0 en proyecciones de atención y expertos compartidos, Q5_0/Q5_1/Q6_K en otras capas y F32 en los parámetros críticos del bloque SSM/Mamba-2.

La model card no proporciona datos sobre longitud de contexto, idiomas soportados, datos de entrenamiento ni benchmarks, por lo que esta ficha refleja únicamente la información verificable en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con mezcla de expertos (MoE) y bloques SSM/Mamba-2 (tag `nemotron_h_moe`) |
| Parametros totales | 31.577.940.288 (~31,58 mil millones) |
| Parametros activos | ~3.000 millones (denominación A3B; cifra exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con precisión mixta: Q8_0, Q6_K, Q5_1, Q5_0, IQ4_NL (tag) y F32 en parámetros SSM |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base; condiciones no detalladas en la model card) |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repo | 18,5 GB (17,20 GiB según la model card) |
| Cuantizador | IsValorum (serie APEX, tier MiniPlus) |
| Modelo base | nvidia/Nemotron-Labs-Cascade-3-30B-A3B |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido que combina capas de atención con capas SSM/Mamba-2 y una estructura MoE con expertos compartidos (`ffn_down_shexp`). El mapa de tensores auditado del GGUF confirma la alternancia de bloques: los índices pares (0, 2, 4, ... 50) contienen parámetros SSM/Mamba-2 (`ssm_a`, `ssm_conv1d`, `ssm_d`, `ssm_dt`, `ssm_in`, `ssm_out`), mientras que los impares (1, 3, 6, ... 51) contienen proyecciones de expertos compartidos. Las capas de atención aparecen en los bloques 5, 12, 19, 26, 33 y 42, lo que sugiere una inserción periódica de atención completa entre capas recurrentes.

La cuantización de IsValorum aplica una política de precisión mixta orientada a preservar los tensores más sensibles: los parámetros del bloque SSM/Mamba-2 se mantienen en F32 (salvo `ssm_in` en Q5_0 y `ssm_out` en Q6_K), las proyecciones de atención usan Q8_0 (salvo `attn_q` en Q5_0), los expertos compartidos usan Q8_0, y los tensores globales `output.weight` (Q8_0) y `token_embd.weight` (Q5_1). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y procesamiento de lenguaje natural en general, por su naturaleza de modelo de lenguaje de 31,6 B parámetros.
- Eficiencia computacional gracias a la arquitectura MoE con ~3 B parámetros activos, lo que reduce el coste por token frente a un modelo denso del mismo tamaño.
- Procesamiento de secuencias largas potencialmente mejorado por los bloques SSM/Mamba-2, aunque la longitud de contexto concreta no está documentada.
- Compatibilidad con endpoints y motores llama.cpp (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Inferencia local en estaciones de trabajo con GPU de consumo: al ocupar 17,20 GiB en GGUF, el modelo puede cargarse en GPUs con 24 GB de VRAM (RTX 3090, RTX 4090) usando llama.cpp, algo inviable con los pesos originales en BF16 (~63 GB).
- Asistentes conversacionales de escritorio: la model card promociona su uso dentro de V-Agent, un agente de escritorio Windows open source del mismo autor, con integración de llama.cpp y servidores MCP para ficheros, búsqueda web y navegador.
- Despliegue en entornos con VRAM limitada mediante cuantización mixta: la preservación en F32 de los parámetros SSM y en Q8_0 de atención y expertos compartidos busca minimizar la pérdida de calidad frente a cuantizaciones uniformes de 4 bits.
- Prototipado de pipelines de generación de texto con la API de llama.cpp o servidores compatibles OpenAI, aprovechando el tag `endpoints_compatible`.
- Evaluación comparativa de cuantizaciones: útil para investigadores que quieran medir el impacto de la política de precisión mixta APEX frente a cuantizaciones estándar (Q4_K_M, Q5_K_M) del mismo modelo base.
- Experimentación con arquitecturas híbridas SSM+MoE: el modelo permite estudiar el comportamiento de bloques Mamba-2 intercalados con atención en tareas de generación de texto sin necesidad de infraestructura de datacenter.
- Uso en flujos de agentes locales con herramientas MCP a través de V-Agent (siete servidores MCP integrados según la model card), siempre que el modelo base soporte instrucciones y formato de herramientas, extremo no verificado en la documentación disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~17,20 GiB solo para los pesos en el tier MiniPlus; hay que añadir el espacio de la caché KV, que depende de la longitud de contexto (no documentada) y del número de capas de atención (6 bloques de atención según el mapa de tensores).
- GPU recomendadas: RTX 3090/4090 (24 GB) para carga completa con contexto moderado; A100 40/80 GB o H100 para contextos largos y mayor throughput.
- Cabe en GPU de consumo: sí, en GPUs de 24 GB o más; en GPUs de 16 GB requeriría descarga parcial a RAM o cuantizaciones más agresivas no incluidas en este repositorio.
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU según V-Agent), V-Agent (motor nativo llama.cpp y Strata/PolyStrata), y servidores compatibles con endpoints GGUF; no se mencionan vLLM, TGI ni Ollama en la documentación.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (base, BF16) | 31,58 B totales / ~3 B activos | no disponible | other | safetensors (presumible) | Pesos originales de NVIDIA Labs; ~63 GB en BF16 |
| Nemotron-Labs-Cascade-3-30B-A3B-VAL-APEX-MiniPlus-V3-GGUF | 31,58 B totales / ~3 B activos | no disponible | other | GGUF (17,20 GiB) | Cuantización mixta auditada por IsValorum |
| Otras cuantizaciones GGUF del mismo base (Q4_K_M, Q5_K_M) | 31,58 B totales | no disponible | other | GGUF | No presentes en la información proporcionada; comparación cualitativa |

No se dispone de datos de benchmarks ni de modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta la longitud de contexto, los idiomas soportados ni los datos de entrenamiento, lo que dificulta evaluar su idoneidad para tareas multilingües o de contexto largo.
- La licencia es "other" y no se detallan las condiciones; antes de un uso comercial es imprescindible consultar la licencia del modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B.
- Al tratarse de una cuantización de 4-5 bits en la mayoría de tensores, es esperable cierta degradación de calidad frente al modelo original en BF16, especialmente en tareas sensibles a precisión numérica; no hay benchmarks publicados que cuantifiquen esta pérdida.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (25 de diciembre de 2026), por lo que carece de validación comunitaria.
- La cuantización la realiza un autor independiente (IsValorum) y no NVIDIA; la reproducibilidad depende de la tabla de tensores publicada (`tensor-map.tsv`), pero no se aportan hashes de verificación en la información disponible.
- Riesgo de alucinación: no cuantificado; aplican los riesgos habituales de los modelos de lenguaje de 30 B.
- El uso de F32 en parámetros SSM incrementa el tamaño del fichero respecto a una cuantización uniforme, lo que puede impedir la carga en GPUs de 16 GB.
- La model card incluye promoción de V-Agent y enlaces de donación; debe separarse el contenido técnico del material promocional.

## Enlaces

- Hugging Face: https://huggingface.co/IsValorum/Nemotron-Labs-Cascade-3-30B-A3B-VAL-APEX-MiniPlus-V3-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Mapa de tensores: https://huggingface.co/IsValorum/Nemotron-Labs-Cascade-3-30B-A3B-VAL-APEX-MiniPlus-V3-GGUF/blob/main/tensor-map.tsv
- V-Agent (repositorio): https://github.com/IsValorum/V-Agent
- V-Agent (releases): https://github.com/IsValorum/V-Agent/releases/latest
- V-Agent (arquitectura): https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- V-Agent (licencia): https://github.com/IsValorum/V-Agent/blob/main/LICENSE
- Ko-fi del autor: https://ko-fi.com/isvalorum
