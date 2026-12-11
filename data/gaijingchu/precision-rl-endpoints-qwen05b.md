# gaijingchu/precision-rl-endpoints-qwen05b

## Resumen

`gaijingchu/precision-rl-endpoints-qwen05b` es un repositorio de pesos finales resultantes de cuatro ejecuciones cortas de ajuste fino con aprendizaje por refuerzo (RL) sobre el modelo base Qwen2.5-0.5B-Instruct. No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de investigación que documenta el resultado de experimentos de RL sobre una tarea de estilo "grade-school math" (problemas matemáticos de nivel escolar). El autor lo publica explícitamente como copia de seguridad de almacenamiento, no como un modelo listo para producción.

El modelo base, Qwen2.5-0.5B-Instruct, es un transformer decoder-only de 0,49 mil millones de parámetros desarrollado por Alibaba Qwen, con una ventana de contexto nativa de 32.768 tokens y licencia Apache 2.0. Este repositorio hereda esa arquitectura y esa licencia, pero su interés es fundamentalmente metodológico: conserva los pesos en fp32 (`final_model.pt`) junto con `metrics.jsonl` de cada ejecución, lo que permite auditar la evolución del entrenamiento y detectar ejecuciones que degradaron.

La relevancia es limitada para uso práctico y alta como material de reproducibilidad: el autor advierte que algunas de las cuatro ejecuciones (E1, E2, E2b, E3b) sufrieron degradación durante el entrenamiento y se conservan solo como registro. Cualquier evaluación de capacidades debe hacerse sobre la ejecución concreta que se elija, no sobre el repositorio en conjunto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-0.5B-Instruct) |
| Parametros totales | 0,49 mil millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (modelo base) |
| Tipos de cuantizacion | no disponible en el repositorio; pesos en fp32 |
| Idiomas soportados | no disponible en el repositorio (el modelo base soporta multilingue, sin detalle) |
| Licencia | Apache 2.0 |
| Formato de pesos | `final_model.pt` (state dict fp32); no hay safetensors ni GGUF |
| Tamano del repositorio | 10,1 GB (cuatro ejecuciones en fp32) |
| Modelo base | Qwen/Qwen2.5-0.5B-Instruct |
| Ejecuciones incluidas | E1, E2, E2b, E3b |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen2.5-0.5B-Instruct: un transformer decoder-only con atención por grupos de consultas (GQA), activación SwiGLU, normalización RMSNorm y embeddings RoPE, con 24 capas y dimensión oculta de 896 (según la configuración pública del modelo base). Sobre esa base, el autor aplica cuatro ejecuciones cortas de ajuste fino con RL sobre una tarea de matemáticas de nivel escolar, usando pesos maestros en fp32 con autocast en bf16. No se especifica el algoritmo de RL empleado (PPO, GRPO, DPO u otro), ni el tamaño del dataset, ni el número de pasos; solo se conservan `metrics.jsonl` por ejecución.

No hay información sobre composición del dataset de entrenamiento, número de tokens vistos, ni si hubo fases de SFT previas o posteriores. El autor documenta que algunas ejecuciones degradaron durante el entrenamiento y se mantienen únicamente como registro. La innovación técnica destacable es la trazabilidad: pesos finales en precisión completa y métricas por ejecución, lo que facilita el análisis de estabilidad del RL en modelos pequeños.

## Capacidades

- Generación de texto y razonamiento básico, heredados del modelo base Qwen2.5-0.5B-Instruct.
- Resolución de problemas matemáticos de nivel escolar, objetivo declarado del ajuste RL.
- Soporte de conversación multi-turno (capacidad del modelo base Instruct).
- Tool calling y function calling: el modelo base Qwen2.5-0.5B-Instruct lo soporta; no se verifica en este repositorio.
- Capacidades multilingües: las del modelo base; no documentadas en este repositorio.
- No se documentan capacidades de visión, audio ni modo thinking.
- Las capacidades reales pueden variar entre ejecuciones (E1, E2, E2b, E3b) y estar mermadas en las que degradaron.

## Casos de uso

- Auditoría de estabilidad de RL en modelos pequeños: comparar `metrics.jsonl` entre E1, E2, E2b y E3b para identificar curvas de recompensa inestables y patrones de degradación.
- Reproducibilidad de experimentos: reutilizar los pesos fp32 como punto de partida para repetir el ajuste con hiperparámetros distintos y contrastar resultados.
- Estudio de precisión numérica: analizar el efecto de pesos maestros fp32 con autocast bf16 en el entrenamiento RL de un modelo de 0,5B.
- Docencia e investigación: material didáctico para ilustrar cómo un RL mal ajustado degrada un modelo Instruct ya competente.
- Pruebas de infraestructura de entrenamiento: usar el repositorio como caso de prueba para pipelines que consumen state dicts en fp32.
- Referencia negativa en evaluación: emplear las ejecuciones degradadas como control en benchmarks de matemáticas para medir la caída de rendimiento frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye únicamente `metrics.jsonl` por ejecución, sin cifras de MMLU, GSM8K, HumanEval ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2 GB solo para pesos (0,49B × 4 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en bf16/fp16: aproximadamente 1 GB para pesos; en cuantización de 8 bits, en torno a 0,5 GB; en 4 bits, en torno a 0,3 GB (estimaciones para el modelo base, ya que el repositorio no incluye pesos cuantizados).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060) es suficiente para inferencia en precisión reducida; A100/H100 no son necesarias.
- Cabe en GPU consumer: sí, en todas las gamas actuales.
- Opciones de despliegue: al no haber safetensors ni GGUF, sería necesario convertir `final_model.pt` a un formato compatible con vLLM, llama.cpp, Ollama o TGI antes de desplegar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| gaijingchu/precision-rl-endpoints-qwen05b | 0,49B | 32.768 (heredado) | Apache 2.0 | Pesos fp32 en `.pt` | Artefacto de investigación, sin benchmarks |
| Qwen/Qwen2.5-0.5B-Instruct | 0,49B | 32.768 | Apache 2.0 | Safetensors, ampliamente disponible | Modelo base de referencia, con benchmarks publicados |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | 32.768 | Apache 2.0 | Safetensors | Alternativa de mayor tamaño y capacidad |
| meta-llama/Llama-3.2-1B-Instruct | 1,24B | 131.072 | Llama 3.2 Community License | Safetensors | Contexto mayor, licencia más restrictiva |

## Limitaciones y advertencias

- No es un modelo listo para producción: el autor lo publica como copia de seguridad de experimentos, no como release.
- Varias ejecuciones (E1, E2, E2b, E3b) degradaron durante el entrenamiento; sus pesos pueden producir salidas incoherentes o peores que el modelo base.
- No hay safetensors ni GGUF: el formato `.pt` requiere conversión manual antes de usar con vLLM, llama.cpp, Ollama o TGI.
- No se documentan sesgos específicos; hereda los del modelo base Qwen2.5-0.5B-Instruct, no evaluados aquí.
- Riesgo de alucinación elevado en un modelo de 0,5B, especialmente tras un RL corto y potencialmente inestable.
- No hay información sobre idiomas soportados ni sobre evaluación multilingüe en este repositorio.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks y la posible degradación desaconsejan su uso en producción.
- El repositorio ocupa 10,1 GB por almacenar cuatro ejecuciones en fp32; conviene descargar solo la carpeta de la ejecución de interés.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gaijingchu/precision-rl-endpoints-qwen05b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
