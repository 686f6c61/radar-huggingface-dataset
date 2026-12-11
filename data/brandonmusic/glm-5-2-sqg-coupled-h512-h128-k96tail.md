# brandonmusic/GLM-5.2-SQG-Coupled-H512-H128-K96Tail

## Resumen

GLM-5.2 SQG Coupled H512/H128 K96Tail es un checkpoint experimental de cuantización publicado por el usuario brandonmusic sobre el modelo base zai-org/GLM-5.2, un transformer de mezcla de expertos (MoE) de la familia GLM. El modelo aplica una transformada acoplada de tipo QSRT con rotaciones de Hadamard por bloques (H512 en la coordenada residual, H128 antes y después de la activación) y cuantización W4A8 sobre los expertos enrutados, manteniendo los componentes no enrutados y la cabeza LM en BF16 de forma byte-idéntica al origen. El objetivo declarado es investigar la re-codificación de expertos a partir de capturas de calibración y matrices Hessianas guardadas, sin leer los shards oficiales de pesos BF16 enrutados.

El checkpoint es explícitamente de investigación y no está cualificado para producción: la divergencia KL de vocabulario completo (KL(BF16 || candidato)) es de 0,1402 de media frente a 0,0758 del origen congelado, un 84,849 % peor, y los umbrales de p99 y CVaR del peor 1 % también fallan. Además, el conjunto de ficheros público está incompleto (faltan las capas enrutadas 3 a 50) y la verificación anónima final no ha concluido, por lo que no debe tratarse como un modelo completo servible.

La relevancia es metodológica: documenta con recibos criptográficos (SHA-256) cada etapa del pipeline de cuantización, el censo de codecs por capa, la paridad de runtime TP4/DCP4/MTP3 y las métricas de calidad, lo que lo convierte en un artefacto útil para estudiar los límites de las transformadas acopladas en MoE de gran tamaño sobre hardware Blackwell, más que en un modelo para desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia GLM-5.2) con capas enrutadas cuantizadas; transformada acoplada QSRT con Hadamard por bloques |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la medición de KLD usa entradas fijas de 2.048 tokens) |
| Tipos de cuantizacion | W4A8 sobre expertos enrutados; ~3,12 bpw medios; capa 3 en K48 sellada (3,0625 bpw), capas 4-77 en K96 (3,125 bpw), capa MTP 78 preservada del origen (3,5 bpw) |
| Idiomas soportados | no disponible |
| Licencia | other (licencia personalizada; consultar términos del autor y del modelo base) |
| Formato de pesos | safetensors (repo de 143,9 GB); runtime vLLM |
| Modelo base | brandonmusic/GLM-5.2-SQG-W4A8 (cuantizado) y zai-org/GLM-5.2 |
| Libreria de inferencia | vLLM |
| Hardware objetivo | Blackwell (mencionado en tags; perfil TP4/DCP4/MTP3 cualificado) |
| Estado | research-only / ficheros públicos incompletos (unsupported) |

## Arquitectura y entrenamiento

El checkpoint no entrena el modelo desde cero: re-codifica los expertos enrutados del origen SQG-W4A8 utilizando capturas de calibración y Hessianas guardadas en el dataset brandonmusic/GLM-5.2-BMM-Law-SQG-Hessians, sin descargar ni leer los shards BF16 oficiales de pesos enrutados. Cada experto enrutado se trata como una única función gate/up/down con tres coordenadas transformadas: Hadamard por bloques firmados H512 en la coordenada residual, H128 en la preactivación y H128 en la postactivación, con activación exacta silu(gate) * up, alpha local H13 de 0,25 y objetivo down condicionado al candidato mediante H2. Las capas 4 a 77 ejecutan el perfil completo por capa con búsqueda de beta; se excluyen explícitamente la reutilización de beta entre flotas, el rescate de velocidad del propietario B300, el fallback de solo identidad y el batching al mismo rate que altere bytes.

El reparto de tasas no es uniforme: la capa 3 usa un códec acoplado K48 sellado (K3 720, K4 48, 3,0625 bpw), las capas 4 a 77 usan K96 (K3 672, K4 96, 3,125 bpw) y la capa MTP 78 se conserva intacta del origen (K3 384, K4 384, 3,5 bpw). La media de las capas objetivo 3 a 77 es 3,1241666666666665 bpw y la media de las 76 capas enrutadas, incluida la MTP, es 3,1291118421052633 bpw. No hay información sobre el volumen de tokens de entrenamiento del modelo base, la composición del dataset ni las etapas de RLHF/DPO, ya que la model card se centra exclusivamente en el proceso de cuantización.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base GLM-5.2 (pipeline text-generation, tags conversational).
- Razonamiento y decodificación con cabeza MTP (multi-token prediction) preservada del origen en la capa 78.
- Capacidades de mezcla de expertos con enrutamiento por token, sujetas a la degradación introducida por la cuantización.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (el campo de idiomas no está poblado).
- Capacidades especiales (visión, audio, modo thinking): no disponible en la información proporcionada.
- Ejecución cualificada en vLLM con paralelismo TP4/DCP4/MTP3 sobre capas 3 a 78.

## Casos de uso

- Investigación sobre cuantización de MoE: el checkpoint sirve para reproducir y auditar el pipeline de transformadas acopladas QSRT, comparando los recibos SHA-256 de calibración, ensamblado y KLD frente al origen congelado.
- Estudio de degradación por capa: los manifiestos sellados y las métricas de paridad K96 por capa permiten aislar qué capas contribuyen más al aumento de KLD (de 0,0758 a 0,1402 de media) y ajustar la asignación de bits.
- Validación de runtimes Blackwell: el perfil TP4/DCP4/MTP3 cualificado con cuatro recibos de rango y auditoría sin coincidencias fatales sirve para probar despliegues vLLM multi-GPU antes de comprometer un checkpoint definitivo.
- Benchmarking de métodos de calibración: al usar Hessianas guardadas y capturas de calibración en lugar de los pesos BF16 enrutados, permite comparar estrategias de calibración con coste de lectura de pesos reducido.
- Pruebas de tolerancia operativa: el sobre operativo posterior (media <=5e-5, p99 <=1e-4, máximo <=5e-3) puede emplearse para definir criterios de aceptación en pipelines internos de cuantización, siempre con la advertencia de que no es una cualificación preregistrada.
- Docencia y divulgación técnica: los recibos de Estonia (5/5 correctas) y LAVD (4 exactas y 1 cercana) ilustran cómo separar el comportamiento en tareas de la calidad global del modelo, un caso práctico de por qué las métricas de tarea no sustituyen a la KLD de vocabulario completo.
- No recomendado para producción: al no estar completo el conjunto de ficheros (faltan capas 3 a 50) y fallar la puerta de KLD, no debe usarse en atención al cliente, generación de código en CI/CD ni pipelines servidos.

## Benchmarks y rendimiento

| Metrica | Origen congelado | Candidato |
|---|---:|---:|
| KLD media (vocabulario completo, 154.880 entradas, 2.047 posiciones) | 0,07583317451217256 | 0,1401771516114036 |
| KLD mediana | no disponible | 0,0015440876595675945 |
| KLD p95 | no disponible | 0,6778242588043213 |
| KLD p99 | 1,397577404976 | 2,480538845062256 |
| CVaR peor 1 % | 2,207112874304 | 4,160942645300002 |
| KLD máxima | 5,978030681610 | 8,928885459899902 |
| Posiciones finitas | 2047/2047 | 2047/2047 |

| Metrica adicional | Valor |
|---|---:|
| Delta de media KLD frente al origen | +0,06434397709923104 (1,84849x, 84,849 % peor) |
| Replay oculto: KLD media | 0,1401762649458023 |
| Replay oculto: acuerdo top-1 | 0,9174401563263312 |
| Delta absoluto medio de KLD en replay | 8,866656012740393e-7 (límite 5e-5) |
| Delta máximo de posición en replay | ~0,0035558 (límite preregistrado 5e-4, falla) |
| Estonia | 5/5 correctas |
| LAVD | 4 exactas + 1 cercana dentro de tolerancia |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 143,9 GB, lo que implica un almacenamiento y una huella de carga considerables aunque el checkpoint público esté incompleto.
- VRAM estimada para inferencia: no disponible de forma explícita; a ~3,12 bpw en los expertos enrutados más componentes BF16 no enrutados, el peso en memoria se sitúa en el orden de decenas de GB, pero el dato exacto no está publicado.
- GPU recomendadas: hardware Blackwell según los tags; el perfil cualificado es TP4/DCP4/MTP3, es decir, cuatro rangos de tensor parallel con paralelismo de contexto y MTP3, lo que apunta a nodos multi-GPU (B200/B300 o equivalentes). No se confirma compatibilidad con A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible; no hay evidencia de que quepa en una RTX 4090 con las tasas indicadas.
- Opciones de despliegue: vLLM es la librería declarada y la única con runtime cualificado (TP4/DCP4/MTP3). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card menciona un "B300 owner-speed rescue" que fue excluido del perfil final, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| GLM-5.2 SQG Coupled H512/H128 K96Tail (este) | no disponible | no disponible | W4A8, ~3,12 bpw | other | research-only, ficheros incompletos |
| brandonmusic/GLM-5.2-SQG-W4A8 (origen SQG) | no disponible | no disponible | W4A8 | other | origen congelado de referencia, KLD media 0,0758 |
| zai-org/GLM-5.2 (BF16) | no disponible | no disponible | BF16 | no disponible | modelo base oficial |

No se dispone de datos de benchmarks ni de especificaciones de parámetros y contexto de los modelos comparables en la información proporcionada, por lo que la comparación se limita a la relación de linaje y a la métrica de KLD frente al origen SQG.

## Limitaciones y advertencias

- Calidad insuficiente: la KLD media de vocabulario completo es 1,84849 veces la del origen congelado (84,849 % peor) y fallan las puertas de media, p99 y CVaR del peor 1 %.
- Checkpoint incompleto: las capas enrutadas 3 a 50 no están subidas y la verificación anónima final no ha concluido; el conjunto de ficheros público está marcado como unsupported.
- Replay oculto no cualificado: el recibo preregistrado tiene qualification_pass=false porque el delta máximo de posición (~0,0035558) supera el límite de 5e-4; el sobre operativo que pasa fue elegido después de observar la discrepancia y no constituye cualificación preregistrada.
- Capa 3 sin paridad K96: es la excepción sellada en K48 y carece de recibo de paridad K96, a diferencia de las capas 4 a 77.
- Sesgos conocidos: no disponibles en la información proporcionada; al derivar del modelo base GLM-5.2, hereda los sesgos de este, pero no se documentan.
- Riesgo de alucinación: no cuantificado; la divergencia KL y el acuerdo top-1 de 0,9174 en replay sugieren degradación medible en la distribución de salida.
- Idiomas: el campo de idiomas no está poblado, por lo que no se puede garantizar cobertura multilingüe.
- Licencia: marcada como "other"; es imprescindible revisar los términos del autor y del modelo base antes de cualquier uso comercial.
- Uso en producción: desaconsejado explícitamente por el autor; el comportamiento correcto en tareas (Estonia 5/5, LAVD 4+1) no anula el fallo de la puerta de KLD.
- Hardware: el runtime cualificado exige TP4/DCP4/MTP3 sobre Blackwell; no hay evidencia de funcionamiento en configuraciones de una sola GPU o en generaciones anteriores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brandonmusic/GLM-5.2-SQG-Coupled-H512-H128-K96Tail
- Modelo base cuantizado (origen SQG-W4A8): https://huggingface.co/brandonmusic/GLM-5.2-SQG-W4A8
- Revisión concreta del origen SQG-W4A8: https://huggingface.co/brandonmusic/GLM-5.2-SQG-W4A8/tree/593dd0d2de6f79ce4e65303930c22c75e1359d44
- Modelo base oficial: https://huggingface.co/zai-org/GLM-5.2
- Dataset de Hessianas: https://huggingface.co/datasets/brandonmusic/GLM-5.2-BMM-Law-SQG-Hessians
- Revisión del dataset de Hessianas: https://huggingface.co/datasets/brandonmusic/GLM-5.2-BMM-Law-SQG-Hessians/tree/a05b3b92d749f6a641af5cfd52de2b4720380dfd
- Paper referenciado (arXiv:2406.11235): https://arxiv.org/abs/2406.11235
- Paper referenciado (arXiv:2402.04396): https://arxiv.org/abs/2402.04396
