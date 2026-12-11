# FINAL-Bench/Darwin-28B-KR-Legal

## Resumen

Darwin-28B-KR-Legal es un modelo de lenguaje multimodal de aproximadamente 28 mil millones de parametros desarrollado por VIDRAFT (publicado bajo la organizacion FINAL-Bench), especializado en el dominio juridico coreano. Se construye mediante ajuste fino supervisado (SFT) sobre Darwin-28B-KR, un modelo base de la familia Darwin que a su vez desciende de Qwen3.5-27B de Alibaba Qwen. El modelo resuelve el problema de la falta de asistencia especializada en derecho coreano: analisis de jurisprudencia, interpretacion de articulos legales, resolucion de examenes de abogacia y redaccion de documentos juridicos.

La arquitectura es `Qwen3_5ForConditionalGeneration`, un transformer hibrido que combina atencion completa con atencion lineal, con 64 capas, tamano oculto de 5120 y un vocabulario de 248.320 tokens. El modelo pesa 26.896 millones de parametros segun los safetensors reales y se distribuye en bfloat16 (aproximadamente 53 GB en disco, 54,7 GB de repositorio). Soporta entrada image-text-to-text, por lo que ademas de texto puede procesar imagenes y video.

Es relevante ahora porque combina tres tendencias: especializacion vertical en dominios regulados (legal), modelos multimodales de tamano medio-alto con licencia permisiva Apache 2.0, y una familia (Darwin) documentada en el paper arXiv:2605.14386 con variantes optimizadas para despliegue en dispositivo (POCKET). Su contexto declarado de 8K a 32K tokens segun el entorno de despliegue lo hace util para documentos juridicos extensos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer hibrido: atencion completa + atencion lineal) |
| Parametros totales | 26.895.998.464 (~26,9B; etiquetado comercial como 28B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8K a 32K tokens segun entorno de despliegue |
| Tipos de cuantizacion | no disponible en la model card (pesos nativos bfloat16; existen builds POCKET GGUF de la familia, no de esta variante) |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16, ~53 GB); libreria transformers |
| Tamano oculto | 5120 |
| Numero de capas | 64 |
| Tamano de vocabulario | 248.320 |
| Modalidades de entrada | texto e imagen (pipeline image-text-to-text) |
| Modelo base | FINAL-Bench/Darwin-28B-KR |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3.5 en su variante `Qwen3_5ForConditionalGeneration`, que combina capas de atencion completa con capas de atencion lineal (hibrida), lo que reduce el coste computacional en secuencias largas frente a un transformer denso clasico. Cuenta con 64 capas, hidden size de 5120 y un vocabulario ampliado de 248.320 tokens, lo que facilita la tokenizacion eficiente del coreano y de terminologia juridica. Al ser un modelo conditional generation con soporte image-text-to-text, incorpora un codificador visual que permite procesar documentos escaneados, capturas y video.

El entrenamiento parte de Darwin-28B-KR, que a su vez resulta de una fusion evolutiva (Darwin V7 MRI-aware merge) entre Darwin-28B-Opus (razonamiento en ingles) y Darwin-27B-KR (especializacion en coreano). Sobre esa base se aplica SFT de dominio juridico en formato ChatML con: corpus de jurisprudencia de tribunales coreanos (decenas de miles de casos), pares pregunta-respuesta de clasificacion, resumen y prediccion de decisiones judiciales, 14 anos de examenes de abogacia coreana (civil, penal, derecho publico y etica) y datos de identidad del modelo. No se especifica en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion porcentual del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento juridico en coreano con alta especializacion (analisis de jurisprudencia, interpretacion de articulos, asesoramiento legal).
- Resolucion de examenes de abogacia coreana (14 anos de convocatorias, incluyendo preguntas de opcion multiple de civil, penal, derecho publico y etica).
- Analisis y resumen de casos: a partir de hechos, identifica normativa aplicable y predice orientacion de la decision.
- Citacion e interpretacion de articulos legales y precedentes.
- Razonamiento en ingles con calidad declarada algo inferior a la del coreano.
- Capacidades multimodales: procesamiento de imagenes y video (image-text-to-text), util para documentos escaneados y material audiovisual.
- Redaccion asistida de documentos juridicos: contratos, demandas, escritos de contestacion.
- Cobertura de areas: civil, penal, derecho publico (constitucional y administrativo), mercantil, laboral, inmobiliario, propiedad intelectual y etica profesional.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita en la model card.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de jurisprudencia: dado un conjunto de sentencias, el modelo resume los fundamentos juridicos, extrae la ratio decidendi y compara precedentes; su contexto de hasta 32K tokens permite procesar resoluciones completas en una sola pasada.
- Prediccion de orientacion de sentencias: a partir de un relato de hechos, identifica los articulos aplicables y estima la decision probable, util como herramienta de simulacion en despachos y clinicas juridicas.
- Preparacion de examenes de abogacia: genera preguntas de opcion multiple al estilo del examen coreano, explica la respuesta correcta y justifica con base normativa, apoyandose en los 14 anos de examenes usados en el entrenamiento.
- Redaccion de borradores de contratos y escritos: produce primeros borradores de contratos, demandas y contestaciones en coreano juridico formal, que el abogado revisa y ajusta.
- Atencion al cliente en servicios legales: gestiona consultas multi-turno de ciudadanos sobre derechos laborales, arrendamientos o reclamaciones, derivando a profesional cuando el caso lo requiere.
- Digitalizacion de archivos judiciales: al aceptar entrada de imagen, procesa documentos escaneados y extrae texto estructurado, articulos citados y partes intervinientes.
- Formacion interna en despachos: actua como tutor que explica conceptos de derecho mercantil, laboral o inmobiliario con ejemplos y referencias normativas.
- Investigacion academica en derecho coreano: asistencia en la revision bibliografica de normativa y doctrina, con la cautela de verificar toda cita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una matriz cualitativa de capacidades (puntuaciones de estrellas) sin cifras numericas verificables para MMLU, HumanEval, GSM8K ni evaluaciones juridicas coreanas. Tampoco se aportan datos de latencia o throughput.

## Requisitos de hardware

- VRAM minima para inferencia en bfloat16: aproximadamente 55 GB (pesos de ~53 GB mas overhead de KV cache).
- GPU recomendadas: NVIDIA Blackwell (B200) como opcion optima; NVIDIA Hopper (H100/H200) como recomendada.
- NVIDIA Ada (L40S): viable pero ajustada con 48 GB, requiere cuantizacion o offloading.
- Ampere y anteriores: no viables en bfloat16 por falta de VRAM.
- GPU de consumo (RTX 4090, 24 GB): no cabe en bfloat16; requeriria cuantizacion a 4 bits (no publicada para esta variante) o despliegue multi-GPU.
- Despliegue recomendado: vLLM con `--trust-remote-code`, `--enforce-eager`, `--max-model-len 8192` y `--gpu-memory-utilization 0.85`; compatible con clientes OpenAI (endpoints_compatible).
- Alternativas de despliegue: la familia Darwin dispone de builds GGUF y MLX en la coleccion POCKET, pero no se confirma una build GGUF especifica para esta variante Legal.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma principal | Licencia | Especializacion |
|---|---|---|---|---|---|
| Darwin-28B-KR-Legal | ~26,9B | 8K-32K | Coreano, ingles | Apache 2.0 | Juridico coreano |
| Darwin-28B-KR (base) | ~28B | no disponible | Coreano, ingles | Apache 2.0 | Generalista coreano |
| Qwen3.5-27B (ancestro) | ~27B | no disponible | Multilingue | no disponible | Generalista |
| Modelos juridicos coreanos alternativos | no disponible | no disponible | Coreano | no disponible | Juridico |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas. La comparativa se limita a parametros, contexto, licencia y especializacion declarada.

## Limitaciones y advertencias

- No sustituye asesoramiento juridico profesional: la propia model card incluye un aviso explicito de que las respuestas son orientativas y requieren validacion por un abogado.
- Riesgo de alucinacion en citas normativas y jurisprudenciales: puede generar referencias a articulos o sentencias inexistentes; toda cita debe verificarse contra fuentes oficiales.
- Sesgos derivados del corpus de entrenamiento: la jurisprudencia coreana puede reflejar sesgos historicos e institucionales que el modelo reproduzca.
- Cobertura limitada de idiomas: solo coreano e ingles; no se garantiza calidad en castellano ni en otras lenguas.
- Contexto variable (8K-32K) segun despliegue: documentos muy extensos pueden requerir truncado o fragmentacion.
- Sin datos publicados de benchmarks: no es posible validar cuantitativamente sus capacidades frente a alternativas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el cumplimiento normativo del ejercicio legal en Corea recae en el usuario.
- Despliegue costoso: requiere GPU de datacenter (55 GB de VRAM en bfloat16); no apto para hardware de consumo sin cuantizacion no publicada.
- Fecha de creacion futura (2026) y ecosistema emergente: la familia Darwin tiene pocas descargas (123) y validacion externa limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FINAL-Bench/Darwin-28B-KR-Legal
- Modelo base: https://huggingface.co/FINAL-Bench/Darwin-28B-KR
- Paper de la familia Darwin: https://huggingface.co/papers/2605.14386
- Dataset LBox Open: https://huggingface.co/datasets/lbox/lbox_open
- Dataset KBL: https://huggingface.co/datasets/lbox/kbl
- Coleccion POCKET: https://huggingface.co/collections/FINAL-Bench/pocket-models-6a618ee5d23eafb7e185a5c6
- Build POCKET-35B GGUF: https://huggingface.co/FINAL-Bench/POCKET-35B-GGUF
- Build POCKET-KR MLX (iPhone): https://huggingface.co/FINAL-Bench/POCKET-KR-MLX
- Build POCKET-EN GGUF: https://huggingface.co/FINAL-Bench/POCKET-EN-GGUF
- Demo CPU en vivo: https://huggingface.co/spaces/FINAL-Bench/POCKET-35B-CPU
- Modelo Darwin-35B-ZTC-ColdWeight: https://huggingface.co/FINAL-Bench/Darwin-35B-ZTC-ColdWeight
- Build POCKET de Darwin-35B-ZTC-ColdWeight: https://huggingface.co/FINAL-Bench/POCKET-Darwin-35B-ZTC-ColdWeight
