# mws-physical-ai/gr00t-n16-real-synth-checkpoints

## Resumen

`mws-physical-ai/gr00t-n16-real-synth-checkpoints` es una colección de fine-tunes del modelo fundacional de robótica NVIDIA GR00T N1.6-3B, desarrollados por `mws-physical-ai` para la tarea de retirada de basura ("remove-trash") con el robot humanoide Unitree G1 equipado con manos BrainCo. El repositorio agrupa catorce configuraciones de entrenamiento que exploran distintas proporciones de episodios reales (teleoperados) frente a episodios sintéticos generados, con el objetivo de medir cómo afecta la mezcla de datos al rendimiento en políticas de manipulación.

Cada carpeta contiene un checkpoint de inferencia completo con su propia configuración, estadísticas de normalización e instrucciones de preprocesamiento (`PREPROCESSING.md`), lo que permite cargarlo como directorio local sin dependencias adicionales. El modelo base tiene 3.000 millones de parámetros y el pipeline declarado es `robotics`.

La relevancia de esta colección es metodológica: publica sistemáticamente checkpoints intermedios y finales de múltiples mezclas real/sintético (desde 0 hasta 200 episodios sintéticos, con 0 a 100 episodios reales), junto con resultados de evaluación en vídeo sobre el G1. Esto permite comparar directamente el impacto del data augmentation sintético en una tarea robótica concreta, algo poco habitual en el ecosistema open source.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base: NVIDIA GR00T N1.6-3B, política fundacional para robótica) |
| Parametros totales | 3B (heredados del modelo base `nvidia/GR00T-N1.6-3B`) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje) |
| Licencia | NVIDIA Open Model License (`nvidia-open-model-license`) |
| Formato de pesos | safetensors |
| Pipeline | robotics |
| Tamaño del repositorio | 255,8 GB |
| Modelo base | `nvidia/GR00T-N1.6-3B` |
| Datasets de entrenamiento | `mws-physical-ai/g1-brainco-remove-trash-teleop-combined-20261120`, `mws-physical-ai/postloop100-20261124` |
| Hardware objetivo | Unitree G1 con manos BrainCo |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base GR00T N1.6-3B (tipo de backbone, mecanismo de atención, encoder de visión o representación de acciones). Lo que sí se documenta es el procedimiento de fine-tuning: cada carpeta corresponde a una mezcla de datos concreta de episodios reales teleoperados y episodios sintéticos, entrenada mediante optimización supervisada sobre la tarea de retirada de basura.

El repositorio publica catorce configuraciones con mezclas que van desde `real0-synth100` (solo sintético) hasta `real100-synth0` (solo real), pasando por combinaciones intermedias como `real50-synth50`, `real80-synth20`, `real20-synth80`, `real100-synth50`, `real100-synth100`, `real100-synth150` y `real100-synth200`. Los entrenamientos se ejecutan entre 12.000 y 20.000 pasos de optimización; los números de época no están disponibles en los metadatos publicados. Para cada configuración se indica el mejor checkpoint (step 3.000, 6.000, 7.000, 11.000 o 12.000 según la mezcla) y el checkpoint final. La carpeta `real50-synth0` contiene la línea base `real20k` entrenada solo con datos reales (52 episodios reales repartidos entre entrenamiento y validación).

## Capacidades

- Generación de políticas de manipulación robótica para el humanoide Unitree G1 con manos BrainCo.
- Ejecución de la tarea específica de retirada de basura, evaluada con métricas de brush, scoop y success.
- Aprendizaje a partir de demostraciones teleoperadas y de datos sintéticos generados.
- Inferencia con checkpoint autocontenido: cada carpeta incluye configuración, estadísticas y preprocesamiento propios.
- No se documentan capacidades de lenguaje natural, visión general, tool calling, agentes ni razonamiento multi-paso; el pipeline es exclusivamente `robotics`.
- No se documenta soporte multilingüe ni modo de razonamiento explícito.

## Casos de uso

- **Evaluación comparativa de data augmentation sintético**: cargar dos checkpoints con distinta proporción real/sintético (por ejemplo `real100-synth0` frente a `real100-synth100`) y medir la tasa de éxito en el mismo conjunto de vídeos de evaluación, para decidir cuánto dato sintético conviene generar antes de invertir en más teleoperación.
- **Despliegue de política de retirada de basura en el Unitree G1**: usar el checkpoint `protocol107/real100-synth0` (step 12.000), que obtiene 62,00 % de éxito y 92,00 % en la métrica brush sobre 50 vídeos puntuados, como política de referencia en el robot físico.
- **Línea base de solo datos reales**: emplear `real50-synth0` (línea base `real20k`, 52 episodios reales, 20.000 pasos) para cuantificar el rendimiento mínimo alcanzable sin generación sintética antes de escalar el dataset.
- **Estudio de escalado de datos sintéticos**: entrenar o evaluar las variantes `real100-synth50`, `real100-synth100`, `real100-synth150` y `real100-synth200` manteniendo fijos los 100 episodios reales, para trazar la curva de rendimiento frente al volumen de datos sintéticos.
- **Transferencia desde simulación pura**: usar `protocol107/real0-synth100` (step 3.000 como mejor checkpoint) para analizar hasta qué punto una política entrenada exclusivamente con datos sintéticos es utilizable en el robot real.
- **Reproducción de experimentos de mezcla de datos**: cada carpeta incluye su `PREPROCESSING.md` y estadísticas, lo que permite reproducir el pipeline de preprocesamiento y comparar configuraciones de forma controlada.
- **Integración en pipelines de investigación en robótica**: cargar el checkpoint como directorio local en el framework de inferencia de GR00T y sustituir la política por defecto en experimentos de manipulación con manos antropomórficas.

## Benchmarks y rendimiento

Los resultados publicados corresponden a evaluación en robot (vídeos del G1 y vídeos externos) sobre el dataset `mws-physical-ai/gr00t-g1-remove-trash-eval-20261127`. Las métricas son brush, scoop, success y la combinación de las tres (all three = 1).

| Checkpoint evaluado | Vídeos G1 | Vídeos externos | Vídeos puntuados | Brush | Scoop | Success | All three = 1 | Media 3 métricas | Media 4 métricas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 100 teleop + 100 synthetic · step 12.000 | 52 | 51 | 50 | 38,5/50 (77,00 %) | 28,5/50 (57,00 %) | 24/50 (48,00 %) | 24/50 (48,00 %) | 91/150 (60,67 %) | 115/200 (57,50 %) |
| 100 teleop + 0 synthetic · step 12.000 | 25 + 57 | 79 | 50 | 46/50 (92,00 %) | 36/50 (72,00 %) | 31/50 (62,00 %) | 29/50 (58,00 %) | no disponible | no disponible |
| 50 teleop + 50 synthetic · step 12.000 | 33 | 0 | 0 (iniciado) | — | — | — | — | — | — |
| 20 teleop + 80 synthetic · step 10.000 | 18 | 0 | 0 (iniciado) | — | — | — | — | — | — |

No se han publicado resultados de benchmarks de lenguaje (MMLU, HumanEval, GSM8K u otros) en la información disponible; el modelo no es de propósito general.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible en la información proporcionada. El modelo base declara 3B parámetros, pero no se especifica el presupuesto de memoria del pipeline de robótica (que incluye encoders de visión y estado).
- **GPU recomendadas**: no disponible. Al ser un modelo de robótica de 3B, es razonable esperar que quepa en GPUs de consumo de gama alta, pero la información no lo confirma.
- **Compatibilidad con GPU de consumo**: no disponible.
- **Opciones de despliegue**: carga como directorio local de checkpoint siguiendo el `PREPROCESSING.md` de cada carpeta. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un pipeline de robótica).
- **Latencia y throughput**: no disponibles.
- **Almacenamiento**: el repositorio completo ocupa 255,8 GB; conviene descargar únicamente la carpeta de la mezcla deseada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mws-physical-ai/gr00t-n16-real-synth-checkpoints` | 3B (base) | no disponible | Política robótica (remove-trash, G1 + BrainCo) | NVIDIA Open Model License | Hugging Face, repo de 255,8 GB con 14 mezclas |
| `nvidia/GR00T-N1.6-3B` | 3B | no disponible | Modelo fundacional de robótica | NVIDIA Open Model License | Hugging Face (modelo base) |
| Otras alternativas de políticas robóticas open source | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa documentada es con el modelo base `nvidia/GR00T-N1.6-3B`, del que estos checkpoints son fine-tunes. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- **Dominio muy restringido**: los checkpoints están especializados en la tarea de retirada de basura con un robot concreto (Unitree G1 con manos BrainCo); no son modelos de propósito general y no deben usarse fuera de ese contexto sin reentrenamiento.
- **Evaluación incompleta**: dos de las cuatro configuraciones con resultados publicados tienen 0 vídeos puntuados ("0 (iniciado)"), por lo que su rendimiento real no está cuantificado.
- **Mejor checkpoint frente a checkpoint final**: el mejor checkpoint no siempre coincide con el último paso (por ejemplo, step 3.000 en `real0-synth100`, step 7.000 en `real50-synth50`); usar el checkpoint final sin comprobar el mejor puede degradar el rendimiento.
- **Sesgos conocidos**: no disponibles en la información proporcionada.
- **Riesgo de alucinación**: no aplica en el sentido habitual de modelos de lenguaje, pero sí existe riesgo de generalización deficiente fuera de la distribución de entrenamiento (objetos, posiciones o condiciones de iluminación no vistas).
- **Restricciones de licencia**: la NVIDIA Open Model License impone condiciones de uso comercial que deben revisarse antes de desplegar en producción; no es una licencia permisiva tipo Apache 2.0.
- **Tamaño del repositorio**: 255,8 GB exigen planificar el almacenamiento y descargar solo las carpetas necesarias.
- **Preprocesamiento obligatorio**: es imprescindible seguir el `PREPROCESSING.md` de cada carpeta antes de cargar el procesador; omitirlo invalida la inferencia.
- **Metadatos incompletos**: no se publican números de época, arquitectura interna ni detalles de los datos sintéticos (generador, simulador, fidelidad).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mws-physical-ai/gr00t-n16-real-synth-checkpoints
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.6-3B
- Dataset de evaluación: https://huggingface.co/datasets/mws-physical-ai/gr00t-g1-remove-trash-eval-20261127
- Resultados de evaluación: https://huggingface.co/datasets/mws-physical-ai/gr00t-g1-remove-trash-eval-20261127#evaluation-results
- Dataset de teleoperación: https://huggingface.co/datasets/mws-physical-ai/g1-brainco-remove-trash-teleop-combined-20261120
- Dataset postloop100: https://huggingface.co/datasets/mws-physical-ai/postloop100-20261124
- Checkpoint `real80-synth20` (último): https://huggingface.co/mws-physical-ai/gr00t-n16-real-synth-checkpoints/tree/main/real80-synth20/checkpoint-last
- Checkpoint `real50-synth0` (último): https://huggingface.co/mws-physical-ai/gr00t-n16-real-synth-checkpoints/tree/main/real50-synth0/checkpoint-last
- Checkpoint `protocol107/real100-synth0` (último): https://huggingface.co/mws-physical-ai/gr00t-n16-real-synth-checkpoints/tree/main/protocol107/real100-synth0/checkpoint-last
- Checkpoint `protocol107/real100-synth100` (último): https://huggingface.co/mws-physical-ai/gr00t-n16-real-synth-checkpoints/tree/main/protocol107/real100-synth100/checkpoint-last
- Checkpoint `protocol107/real100-synth150` (último): https://huggingface.co/mws-physical-ai/gr00t-n16-real-synth-checkpoints/tree/main/protocol107/real100-synth150/checkpoint-last
- Checkpoint `protocol107/real100-synth200` (último): https://huggingface.co/mws-physical-ai/gr00t-n16-real-synth-checkpoints/tree/main/protocol107/real100-synth200/checkpoint-last
- Checkpoint `protocol107/real100-synth50` (último): https://huggingface.co/mws-physical-ai/gr00t-n16-real-synth-checkpoints/tree/main/protocol107/real100-synth50/checkpoint-last
- Checkpoint `protocol107/real80-synth20` (último): https://huggingface.co/mws-physical-ai/gr00t-n16-real-synth-checkpoints/tree/main/protocol107/real80-synth20/checkpoint-last
- Checkpoint `skurchev_dogen_20261129/synth100` (último): https://huggingface.co/mws-physical-ai/gr00t-n16-real-synth-checkpoints/tree/main/skurchev_dogen_20261129/synth100/checkpoint-last
- Checkpoint `skurchev_dogen_20261129/synth80_real20` (último): https://huggingface.co/mws-physical-ai/gr00t-n16-real-synth-checkpoints/tree/main/skurchev_dogen_20261129/synth80_real20/checkpoint-last
