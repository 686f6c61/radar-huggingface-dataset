# AZH04/harness-midtraining-exp038-rl

## Resumen

Harness-midtraining-exp038-rl es un conjunto de checkpoints intermedios de aprendizaje por refuerzo (RL) publicados por el usuario AZH04 sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. No se trata de un modelo final ni de un producto listo para uso, sino de artefactos de investigación generados durante un experimento de ajuste fino con SFT (supervised fine-tuning) como fase de mid-training previa al RL, seguido de entrenamiento con GRPO mediante la librería verl. El autor lo declara explícitamente como "research artifacts, not intended for use".

El experimento (exp038) parte de las "first-recipe arms" y emplea tareas sintéticas de planificación (synthetic planning tasks) como señal de entrenamiento. La estructura del repositorio organiza los checkpoints por brazo y paso (`<arm>/step_<N>`), cada uno exportado como modelo de Hugging Face con pesos safetensors, tokenizer y configuración.

Por tanto, la relevancia de esta ficha es limitada: no hay benchmarks publicados, no hay idiomas declarados, no hay pipeline definido y el propio autor desaconseja su uso. Hereda la arquitectura y el tamaño del modelo base Qwen3-4B-Instruct-2507 (4 mil millones de parámetros, transformer denso), pero las modificaciones introducidas por el RL no están documentadas más allá de la mención a GRPO y tareas de planificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B-Instruct-2507); detalles no disponibles |
| Parametros totales | 4 mil millones (heredados del modelo base) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (incluye tokenizer y config) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Qwen3-4B-Instruct-2507, un transformer denso de 4 mil millones de parámetros. Sobre esa base, el autor aplica un pipeline de dos fases: primero un SFT de "harness" como mid-training, y después un entrenamiento de RL con GRPO implementado en verl. La señal de entrenamiento se basa en tareas sintéticas de planificación.

El repositorio contiene checkpoints intermedios organizados por brazo experimental y número de paso (`<arm>/step_<N>`), lo que sugiere que el objetivo es comparar distintas recetas ("arms") durante el proceso de RL. No se especifican el número de tokens de entrenamiento, la composición del dataset sintético, ni si hubo DPO, RLHF adicional u otras técnicas. Tampoco se documentan innovaciones técnicas más allá del uso de GRPO y verl.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base Qwen3-4B-Instruct-2507, aunque el efecto del RL sobre estas capacidades no está medido ni documentado.
- Planificación: el entrenamiento se orienta explícitamente a tareas sintéticas de planificación, por lo que se espera cierta especialización en ese dominio, sin métricas publicadas.
- Tool calling / function calling: no disponible (no confirmado para estos checkpoints).
- Agentes y razonamiento multi-paso: plausible por la naturaleza de las tareas de planificación, pero no verificado.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Investigación en RL para LLM: los checkpoints sirven para estudiar la evolución del modelo a lo largo de los pasos de GRPO y comparar brazos experimentales del exp038.
- Reproducción de experimentos: permiten replicar o auditar la receta de mid-training con SFT seguida de RL descrita por el autor.
- Análisis de planificación sintética: útiles para evaluar cómo el RL afecta a tareas de planificación generadas sintéticamente.
- Estudio de dinámicas de entrenamiento: comparación de checkpoints intermedios para analizar estabilidad y deriva del modelo durante el RL.
- Baseline para nuevas recetas: pueden emplearse como punto de partida en experimentos propios de GRPO con verl.
- Docencia y formación: material de ejemplo para explicar pipelines de SFT + RL en modelos pequeños.

No se recomienda su uso en producción, atención al cliente, generación de código en CI/CD ni aplicaciones finales: el autor lo declara explícitamente como artefacto de investigación no destinado a uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; para un modelo denso de 4 mil millones de parámetros en FP16 se requieren aproximadamente 8 GB de VRAM, y en cuantizaciones de 8 bits o 4 bits podría reducirse a rangos de 4-6 GB, aunque no se han publicado cuantizaciones para estos checkpoints.
- GPU recomendadas: no disponible; por tamaño, cabría en GPUs de consumo como RTX 3090 o RTX 4090 en FP16, y en GPUs de datacenter (A100, H100) para entrenamiento o inferencia a mayor escala.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de 4B, aunque no está verificado para estos checkpoints concretos.
- Opciones de despliegue: vLLM, llama.cpp, Ollama o TGI serían compatibles con el formato safetensors del modelo base, pero no hay confirmación ni conversiones publicadas para estos checkpoints.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| harness-midtraining-exp038-rl | 4B (heredados) | no disponible | sin benchmarks publicados | apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | no disponible en la informacion proporcionada | benchmarks del modelo base no incluidos aqui | apache-2.0 | Hugging Face (modelo base) |
| Alternativas de 4B de otros proveedores | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa rigurosa con modelos de la misma categoría; la comparación más directa es con su propio modelo base, del que hereda arquitectura y tamaño.

## Limitaciones y advertencias

- El autor declara explícitamente que son artefactos de investigación no destinados a uso ("research artifacts, not intended for use").
- No hay benchmarks, evaluación de calidad ni documentación de sesgos.
- Riesgo de alucinación y de comportamientos derivados del RL no evaluados.
- Idiomas soportados no declarados; el comportamiento multilingüe es incierto.
- Longitud de contexto no documentada para estos checkpoints.
- El repositorio contiene múltiples checkpoints intermedios por brazo y paso; no está claro cuál es el "final" ni cuál debe usarse.
- Licencia apache-2.0 heredada del modelo base, pero conviene verificar las condiciones del modelo Qwen3-4B-Instruct-2507 para uso comercial.
- Sin descargas ni likes en el momento de la consulta; ausencia de validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/AZH04/harness-midtraining-exp038-rl
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
