# GY2233/nextt-arena-canon-depth-lab

## Resumen

NextTransformer arena v1: Canon depth mixing research es un checkpoint de investigación publicado por el usuario GY2233 dentro del proyecto NextTransformer. Se trata de una entrada de "arena" (evaluación competitiva interna del proyecto) generada de forma automatizada por un agente denominado gpt-6-astra mediante NextT-Gym, sin intervención humana, y seleccionada sobre el split de desarrollo. El modelo explora una variante arquitectónica concreta: un tronco AttnRes-Canon con Full AttnRes sobre 23 grupos de profundidad y capas Canon de 4 taps (A–D), más una compuerta sigmoidea por cabeza sobre cada salida de atención.

El interés del checkpoint es fundamentalmente metodológico: documenta de forma exhaustiva un experimento controlado (49.152B tokens de entrada de ClimbMix, contexto de 2.048 tokens, 46.875 actualizaciones de 1.048.576 tokens, semilla 42) con logs, auditorías y pruebas de coste preregistradas. No es un modelo pensado para uso en producción ni para despliegue conversacional, sino un artefacto de investigación reproducible.

Con 1.357.578.504 parámetros y un coste de 4,697832 GFLOPs por token de entrada (+0,544% respecto al ancla SSSL), el modelo se sitúa en la escala de ~1,3B parámetros con contexto corto. Su relevancia actual reside en la trazabilidad del experimento y en la publicación de pesos, logs y manifiestos verificables por SHA-256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NextTransformer con tronco AttnRes-Canon (Full AttnRes sobre 23 grupos de profundidad, capas Canon de 4 taps A–D, compuerta sigmoidea por cabeza en cada salida de atención) |
| Parametros totales | 1.357.578.504 |
| Parametros activos | no disponible (no se describe como MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model.pt`, checkpoint serializado con estado del entrenador) |

## Arquitectura y entrenamiento

El modelo emplea un tronco denominado AttnRes-Canon: Full AttnRes distribuido sobre 23 grupos de profundidad, combinado con capas Canon de 4 taps (etiquetadas A–D) que actúan como mezcla de profundidad. Sobre cada salida de atención se aplica una compuerta sigmoidea por cabeza calculada a partir de la entrada de la capa. Las capas Canon están implementadas como convoluciones depthwise en PyTorch eager, sin kernels fusionados, lo que condiciona el rendimiento en inferencia.

El entrenamiento siguió el protocolo de referencia sin modificaciones: 49.152B tokens de entrada del dataset ClimbMix (karpathy/climbmix-400b-shuffle), 46.875 actualizaciones de 1.048.576 tokens cada una y semilla 42. El coste computacional declarado es de 4,697832 GFLOPs por token de entrada, un +0,544% respecto al ancla SSSL. No se documentan fases de RLHF, DPO ni ajuste por instrucciones; el objetivo de entrenamiento es de modelado de lenguaje sobre el corpus, evaluado mediante BPB y CORE-22. El candidato se seleccionó sobre el split de desarrollo tras 128 actualizaciones, sin usar el shard de validación ni CORE para la selección.

## Capacidades

- Modelado de lenguaje autoregresivo sobre secuencias de hasta 2.048 tokens.
- Predicción de siguiente token con métricas de calidad medidas en BPB (bits por byte) sobre los splits de entrenamiento y validación.
- Evaluación en la suite CORE-22 (puntuación de arena ×100), orientada a medir capacidades de modelado base.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe específica ni cobertura de idiomas.
- No se documenta modo de razonamiento explícito, visión, audio ni otras modalidades.
- No se documenta ajuste por instrucciones ni formato de chat.

## Casos de uso

- Reproducción de experimentos de mezcla de profundidad: el checkpoint permite cargar los pesos con el código de NextTransformer y comparar el comportamiento del tronco AttnRes-Canon frente al ancla SSSL, verificando la diferencia de coste declarada del +0,544% en GFLOPs por token.
- Investigación sobre compuertas de atención: la compuerta sigmoidea por cabeza ofrece un objeto de estudio concreto para analizar cómo modula la contribución de cada cabeza, con logs de entrenamiento completos para correlacionar dinámicas internas y métricas de validación.
- Auditoría de reproducibilidad: los ficheros `complete.json`, `logs/metrics.jsonl` y los manifiestos con SHA-256 permiten verificar la integridad del checkpoint y reconstruir la curva de entrenamiento evento a evento, útil en trabajos de trazabilidad de experimentos.
- Estudio de selección de candidatos en "arena": el registro de selección sobre el split de desarrollo tras 128 actualizaciones sirve como caso práctico para analizar sesgos de selección y protocolos de evaluación competitiva entre variantes arquitectónicas.
- Docencia y formación en arquitecturas transformer modificadas: al ser un modelo de ~1,3B parámetros con contexto corto y licencia MIT, puede ejecutarse en entornos académicos para ilustrar variantes de residuales de atención y mezcla de profundidad sobre código abierto.
- Línea base para comparativas de eficiencia: su coste por token y su BPB final (0,657993 en validación independiente) permiten usarlo como referencia cuantitativa al evaluar nuevas variantes del mismo proyecto con presupuesto de cómputo comparable.

## Benchmarks y rendimiento

| Metrica (actualizacion 46.875) | Valor |
|---|---:|
| CORE-22 ×100 (puntuacion de arena; no usada para seleccion; recorte izquierdo de 2.048 tokens) | 35,9184 |
| BPB de validacion periodica | 0,660721 |
| BPB de validacion final independiente | 0,657993 |
| BPB de entrenamiento final independiente | 0,660080 |
| Parametros | 1.357.578.504 |
| Computo de entrenamiento | 4,697832 GFLOPs por token de entrada (+0,544% respecto al ancla SSSL) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 1.357.578.504 parámetros, en fp32 los pesos ocupan aproximadamente 5,4 GB; en fp16/bf16, unos 2,7 GB; en int8, unos 1,4 GB. Estas cifras son estimaciones por tamaño de parámetros, no datos publicados.
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs de consumo con al menos 8 GB de VRAM en precisión reducida, pero no hay validación publicada.
- Cabe en GPU de consumo: probablemente sí en modelos con 8 GB o más en fp16, aunque no está verificado ni documentado.
- Opciones de despliegue: únicamente la carga mediante el código de NextTransformer (`nexttransformer.models.load_model`) con el commit fork `0035b59`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Las capas Canon son convoluciones depthwise en PyTorch eager sin kernels fusionados, lo que previsiblemente penaliza el rendimiento en inferencia, aunque no se aportan medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NextTransformer arena v1: Canon depth mixing research | 1.357.578.504 | 2.048 | MIT | Pesos en Hugging Face, carga con código propio | Checkpoint de investigación con logs y auditoría |
| Ancla SSSL del mismo proyecto | no disponible | no disponible | no disponible | no disponible | Referencia de coste (+0,544% GFLOPs/token del modelo evaluado) |
| Alternativas externas de ~1,3B | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos comparativos en la informacion disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables externos en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados provienen de una única semilla (semilla 42); no hay evidencia de robustez entre semillas.
- El candidato se seleccionó sobre el split de desarrollo tras 128 actualizaciones y nunca se eligió con el shard de validación ni con CORE, lo que introduce un posible sesgo de selección.
- Las capas Canon son convoluciones depthwise en PyTorch eager sin kernels fusionados, con la penalización de rendimiento que ello implica en producción.
- Contexto limitado a 2.048 tokens, insuficiente para conversaciones largas, documentos extensos o tareas de agente con memoria amplia.
- No se documentan idiomas soportados, ajuste por instrucciones ni formato de chat; el modelo es un modelo base de investigación.
- Riesgo de alucinación inherente a un modelo de lenguaje base sin alineamiento documentado (no se reportan RLHF ni DPO).
- No se documentan sesgos conocidos, pero tampoco evaluaciones de sesgo.
- Licencia MIT: permite uso comercial y modificación, pero el modelo se publica como artefacto de investigación sin garantías de idoneidad para producción.
- Los ficheros de procedencia se publicaron con redacciones (nombre de host y rutas locales sustituidos por `<redacted>`); el resto de campos y hashes se mantiene.
- Los 32 shards de optimizador y flujo de datos no están publicados, por lo que no es posible reanudar el entrenamiento desde el checkpoint tal cual.
- La carga requiere código específico del proyecto (commit fork `0035b59`) y comprobación estricta de tamaño y SHA-256 contra `complete.json`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GY2233/nextt-arena-canon-depth-lab
- Repositorio NextTransformer: https://github.com/Interactive-Active-AI/NextTransformer
- Código del método: https://github.com/Interactive-Active-AI/NextTransformer/tree/main/nexttransformer/methods/canon_depth_lab
- Registro de la ejecución: https://github.com/Interactive-Active-AI/NextTransformer/blob/main/results/runs/canon_depth_lab.json
- Auditoría acumulativa: https://github.com/Interactive-Active-AI/NextTransformer/blob/main/evidence/audits/canon_depth_lab.json
- Tarjeta de divulgación de arena: https://github.com/Interactive-Active-AI/NextTransformer/blob/main/results/arena/canon-depth-lab.json
- Propuesta preregistrada (issue #72): https://github.com/Interactive-Active-AI/NextTransformer/issues/72
- Fork con el plugin de carga: https://github.com/ggeeyyi/NextTransformer (rama `gy/arena-canon-depth-lab`, commit `0035b59`)
- Dataset ClimbMix: https://huggingface.co/datasets/karpathy/climbmix-400b-shuffle
