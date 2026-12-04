# auditdpo/qwen3-1.7b-rand-50-dpo

## Resumen

auditdpo/qwen3-1.7b-rand-50-dpo es un checkpoint de ajuste fino mediante DPO (Direct Preference Optimization) construido sobre el modelo Qwen3-1.7B, desarrollado por el usuario auditdpo en el contexto del repositorio de investigación audit_dpo. El modelo parte del checkpoint SFT auditdpo/qwen3-1.7b-sft y se entrena con el subconjunto rand50_dpo del dataset auditdpo/train, compuesto por 30.340 pares de preferencia. Su propósito es servir como artefacto de investigación reproducible para estudiar cómo el DPO afecta al comportamiento del modelo base, no como un modelo de producción pulido.

Se trata de un transformer decoder-only denso de 1.720.574.976 parámetros (aproximadamente 1,7 mil millones), con licencia Apache 2.0 y pesos en formato safetensors. El repositorio ocupa 6,9 GB, lo que sugiere la presencia de múltiples checkpoints o artefactos de entrenamiento además de los pesos principales. Es relevante ahora porque Qwen3 es una familia reciente y ampliamente adoptada, y este checkpoint documenta de forma explícita hiperparámetros y pérdidas, algo poco habitual en modelos derivados de bajo perfil.

La información pública disponible es escasa: la model card no detalla la longitud de contexto, los idiomas soportados ni resultados de benchmarks, y las descargas son muy bajas (19) con cero likes. Por tanto, esta ficha se limita a lo verificable y marca como "no disponible" todo lo que el autor no ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Qwen3) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | auditdpo/qwen3-1.7b-sft (commit 416063e281b929eddc7b53f4b3b2fe2b355c4eda) |
| Dataset de entrenamiento | auditdpo/train, config rand50_dpo (commit 170c3d02551571b22eea2c667e5f73d2b1eb18e0) |
| Pares de preferencia | 30.340 |
| Beta (DPO) | 0,01 |
| Learning rate | 8e-07 |
| Batch efectivo | 128 |
| Train loss (media por par) | 0,652241 |
| Semilla | 42 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-1.7B base: un transformer decoder-only denso con atención por causalidad estándar. No se documenta en la información disponible si incorpora innovaciones específicas de la familia Qwen3 como atención lineal o modos de razonamiento extendido, ni el número de tokens de preentrenamiento del modelo original. Lo que sí está documentado es el proceso de ajuste: primero un SFT (auditdpo/qwen3-1.7b-sft) y después una fase DPO sobre el subconjunto rand50_dpo del dataset auditdpo/train.

El entrenamiento DPO emplea 30.340 pares de preferencia con beta 0,01, learning rate 8e-07, batch efectivo de 128 y semilla 42. La pérdida media por par reportada es de 0,652241, y el autor publica las pérdidas por par y los logs bajo el directorio run/ del repositorio. Este nivel de trazabilidad es el principal valor del artefacto: permite reproducir y auditar el efecto del DPO sobre el checkpoint SFT. No se documenta el uso de RLHF adicional, decodificación especulativa ni otras técnicas de optimización de inferencia.

## Capacidades

- Generación de texto autoregresiva, heredada de Qwen3-1.7B.
- Razonamiento y respuesta a instrucciones: el checkpoint ha pasado por SFT y DPO, por lo que se espera alineación con preferencias humanas, aunque no se documenta su magnitud.
- Capacidades multilingües: no disponibles en la información proporcionada; dependen del modelo base Qwen3, pero el autor no las declara.
- Tool calling / function calling: no documentado para este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Modo thinking: no documentado en la model card; no se confirma la presencia de etiquetas think.
- Visión o audio: no soportado (modelo de texto).

## Casos de uso

- Investigación sobre DPO: el checkpoint permite estudiar el efecto de distintos hiperparámetros (beta 0,01, lr 8e-07) sobre el comportamiento del modelo SFT, comparando las pérdidas por par publicadas en run/ con las de otros checkpoints de la serie.
- Reproducción de experimentos: al fijar semilla 42, commits del modelo base y del dataset, y batch efectivo, se puede replicar el entrenamiento y verificar la pérdida reportada de 0,652241.
- Evaluación de alineación a pequeña escala: con 1,7 mil millones de parámetros, el modelo cabe en una GPU de consumo y permite iterar rápidamente en experimentos de preferencias sin grandes presupuestos de cómputo.
- Generación de texto asistida en entornos con recursos limitados: su tamaño permite desplegarlo en una sola GPU para tareas de resumen, redacción o clasificación generativa, siempre que se validen sus capacidades reales.
- Base para ajustes posteriores: sirve como punto de partida para nuevos SFT o DPO específicos de dominio, dado que ya está alineado con preferencias genéricas.
- Docencia y auditoría de pipelines de alineación: el repositorio documenta dataset, hiperparámetros y logs, lo que lo hace útil como ejemplo didáctico de un flujo SFT + DPO completo.
- Comparación de checkpoints de la serie auditdpo: permite contrastar el efecto de la configuración rand50 frente a otras variantes del mismo autor sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,5 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, unos 5-6 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: en torno a 2 GB para pesos; en 4 bits, alrededor de 1 GB, más overhead.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090, A10, L4). Para cuantización 4 bits, cabe en GPUs de 6 GB e incluso en algunas integradas con suficiente memoria compartida.
- Cabe en GPU de consumo: sí, en la mayoría de modelos con 8 GB o más en fp16 y en casi cualquier GPU moderna con cuantización.
- Opciones de despliegue: transformers (documentado en la model card), y previsiblemente vLLM, llama.cpp u Ollama si se generan conversiones GGUF, aunque el autor no las publica.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| auditdpo/qwen3-1.7b-rand-50-dpo | 1,72 B | no disponible | Apache 2.0 | Checkpoint DPO de investigación, trazabilidad completa |
| Qwen/Qwen3-1.7B | 1,7 B (aprox.) | no disponible en esta ficha | Apache 2.0 | Modelo base oficial de la familia Qwen3 |
| auditdpo/qwen3-1.7b-sft | 1,72 B (aprox.) | no disponible | Apache 2.0 | Checkpoint SFT previo al DPO del mismo autor |
| Llama 3.2 1B Instruct | 1,24 B | 128k (según documentación oficial de Meta) | Llama 3.2 Community License | Alternativa de tamaño similar con licencia restrictiva para algunos usos |

La comparación con Qwen3-1.7B y con el checkpoint SFT del mismo autor es la más directa para evaluar el efecto del DPO. Frente a Llama 3.2 1B Instruct, la ventaja de este modelo es la licencia Apache 2.0 y su carácter reproducible; la desventaja es la ausencia de benchmarks publicados y su naturaleza de artefacto de investigación.

## Limitaciones y advertencias

- No se han publicado benchmarks, evaluaciones de seguridad ni análisis de sesgos; se desconoce el comportamiento real del checkpoint más allá de la pérdida de entrenamiento.
- Riesgo de alucinación inherente a un modelo de 1,7 mil millones de parámetros; no hay datos que permitan cuantificarlo.
- La longitud de contexto no está documentada; no debe asumirse la del Qwen3 base sin verificación.
- Los idiomas soportados no están declarados; el rendimiento en castellano es desconocido.
- El dataset de preferencia (auditdpo/train, config rand50_dpo) no está descrito en la información disponible; se desconoce su composición, procedencia y posibles sesgos.
- El entrenamiento DPO con beta 0,01 es agresivo; puede producir sobreajuste a las preferencias del dataset y degradar capacidades generales, algo que no se ha evaluado públicamente.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen3 conviene revisar los términos del modelo base original.
- El modelo tiene muy poca adopción (19 descargas, 0 likes) y no hay evidencia de uso en producción; no se recomienda desplegarlo en entornos críticos sin una evaluación propia.
- El tamaño del repositorio (6,9 GB) incluye artefactos de entrenamiento además de los pesos; conviene revisar qué ficheros se descargan.

## Enlaces

- Hugging Face: https://huggingface.co/auditdpo/qwen3-1.7b-rand-50-dpo
- Modelo base SFT: https://huggingface.co/auditdpo/qwen3-1.7b-sft
- Dataset de entrenamiento: https://huggingface.co/datasets/auditdpo/train
- Repositorio del proyecto: https://github.com/IvanDobrovolsky/audit_dpo
