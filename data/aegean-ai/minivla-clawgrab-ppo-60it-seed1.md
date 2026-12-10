# aegean-ai/minivla-clawgrab-ppo-60it-seed1

## Resumen

MiniVLA Clawgrab PPO 60it Seed1 es un modelo de visión-lenguaje-acción (VLA, vision-language-action) de escala muy reducida publicado por aegean-ai. Con 915.853 parámetros totales según los pesos en safetensors, se trata de un ajuste fino mediante PPO (optimización de política proximal) sobre una política de clonación de comportamiento, entrenado contra una recompensa dispersa de entrega en una tarea concreta de manipulación robótica. La variante corresponde a la línea base y al segundo seed del experimento.

El modelo no es un LLM de propósito general: su función es mapear observaciones (presumiblemente visuales y de estado del robot) a acciones de control, dentro de un entorno de agarre y entrega. Su relevancia es experimental: sirve como punto de comparación reproducible para estudiar la estabilidad del ajuste con PPO en políticas VLA minúsculas, con 60 iteraciones de entrenamiento y múltiples seeds.

La información pública es extremadamente limitada: la model card apenas describe el origen del ajuste y una tabla con una métrica de historial de siete valores, sin especificar su significado. No hay datos publicados sobre arquitectura interna, contexto, idiomas ni benchmarks. Todo lo que sigue refleja únicamente lo disponible y marca explícitamente los vacíos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (VLA, vision-language-action, según la model card) |
| Parametros totales | 915.853 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card indica que el modelo parte de una política de clonación de comportamiento (behavioral cloning) y se ajusta con PPO contra una recompensa dispersa de entrega ("sparse delivery reward"), en la variante baseline y con el segundo seed. El entrenamiento consta de 60 iteraciones. No se detalla la arquitectura interna (posible transformer multimodal con cabeza de acciones, pero no confirmado), ni el número de tokens, la composición del dataset, ni si hubo etapas adicionales de RLHF o DPO más allá del propio PPO.

Tampoco se especifica el entorno de simulación o el robot utilizado, la dimensionalidad del espacio de observación o de acciones, ni la función de recompensa exacta. La única métrica publicada es un campo "history" descrito como "list of 7 values", sin nombres de eje ni unidades, por lo que no permite extraer conclusiones cuantitativas sobre la curva de aprendizaje.

## Capacidades

- Control de política para una tarea de manipulación robótica de agarre y entrega, según el nombre del modelo ("clawgrab") y la descripción del entrenamiento.
- Toma de decisiones secuenciales a partir de observaciones, en el marco de un problema de RL con recompensa dispersa.
- Ajuste fino sobre una política de clonación de comportamiento previa, lo que sugiere herencia de las capacidades de imitación del modelo base.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes multietapa ni multilingüismo.
- No se documenta modo de razonamiento explícito ni soporte de audio.

## Casos de uso

- Investigación en aprendizaje por refuerzo robótico: servir como política de referencia para comparar la estabilidad de PPO con recompensa dispersa frente a otras variantes y seeds del mismo experimento.
- Reproducibilidad de experimentos: al estar etiquetado como seed 1 de la variante baseline, permite replicar y contrastar resultados entre ejecuciones.
- Estudio de ajuste fino desde clonación de comportamiento: útil para analizar cómo evoluciona una política imitada cuando se optimiza con una recompensa escasa.
- Evaluación de recompensas dispersas: el modelo puede emplearse como caso de prueba para medir la dificultad de aprendizaje cuando la señal de recompensa solo aparece al completar la entrega.
- Docencia y divulgación: por su tamaño inferior a un millón de parámetros, es adecuado para ilustrar pipelines completos de RL sobre políticas VLA en entornos controlados.
- Punto de partida para ablaciones: permite inicializar experimentos propios que modifiquen la recompensa, el número de iteraciones o el entorno, manteniendo una línea base conocida.

En todos los casos, el uso queda condicionado a la disponibilidad del entorno y de la política base originales, que no se documentan en la información proporcionada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye una tabla con una métrica "history" descrita como una lista de siete valores, sin definición, escala ni comparación con otros modelos, por lo que no se presenta como resultado de benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa, dado el tamaño de 915.853 parámetros (aproximadamente 3,7 MB en fp32 y 1,8 MB en fp16). La cifra real depende de las activaciones y del entorno de simulación asociado.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente para los pesos; el cuello de botella estará en el simulador o el robot, no en el modelo.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos unos pocos GB de memoria, incluidas GTX 1050 Ti, RTX 3060 o superiores.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser una política de acciones y no un modelo de lenguaje, requeriría un runner específico del entorno de RL.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma familia MiniVLA, ni variantes publicadas por el mismo autor con las que contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Información pública mínima: no hay arquitectura, contexto, idiomas ni datos de entrenamiento documentados, lo que impide evaluar su comportamiento fuera del entorno previsto.
- Especialización extrema: es una política para una tarea concreta de agarre y entrega; no debe tratarse como un modelo de propósito general.
- Riesgo de sobreajuste al entorno: al entrenarse con PPO durante 60 iteraciones sobre una recompensa específica, su generalización a otras tareas o robots no está demostrada.
- Sesgos: no documentados; al ser un modelo de control, los sesgos relevantes serían los del dataset de clonación de comportamiento original, no descrito.
- Alucinación: el concepto no aplica directamente a una política de acciones, pero sí el riesgo de acciones erráticas fuera de distribución.
- Licencia apache-2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni documentación de seguridad para despliegue físico.
- Sin métricas verificables: la única tabla publicada carece de definición, por lo que no es posible validar el rendimiento declarado.
- Advertencia para producción: no se recomienda su uso en sistemas físicos reales sin una evaluación independiente y sin el entorno de simulación original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aegean-ai/minivla-clawgrab-ppo-60it-seed1
- No se han encontrado en la información proporcionada papers, blogs, repositorios ni demos adicionales.
