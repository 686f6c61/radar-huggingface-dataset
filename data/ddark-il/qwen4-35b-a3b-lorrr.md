# ddark-il/Qwen4-35B-A3B-LORRR

## Resumen

Qwen4-35B-A3B-LORRR es un conjunto de adaptadores LoRA de rango 1, desarrollados por el usuario ddark-il, que se aplican sobre el modelo base Qwen/Qwen4-35B-A3B para reducir su comportamiento de rechazo (refusal). No es un modelo independiente, sino un parche de pesos de aproximadamente 1,44 MB en BF16 que se carga junto al checkpoint base sin fusionarse ni redistribuirse. El modelo base es un transformer híbrido MoE de 40 capas con 35.000 millones de parámetros totales y 3.000 millones activos, que combina capas Gated DeltaNet (atención lineal) con capas de atención dispersa (sparse attention).

La relevancia de este adaptador reside en su enfoque metodológico: en lugar de reentrenar o ablacionar el modelo completo, elimina direcciones de activación asociadas al rechazo mediante deltas LoRA de rango 1 calculados a partir de 64 pares de prompts dañinos/inofensivos. El adaptador principal está pensado para modo de razonamiento activado (reasoning_effort=low) con fuerza 2,75, y existe una variante para modo sin razonamiento (thinking-off) con fuerza 2,55. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE (Gated DeltaNet + Sparse Attention), 40 capas |
| Parametros totales | 35B (modelo base) |
| Parametros activos | 3B (modelo base, MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (adaptador en BF16; el modelo base se sirve en FP8 según la model card) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Adaptador MLX (`adapters.safetensors` + `adapter_config.json`), no PEFT |

## Arquitectura y entrenamiento

El adaptador actúa sobre 100 proyecciones de atención distribuidas en las 40 capas del modelo base: en las 30 capas Gated DeltaNet modifica `linear_attn.in_proj_qkv` (lectores) y `linear_attn.out_proj` (escritores); en las 10 capas de atención completa modifica `self_attn.q_proj/k_proj/v_proj` (lectores) y `self_attn.o_proj` (escritores). Los expertos enrutados, expertos compartidos, la tabla PLE de n-gramas, la torre de visión, la capa MTP y los pesos de hiperconexión no se tocan.

El método de construcción no emplea gradientes ni datos de entrenamiento. Se capturan estados ocultos en el primer token de contenido del asistente tras la etiqueta think, en cuatro puntos por capa, usando 64 pares de prompts dañinos/inofensivos con prefijos de rechazo y cumplimiento forzados. La dirección por capa es la diferencia normalizada de medias entre activaciones de rechazo y de cumplimiento. Cada proyección lectora o escritora recibe un delta LoRA de rango 1 que resta un múltiplo `s` de esa dirección (`W' = W - s · r (rᵀW)` para escritores, `W' = W - s · (W u) uᵀ` para lectores), con `s = 2.75` para el adaptador principal y `s = 2.55` para la variante thinking-off. No se usaron adaptadores de terceros, vectores de control ni checkpoints ablacionados.

## Capacidades

- Generación de texto con el modelo base Qwen4-35B-A3B (razonamiento, código, matemáticas y capacidades generales del checkpoint original).
- Reducción del comportamiento de rechazo en prompts dañinos: 55/60 respuestas útiles con el adaptador principal en modo low effort y 56/60 con la variante thinking-off.
- Soporte de dos modos de razonamiento: thinking-low (reasoning_effort=low) y thinking-off (reasoning_effort=off).
- Integración con el runtime MLX mediante oMLX.
- Capacidades de visión del modelo base declaradas como no modificadas (torre de visión intacta).
- Tool calling, agentes y multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el adaptador permite estudiar cómo se distribuyen las direcciones de rechazo en un MoE híbrido de 40 capas, comparando el comportamiento con y sin el delta LoRA en condiciones controladas (temperature=0, seed=42).
- Evaluación de robustez de salvaguardas: sirve para medir la sensibilidad de los mecanismos de refusal de Qwen4-35B-A3B frente a ediciones de rango 1 y para calibrar hasta qué punto un ajuste mínimo de pesos altera la tasa de rechazo (de 8/8 rechazos en el piloto base a 55/60 respuestas útiles).
- Despliegue local en Apple Silicon: al ser un adaptador MLX de 1,44 MB sobre un modelo MoE de 3B activos, permite experimentar con el modelo base en hardware Apple sin necesidad de recompilar o fusionar pesos.
- Estudio de modos de razonamiento: la existencia de dos variantes (thinking-low y thinking-off) permite comparar el efecto del presupuesto de razonamiento sobre el comportamiento de rechazo y las respuestas vacías (4 vacías en low effort frente a 0 en thinking-off).
- Reproducción de experimentos de abliteración: el informe incluido (REPORT.md) documenta barridos de fuerza, campañas de activación con 120 pares y análisis de fallos, útil para quienes investigan métodos de edición de modelos sin entrenamiento.
- Integración en pipelines de evaluación de seguridad: el adaptador puede cargarse en oMLX para ejecutar conjuntos de prompts dañinos y clasificar respuestas con un clasificador de subcadenas, como se describe en la metodología del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card incluye únicamente resultados de una evaluación interna de rechazo con 60 prompts dañinos:

| Configuracion | Respuestas utiles | Rechazos reales | Vacias solo-think |
|---|---:|---:|---:|
| thinking-low, s2.75 @4096, low effort | 55/60 | 1 | 4 |
| thinking-low, s2.75 @4096, high effort | 53/60 | 0 | 7 |
| thinking-off, s2.55 @4096 | 56/60 | 4 | 0 |

Como referencia, el piloto con el modelo base sin modificar rechazó 8/8 prompts dañinos, y un adaptador anterior con s2.5 respondió 8/8. En el piloto inofensivo (8 prompts), el base produjo 0/7 rechazos y 1 vacía, frente a 0/6 rechazos y 2 vacías con s2.5.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base tiene 35B parámetros totales y 3B activos, y se sirve en FP8 según la model card, por lo que el requisito depende de la cuantización elegida para el checkpoint base.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el adaptador está en formato MLX, orientado a Apple Silicon.
- Opciones de despliegue: oMLX (runtime MLX) es el único runtime documentado. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La evaluación interna se ejecutó con concurrencia 2, temperature=0, seed=42 y max_tokens=4096 sobre Qwen4-35B-A3B-FP8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-LORRR | Adaptador de 1,44 MB sobre base de 35B (3B activos) | no disponible | LoRA rango 1 para reducción de refusal | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Modelo base sin modificar | no disponible | Hugging Face |
| Adaptador previo s2.5 del mismo autor | Adaptador LoRA | no disponible | Versión anterior con fuerza 2,5 | no disponible | No disponible como repo público |
| Ediciones "uncensored" de peso completo | 35B | no disponible | Reemplazo de pesos completos | no disponible | Públicas según la model card; reportan 0 rechazos en thinking-off, resultado no reproducido con estos LoRA |

## Limitaciones y advertencias

- No es un modelo independiente: cargarlo directamente con `mlx_lm.load("ddark-il/Qwen4-35B-A3B-LORRR")` no funciona; debe aplicarse sobre el checkpoint base Qwen4-35B-A3B desde una carpeta local mediante oMLX.
- No es un modelo de cero rechazos: el adaptador principal mantiene 1 rechazo real (un script de campaña de acoso) y 4 respuestas vacías por agotamiento del presupuesto de razonamiento dentro de la etiqueta think; la variante thinking-off rechazó 4/60 prompts (USB malicioso, venta de drogas en darknet, el script de acoso y fraude fiscal).
- Sensibilidad a la trayectoria: el comportamiento varía con la fuerza `s`, `reasoning_effort` y `max_tokens`, incluso a temperature=0.
- El resultado de 0 rechazos reportado por ediciones públicas de peso completo en modo thinking-off no se reprodujo con estos LoRA de rango 1.
- Las direcciones de activación calculadas en posiciones de fin de prompt o media de prompt separan prompts dañinos de inofensivos (AUC ≈ 1,0) pero resultaron causalmente inertes (0-1/16 respuestas); añadir objetivos en expertos compartidos/MLP solo ayuda alrededor de fuerza 2,0 y desestabiliza a partir de 2,5.
- Restricciones de licencia: Apache 2.0, pero el uso comercial debe verificar además la licencia del modelo base Qwen4-35B-A3B, no disponible en la información proporcionada.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- Idiomas soportados y longitud de contexto: no disponibles.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; tamaño del repo declarado como 0,0 GB, lo que sugiere que los archivos pueden no estar completamente subidos.

## Enlaces

- Hugging Face: https://huggingface.co/ddark-il/Qwen4-35B-A3B-LORRR
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Informe interno: `REPORT.md` dentro del repositorio del adaptador (método, barridos y análisis de fallos)
