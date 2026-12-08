# angronain/cvescore-deberta

## Resumen

CVEscore es un modelo de clasificación de texto derivado de `microsoft/deberta-v3-base` mediante ajuste fino, desarrollado por el usuario angronain. Su tarea es predecir el vector CVSS v3.1 (métricas AV, AC, PR, UI, S, C, I y A) directamente a partir de la descripción textual de una vulnerabilidad CVE. A partir del vector predicho, la puntuación base y la severidad se calculan con la fórmula oficial de CVSS v3.1, de modo que el modelo no aprende la puntuación de forma directa sino los componentes que la determinan.

El modelo resuelve un problema concreto del ciclo de vida de la gestión de vulnerabilidades: la ventana temporal entre la publicación de un CVE y su puntuación oficial por parte de NVD o del CNA correspondiente. En esa ventana, los equipos de seguridad necesitan una estimación provisional para priorizar el triaje. CVEscore ofrece esa estimación en aproximadamente 1 ms por CVE en una RTX 5080 con procesamiento por lotes.

Técnicamente es un transformer encoder DeBERTa-v3-base (arquitectura con atención desacoplada y embeddings de posición relativos) con ocho cabezas de clasificación superpuestas. El contexto efectivo es el de DeBERTa-v3-base (512 tokens), suficiente para descripciones CVE típicas. El modelo se distribuye con licencia MIT y pesos en safetensors, con un tamaño de repositorio de 1,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-base) con 8 cabezas de clasificación |
| Parametros totales | no disponible (el modelo base DeBERTa-v3-base ronda los 184 M, dato no confirmado en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible de forma explícita (heredada de DeBERTa-v3-base, 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | microsoft/deberta-v3-base |
| Pipeline | text-classification |
| Dataset de entrenamiento | nvd (NVD CVE JSON 2.0) |
| Tamaño del repositorio | 1,5 GB |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/deberta-v3-base`, un encoder transformer con atención desacoplada (disentangled attention) y embeddings de posición relativos, y le superpone ocho cabezas de clasificación independientes, una por cada métrica base del vector CVSS v3.1: vector de ataque (AV), complejidad de ataque (AC), privilegios requeridos (PR), interacción de usuario (UI), alcance (S), confidencialidad (C), integridad (I) y disponibilidad (A). Cada cabeza produce una distribución de probabilidad sobre los valores posibles de su métrica, y la puntuación base se deriva aplicando la fórmula oficial de CVSS v3.1 al vector resultante.

El entrenamiento emplea los feeds JSON 2.0 de NVD, seleccionando CVEs que dispongan de vector CVSS v3.1 (se prefiere la puntuación de NVD y, en su defecto, la del CNA). La partición es temporal, no aleatoria: entrenamiento con CVEs publicados antes del 1 de octubre de 2024, validación hasta finales de 2024 y test con CVEs publicados a partir de 2025, lo que evita fuga de información del futuro. El formato de entrada incorpora un prefijo que indica quién puntúa el CVE (`[NVD]` o `[CNA: <org>]`), y se eliminan previamente los vectores y puntuaciones CVSS citados en la descripción mediante la función `strip_cvss` del repositorio.

## Capacidades

- Predicción del vector CVSS v3.1 completo (8 métricas) a partir de la descripción textual de un CVE en inglés.
- Cálculo de la puntuación base y de la severidad mediante la fórmula oficial de CVSS v3.1 a partir del vector predicho.
- Condicionamiento por puntuador: el prefijo `[NVD]` predice el vector que asignaría NVD; `[CNA: <org>]` predice el del CNA indicado (por ejemplo, `wordfence` o `cisa-adp`).
- Salida de probabilidades por cabeza, lo que permite calcular una confianza agregada (producto de las probabilidades top de las 8 cabezas) para el enrutado a revisión humana.
- Procesamiento por lotes con latencia de aproximadamente 1,01 ms/CVE en una RTX 5080.
- Capacidad de clasificación de texto multietiqueta estructurada; no genera texto libre ni soporta tool calling, agentes ni razonamiento multi-paso.
- Sin capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Triaje de vulnerabilidades recién publicadas: pre-puntuar automáticamente cada CVE entrante antes de que NVD o el CNA publiquen su score oficial, permitiendo priorizar parches y mitigaciones en las primeras horas.
- Enrutado a analistas humanos: usando el producto de las probabilidades top de las 8 cabezas como medida de confianza, derivar a revisión manual las predicciones de baja confianza y automatizar solo las de alta confianza.
- Enriquecimiento de bases de datos de vulnerabilidades: poblar campos de severidad y vector CVSS en inventarios internos o SIEM cuando el dato oficial aún no está disponible.
- Alertas de seguridad automatizadas: generar notificaciones con severidad estimada para equipos de operaciones, reduciendo el ruido de CVEs sin score durante la ventana de publicación.
- Análisis de discrepancias NVD-CNA: al poder condicionar la predicción por puntuador, comparar el vector esperado por NVD frente al del CNA y detectar divergencias sistemáticas en proveedores concretos.
- Investigación en seguridad y métricas: estudiar la relación entre el texto de las descripciones y las métricas CVSS, o evaluar la calidad de las descripciones de CVE como señal predictiva.
- Priorización en pipelines de gestión de parches: integrar el modelo como paso previo a la cola de remediación para ordenar por severidad estimada cuando el volumen de CVEs supera la capacidad de análisis manual.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test de 123.459 CVEs publicados a partir de 2025, cada uno etiquetado con su puntuador real:

| Metrica | Valor |
|---|---|
| Coincidencia exacta del vector | 0,467 |
| Precisión de severidad | 0,691 |
| MAE de la puntuación base | 0,860 |
| Velocidad de inferencia | 1,01 ms/CVE (RTX 5080, por lotes) |

F1 macro por métrica: AV 0,782; AC 0,707; PR 0,746; UI 0,903; S 0,851; C 0,819; I 0,819; A 0,796.

Ablación adicional reportada por el autor: con todos los CVEs promptados como `[NVD]`, la coincidencia exacta global es 0,393 (0,552 sobre CVEs puntuados por NVD). Etiquetar cada CVE con su puntuador real eleva la coincidencia exacta en CVEs puntuados por CNA de 0,339 a 0,438.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 1,5 GB en safetensors, por lo que la inferencia en fp16 requiere del orden de 1-2 GB de VRAM, más el overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; el autor reporta mediciones en RTX 5080. Para lotes grandes, A100 o H100 no aportan ventaja significativa dado el tamaño del modelo.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y similares. También es viable en CPU para volúmenes moderados.
- Opciones de despliegue: el autor proporciona la clase `CVSSModel` en el repositorio de GitHub; al ser un modelo de clasificación estándar de Hugging Face, es compatible con `transformers`, y potencialmente con `vLLM` o `TGI` para clasificación, aunque no se documenta explícitamente. `llama.cpp` y `Ollama` no aplican al no ser un modelo generativo.
- Latencia y throughput: 1,01 ms/CVE en RTX 5080 con procesamiento por lotes, lo que equivale a unos 990 CVEs por segundo en esa configuración.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CVEscore (este) | no disponible (base ~184 M) | 512 tokens (heredado) | Predicción de vector CVSS v3.1 | MIT | Hugging Face + GitHub |
| DeBERTa-v3-base (base) | ~184 M | 512 tokens | Clasificación genérica | MIT | Hugging Face |
| Modelos LLM generativos (p. ej. Llama, Mistral) promptados para CVSS | miles de millones | 8k-128k | Predicción de CVSS vía prompting | variables | Hugging Face |

No se dispone en la información proporcionada de otros modelos especializados en predicción de CVSS con los que comparar directamente métricas de rendimiento. La comparación con LLM generativos es cualitativa: CVEscore ofrece latencia de milisegundos y salida estructurada determinista, mientras que un LLM requeriría prompts más largos, mayor VRAM y produciría salidas menos consistentes para esta tarea acotada.

## Limitaciones y advertencias

- Solo procesa descripciones en inglés; las descripciones en otros idiomas no están soportadas.
- Las descripciones vagas o genéricas (por ejemplo, "unspecified vulnerability") se puntúan mal, ya que el modelo depende de la señal textual de la descripción.
- NVD y los CNA discrepan en la mayoría de CVEs puntuados por ambos (solo un 18% de coincidencia exacta en CVEs de 2025 en adelante), lo que impone un techo estructural a la precisión alcanzable.
- Solo cubre CVSS v3.1; no predice CVSS v4.0.
- No es un sustituto de la puntuación por analistas: el autor lo describe explícitamente como ayuda al triaje.
- La coincidencia exacta del vector es del 46,7% en el conjunto de test, por lo que un porcentaje relevante de predicciones diferirá del vector oficial; conviene usar la confianza agregada para filtrar.
- Es necesario eliminar previamente los vectores y puntuaciones CVSS citados en la descripción (función `strip_cvss`), ya que el modelo se entrenó sin ellos y su presencia puede sesgar la predicción.
- El rendimiento depende de usar el prefijo de puntuador correcto; promptar todo como `[NVD]` degrada la precisión en CVEs puntuados por CNA.
- Licencia MIT: permite uso comercial y modificación, pero se recomienda conservar el aviso de copyright.
- Modelo con muy baja adopción (16 descargas, 1 like en el momento de la consulta), lo que implica poca validación externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/angronain/cvescore-deberta
- Repositorio GitHub (código, pipeline de entrenamiento y clase `CVSSModel`): https://github.com/atomic-crafter/CVEscore
- Resultados de ablación: https://github.com/atomic-crafter/CVEscore/blob/master/results/ablation.md
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Dataset NVD: https://nvd.nist.gov/
