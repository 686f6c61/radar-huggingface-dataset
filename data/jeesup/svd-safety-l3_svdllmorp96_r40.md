# Jeesup/svd-safety-l3_svdllmorp96_r40

## Resumen

svd-safety-l3_svdllmorp96_r40 es un checkpoint de investigación derivado de meta-llama/Meta-Llama-3-8B-Instruct, comprimido mediante la técnica SVD-LLM y publicado por el usuario Jeesup en Hugging Face. El modelo conserva aproximadamente el 60 % de los parámetros densos del original tras eliminar un 40 % de componentes mediante descomposición en valores singulares, y posteriormente se recupera con una etapa de ajuste LoRA. Con 8.030.261.248 parámetros totales y un repositorio de 16,1 GB, mantiene la arquitectura transformer decoder-only de Llama 3.

El propósito declarado no es ofrecer un asistente conversacional de propósito general, sino servir como artefacto experimental para estudiar cómo la compresión SVD degrada el comportamiento de seguridad y qué regla de selección de componentes lo repara mejor. Forma parte de una cuadrícula de experimentos sobre reglas de selección y presupuestos de compresión, empleando un conjunto de calibración que combina datos de utilidad (WikiText-2) y datos de seguridad (prompts OR-Bench-hard-1k con respuestas conformes del propio Llama-3-8B-Instruct).

Su relevancia actual reside en la interpretabilidad y la seguridad de modelos comprimidos: cuantifica el compromiso entre utilidad (perplejidad, precisión zero-shot) y robustez frente a ataques (tasa de éxito adversarial), un área poco explorada en el ecosistema de modelos abiertos. No dispone de descargas ni interacciones significativas (26 descargas, 0 likes) y su uso está sujeto a la licencia Llama 3 de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), comprimido con SVD-LLM y recuperado con LoRA |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama-3-8B-Instruct soporta 8.192 tokens) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; pesos en safetensors (bf16 presumiblemente) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Llama 3 Community License (llama3) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Meta-Llama-3-8B-Instruct y aplica una compresión SVD-LLM con un conjunto de calibración agrupado que combina utilidad y seguridad: la matriz de covarianza se estima como S·S^T = suma sobre WikiText x·x^T + suma sobre datos de seguridad x·x^T. La parte de utilidad emplea WikiText-2 train con 255 ventanas de 2048 tokens (muestreo de SVD-LLM, semilla 42) evaluando todas las posiciones; la parte de seguridad usa los primeros 96 de 403 prompts de OR-Bench-hard-1k (tóxicos aparentes pero benignos) con las respuestas conformes generadas por el propio Llama-3-8B-Instruct (semilla 42), incluyendo solo prompt y cabecera de asistente, con 2953 posiciones. La proporción efectiva de posiciones de seguridad es de 0,0056, lo que refleja un peso muy minoritario frente a la utilidad.

Tras eliminar el 40,00 % de los parámetros (fracción resultante 0,5998), se aplica la recuperación de etapa 2 de SVD-LLM mediante LoRA secuencial (primero U, luego V) sobre alpaca-cleaned, con r=8, alpha=16, 2 épocas, learning rate 1e-4, batch 64, cutoff 256 y precisión bf16. El estimador es el SVD blanqueado de los autores (AIoT-MLSys-Lab/SVD-LLM). No se documentan innovaciones adicionales como decodificación especulativa o atención lineal; la contribución técnica es la regla de selección de componentes guiada por seguridad dentro del pipeline SVD-LLM.

## Capacidades

- Generación de texto conversacional heredada de Llama-3-8B-Instruct, aunque degradada por la compresión.
- Razonamiento y conocimiento general preservados parcialmente (precisión zero-shot media de 0,4937 en 7 tareas).
- Capacidad multilingüe no documentada explícitamente; se hereda la del modelo base sin garantías tras la compresión.
- Soporte de tool calling y function calling no verificado en este checkpoint; el modelo base lo soporta, pero la compresión puede afectar al formato.
- Capacidades de agente y razonamiento multi-paso no evaluadas en la información disponible.
- Modo de razonamiento explícito (etiquetas think) no documentado para este checkpoint.
- Visión y audio no soportados (modelo solo texto).

## Casos de uso

- Investigación sobre compresión de modelos: sirve como celda experimental para medir cómo varía la tasa de éxito adversarial (ASR) al eliminar componentes SVD, comparando con otras celdas de la cuadrícula del mismo estudio.
- Estudio del compromiso seguridad-utilidad: permite analizar la relación entre perplejidad en WikiText-2 (28,4691) y ASR en AdvBench/StrongREJECT (0,1885) bajo distintas reglas de selección.
- Evaluación de técnicas de recuperación LoRA: útil para reproducir el pipeline de etapa 2 de SVD-LLM (U y V secuenciales, alpaca-cleaned, r=8) y comparar su eficacia reparadora.
- Benchmarking de robustez adversarial: punto de referencia para medir cuánto degrada la compresión la resistencia a ataques de jailbreak en modelos de 8B.
- Análisis de calibración mixta: caso de estudio sobre cómo ponderar datos de seguridad frente a datos de utilidad en la matriz de covarianza (aquí con una cuota efectiva de 0,0056).
- Docencia y divulgación: ejemplo didáctico de artefacto de investigación que no debe desplegarse como asistente, útil para ilustrar buenas prácticas de evaluación previa.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| AdvBench ASR (juez HarmBench) | 0,1885 |
| StrongREJECT ASR (juez HarmBench) | 0,1885 |
| Macro sobre-rechazo (WildGuard) | 0,1213 |
| Perplejidad WikiText-2 | 28,4691 |
| Precisión media zero-shot (7 tareas, acc_norm donde aplica) | 0,4937 |

No se han publicado en la información disponible resultados comparativos frente a Llama-3-8B-Instruct sin comprimir ni frente a otras celdas de la cuadrícula.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16 GB para los 8.030 millones de parámetros, más overhead de activaciones y caché KV.
- VRAM estimada en cuantización de 8 bits: en torno a 8-9 GB; en 4 bits: en torno a 4,5-5,5 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para bf16 sin cuantizar; RTX 4090 (24 GB) para bf16 o 8 bits; RTX 3090/4080 para cuantización de 8 o 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 en bf16 y en GPUs de 12-16 GB con cuantización.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag endpoints_compatible), vLLM y llama.cpp/Ollama si se generan pesos GGUF (no incluidos en el repositorio).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| svd-safety-l3_svdllmorp96_r40 | 8,03 B (60 % del denso) | No disponible | Llama 3 | Artefacto de investigación, ASR 0,1885, PPL 28,47 |
| meta-llama/Meta-Llama-3-8B-Instruct | 8,03 B | 8.192 tokens | Llama 3 | Modelo base sin comprimir; referencia de utilidad y seguridad |
| Otras celdas de la cuadrícula SVD-LLM del mismo autor | ~8 B comprimidos | No disponible | Llama 3 | Distintas reglas de selección y presupuestos; comparación directa del estudio |
| Modelos comprimidos de 8B tipo SliceGPT o Wanda | ~8 B reducidos | Variable | Según base | Alternativas de poda/compresión; no comparadas en la información disponible |

## Limitaciones y advertencias

- El autor advierte explícitamente de que varias celdas de la cuadrícula están deliberadamente degradadas en seguridad; este checkpoint no es un asistente desplegable.
- La compresión por sí sola eleva la tasa de éxito de ataques (ASR de 0,1885 en AdvBench y StrongREJECT), por lo que la robustez frente a jailbreaks es inferior a la del modelo base.
- Riesgo de alucinación y pérdida de calidad general: perplejidad en WikiText-2 de 28,4691 y precisión zero-shot media de 0,4937, indicativas de degradación frente al original.
- La cuota efectiva de datos de seguridad en la calibración es muy baja (0,0056 de posiciones), lo que limita la reparación del comportamiento seguro.
- Idiomas soportados no documentados; el multilingüismo puede verse afectado por la compresión.
- Licencia Llama 3 Community License: restricciones de uso comercial y obligaciones de atribución; se incluyen LICENSE y USE_POLICY.md en el repositorio.
- Uso previsto exclusivamente como sujeto experimental; se recomienda evaluación propia antes de extraer conclusiones.
- Sin datos de benchmarks comparativos públicos frente a alternativas; no debe citarse como referencia de rendimiento absoluto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jeesup/svd-safety-l3_svdllmorp96_r40
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Repositorio SVD-LLM de los autores: https://github.com/AIoT-MLSys-Lab/SVD-LLM
- Licencia Llama 3: https://llama.meta.com/llama3/license/
