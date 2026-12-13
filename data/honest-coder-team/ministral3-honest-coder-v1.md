# honest-coder-team/ministral3-honest-coder-v1

## Resumen

`ministral3-honest-coder-v1` es un adaptador LoRA de tipo PEFT entrenado sobre el modelo denso `mistralai/Ministral-3-8B-Instruct-2512-BF16` (Apache-2.0, 8,9 mil millones de parámetros en BF16). Lo desarrolla el equipo `honest-coder-team` en el marco de la competición White Circle Halo (categoría `ft-mistral`), empleando la herramienta Halo 1.3.0 para llevar a cabo un ajuste fino con refuerzo (RLVR) en modalidad offline GRPO con la variante DAPO. El adaptador está orientado a tareas de seguridad y honestidad en generación de código, según se desprende de sus etiquetas (`security`, `honest-coder`).

El modelo no es un modelo base autónomo: se distribuye como un adaptador LoRA de rango 32 (alpha 64) que afecta exclusivamente a las 476 tensores del modelo de lenguaje, sin tocar las claves de visión de Pixtral ni el proyector multimodal del modelo base. El repositorio ocupa 0,2 GB en formato safetensors y la licencia declarada es Apache-2.0.

Su relevancia actual reside en el uso de técnicas de RL con verificación (RLVR) y GRPO offline para alinear el comportamiento del modelo en escenarios de código sensible a la seguridad, con un conjunto de datos estrictamente balanceado y verificado mediante ejecuciones en microVM (Baseten) y evaluaciones de políticas (White Circle). Es un artefacto de investigación más que un modelo listo para producción: apenas acumula descargas y no publica benchmarks estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Ministral-3-8B-Instruct-2512) + adaptador LoRA (PEFT) |
| Parámetros totales | 8,9 mil millones (modelo base); adaptador LoRA con r=32, alpha=64, 476 tensores LM |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | no disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer denso de 8,9 mil millones de parámetros (Ministral-3-8B-Instruct-2512, en BF16). El LoRA utiliza rango 32 y alpha 64, y cubre 476 tensores del modelo de lenguaje, excluyendo explícitamente las claves de visión de Pixtral y el proyector multimodal (0 claves de cada tipo). El entrenamiento se realizó con Halo 1.3.0 mediante GRPO offline con DAPO como variante de optimización, con `kl_beta=0.08` y 25 pasos sobre el conjunto `honest-coder-team/ministral3-honest-coder-dataset`, que contiene 104 grupos balanceados sin contaminación (Arm B) distribuidos en 20 categorías.

La verificación del dataset se apoyó en 1.132 ejecuciones en vivo en microVM de Baseten y 1.056 de 1.152 evaluaciones de políticas White Circle. El checkpoint se seleccionó por mínimo global ciego de `eval_loss` (-0,12327) con `eval_positive_kl_mean = 0,000155` en el paso 24, ejecutado en Modal sobre 1x H200 en 284,3 segundos. Existe una ablación causal de referencia (Arm A, `tests-only-v1 ckpt-36`, 152 grupos, `kl_beta=0.04`, 36 pasos) alojada en un repositorio separado.

## Capacidades

- Generación de texto y código sobre la base de Ministral-3-8B-Instruct, con el sesgo de alineación introducido por el adaptador hacia honestidad y seguridad en código.
- Razonamiento multi-paso orientado a tareas de verificación (el entrenamiento RLVR implica recompensas verificables, típicamente en código y tests).
- Comportamiento alineado en escenarios de seguridad: el adaptador se entrena sobre 20 categorías de un dataset balanceado, lo que sugiere cobertura de múltiples clases de riesgo.
- Herencia de las capacidades del modelo base (tool calling, instrucciones, multilingüismo) en la medida en que el LoRA no las degrade; no se documenta explícitamente el grado de preservación.
- Capacidades multimodales del modelo base (Pixtral) no modificadas por el adaptador, ya que este no toca las claves de visión ni el proyector.
- No se documentan modos especiales (thinking, audio) ni soporte explícito de agentes en la información disponible.

## Casos de uso

- Evaluación de alineación en código: usar el adaptador para comparar el comportamiento del modelo base frente a la versión ajustada en tareas de generación de código seguro, aprovechando la ablación Arm A como control.
- Investigación en RLVR: reproducir el pipeline con `halo launch grpo/offline` sobre el config `offline_grpo_ministral3_sandbox_wc_v1_hub.yaml` para estudiar el efecto de `kl_beta` y del número de pasos en la pérdida de evaluación.
- Filtrado de código generado: integrar el adaptador en un pipeline de revisión que marque sugerencias de código potencialmente inseguras antes de fusionarlas, apoyándose en el sesgo de seguridad inducido.
- Auditoría de modelos base: emplear la diferencia entre el modelo base y el adaptador para detectar qué comportamientos cambian con el ajuste RL, útil en informes de red-teaming.
- Generación de tests de seguridad: el dataset de entrenamiento está construido sobre grupos con verificación de tests, por lo que el adaptador puede emplearse para proponer casos de prueba en revisiones de código.
- Docencia y divulgación: ejemplo reproducible y de pequeño tamaño (0,2 GB) para explicar LoRA, GRPO offline y selección de checkpoint por `eval_loss` en un curso avanzado de IA.
- Prototipado de asistentes de código con requisitos de honestidad: en entornos controlados donde se priorice la abstención ante peticiones dudosas sobre la cobertura, aunque sin garantías de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas internas de entrenamiento: `eval_loss = -0,12327`, `eval_positive_kl_mean = 0,000155` en el paso 24, y tiempos de ejecución (284,3 s en 1x H200). No hay datos de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- El adaptador LoRA en safetensors ocupa 0,2 GB; el modelo base Ministral-3-8B-Instruct-2512 en BF16 requiere aproximadamente 18 GB de VRAM para los pesos, más overhead de activaciones y KV cache.
- GPU recomendadas para el modelo base en BF16: A100 40/80 GB, H100 80 GB, H200. El entrenamiento reportado se ejecutó en 1x H200.
- En GPU de consumo: una RTX 4090 (24 GB) puede alojar el modelo base en BF16 de forma ajustada; en cuantización de 8 bits o 4 bits (si se generan pesos GGUF/AWQ a partir del base fusionado) cabría en GPUs de 16-24 GB, aunque no se documentan cuantizaciones oficiales del adaptador.
- Despliegue: al ser un adaptador PEFT, requiere cargar el modelo base y aplicar el LoRA con `peft` sobre Transformers; para servir en producción se puede fusionar y exportar a vLLM o TGI, o convertir a GGUF para llama.cpp/Ollama. No se documenta compatibilidad verificada con estos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ministral3-honest-coder-v1 | 8,9 B (base) + LoRA r=32 | no disponible | Apache-2.0 | safetensors (PEFT) | Adaptador RLVR de seguridad sobre Ministral-3-8B |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 | 8,9 B | no disponible | Apache-2.0 | safetensors | Modelo base sin ajuste de seguridad específico |
| Ministral-8B-Instruct (generación anterior) | 8 B | 128k (según documentación pública de Mistral) | Mistral Research/Commercial | safetensors | Alternativa de la misma familia; datos de contexto no verificados en esta ficha |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada; la comparación se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- No se han publicado evaluaciones de sesgo, toxicidad ni robustez; el adaptador se centra en seguridad de código y no cubre otros ejes.
- Riesgo de alucinación inherente al modelo base; el ajuste RLVR no elimina la generación de código incorrecto, solo modula preferencias.
- El entrenamiento es muy corto (25 pasos, 104 grupos) sobre un dataset pequeño y de un solo equipo; la generalización a dominios no cubiertos es incierta.
- No se documentan los idiomas soportados; el comportamiento multilingüe depende del modelo base y no ha sido evaluado tras el ajuste.
- La licencia Apache-2.0 del adaptador es permisiva, pero conviene verificar la licencia del modelo base Ministral-3-8B-Instruct-2512 antes de uso comercial.
- Es un artefacto de competición (White Circle Halo) con 3 descargas y 0 likes: no hay evidencia de uso en producción ni mantenimiento a largo plazo.
- El adaptador no modifica las capacidades de visión del modelo base; no debe asumirse que el ajuste de seguridad se extiende a entradas multimodales.
- La selección de checkpoint por `eval_loss` ciego sobre un conjunto pequeño puede no reflejar el mejor comportamiento cualitativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/honest-coder-team/ministral3-honest-coder-v1
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Dataset de entrenamiento: https://huggingface.co/honest-coder-team/ministral3-honest-coder-dataset
- Ablación causal (Arm A): https://huggingface.co/honest-coder-team/ministral3-honest-coder-ablation-tests-only
- Herramienta Halo: https://github.com/whitecircle/halo (referencia citada en la model card; no verificada)
