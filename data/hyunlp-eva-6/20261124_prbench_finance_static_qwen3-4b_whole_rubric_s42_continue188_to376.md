# hyunlp-eva-6/20261124_prbench_finance_static_qwen3-4b_whole_rubric_s42_continue188_to376

## Resumen

Este repositorio aloja un experimento de entrenamiento continuado sobre Qwen3-4B-Instruct-2507, desarrollado por el usuario hyunlp-eva-6 dentro de la organizacion hyu-nlp-eva4. Se trata de un fine-tuning con GRPO (Group Relative Policy Optimization) orientado a mejorar el rendimiento en PRBench Finance, un benchmark de evaluacion en el dominio financiero. El experimento parte del checkpoint global_step_000188 de un experimento padre y aplica 188 actualizaciones adicionales (pasos 189 a 376) manteniendo el mismo conjunto de datos, semilla y configuracion cientifica.

El modelo base es Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4.000 millones de parametros con capacidades de instruccion. Sobre el se aplica un proceso de RL con un juez fijo (Qwen3-32B) que realiza una evaluacion de rubrica completa. El objetivo declarado es comprobar si un entrenamiento adicional mejora la puntuacion en PRBench Finance respecto a la linea base del paso 188, que registraba una recompensa media de 0,510227 y un 50,0 % de respuestas con puntuacion superior a 0,5.

La relevancia de este repositorio es fundamentalmente metodologica: documenta un experimento de continuacion controlado, con trazabilidad de checkpoints, estado del optimizador, scheduler y dataloader. No obstante, el repositorio se encuentra en una fase inicial de publicacion (solo metadatos, sin pesos en la raiz) y carece de licencia, idiomas declarados y resultados de benchmarks publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B-Instruct-2507); detalles internos no disponibles |
| Parametros totales | Aproximadamente 4.000 millones (modelo base Qwen3-4B-Instruct-2507) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (segun tags del repositorio); checkpoints en subcarpetas `checkpoints/global_step_000XXX` |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Metodo de entrenamiento | GRPO con juez Qwen3-32B, rubric grading completo |
| Learning rate | 1e-6 |
| Batch de entrenamiento | 32 prompts x 8 respuestas por prompt |
| Dataset | Finance train 540 / validacion held-out 60, semilla 42 |
| Tamano del repositorio | 3024,9 GB (incluye checkpoints intermedios) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Qwen3-4B-Instruct-2507, un transformer denso de la familia Qwen3, aunque la model card no detalla capas, dimensiones ocultas ni mecanismos de atencion especificos. El proceso de entrenamiento es un fine-tuning con GRPO sobre el checkpoint global_step_000188 de un experimento padre (revision `a97b3ca9aafd62a8d8f81ed4fb0b6caba0b1a08a`). Se aplican 188 actualizaciones adicionales (pasos acumulados 189 a 376) con un learning rate de 1e-6, 32 prompts por paso y 8 respuestas generadas por prompt. La divergencia KL esta desactivada, en linea con los pasos 117 a 188 del experimento padre.

El sistema de recompensa emplea un juez fijo basado en Qwen3-32B que realiza una evaluacion de rubrica completa (whole-rubric grading). Un unico juez "sleepable" comparte la GPU con la politica, lo que preserva la configuracion cientifica pero altera el enrutamiento en tiempo de ejecucion y el throughput. El dataset de entrenamiento (540 ejemplos de finanzas) y el de validacion held-out (60 ejemplos) se mantienen sin cambios respecto al padre, con semilla 42. Los checkpoints se publican y verifican paso a paso, reteniendo localmente modelos cada 10 pasos mas el ultimo/final, y conservando el estado reanudable solo para el checkpoint mas reciente.

## Capacidades

- Generacion de texto y razonamiento en el dominio financiero, heredadas del modelo base Qwen3-4B-Instruct-2507 y reforzadas mediante GRPO sobre PRBench Finance.
- Respuesta a instrucciones en formato conversacional (modelo Instruct).
- Razonamiento multi-paso orientado a tareas de evaluacion con rubrica, dado el diseno del entrenamiento.
- Capacidades multilingues: no disponibles en la informacion proporcionada (dependen del modelo base, no declaradas en este repositorio).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en la informacion proporcionada.
- Evaluacion de calidad mediante juez externo Qwen3-32B con rubric grading (parte del pipeline de entrenamiento, no una capacidad de inferencia del modelo en si).

## Casos de uso

- Evaluacion de estrategias de RL en dominio financiero: el modelo sirve como sujeto de prueba para medir si el entrenamiento continuado con GRPO mejora la recompensa media en PRBench Finance respecto a la linea base del paso 188 (0,510227).
- Investigacion en alineacion y recompensas con juez LLM: permite estudiar el efecto de un juez fijo Qwen3-32B con rubric grading sobre la politica, manteniendo constante el resto de variables (dataset, semilla, learning rate).
- Reproducibilidad de experimentos de fine-tuning: la trazabilidad de checkpoints, estado del optimizador, scheduler, RNG y dataloader facilita replicar la trayectoria de entrenamiento desde el paso 188 hasta el 376.
- Analisis de curvas de aprendizaje en RL: al publicar checkpoints cada 10 pasos, se pueden comparar metricas de validacion a lo largo del entrenamiento y detectar saturacion o degradacion.
- Generacion de respuestas financieras asistidas: el modelo base Qwen3-4B-Instruct-2507 puede emplearse para tareas de pregunta-respuesta financiera, aunque el ajuste GRPO esta orientado a la evaluacion con rubrica mas que a produccion.
- Baseline para comparativas de metodos de RL: sirve como referencia para otros experimentos que usen GRPO, DPO u otros algoritmos sobre el mismo modelo base y dataset financiero.
- Estudio de coste computacional de jueces en el bucle de entrenamiento: la configuracion de juez compartiendo GPU con la politica permite medir el impacto en throughput y enrutamiento en tiempo de ejecucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento declarado es la validacion del paso 188 del experimento padre, que actua como linea base:

| Metrica | Valor (paso 188, baseline) |
|---|---|
| Recompensa media (validacion held-out) | 0,510227 |
| Fraccion con puntuacion > 0,5 | 50,0 % |

No se proporcionan resultados del paso 376 ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Para un modelo denso de aproximadamente 4.000 millones de parametros, las estimaciones habituales serian del orden de 8-9 GB en FP16/BF16 y 3-5 GB en cuantizaciones de 4 bits, aunque estas cifras no las confirma la model card.
- GPU recomendadas: no disponible en la informacion proporcionada. El entrenamiento emplea un juez Qwen3-32B que comparte GPU con la politica, lo que implica requisitos de memoria elevados durante el entrenamiento (no cuantificados).
- Compatibilidad con GPU de consumo: no confirmada. Por tamano del modelo base, seria plausible en GPUs de consumo con cuantizacion, pero no hay dato oficial.
- Opciones de despliegue: la libreria declarada es transformers. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card indica que el enrutamiento en tiempo de ejecucion y el throughput difieren del experimento padre, pero sin cifras.
- Almacenamiento: el repositorio ocupa 3024,9 GB, por lo que la descarga completa requiere espacio en disco considerable; los pesos estan en subcarpetas de checkpoints.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (Qwen3-4B + GRPO Finance) | ~4.000 M | No disponible | No disponible | Hugging Face (checkpoints en subcarpetas) | Fine-tuning GRPO sobre PRBench Finance |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4.000 M | No disponible en esta ficha | No disponible en esta ficha | Hugging Face | Modelo base sin ajuste financiero |
| Qwen3-32B (juez del pipeline) | ~32.000 M | No disponible en esta ficha | No disponible en esta ficha | Hugging Face | Usado como juez, no como alternativa de inferencia |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada, por lo que la comparativa se limita a parametros y disponibilidad.

## Limitaciones y advertencias

- El repositorio se encuentra en fase inicial: solo contiene metadatos y los pesos apareceran en `checkpoints/global_step_000189` en adelante tras el entrenamiento y la publicacion verificada; no hay modelos en la raiz del repositorio.
- No se declara licencia, lo que impide determinar si el uso comercial esta permitido. Es un riesgo legal relevante para produccion.
- No se declaran idiomas soportados; el comportamiento multilingue depende del modelo base y no esta verificado en este ajuste.
- El ajuste GRPO esta orientado a un benchmark especifico (PRBench Finance) con un juez concreto (Qwen3-32B); el rendimiento fuera de ese dominio o con otro evaluador no esta garantizado.
- Riesgo de sobreajuste al juez: al usar un unico juez fijo con rubric grading, la politica puede optimizar para las preferencias de ese juez y no para calidad general.
- La validacion del paso 188 (recompensa media 0,510227, 50,0 % > 0,5) es la linea base; no se han publicado resultados del paso 376, por lo que no se puede confirmar mejora.
- El experimento es una continuacion de la misma trayectoria y split, no una replicacion independiente; la model card lo advierte explicitamente.
- El tamano del repositorio (3024,9 GB) implica costes de almacenamiento y descarga elevados.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado ni mitigado de forma especifica en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hyunlp-eva-6/20261124_prbench_finance_static_qwen3-4b_whole_rubric_s42_continue188_to376
- Experimento padre (Finance through step 188): https://huggingface.co/hyu-nlp-eva4/20261112_prbench_finance_static_qwen3-4b_whole_rubric_s42
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Revision del padre en el Hub: `a97b3ca9aafd62a8d8f81ed4fb0b6caba0b1a08a`
