# MubitLabs/Mubit-Qwen3-Coder-Next-WeightEditor-REAP-50pct

## Resumen

Mubit-Qwen3-Coder-Next-WeightEditor-REAP-50pct es un checkpoint derivado de Qwen/Qwen3-Coder-Next desarrollado por MubitLabs mediante edición de pesos sin entrenamiento por gradiente. El modelo elimina físicamente la mitad de los expertos enrutados en las 48 capas MoE del modelo base (de 512 a 256 expertos por capa), aplicando una selección multi-dominio con la técnica REAP sobre el conjunto OpenMOSE, y compensa la pérdida con un ajuste foldado de SARATHI directamente en los tensores de `shared_expert.down_proj.weight`. El resultado es un checkpoint de 41.000 millones de parámetros que conserva la arquitectura Qwen3-Next y la licencia Apache 2.0.

La propuesta central es reducir el coste de despliegue sin reentrenamiento: pasa de 159,35 GB en BF16 a 81,99 GB, y a 41,0 GB en FP8, lo que permite servirlo en una única GPU L40S de 48 GB. Según las mediciones del autor, mantiene o mejora el rendimiento en tareas de edición de pesos y generación de código respecto al modelo base, con un throughput en decodificación eager un 8,3% superior, a costa de una pérdida notable en recuperación STEM general.

Es relevante para equipos que necesitan un modelo de código de gran tamaño con ventana de contexto amplia y quieren evitar infraestructura de 141 GB o más, asumiendo una degradación controlada en conocimiento general y un aumento de la divergencia KL en texto fuera de dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3-Next), 48 capas MoE con expertos enrutados y experto compartido |
| Parametros totales | 40.994.519.808 (41,0 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (82,0 GB), FP8 (41,0 GB), W4A16 (22,6 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (37.527 tensores en 40 shards) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-Coder-Next, un transformer con mezcla de expertos (MoE) en el que cada una de las 48 capas MoE contiene 512 expertos enrutados más un experto compartido. MubitLabs aplica REAP (expert pruning) con selección multi-dominio sobre OpenMOSE para reducir a 256 expertos por capa, eliminando físicamente los pesos de los expertos descartados. Sobre ese checkpoint podado se aplica una compensación SARATHI sin hooks de ejecución, foldada en los tensores BF16 de `shared_expert.down_proj.weight`, de modo que la inferencia usa exclusivamente operaciones estándar de transformers.

No hay entrenamiento por gradiente en ninguna fase: todo el proceso es edición de pesos (weight editing) y poda estructural. El autor reporta paridad de recarga con diferencia absoluta máxima de logits de 0,00e+00, y compatibilidad con `trust_remote_code=False` y `use_kernels=False`. La evaluación se realizó en BF16 sobre una NVIDIA B300 SXM6 AC. No se detallan el número de tokens de entrenamiento del modelo base, la composición del dataset original ni si hubo RLHF o DPO en Qwen3-Coder-Next.

## Capacidades

- Generación de texto y código con soporte conversacional multi-turno.
- Emisión de planes de edición en JSON estricto (Track 1: 60,0% exacto, 100% de validez de esquema).
- Síntesis de auditores adversariales con umbrales y look-alikes (Track 2: 70,0% exacto, 100% de validez de esquema).
- Cirugía de pesos ejecutable en PyTorch y diagnóstico de bugs (Track 3: 60,0% de precisión en tests unitarios ejecutables, 87,5% en diagnóstico de bugs).
- Razonamiento STEM y resolución de problemas tipo HumanEval (Track 4: 55,0% combinado).
- Compatibilidad con el ecosistema transformers y despliegue en vLLM con cuantización FP8.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, function calling y agentes multi-paso: no documentado explícitamente en la model card, aunque hereda las del modelo base.

## Casos de uso

- Edición automatizada de pesos de modelos: el modelo puede generar planes de edición JSON válidos y ejecutar cirugía de pesos en PyTorch, lo que lo hace adecuado como componente de pipelines de poda y compensación de checkpoints.
- Auditoría de modelos y detección de umbrales: su rendimiento en Track 2 (70,0% exacto) permite usarlo para sintetizar auditores adversariales y detectar comportamientos límite en modelos desplegados.
- Diagnóstico de bugs en código de producción: con 87,5% de acierto en diagnóstico y 60,0% en tests unitarios ejecutables, encaja en flujos de revisión automática de parches.
- Asistente de código en IDE con contexto largo: al heredar la ventana de contexto de Qwen3-Coder-Next y caber en una L40S en FP8, permite autocompletado y refactorización en entornos con presupuesto de GPU limitado.
- Servicio de generación de código a escala: con un coste proyectado de 0,3624 USD por millón de tokens de salida en vLLM sobre L40S, es viable para APIs internas de generación de código con batching continuo.
- Prototipado e investigación en poda de MoE: sirve como referencia reproducible de REAP multi-dominio con compensación SARATHI, útil para estudiar el equilibrio entre tamaño, latencia y calidad.
- Despliegue en estaciones de trabajo con GPU de 48 GB: al caber en FP8 o W4A16 (22,6 GB), permite ejecutar un modelo de 41 B en hardware de gama profesional sin clúster.

## Benchmarks y rendimiento

Evaluación en BF16 sobre 1x NVIDIA B300 SXM6 AC, con `trust_remote_code=False` y `use_kernels=False`. T1: JSON estricto (n=20); T2: auditores adversariales (n=20); T3: cirugía de pesos y diagnóstico (n=20); T4: 10 preguntas MMLU-STEM y 10 problemas HumanEval.

| Modelo | Expertos/capa | BF16 / FP8 (GB) | T1 JSON | T2 Auditor | T3 Code | T4 STEM+HE | Macro-4 | C4 KL (media / mediana) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3-Coder-Next (base) | 512 | 159,3 / 79,7 | 60,0% | 55,0% | 65,0% | 80,0% | 65,0% | 0,0000 / 0,0000 |
| REAP genérico C4 (50%) | 256 | 82,0 / 41,0 | 0,0% | 5,0% | 0,0% | 25,0% | 7,5% | 0,4477 / 0,1459 |
| REAP código unidominio (50%) | 256 | 82,0 / 41,0 | 60,0% | 70,0% | 60,0% | 70,0% | 65,0% | 1,5050 / 0,9709 |
| OpenMOSE REAP puro (50%, sin fold) | 256 | 82,0 / 41,0 | 60,0% | 65,0% | 55,0% | 50,0% | 57,5% | 1,0568 / 0,5584 |
| Mubit-...-REAP-50pct | 256 | 82,0 / 41,0 | 60,0% | 70,0% | 60,0% | 55,0% | 61,2% | 1,0658 / 0,5707 |

Datos adicionales reportados por el autor:

| Metrica | Valor |
|---|---|
| Media Tracks 1-3 | 63,3% (+3,3 pp sobre el base) |
| Reduccion de tamano BF16 | 77,4 GB (159,35 a 81,99 GB) |
| Throughput eager (batch=8) | 99,5 tok/s vs 91,9 tok/s del base (+8,3%) |
| Coste proyectado vLLM FP8 en L40S | 0,3624 USD/M tokens (69x mas barato que APIs de 25 USD/M) |
| Coste medido en eager | 3,044 USD/M tokens |
| Diferencia maxima de logits en recarga | 0,00e+00 |
| MMLU-STEM (n=10) | 50,0% (base: 90,0%) |
| HumanEval (n=10) | 60,0% (base: 70,0%) |

## Requisitos de hardware

- VRAM estimada: 82,0 GB en BF16, 41,0 GB en FP8, 22,6 GB en W4A16.
- GPU recomendadas: 1x L40S de 48 GB para FP8; 1x H200 de 141 GB para BF16 con holgura; el modelo base requiere al menos 159,3 GB en BF16.
- Cabe en GPU de consumo: W4A16 (22,6 GB) puede caber en RTX 4090 de 24 GB; FP8 no cabe en GPUs de 24 GB.
- Opciones de despliegue: transformers (`trust_remote_code=False`), vLLM con `--quantization fp8`, llama.cpp y Ollama no documentados en la model card.
- Latencia y throughput: 99,5 tok/s en decodificación eager con batch_size=8 y `use_kernels=False`; el coste proyectado en vLLM FP8 asume un multiplicador de batching continuo de 12x y un ciclo de trabajo del 70%.

## Comparativa con modelos similares

| Modelo | Parametros | Expertos/capa | Contexto | Macro-4 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Mubit-...-REAP-50pct | 41,0 B | 256 | no disponible | 61,2% | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-Coder-Next (base) | 79,7 B (BF16 FP8) | 512 | no disponible | 65,0% | Apache 2.0 | Hugging Face |
| Mubit-...-REAP-25pct | 384 expertos/capa, 120,7 GB BF16 | 384 | no disponible | 66,2% | Apache 2.0 | Hugging Face |

El modelo base conserva mejor MMLU-STEM (90,0% frente a 50,0%) y Macro-4 (65,0% frente a 61,2%), pero requiere 159,3 GB en BF16. La variante REAP-25pct mantiene 384 expertos por capa y ofrece mayor retención STEM (66,2% Macro-4) a cambio de 120,7 GB en BF16 o 60,3 GB en FP8, sin caber en una L40S de 48 GB en FP8.

## Limitaciones y advertencias

- Caída acusada en conocimiento STEM general: MMLU-STEM pasa de 90,0% a 50,0% en la división de n=10, por lo que no es adecuado para tareas que dependan de recall científico amplio.
- HumanEval baja de 70,0% a 60,0% respecto al base; la poda no es neutra en generación de código general.
- Divergencia KL en prosa fuera de dominio de 1,0658 de media y 0,5707 de mediana en C4, muy superior al base (0,0000), lo que indica degradación en texto generalista.
- El podado genérico con C4 colapsa el rendimiento (7,5% Macro-4), lo que evidencia que la elección del corpus de calibración es crítica; no se garantiza robustez fuera del dominio OpenMOSE.
- Los benchmarks tienen tamaños de muestra pequeños (n=20 por track, n=10 en MMLU-STEM y HumanEval), por lo que la varianza estadística es alta y los resultados deben interpretarse con cautela.
- El coste proyectado de 0,3624 USD/M tokens depende de supuestos de batching (12x) y ciclo de trabajo (70%); el coste medido en eager es 3,044 USD/M tokens, casi un orden de magnitud superior.
- Licencia Apache 2.0 heredada del modelo base, con las consideraciones de la model card de Qwen/Qwen3-Coder-Next; no se documentan sesgos específicos ni idiomas soportados.
- Riesgo de alucinación no cuantificado en la información disponible; el modelo no ha pasado por un proceso de alineación adicional tras la poda.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en esta variante, aunque puede heredarlo del base.

## Enlaces

- Hugging Face: https://huggingface.co/MubitLabs/Mubit-Qwen3-Coder-Next-WeightEditor-REAP-50pct
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
- Variante con poda al 25%: https://huggingface.co/MubitLabs/Mubit-Qwen3-Coder-Next-WeightEditor-REAP-25pct
