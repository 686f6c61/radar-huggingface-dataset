# mopdEvaluation/Qwen3.5-2B-GRPO-code

## Resumen

`Qwen3.5-2B-GRPO-code` es un modelo especializado en generación de código, obtenido mediante ajuste fino con Group Relative Policy Optimization (GRPO) sobre el modelo base `Qwen/Qwen3.5-2B`. Lo desarrolla el equipo de investigación `mopdEvaluation` (vinculado a AIM-UoFA) como artefacto oficial del proyecto MOPD-Bench (arXiv:2612.36522), un benchmark de destilación on-policy multi-profesor para consolidar capacidades prácticas en un único estudiante.

El modelo actúa como **profesor congelado** de generación de código dentro de la suite de 18 profesores GRPO publicada por el proyecto (3 escalas —2B, 4B y 9B— por 6 dominios). Su función principal es servir como fuente de supervisión para destilar capacidades de programación en un estudiante `Qwen3.5-2B` que consolida las seis especialidades, y también puede evaluarse o usarse directamente como especialista de dominio en razonamiento de un solo turno.

Con 2B parámetros y formato estándar de `transformers` en safetensors, está pensado para entornos de investigación y despliegue ligero donde se requiere un modelo de código compacto, entrenable y destilable, no como un asistente generalista de propósito amplio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura Qwen3.5 del modelo base; detalles internos no disponibles) |
| Parametros totales | 2B (según nomenclatura y modelo base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, apto para cuantización posterior con herramientas estándar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato estándar de Hugging Face `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` y se ajusta con **Group Relative Policy Optimization (GRPO)**, una técnica de aprendizaje por refuerzo que optimiza la política relativa a un grupo de generaciones por prompt, sin necesidad de un modelo de recompensa separado. El entrenamiento se realiza sobre el conjunto **JustGRPO ACECode Hard**, compuesto por 20.822 problemas de programación, y está orientado a **razonamiento de un solo turno** en el dominio de generación de código.

Los benchmarks in-domain declarados por el autor son HumanEval+, MBPP+, LiveCodeBench v5 y LiveCodeBench v6. El checkpoint se distribuye en formato safetensors de `transformers` y es cargable directamente tanto con `transformers` como con `vLLM`. Su papel dentro de MOPD-Bench es el de profesor congelado de código que, junto con los profesores de matemáticas, seguimiento de instrucciones, ALFWorld, WebShop y Search-QA, alimenta la destilación on-policy hacia un estudiante único de `Qwen3.5-2B`. No se proporcionan en la información disponible detalles sobre número de tokens de entrenamiento, composición del dataset ni innovaciones técnicas adicionales.

## Capacidades

- Generación de código en tareas de razonamiento de un solo turno.
- Resolución de problemas de programación evaluados en HumanEval+, MBPP+ y LiveCodeBench v5/v6.
- Razonamiento de código con trazas de pensamiento (etiquetas think) heredadas del modelo base Qwen3.5, según la naturaleza de la familia.
- Generación de texto conversacional (`pipeline_tag: text-generation`, tag `conversational`).
- Capacidad multimodal declarada en los tags (`image-text-to-text`), aunque el foco del ajuste es código.
- Rol de profesor en pipelines de destilación on-policy multi-profesor (MOPD-Bench).
- No hay información disponible sobre soporte explícito de tool calling, function calling, agentes multi-paso, multilingüismo ni otras capacidades especiales.

## Casos de uso

- **Destilación on-policy de un estudiante de código**: usar este checkpoint como profesor congelado en MOPD-Bench para generar trayectorias de alta calidad en programación que entrenen a un estudiante `Qwen3.5-2B` que consolide varias capacidades en un solo modelo.
- **Evaluación de referencia de profesores de código**: ejecutar los scripts de evaluación del repositorio MOPD-Bench (`eval_gpu.sh --teacher code --size 2b --benchmarks code`) para obtener métricas base en HumanEval+, MBPP+ y LiveCodeBench v5/v6 antes de comparar con estudiantes destilados.
- **Generación de código en entornos con recursos limitados**: al ser un modelo de 2B parámetros, puede desplegarse en GPU de consumo para tareas de autocompletado y generación de funciones en pipelines de desarrollo local.
- **Asistente de programación de un solo turno**: integrarlo en herramientas de consulta puntual de código (explicar una función, escribir un test, traducir entre lenguajes) donde no se requiere memoria conversacional larga.
- **Investigación en RL para código**: servir como punto de partida o línea base para experimentos con GRPO y otras técnicas de refuerzo sobre modelos Qwen3.5 pequeños.
- **Generación de datos sintéticos de programación**: producir soluciones de referencia y trazas de razonamiento para construir datasets de entrenamiento o evaluación en dominios de código.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. El autor únicamente enumera los benchmarks in-domain utilizados (HumanEval+, MBPP+, LiveCodeBench v5 y LiveCodeBench v6) sin incluir las puntuaciones obtenidas.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma oficial. Para un modelo de 2B parámetros, las estimaciones orientativas habituales serían aproximadamente 4 GB en fp16 y 1,5-2,5 GB en cuantizaciones de 4 bits, pero el autor no publica cifras verificadas.
- **GPU recomendadas**: no especificadas por el autor. Por tamaño, cabría en GPU de consumo como RTX 3060/4060/4090 en cuantizaciones bajas, y en A100/H100 para entrenamiento o destilación a mayor throughput.
- **Despliegue**: compatible con `transformers` y `vLLM` según la model card. No se mencionan integraciones verificadas con llama.cpp, Ollama o TGI, aunque el formato safetensors permite conversión posterior.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mopdEvaluation/Qwen3.5-2B-GRPO-code` | 2B | no disponible | Profesor GRPO de código | Apache 2.0 | Hugging Face (29 descargas) |
| `mopdEvaluation/Qwen3.5-4B-GRPO-code` | 4B | no disponible | Profesor GRPO de código (misma suite) | Apache 2.0 | Hugging Face |
| `mopdEvaluation/Qwen3.5-9B-GRPO-code` | 9B | no disponible | Profesor GRPO de código (misma suite) | Apache 2.0 | Hugging Face |
| `Qwen/Qwen3.5-2B` | 2B | no disponible | Modelo base generalista | Apache 2.0 | Hugging Face |

La comparativa más directa es con las otras escalas de la misma suite de profesores de código (4B y 9B), que comparten método de entrenamiento y dataset pero difieren en tamaño, y con el modelo base `Qwen3.5-2B` sin ajuste GRPO. No se dispone de datos de rendimiento para contrastar numéricamente.

## Limitaciones y advertencias

- **Especialización estrecha**: el ajuste GRPO se centra exclusivamente en generación de código de un solo turno; su rendimiento en otras tareas (matemáticas, agentes, conversación general) no está garantizado y probablemente herede el del modelo base sin mejoras.
- **Rol de profesor**: el modelo está diseñado como profesor congelado para destilación, no necesariamente como asistente final de producción; su uso directo debe validarse.
- **Riesgo de alucinación**: como todo modelo de lenguaje, puede generar código incorrecto o inventar APIs; no hay evaluaciones publicadas de fiabilidad en producción.
- **Contexto e idiomas**: no se han publicado datos sobre longitud de contexto ni idiomas soportados; no asumir capacidades multilingües más allá de las del modelo base.
- **Licencia**: Apache 2.0 permite uso comercial, pero el modelo deriva de `Qwen/Qwen3.5-2B` y conviene verificar las condiciones del modelo base y de los datos de entrenamiento (JustGRPO ACECode Hard) antes de uso comercial.
- **Recuento de parámetros no verificado**: el tamaño de 2B proviene de la nomenclatura y del modelo base, no de un recuento verificado; el tamaño del repositorio (4,6 GB) sugiere pesos en precisión alta, pero no debe inferirse VRAM a partir de él.
- **Madurez**: 29 descargas y 0 likes en el momento de la consulta; es un artefacto de investigación reciente (creado en diciembre de 2026) sin validación comunitaria extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mopdEvaluation/Qwen3.5-2B-GRPO-code
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Paper (arXiv): https://arxiv.org/abs/2612.36522
- Página del proyecto: https://aim-uofa.github.io/MOPD-Bench
- Repositorio GitHub: https://github.com/aim-uofa/MOPD-Bench
- Dataset y assets: https://huggingface.co/datasets/mopdEvaluation/mopd-data
- Organización en Hugging Face: https://huggingface.co/mopdEvaluation
