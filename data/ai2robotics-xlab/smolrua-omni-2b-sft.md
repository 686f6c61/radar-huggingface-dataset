# AI2Robotics-XLab/SmolRUA-Omni-2B-SFT

## Resumen

SmolRUA-Omni-2B-SFT es un ajuste fino supervisado (SFT) del modelo multimodal LiquidAI/LFM3-Omni-2B, publicado por AI2Robotics-XLab y orientado a robótica, en concreto al benchmark LIBERO. El checkpoint corresponde al paso 10.674 del entrenamiento e incluye los pesos ajustados junto con el tokenizador y el procesador necesarios para cargarlo. Su arquitectura subyacente es la del LFM3-Omni-2B de Liquid AI, un modelo de tipo lfm3_omni con 2.166.928.384 parámetros totales (aproximadamente 2,17 mil millones) y soporte de visión y texto.

El modelo resuelve tareas de manipulación robótica guiadas por instrucciones en lenguaje natural, tomando observaciones visuales y texto como entrada para generar acciones. Su relevancia radica en que demuestra que un modelo de 2B parámetros puede alcanzar un 84,75 % de éxito (1.695/2.000) en el benchmark estándar LIBERO tras un ajuste fino, lo que lo sitúa como una alternativa ligera y desplegable en hardware modesto frente a modelos robóticos de mayor tamaño.

El repositorio ocupa 4,5 GB en formato safetensors y se distribuye bajo la licencia LFM Open License v1.0 (etiquetada como "other" en el Hub), con términos de redistribución y uso heredados de Liquid AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | lfm3_omni (modelo multimodal de Liquid AI, requiere custom_code) |
| Parametros totales | 2.166.928.384 (~2,17 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (etiquetada como "other") |
| Formato de pesos | safetensors (repo de 4,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-Omni-2B, un modelo multimodal de la familia LFM3 de Liquid AI que procesa visión y texto. La arquitectura exacta (transformer, híbrida o SSM) no se detalla en la información disponible; la etiqueta del Hub indica lfm3_omni y requiere código personalizado (custom_code) para su carga, lo que sugiere componentes de arquitectura no estándar respecto a transformers convencionales.

El entrenamiento consistió en un ajuste fino supervisado (SFT) hasta el paso 10.674 sobre el benchmark LIBERO. El manifiesto de entrenamiento incluye 1.856 de los 2.000 estados iniciales de evaluación del benchmark estándar LIBERO. No se dispone de datos sobre el número total de tokens de entrenamiento, la composición del dataset, ni sobre el uso de RLHF o DPO. La evaluación se realizó con un arnés descrito en el dataset de rollouts asociado.

## Capacidades

- Generación de acciones robóticas a partir de observaciones visuales e instrucciones de texto (pipeline robotics).
- Procesamiento multimodal: visión y texto como entrada para el benchmark LIBERO.
- Ejecución de tareas de manipulación en el entorno LIBERO con un 84,75 % de éxito en la evaluación estándar.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el modelo se usa en rollouts de tarea única.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, audio, etc.): no disponible.

## Casos de uso

- Evaluación de manipulación robótica en LIBERO: el modelo puede desplegarse como política de control para resolver las tareas del benchmark estándar LIBERO, donde obtiene 1.695/2.000 (84,75 %) de éxito, lo que lo hace adecuado como línea base reproducible para comparar nuevas políticas.
- Investigación en ajuste fino de modelos pequeños para robótica: al partir de un modelo de 2,17 B parámetros, sirve como punto de partida para experimentos de SFT con presupuestos de cómputo reducidos, replicando el procedimiento del paso 10.674.
- Despliegue en hardware de borde: con ~2,17 B parámetros y pesos safetensors de 4,5 GB, el modelo puede cargarse en GPUs de consumo para inferencia local en laboratorios de robótica, evitando dependencias de clústeres grandes.
- Generación de rollouts sintéticos para datasets de robótica: el modelo puede ejecutar políticas en el simulador LIBERO para producir trayectorias de entrenamiento o validación, como el dataset de rollouts publicado por el autor.
- Comparación de políticas multimodales visión-texto: sirve como referencia para medir el impacto de distintas estrategias de SFT sobre el rendimiento en LIBERO frente a otros checkpoints del mismo modelo base.
- Prototipado de agentes robóticos guiados por lenguaje: el modelo acepta instrucciones de texto junto con observaciones visuales, lo que permite prototipar pipelines de control por lenguaje en entornos simulados antes de transferir a hardware real.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| LIBERO estándar | 1.695/2.000 (84,75 %) | Arnés de evaluación del dataset de rollouts; 3 rollouts Long terminaron con error de inferencia y cuentan como fallos; la submission completa de 2.000 muestras se ejecutó tras un incidente previo de scheduler |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2,17 B parámetros en safetensors (4,5 GB), en precisión completa (fp32) se requerirían ~8,7 GB, en fp16/bf16 ~4,3 GB, y en cuantización de 8 bits ~2,2 GB (estimaciones basadas en el tamaño de parámetros, no en datos del autor).
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: probablemente sí en tarjetas con 8 GB o más en fp16, y en tarjetas de 4-6 GB con cuantización, aunque no hay confirmación del autor.
- Opciones de despliegue: no disponible; el modelo requiere custom_code, por lo que la carga estándar en vLLM, llama.cpp, Ollama o TGI no está garantizada sin adaptación.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento LIBERO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolRUA-Omni-2B-SFT | 2,17 B | no disponible | 84,75 % (1.695/2.000) | LFM Open License v1.0 | Hugging Face |
| LiquidAI/LFM3-Omni-2B (base) | ~2 B | no disponible | no disponible | LFM Open License v1.0 | Hugging Face |
| Otros modelos robóticos de ~2B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas concretas de la misma categoría; la única referencia directa es el modelo base LiquidAI/LFM3-Omni-2B, del que este checkpoint es un ajuste fino.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no evaluado; al ser un modelo de política robótica, los errores se manifiestan como acciones incorrectas más que como texto alucinado.
- Limitaciones de contexto o idioma: no disponible; los idiomas soportados no se especifican.
- Restricciones de licencia: LFM Open License v1.0 (etiquetada como "other"); incluye términos de redistribución y uso del upstream que deben revisarse antes de uso comercial.
- Caveat de evaluación: el manifiesto de entrenamiento incluye 1.856 de los 2.000 estados iniciales de evaluación de LIBERO, por lo que el 84,75 % puede estar parcialmente inflado por solapamiento entre entrenamiento y evaluación; debe interpretarse con cautela como medida de generalización.
- Tres rollouts Long terminaron con error de inferencia y se contabilizaron como fallos; la submission completa se ejecutó tras un incidente de scheduler, lo que introduce incertidumbre sobre la reproducibilidad exacta.
- El modelo requiere custom_code para cargarse, lo que puede complicar la integración en frameworks de despliegue estándar.
- Los pesos y la configuración de exportación difieren de la release original de Liquid AI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AI2Robotics-XLab/SmolRUA-Omni-2B-SFT
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Dataset de rollouts: https://huggingface.co/datasets/OpenPhysLab/SmolRUA-Omni-2B-SFT-LIBERO
