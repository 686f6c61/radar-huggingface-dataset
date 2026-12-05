# 5hadytru/so101_bench_pi05

## Resumen

SO-101 Bench pi0.5 es un checkpoint de robótica publicado por el autor 5hadytru, resultado de un ajuste fino completo (full fine-tune) del modelo base `lerobot/pi05_base` sobre el conjunto de datos de teleoperación simulada SO-101 Bench. El modelo resuelve el problema de manipulación espacial en un entorno accesible de bajo coste (el brazo SO-101), proporcionando una política visión-lenguaje-acción (VLA) entrenada específicamente para esa plataforma. Es relevante porque acompaña al artículo "SO-101 Bench: Accessible Spatial Manipulation" y sirve como referencia reproducible para investigadores que trabajan con robótica de bajo presupuesto.

El checkpoint oficial corresponde al paso 18.000 (micro-pasos de LeRobot), es decir, 9.000 actualizaciones del optimizador con batch global de 256, lo que equivale a 2,30 millones de muestras y aproximadamente 1,15 épocas. El entrenamiento se ejecutó en 4 GPU A100 de 80 GB durante un presupuesto de 36 horas, con pesos EMA 0,999 en bf16. El modelo cuenta con 4.143.404.816 parámetros y un tamaño de repositorio de 8,3 GB.

La validación sobre el conjunto de validación de 39 episodios de SO-101 Bench arroja una tasa de éxito de 16/39 (41 %), aunque el mejor checkpoint validado fue el paso 12.000 con 18/39. El modelo se distribuye bajo licencia Apache 2.0 y se carga mediante `PI05Policy.from_pretrained` de la librería LeRobot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en pi0.5 (transformers, política de imitación con chunks de acción) |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

El modelo es un full fine-tune de `lerobot/pi05_base`, una política visión-lenguaje-acción de tipo imitación que procesa observaciones multimodales (cuatro cámaras: `overhead`, `wrist`, `overhead_init` y `wrist_init`) y emite secuencias de acciones articulares en unidades nativas de LeRobot. La receta de entrenamiento parte de la configuración OpenPI `pi05_libero` escalada al presupuesto disponible: warmup hasta 5e-5 y después tasa constante, optimizador AdamW con betas 0.9/0.95, normalización por cuantiles y chunks de 30 pasos (la evaluación ejecuta 15).

El conjunto de entrenamiento es `5hadytru/so101_bench_sim_WM`, con 3.629 episodios y 1.996.120 fotogramas de teleoperación simulada. El entrenamiento se realizó sobre 4 GPU A100 de 80 GB durante 36 horas, alcanzando 9.000 actualizaciones del optimizador (2,30 millones de muestras, ~1,15 épocas). Se aplicó media móvil exponencial (EMA) con factor 0,999 y precisión bf16. No se documentan fases de RLHF ni DPO; se trata de aprendizaje por imitación supervisado sobre demostraciones.

## Capacidades

- Manipulación robótica de tipo VLA: genera secuencias de acciones articulares a partir de observaciones visuales multicámara.
- Procesamiento de cuatro flujos visuales simultáneos (`overhead`, `wrist` y sus frames iniciales estabilizados).
- Control de un brazo SO-101 en tareas de manipulación espacial simulada.
- Ejecución de chunks de acción de 30 pasos con evaluación a 15 pasos.
- Integración nativa con LeRobot mediante `PI05Policy`.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo ni modos de razonamiento explícito.

## Casos de uso

- Investigación en manipulación espacial accesible: sirve como checkpoint de referencia del benchmark SO-101 Bench para comparar nuevas políticas sobre el brazo de bajo coste SO-101.
- Reproducción de experimentos: al estar publicado el dataset de entrenamiento y la receta, permite replicar el pipeline completo con LeRobot y OpenPI.
- Evaluación de políticas VLA en simulación: el checkpoint puede evaluarse directamente sobre el conjunto de validación de 39 episodios para medir tasas de éxito.
- Punto de partida para fine-tuning específico: al ser un full fine-tune de `pi05_base`, puede reutilizarse como inicialización para tareas de manipulación relacionadas con SO-101.
- Docencia y formación en robótica: su licencia Apache 2.0 y su integración con LeRobot facilitan su uso en cursos prácticos de aprendizaje por imitación.
- Desarrollo de pipelines de teleoperación simulada: el modelo consume observaciones multicámara y produce acciones en unidades nativas, lo que encaja en bucles de control simulados.
- Comparación de estrategias de entrenamiento: el contraste entre el checkpoint final (16/39) y el mejor validado (18/39 en el paso 12.000) es útil para estudiar sobreajuste y selección de checkpoints.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| SO-101 Bench val (39 episodios) | Tasa de exito, checkpoint final (paso 18000) | 16/39 (41 %) |
| SO-101 Bench val (39 episodios) | Tasa de exito, mejor checkpoint (paso 12000) | 18/39 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que se trata de un modelo de robótica y no de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 4.143 millones de parámetros en bf16, los pesos ocupan aproximadamente 8,3 GB, por lo que se necesita al menos esa cantidad más el overhead de activaciones y buffers visuales.
- GPU recomendadas: el entrenamiento se realizó en 4x A100-80GB; para inferencia se recomienda al menos una GPU con 16-24 GB de VRAM (A100, L40S, RTX 4090) para acomodar pesos y procesamiento de cuatro cámaras.
- Cabe en GPU de consumo: previsiblemente sí en RTX 4090 (24 GB) y posiblemente en GPUs de 16 GB, aunque no se documenta oficialmente.
- Opciones de despliegue: LeRobot (`PI05Policy.from_pretrained`) es el método documentado; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para políticas VLA de robótica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SO-101 Bench pi0.5 (este modelo) | 4.143 M | no disponible | 16/39 (41 %) en SO-101 Bench val | Apache 2.0 | Hugging Face |
| lerobot/pi05_base | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros checkpoints de SO-101 Bench | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en el brazo SO-101 y en el entorno simulado de SO-101 Bench; su generalización a otros robots o entornos reales no está documentada.
- La tasa de éxito en validación es del 41 % (16/39), lo que implica un rendimiento moderado y no apto para producción sin supervisión.
- El checkpoint final (paso 18.000) rinde peor que el paso 12.000 (18/39), lo que sugiere sobreajuste o degradación tardía; conviene considerar el checkpoint intermedio.
- No se documentan sesgos, riesgos de alucinación ni comportamiento multilingüe, al no ser un modelo de lenguaje general.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `lerobot/pi05_base` puede tener condiciones propias que deben verificarse.
- Los pesos están en bf16 y en formato safetensors para LeRobot; no hay versiones cuantizadas publicadas.
- No se especifican limitaciones de contexto ni de idioma.

## Enlaces

- [Hugging Face: 5hadytru/so101_bench_pi05](https://huggingface.co/5hadytru/so101_bench_pi05)
- [Paper SO-101 Bench: Accessible Spatial Manipulation](https://huggingface.co/papers/2610.36420)
- [Project page](https://so101-bench.github.io/)
- [Repositorio de código](https://github.com/5hadytru/so101_bench)
- [Modelo base lerobot/pi05_base](https://huggingface.co/lerobot/pi05_base)
- [Dataset 5hadytru/so101_bench_sim_WM](https://huggingface.co/datasets/5hadytru/so101_bench_sim_WM)
