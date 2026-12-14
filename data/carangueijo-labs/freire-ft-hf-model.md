# Carangueijo-Labs/freire-ft-hf-model

## Resumen

FREIRE (Qwen FREIRE-RL2) es un ajuste fino de parámetros completos del modelo Qwen/Qwen3.5-2B publicado por Carangueijo Labs en el contexto de la White Circle Halo Competition. El modelo parte de los pesos oficiales de Qwen3.5-2B (aproximadamente 1.880 millones de parámetros según los metadatos del Hub) y aplica entrenamiento por refuerzo offline con GRPO en dos etapas, más una tercera etapa de actualización con datos frescos generados por la propia política.

El objetivo del experimento es medir qué ocurre cuando el modelo genera su propio conjunto de práctica siguiente: tras dos etapas de 50 actualizaciones con 6.510 completions puntuadas, la política actualizada generó 1.901 completions retenidas que alimentaron 14 actualizaciones adicionales. El resultado reportado es una mejora en GSM8K de 82 puntos netos sobre 1.319 ítems emparejados (1.011 a 1.093 con el verificador original), a costa de una caída en IFEval de 61,2% a 59,1%.

Es relevante como caso de estudio metodológico sobre RL autogenerado y verificación de recompensas, no como un modelo de propósito general: el autor lo describe explícitamente como evidencia específica en matemáticas. La licencia Apache 2.0 y el formato safetensors facilitan su inspección y reproducción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | 1.881.825.088 (~1,88 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 3,8 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3.5-2B, un transformer de texto de la familia Qwen3.5 identificado en el Hub con el tag `qwen3_5_text`. El ajuste es de parámetros completos (no LoRA ni adaptadores), con pérdida DAPO y entrenamiento por refuerzo offline GRPO ejecutado en H100 mediante el framework Halo (repositorio whitecircle/halo, commit `db5cca3f`).

El proceso consta de tres etapas: dos etapas de 50 actualizaciones que reutilizan 6.510 completions puntuadas, seguidas de una etapa de 14 actualizaciones sobre 1.901 completions retenidas generadas por la política ya actualizada. En total, 114 pasos de optimizador y 1.202,4 segundos de tiempo combinado de worker. Cada reinicio usa el checkpoint anterior como referencia. El autor advierte que el experimento no aísla la contribución de refrescar los datos.

Un detalle metodológico relevante: el entrenamiento usó las recompensas originales, pero una comprobación numérica final más estricta cambió los vectores de recompensa en 66 de 980 grupos de la primera ronda y 54 de 591 grupos frescos, reduciendo las completions aceptadas de 1.748 a 1.694. Esto es un reescorado; los pesos no cambiaron durante la auditoría y el efecto de reentrenar con recompensas corregidas es desconocido.

## Capacidades

- Generación de texto en inglés y, presumiblemente, multilingüe según el modelo base (no documentado en la model card).
- Razonamiento matemático: es la capacidad objetivo del ajuste, con mejora medida en GSM8K.
- Seguimiento de instrucciones: capacidad evaluada con IFEval, con una caída registrada de 61,2% a 59,1%.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.
- No hay datos sobre capacidades de código, visión u otras modalidades.

## Casos de uso

- Evaluación de metodologías de RL autogenerado: el modelo sirve como artefacto reproducible para estudiar cómo afecta el refresco de datos generados por la propia política en un ciclo GRPO, gracias a que el autor publica el recetario (`freire/v3-correct-1.yaml`), el script de reproducción y el manifiesto del dataset.
- Investigación sobre verificación de recompensas: la discrepancia documentada entre el verificador original y un comprobador numérico más estricto (66/980 y 54/591 grupos afectados) lo convierte en un caso práctico para estudiar el impacto del ruido en la señal de recompensa.
- Benchmarking de matemáticas a pequeña escala: con 1,88 B de parámetros y licencia Apache 2.0, es adecuado para ejecutar evaluaciones GSM8K en hardware modesto y comparar contra el Qwen3.5-2B original.
- Punto de partida para ajustes posteriores: al ser un fine-tune de parámetros completos en safetensors, puede usarse como checkpoint base para experimentos de RL o SFT adicionales sin restricciones de licencia.
- Estudio de compromisos entre especialización y seguimiento de instrucciones: la caída en IFEval frente a la ganancia en GSM8K lo hace útil para analizar el trade-off en modelos pequeños.
- Reproducción de experimentos en entornos académicos: el pipeline documentado (Modal, H100, 1.202,4 s de worker) es replicable con recursos limitados comparado con modelos de mayor escala.

## Benchmarks y rendimiento

| Benchmark | Original (Qwen3.5-2B) | FREIRE-RL2 | Ganancia neta | Ganancias / pérdidas |
|---|---:|---:|---:|---:|
| GSM8K test, 1.319 ítems emparejados (verificador original) | 1.011 | 1.093 | 82 | 154 / 72 |
| GSM8K test, mismas respuestas con verificador corregido | 1.033 | 1.093 | 60 | 134 / 74 |
| Panel previo de 1.000 ítems (puntuación corregida) | 802 | 844 | 42 | No disponible |
| IFEval | 61,2% | 59,1% | -2,1 pp | No disponible |

Nota del autor: una medición greedy por lado informó la selección; el panel de 1.000 ítems ya había sido consultado previamente.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,8 GB de pesos más overhead de activaciones y KV cache; en la práctica, entre 5 y 6 GB para contextos moderados.
- VRAM en cuantización de 8 bits: alrededor de 2 GB de pesos; en 4 bits, alrededor de 1 GB (no se publican cuantizaciones oficiales, pero el modelo base Qwen3.5-2B suele estar disponible en GGUF de terceros).
- GPU recomendadas para entrenamiento: H100, según la model card (Modal ejecutó el entrenamiento en H100).
- GPU para inferencia: cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores; también en Apple Silicon con memoria unificada de 8 GB o más.
- Opciones de despliegue: al estar en safetensors y ser compatible con la arquitectura Qwen3.5, debería cargarse con transformers, vLLM o TGI; para cuantización, llama.cpp u Ollama requerirían conversión a GGUF (no disponible en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | IFEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen/Qwen3.5-2B (base) | ~1,88 B | No disponible | 1.011 (verificador original) | 61,2% | Apache 2.0 | Hugging Face |
| FREIRE-RL2 (este modelo) | ~1,88 B | No disponible | 1.093 (verificador original) | 59,1% | Apache 2.0 | Hugging Face |
| Alternativas de ~2 B en la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa más relevante es contra el modelo base, ya que el ajuste solo modifica pesos de Qwen3.5-2B. No se dispone de datos de otros modelos de tamaño comparable en la información proporcionada.

## Limitaciones y advertencias

- El autor describe el resultado como "evidencia específica en matemáticas": no hay garantía de mejora fuera de GSM8K.
- Caída documentada en seguimiento de instrucciones (IFEval de 61,2% a 59,1%), lo que puede degradar el comportamiento en tareas generales de instrucción.
- El experimento no aísla la contribución del refresco de datos frente a las etapas adicionales de RL; las conclusiones causales son limitadas.
- Discrepancia entre verificador original y corregido: los vectores de recompensa cambiaron en 120 grupos de 1.571; el efecto de reentrenar con recompensas corregidas es desconocido.
- Selección basada en una única medición greedy por lado y en un panel de 1.000 ítems ya consultado previamente, lo que introduce riesgo de sobreajuste a la evaluación.
- No se documentan idiomas soportados, longitud de contexto ni sesgos conocidos.
- Riesgo de alucinación no evaluado en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el autor indica que se deben retener los avisos upstream de Qwen.
- El modelo tiene solo 5 descargas y 0 likes en el Hub, sin validación comunitaria ni soporte aparente.

## Enlaces

- Hugging Face: https://huggingface.co/Carangueijo-Labs/freire-ft-hf-model
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B/tree/15852e8c16360a2fea060d615a32b45270f8a8fc
- Framework Halo: https://github.com/whitecircle/halo/tree/db5cca3f2f529557a50dc9c76d116469dfbbdb32
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
