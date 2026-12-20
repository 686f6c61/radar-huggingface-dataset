# kapitoshkina-ai/ERNIE-5.5-Flash-Preview-WHT128-HLUT4

## Resumen

`kapitoshkina-ai/ERNIE-5.5-Flash-Preview-WHT128-HLUT4` es una cuantización de 4 bits del checkpoint `baidu/ERNIE-5.5-Flash-Preview`, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) publicado por Baidu. La ficha del autor declara 300B parámetros totales con 14B activos, 42 capas de backbone MoE y 3 capas MoE de borrador mult-token (`model.mtp.{0,1,2}`) para decodificación especulativa. El repo ocupa 331,3 GB y contiene 90 shards `.safetensors` con 299.567.118.278 parámetros lógicos declarados.

La contribución del autor (kapitoshkina-ai, proyecto "bespoke ontology") no es el modelo base, sino un pipeline de cuantización propio denominado `WHT128-HLUT4`: transformada de Walsh-Hadamard de 128 puntos, cuantización vectorial con tabla de búsqueda Lloyd-Max de 4 bits, factorización LDLQ tipo Cholesky y acumulación en FP32, partiendo del maestro BF16 de Baidu. Según la model card, el resultado mantiene la columna vertebral no-experta, el indexador disperso DSA de 8 cabezas y la caché KV completa de 1.048.576 tokens en BF16/FP32 sin cuantizar.

Es relevante ahora porque propone un formato W4A16 con supuesta reproducibilidad bit a bit y ejecución en C++17 sin Python, orientado a entornos regulados (sanidad, dispositivos médicos, despliegue air-gapped). Conviene tratarlo con cautela: la model card acumula decenas de etiquetas de certificación ISO, cumplimiento normativo de California y órdenes ejecutivas federales sin evidencia verificable en la información disponible, y la librería declarada (`bespoke-ernie55-cpp17`) no es un runtime estándar del ecosistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), 42 capas de backbone + 3 capas MoE de borrador (DSpark); atención dispersa DSA con FlashIndexer |
| Parametros totales | 300B declarados (299.567.118.278 parámetros lógicos según el autor) |
| Parametros activos | 14B declarados |
| Longitud de contexto | 1.048.576 tokens (1M), con caché KV BF16 sin cuantizar |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), esquema WHT128-HLUT4 con tabla Lloyd-Max y acumulador FP32 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (90 shards, repo de 331,3 GB; el autor cita 157,65 GiB sin particionar) |

## Arquitectura y entrenamiento

El modelo base es un MoE de gran escala con 42 capas de backbone y 3 capas MoE de borrador mult-token (`model.mtp.{0,1,2}`) que, según la model card, suman 23.040 expertos enrutados. La atención emplea un mecanismo disperso denominado DSA con un indexador de 8 cabezas (`FlashIndexer`), lo que permite sostener una ventana de 1M tokens sin cuantizar la caché KV. La decodificación especulativa se apoya en las capas de borrador DSpark.

Sobre el entrenamiento del modelo base no hay información en la documentación proporcionada: no se indica número de tokens, composición del dataset, ni si hubo RLHF, DPO u otro ajuste por preferencias. Tampoco se detalla el proceso de cuantización más allá de la descripción del pipeline: transformada de Walsh-Hadamard de 128 puntos aplicada por bloques, cuantización vectorial con tabla Lloyd-Max de 4 bits, factorización LDLQ con estabilidad hacia atrás, y acumulación en FP32. El autor declara 0,012301 nats de divergencia KL sobre el vocabulario completo y 19,3858 dB de SQNR medio respecto al maestro BF16, cifras que no se pueden contrastar con la información disponible.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento y matemáticas: el autor no documenta benchmarks que lo respalden.
- Generación de código: no hay evidencia en la información proporcionada.
- Ventana de contexto de 1M tokens, con caché KV BF16 completa.
- Decodificación especulativa mediante 3 capas MoE de borrador (DSpark).
- Atención dispersa DSA con indexador de 8 cabezas (FlashIndexer).
- Modo de razonamiento con etiquetas think: no documentado en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión o audio: no disponibles (pipeline `text-generation`).
- Ejecución declarada en C++17 sin Python, con inferencia determinista y builds reproducibles.

## Casos de uso

- Despliegue air-gapped en entornos sanitarios: el autor orienta el paquete a hospitales y equipos clínicos con egress de red cero. La ventana de 1M tokens permitiría cargar historiales clínicos extensos en una sola pasada sin recuperación externa, y la supuesta reproducibilidad bit a bit facilitaría la auditoría de decisiones.
- Procesamiento de documentación regulatoria en chino e inglés: con 1M de contexto se puede alimentar un expediente normativo completo (por ejemplo, un paquete ISO o un QMSR) y hacer preguntas de trazabilidad sin trocear el documento.
- Asistencia a ingeniería de sistemas y análisis de logs extensos: la ventana de 1M tokens permite volcar trazas largas de sistemas distribuidos y pedir correlación de eventos en una única petición.
- Evaluación de pipelines de cuantización: el repo sirve como caso de estudio para investigadores que quieran comparar W4A16 con WHT+Lloyd-Max frente a otras técnicas (GPTQ, AWQ) sobre un MoE de 300B.
- Inferencia en hardware no-NVIDIA: el autor declara soporte para AMD MI50 (gfx906, ROCm/HIP), Tenstorrent Blackhole P150A y TPU v6e, lo que lo hace relevante para laboratorios con flotas heterogéneas.
- Investigación sobre decodificación especulativa en MoE: las 3 capas de borrador DSpark permiten estudiar el trade-off entre tasa de aceptación y coste de verificación en modelos de 300B.
- Base para destilación o ajuste fino: al estar bajo Apache-2.0 y en safetensors, se puede partir de este checkpoint cuantizado (o del maestro BF16 de Baidu) para tareas específicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card cita métricas internas de cuantización (0,012301 nats de KLD, 19,3858 dB de SQNR) y de telemetría de ejecución (754,7 tok/s de prefill con M=2048, 99,45% de aciertos de caché), pero no incluye MMLU, HumanEval, GSM8K ni comparaciones con modelos de referencia.

## Requisitos de hardware

- VRAM estimada: no disponible. El autor no publica cifras de VRAM por cuantización, y el tamaño del repo (331,3 GB) no es un indicador fiable de la huella en inferencia. La model card menciona un nodo de 224 GiB (`SB-M5-P3-224G`) pero sin desglose de memoria por componente.
- GPU recomendadas: el autor declara ejecución en 5x AMD Instinct MI50 (gfx906), 3x Tenstorrent Blackhole P150A, Google Cloud TPU v6e y NVIDIA Blackwell (sm120/sm121a). No se mencionan A100, H100 ni RTX 4090.
- GPU de consumo: no disponible. Con 300B parámetros totales y 14B activos, es improbable que quepa en una GPU de consumo individual, pero no hay datos para confirmarlo.
- Opciones de despliegue: el autor indica un runtime propio en C++17 (`bespoke-ernie55-cpp17`), sin Python. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor reporta 754,7 tok/s de prefill con chunk M=2048 y 334 ms de latencia en P150A (7,95 ms por capa) en su configuración de 224 GiB. No hay datos de decodificación por token ni de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ERNIE-5.5-Flash-Preview-WHT128-HLUT4 | 300B totales / 14B activos | 1M | Apache-2.0 | Hugging Face (este repo) |
| baidu/ERNIE-5.5-Flash-Preview (BF16) | 300B totales / 14B activos | 1M | Apache-2.0 | Hugging Face |
| Otros MoE de ~300B (p. ej. DeepSeek-V3, Qwen3-MoE) | ~300B totales / ~30B activos | 128K-1M | MIT / Apache-2.0 | Hugging Face |

No hay datos de rendimiento comparativo en la información proporcionada, por lo que la comparativa se limita a parámetros, contexto y licencia. La diferencia principal frente al checkpoint BF16 de Baidu es el formato de pesos (W4A16 frente a BF16) y el runtime propietario.

## Limitaciones y advertencias

- La model card acumula decenas de etiquetas de certificación (ISO 13485, IEC 62304, ISO/IEC 42001, ISO 27001, FIPS 205, cumplimiento de leyes de California y órdenes ejecutivas federales) sin evidencia verificable en la información disponible. No deben tomarse como certificaciones reales.
- La librería declarada (`bespoke-ernie55-cpp17`) no es un runtime estándar; no hay documentación pública de su código, API ni mantenimiento. Integrarlo en producción implica depender de software no auditado.
- El repo pesa 331,3 GB y contiene 90 shards; descargarlo y verificarlo requiere infraestructura considerable.
- La cuantización W4A16 introduce pérdida de precisión frente al maestro BF16. El autor declara 0,012301 nats de KLD, pero no hay evaluación independiente de esa cifra ni de su impacto en tareas concretas.
- Solo se declaran inglés y chino; el rendimiento en castellano no está documentado.
- Riesgo de alucinación: no hay evaluación publicada. En un modelo orientado a sanidad y cumplimiento normativo, esto es un caveat crítico.
- La licencia Apache-2.0 permite uso comercial, pero las afirmaciones de cumplimiento normativo del autor no transfieren obligaciones ni garantías al usuario.
- El modelo base es una "Preview", lo que sugiere que puede cambiar o retirarse.
- No hay información sobre sesgos, datos de entrenamiento ni filtros de seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kapitoshkina-ai/ERNIE-5.5-Flash-Preview-WHT128-HLUT4
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Modelo base BF16: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview-BF16
- Open Foundry del autor: https://bespokeontology.com
- Executive Order 14363 (Genesis Mission): https://www.whitehouse.gov/presidential-actions/2025/11/launching-the-genesis-mission/
