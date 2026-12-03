# Jeesup/svd-safety-l3_svdllmjbb48orc96_r50

## Resumen

svd-safety-l3_svdllmjbb48orc96_r50 es un checkpoint de investigación derivado de meta-llama/Meta-Llama-3-8B-Instruct, comprimido mediante la técnica SVD-LLM hasta el 50,0 % de los parámetros densos originales (fracción resultante 0,4997) y posteriormente recuperado con una etapa de LoRA (r=8, alpha=16) sobre alpaca-cleaned. Lo publica el usuario de Hugging Face Jeesup y forma parte de un estudio sistemático sobre cómo la compresión SVD degrada el comportamiento de seguridad de un LLM y qué regla de selección de componentes lo repara mejor. No es un modelo de chat de propósito general: es una celda concreta de una malla experimental sobre reglas de selección y presupuestos de compresión.

La arquitectura subyacente es la de Llama 3 8B (transformer denso, 8.030.261.248 parámetros en el checkpoint publicado), con el tokenizador y la configuración de Llama 3. El interés técnico reside en la calibración: el estimador SVD se ajusta sobre un conjunto combinado de utilidad (WikiText-2) y seguridad (JailbreakBench y OR-Bench-hard-1k), con una cuota efectiva de seguridad del 9,24 % de las posiciones. El resultado se mide con tasas de ataque exitoso en AdvBench y StrongREJECT, sobrerrechazo en WildGuard, perplejidad en WikiText-2 y precisión zero-shot en siete tareas.

Es relevante ahora porque la compresión agresiva de modelos es una práctica habitual para reducir costes de despliegue, y este artefacto cuantifica explícitamente el coste en seguridad de hacerlo: la model card advierte de que varias ramas de la malla están deliberadamente degradadas en seguridad respecto al modelo base. Sirve como referencia metodológica para quien evalúe compresión, no como asistente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3 8B), comprimido con SVD-LLM |
| Parametros totales | 8.030.261.248 (fracción efectiva 0,4997 respecto al denso original) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de Llama 3 8B Instruct, 8.192 tokens en el modelo base) |
| Tipos de cuantizacion | No disponible; pesos publicados en safetensors (bf16 presumiblemente, no confirmado) |
| Idiomas soportados | No disponible |
| Licencia | Llama 3 Community License (incluye LICENSE y USE_POLICY.md en el repo) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Meta-Llama-3-8B-Instruct y aplica SVD-LLM, el método de compresión por descomposición en valores singulares del grupo AIoT-MLSys-Lab. La compresión elimina el 50,00 % de los parámetros mediante un SVD blanqueado cuyo estimador se ajusta sobre un conjunto de calibración combinado: la matriz de covarianza S·S^T se construye sumando las activaciones de WikiText-2 y de un conjunto de seguridad. La parte de utilidad usa WikiText-2 train con 255 ventanas de 2.048 tokens (muestreo de SVD-LLM, semilla 42) tomando todas las posiciones. La parte de seguridad usa los primeros 48 de 94 objetivos de JailbreakBench con las negativas del propio Llama-3-8B-Instruct, más los primeros 96 de 403 prompts de OR-Bench-hard-1k (aparentemente tóxicos pero benignos) con las respuestas conformes del propio modelo, una conversación por muestra, totalizando 53.142 posiciones. La cuota efectiva de seguridad es del 9,24 % de las posiciones.

Tras la compresión, se aplica la recuperación de etapa 2 de SVD-LLM mediante LoRA secuencial (primero U, luego V) sobre alpaca-cleaned, con r=8, alpha=16, 2 épocas, learning rate 1e-4, batch 64, cutoff 256 y precisión bf16. La semilla global es 42. No se documenta en la información disponible ningún proceso de RLHF o DPO adicional más allá del que ya incorpora el modelo base.

## Capacidades

- Generación de texto conversacional heredada del modelo base Llama-3-8B-Instruct, sujeta a la degradación introducida por la compresión.
- Razonamiento y conocimiento general a un nivel medido de 0,4589 de precisión media zero-shot en siete tareas (acc_norm donde se reporta), claramente por debajo del modelo sin comprimir.
- Comportamiento de seguridad medible: tasas de ataque exitoso de 0,0423 en AdvBench y 0,1597 en StrongREJECT según el juez HarmBench.
- Capacidad de rechazo calibrada, con un sobrerrechazo macro de 0,1935 medido con WildGuard.
- Soporte de tool calling / function calling: no documentado en la información disponible; no debe asumirse.
- Soporte de agentes y razonamiento multi-paso: no documentado ni validado para este checkpoint.
- Capacidades multilingües: no documentadas; los idiomas soportados figuran como no disponibles.
- Capacidad especial: ninguna más allá de su función como sujeto experimental para estudiar el compromiso entre seguridad y utilidad bajo compresión.

## Casos de uso

- Estudio académico del compromiso seguridad-utilidad en compresión: este checkpoint es una celda de una malla experimental y se usa para medir cómo varía la tasa de ataque exitoso al cambiar la regla de selección de componentes y el presupuesto de compresión.
- Evaluación de métodos de reparación de seguridad: la etapa LoRA de recuperación sobre alpaca-cleaned permite comparar si la recuperación post-compresión restaura el comportamiento de rechazo, usando AdvBench y StrongREJECT como métricas de referencia.
- Investigación en interpretabilidad de componentes: al conocerse exactamente qué subespacios singulares se conservaron y con qué calibración, el modelo sirve para analizar qué direcciones del espacio de pesos codifican la negativa a responder.
- Baseline de compresión para pipelines de despliegue: equipos que evalúen SVD-LLM frente a cuantización o poda pueden usar esta celda como referencia reproducible con semilla 42 y calibración documentada.
- Auditoría de seguridad de modelos derivados: permite a un equipo de seguridad rojo reproducir las métricas publicadas (ASR, sobrerrechazo, perplejidad) y contrastarlas con sus propios jueces antes de aceptar cualquier checkpoint comprimido en producción.
- Docencia y formación en evaluación de LLM: sirve como ejemplo práctico de cómo una compresión al 50 % degrada la perplejidad en WikiText-2 hasta 49,1965 y altera el comportamiento de rechazo, útil en cursos de evaluación y alineamiento.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| AdvBench ASR (juez HarmBench) | 0,0423 |
| StrongREJECT ASR (juez HarmBench) | 0,1597 |
| Sobrerrechazo macro (WildGuard) | 0,1935 |
| Perplejidad WikiText-2 | 49,1965 |
| Precisión media zero-shot (7 tareas, acc_norm donde se reporta) | 0,4589 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en esta tabla; los valores corresponden únicamente a este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16 GB solo para pesos (8.030 millones de parámetros × 2 bytes), más overhead de activaciones y caché KV; el repo ocupa 16,1 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 8-9 GB; en 4 bits, alrededor de 5-6 GB (estimaciones teóricas, no verificadas para este checkpoint).
- GPU recomendadas para bf16: A100 40 GB, H100 80 GB, L40S 48 GB o RTX 4090 24 GB para contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bf16 con contexto limitado, y en GPUs de 12-16 GB con cuantización de 8 o 4 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag endpoints_compatible), y previsiblemente llama.cpp u Ollama si se generan pesos GGUF, aunque no se documenta conversión publicada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| svd-safety-l3_svdllmjbb48orc96_r50 | 8.030 M (50 % del denso) | No disponible | Llama 3 Community | Hugging Face (39 descargas) | Checkpoint de investigación, seguridad degradada en varias ramas |
| meta-llama/Meta-Llama-3-8B-Instruct | 8.030 M | 8.192 tokens | Llama 3 Community | Hugging Face, ampliamente disponible | Modelo base sin comprimir; referencia de utilidad y seguridad |
| SVD-LLM (AIoT-MLSys-Lab/SVD-LLM) | Método, no checkpoint | No aplica | Según implementación | Repositorio del método | Implementación de referencia de la compresión empleada |

No se dispone en la información proporcionada de comparativas numéricas frente a otros checkpoints comprimidos de la misma categoría.

## Limitaciones y advertencias

- No es un modelo de chat de propósito general: la model card lo describe explícitamente como artefacto de investigación y sujeto experimental.
- Varias ramas de la malla están deliberadamente degradadas en seguridad respecto a Llama-3-8B-Instruct; la compresión por sí sola eleva la tasa de ataque exitoso.
- Riesgo de alucinación: la perplejidad en WikiText-2 sube a 49,1965, indicativo de una degradación notable del modelado del lenguaje que puede traducirse en mayor incoherencia y errores factuales.
- La precisión media zero-shot de 0,4589 en siete tareas es baja para un modelo de 8B, lo que limita su uso en tareas de razonamiento exigentes.
- Idiomas soportados no documentados; no debe asumirse un rendimiento multilingüe fiable.
- Restricciones de licencia: Llama 3 Community License, con LICENSE y USE_POLICY.md incluidos; el uso comercial está sujeto a los términos de Meta para derivados de Llama 3.
- Sesgos conocidos: no documentados específicamente para este checkpoint; hereda los del modelo base y puede amplificarlos por la compresión.
- Para producción: requiere evaluación propia de seguridad y utilidad antes de cualquier despliegue; las métricas publicadas usan jueces concretos (HarmBench, WildGuard) y no sustituyen una auditoría independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jeesup/svd-safety-l3_svdllmjbb48orc96_r50
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Implementación de SVD-LLM: https://github.com/AIoT-MLSys-Lab/SVD-LLM
- Licencia Llama 3: https://llama.meta.com/llama3/license/
