# augen6/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive

## Resumen

Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive es una cuantizacion GGUF no censurada del modelo multimodal Qwen3.6-35B-A3B de Alibaba Qwen, publicada por el usuario augen6 (con el trabajo de cuantizacion atribuido a HauhauCS). El modelo base es un transformer de tipo mezcla de expertos (MoE) con 34.660.610.688 parametros totales y aproximadamente 3.000 millones de parametros activos por token, disenado para tareas de imagen-texto-a-texto, razonamiento y generacion conversacional.

La variante "Aggressive" elimina los mecanismos de rechazo del modelo original mediante tecnicas de abliteration, manteniendo segun su autor el 100 % de las capacidades del modelo base. Se distribuye exclusivamente en formato GGUF con cuantizaciones personalizadas K_P ("Perfect") generadas con importance matrix, pensadas para preservar la calidad de los pesos abliterated y compatibles con llama.cpp, LM Studio y cualquier runtime GGUF estandar.

Su relevancia actual reside en que combina una arquitectura MoE hibrida (atencion lineal y softmax completa en proporcion 3:1) con 262 000 tokens de contexto nativo y capacidades multimodales (texto, imagen y video) en un paquete que puede ejecutarse en hardware de consumo gracias a su bajo numero de parametros activos, todo ello bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida (atencion lineal + softmax completa, ratio 3:1) |
| Parametros totales | 34.660.610.688 (~35B) |
| Parametros activos | ~3B por forward pass (256 expertos, 8 enrutados por token) |
| Longitud de contexto | 262 000 tokens nativo (recomendado mantener al menos 128K) |
| Tipos de cuantizacion | Q8_K_P, Q8_0, Q6_K_P, Q6_K, Q5_K_P, Q5_K_M, Q4_K_P, Q4_K_M, IQ4_NL, IQ4_XS, Q3_K_P, Q3_K_M, IQ3_M, Q2_K_P, IQ2_M, mmproj f16 |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con archivo mmproj separado para vision) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B emplea una arquitectura MoE hibrida de 40 capas que alterna atencion lineal y atencion softmax completa en una proporcion de 3:1, lo que reduce el coste computacional en contextos largos manteniendo la calidad de recuperacion de informacion. Cada token activa 8 de los 256 expertos disponibles, lo que da lugar a unos 3 000 millones de parametros activos sobre un total de 35 000 millones, un diseno que prioriza el throughput en inferencia frente al coste de memoria.

La variante publicada por augen6 no modifica los datos de entrenamiento ni las capacidades del modelo original: aplica abliteration sobre los pesos del modelo base y despues genera cuantizaciones GGUF con importance matrix (imatrix) especifica para preservar la calidad en los pesos modificados. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO del modelo base en la informacion proporcionada. La model card indica que el modelo base incorpora etiquetas think para el modo de razonamiento y que el modelo soporta modo thinking y no-thinking con hiperparametros de muestreo diferenciados.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 262 000 tokens.
- Razonamiento explicito mediante modo thinking (etiquetas think) y modo no-thinking, con ajustes de temperatura y top_p recomendados para cada uno.
- Comprension de imagenes y video como entrada (pipeline image-text-to-text), requiriendo el archivo mmproj para el soporte de vision.
- Generacion de codigo y tareas de precision, con hiperparametros de muestreo especificos recomendados (temperature=0.6, top_p=0.95).
- Capacidades multilingues en ingles, chino y otros idiomas.
- Soporte de plantilla de chat Jinja en llama.cpp (flag --jinja).
- Sin rechazos: 0 de 465 prompts de prueba rechazados segun el autor de la cuantizacion.
- Compatibilidad con endpoints y runtimes GGUF estandar (llama.cpp, LM Studio).

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un MoE multimodal sin mecanismos de rechazo, comparando respuestas con el modelo base para analizar el efecto de la abliteration en dominios sensibles.
- Analisis de documentos largos con imagenes: gracias a sus 262 000 tokens de contexto y soporte de vision, puede procesar informes extensos con graficos, tablas escaneadas y figuras, resumiendo o extrayendo datos en una sola pasada.
- Generacion de codigo en pipelines locales: su naturaleza MoE con ~3B activos permite ejecutarlo en estaciones de trabajo con GPU de consumo y usarlo para autocompletado, refactorizacion o generacion de tests sin depender de APIs externas.
- Procesamiento de video para catalogacion: la entrada multimodal permite describir, etiquetar y resumir clips de video en flujos de archivado o moderacion de contenido propio.
- Asistente conversacional sin filtros para escritura creativa: util para guiones, ficcion y contenido donde los rechazos del modelo base interrumpen el flujo creativo, manteniendo el contexto largo entre capitulos.
- Despliegue en entornos aislados (air-gapped): al ser GGUF y Apache 2.0, puede ejecutarse en infraestructura sin conexion con llama.cpp o LM Studio, adecuado para laboratorios y entornos con requisitos de privacidad estrictos.
- Evaluacion comparativa de cuantizaciones: los distintos niveles K_P, K_M e IQ permiten medir el impacto de la cuantizacion en un MoE abliterated sobre tareas de razonamiento y vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta una metrica de rechazo (0 de 465 prompts) y no incluye resultados de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (solo pesos): IQ2_M ~11 GB, Q2_K_P ~15 GB, IQ3_M ~15 GB, Q3_K_P ~19 GB, IQ4_XS ~19 GB, IQ4_NL ~20 GB, Q4_K_M ~21 GB, Q4_K_P ~23 GB, Q5_K_P ~28 GB, Q6_K_P ~31 GB, Q8_K_P ~44 GB.
- Para vision hay que sumar el archivo mmproj f16 (~899 MB) y el espacio de cache KV correspondiente al contexto configurado.
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones Q4 y Q5; RTX 3090 o 4080 (16-24 GB) para IQ4 y Q3; A100 40/80 GB o H100 para Q8 y contextos largos con vision.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas con cuantizaciones IQ3 o Q4; las cuantizaciones Q2 e IQ2 permiten incluso 12 GB, con perdida de calidad esperable.
- Opciones de despliegue: llama.cpp (con flag --jinja), LM Studio, y cualquier runtime compatible con GGUF; no se distribuyen pesos safetensors en este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada; al activar solo ~3B parametros por token, el throughput deberia ser notablemente superior al de un modelo denso de 35B, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive | ~35B | ~3B | 262K | Texto, imagen, video | Apache 2.0 | GGUF |
| Qwen/Qwen3.6-35B-A3B (base) | ~35B | ~3B | 262K | Texto, imagen, video | Apache 2.0 | safetensors y otros |
| Otras variantes uncensored de Qwen3.6-35B-A3B | ~35B | ~3B | 262K | Texto, imagen, video | Apache 2.0 | GGUF |

La comparacion principal es con el modelo base: comparten arquitectura, contexto y capacidades, y la diferencia radica en la eliminacion de rechazos y en el formato GGUF cuantizado. No se dispone de datos de rendimiento comparativo entre esta variante y el modelo original en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los rechazos, lo que implica que el modelo puede generar contenido danino, ofensivo o ilegal; no es adecuado para aplicaciones orientadas al publico sin filtros externos.
- La model card advierte de que la variante Aggressive puede anadir breves avisos (disclaimers) heredados del entrenamiento del modelo base, aunque el contenido completo siempre se genera.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad para esta variante.
- El soporte de vision requiere cargar el archivo mmproj junto al GGUF principal; sin el, el modelo funciona solo como texto.
- La model card recomienda mantener al menos 128K de contexto para preservar las capacidades de razonamiento, lo que incrementa notablemente el uso de memoria KV.
- El widget de compatibilidad de hardware de Hugging Face no reconoce las cuantizaciones K_P y puede mostrar menos archivos de los existentes.
- Las cuantizaciones Q2 e IQ2 reducen la calidad de forma apreciable, especialmente en tareas de razonamiento y vision.
- No hay informacion sobre sesgos especificos del modelo base ni sobre su evaluacion en idiomas distintos del ingles y el chino.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/augen6/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio del autor de la cuantizacion: https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Discord del autor: https://discord.gg/SZ5vacTXYf
