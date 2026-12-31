# Compositioner-Generalizer/shenfeng

## Resumen

`shenfeng` es un repositorio de checkpoints de ajuste fino con GRPO (Group Relative Policy Optimization) publicados por Compositioner-Generalizer. No es un modelo unico, sino tres series independientes de entrenamiento por refuerzo que parten del mismo checkpoint SFT de OMEGA Think (paso 1520), alojado en `Hammington/omega-think-gh083-20261221-0908z`. Cada serie contiene cinco checkpoints completos en BF16 (pasos 40, 80, 120, 160 y 200), con pesos, configuracion y tokenizador en cada subcarpeta.

El objetivo experimental es medir hasta que punto el RL con GRPO sobre tareas matematicas concretas (rango de matrices, GCD de polinomios y un control atomico compuesto por habilidades basicas) generaliza o no a otras tareas del mismo dominio. Los resultados muestran una generalizacion limitada: ningun entrenamiento supera el 36 % de acierto en ninguna de las tres tareas evaluadas y la mayoria de los aciertos se concentra en la tarea entrenada.

El repo ocupa 365,6 GB y acumula 23 descargas en la fecha de consulta. Su interes principal es metodologico: ilustra el comportamiento de GRPO en dominios matematicos con recompensas verificables, con trayectorias completas de rollouts y evaluaciones por paso publicadas para inspeccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (etiqueta `qwen2` en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (las evaluaciones truncan a 24.576 tokens) |
| Tipos de cuantizacion | no disponible (los checkpoints se publican en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Qwen2 segun la etiqueta declarada, pero la model card no detalla el numero de capas, dimensiones, cabezas ni parametros. Los pesos se almacenan en BF16 y se cargan con `AutoModelForCausalLM` y `AutoTokenizer` apuntando a una subcarpeta concreta (`<tarea>/global_step_<paso>`).

El entrenamiento parte del checkpoint SFT de OMEGA Think (paso 1520) y aplica GRPO durante 200 pasos con 32 prompts por paso, ocho respuestas por prompt y una tasa de aprendizaje de 1e-6. Se usan los splits reparametrizados `omega-compositional-rephrased` del dataset `Compositioner-Generalizer/omega-verl`: 416 preguntas para rango de matrices, 507 para GCD de polinomios y 768 para el control atomico (128 preguntas de cada una de seis habilidades atomicas). Ademas se documentan tres series adicionales que combinan 128 preguntas de cada uno de dos pares de habilidades atomicas (256 preguntas por serie). No se especifica el numero de tokens de entrenamiento totales ni si hubo etapas previas de RLHF o DPO.

## Capacidades

- Generacion de texto en modo modelo causal de lenguaje, con pipeline `text-generation`.
- Razonamiento matematico verificado mediante recompensas: rango de matrices, GCD de polinomios, algebra de circulos y habilidades atomicas relacionadas.
- Generacion de cadenas de razonamiento largas: las evaluaciones usan truncamiento a 24.576 tokens, lo que indica que el modelo produce respuestas prolongadas en tareas complejas.
- Compatible con el ecosistema `transformers` y con endpoints compatibles (etiqueta `endpoints_compatible`).
- No hay evidencia en la documentacion de soporte de tool calling, function calling, agentes, vision, audio ni multimodalidad.
- Cobertura multilingue: no disponible; la model card no lista idiomas.

## Casos de uso

- Investigacion sobre generalizacion de GRPO en tareas matematicas con recompensa verificable: comparar la transferencia entre riqueza composicional y contencion de deriva entre los tres conjuntos de entrenamiento usando los rollouts y reportes del paso 200.
- Generacion de soluciones de algebra lineal y GCD de polinomios en entornos educativos controlados, aprovechando que los aciertos se concentran en la tarea entrenada (hasta 26 % en GCD y 24 % en rango de matrices).
- Analisis de estabilidad del RL: inspeccionar los checkpoints intermedios (pasos 40 a 200) para estudiar la evolucion de la calidad y de la longitud de respuesta a lo largo del entrenamiento.
- Auditoria de evaluacion: usar los archivos `rollouts.jsonl` con 150 registros y `report.json` para reproducir metricas de pass@1 y el recuento de respuestas truncadas.
- Generacion de datos sinteticos de razonamiento matematico con etiquetas de correccion, aprovechando los campos `ground_truth`, `extracted_answer` y `grade` de los rollouts publicados.
- Estudio de contaminacion de datos y evaluacion cruzada entre tareas dentro de un banco comun de 150 preguntas (50 por tarea) con decodificacion greedy.

## Benchmarks y rendimiento

Resultados de los checkpoints finales (paso 200), evaluados con decodificacion greedy en 150 preguntas (50 por tarea), metrica pass@1:

| Conjunto de entrenamiento | Circles & algebra | Matrix rank | Polynomial GCD | Media macro | Correctas | Al limite |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Matrix rank | 32 % | 24 % | 10 % | 22,00 % | 33/150 | 67 |
| Polynomial GCD | 36 % | 18 % | 26 % | 26,67 % | 40/150 | 45 |
| Atomic control | 32 % | 16 % | 4 % | 17,33 % | 26/150 | 86 |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K ni similares) para este modelo. Tampoco hay datos de los tres conjuntos de pares atomicos, cuya descripcion aparece cortada en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; la model card no indica el numero de parametros. En BF16, los pesos completos ocuparian aproximadamente el doble del tamano en parametros; el repo de 365,6 GB contiene 15 checkpoints completos, lo que implica un tamano por checkpoint del orden de decenas de GB, pero la cifra exacta no se publica.
- GPU recomendadas: no disponible. Dado el uso de BF16 y ventanas de generacion de hasta 24.576 tokens, el KV cache sera el factor dominante de memoria.
- Cabe en GPU consumer: no disponible; no se puede confirmar sin el numero de parametros.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `AutoTokenizer` seleccionando la subcarpeta del checkpoint; el tyokenizador debe cargarse de la misma subcarpeta que el modelo. Compatible con endpoints. No hay documentacion de soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. Si se conocen el numero de tokens generados por respuesta (campo `generated_tokens` de los rollouts) y el recuento de respuestas que alcanzan el limite de 24.576 tokens (45 a 86 sobre 150 segun la serie).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultados publicados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `shenfeng` (Compositioner-Generalizer) | no disponible | no disponible | Pass@1 entre 4 % y 36 % en tres tareas matematicas | Apache 2.0 | Hugging Face, 23 descargas |
| `Hammington/omega-think-gh083-20261221-0908z` (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos de la misma categoria (Qwen2) | no disponible | no disponible | no disponible | Apache 2.0 en la familia Qwen2 | Hugging Face |

No hay datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Generalizacion muy limitada: el mejor entrenamiento obtiene un 26,67 % de media macro y entre el 4 % y el 36 % por tarea, por debajo de una tasa de acierto util para produccion.
- Truncamiento frecuente: entre 45 y 86 de las 150 respuestas greedy alcanzan el limite de 24.576 tokens, con `finish_reason = length`. En el control atomico el 57 % de las respuestas se truncan.
- Deriva composicional: el control atomico rinde peor que los entrenamientos especificos en todas las tareas, lo que sugiere degradacion al combinar habilidades atomicas.
- Riesgo de alucinacion en razonamiento matematico prolongado, especialmente en respuestas truncadas sin respuesta final extraida.
- Idiomas y sesgos: no disponibles; la model card no documenta evaluaciones de sesgo ni cobertura linguistica.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base tiene su propia licencia y condiciones que deben revisarse por separado.
- Repositorio de 365,6 GB: descargar el conjunto completo es inviable en la mayoria de entornos; debe seleccionarse una unica subcarpeta de checkpoint.
- La model card esta incompleta: la seccion de pares atomicos aparece cortada y faltan especificaciones de tamano, arquitectura y contexto.
- Los archivos `SHA256SUMS` listan digests de los 15 checkpoints, los ficheros de evaluacion, la model card y la licencia; conviene verificarlos antes de usar los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Compositioner-Generalizer/shenfeng
- Modelo base: https://huggingface.co/Hammington/omega-think-gh083-20261221-0908z
- Checkpoint SFT de partida (paso 1520): https://huggingface.co/Hammington/omega-think-gh083-20261221-0908z/tree/1151abe7b90aaf748b5acb07bd7dc20458453c8c/omega-think-gh083-20261221-0908z/latest
- Dataset de entrenamiento: https://huggingface.co/datasets/Compositioner-Generalizer/omega-verl/tree/60f8151166c1b915c87299ebcc0846c8baa169a4/omega-compositional-rephrased
- Checkpoints de rango de matrices: https://huggingface.co/Compositioner-Generalizer/shenfeng/tree/main/comp_matrix_rank
- Checkpoints de GCD de polinomios: https://huggingface.co/Compositioner-Generalizer/shenfeng/tree/main/comp_polynomial_gcd
- Checkpoints de control atomico: https://huggingface.co/Compositioner-Generalizer/shenfeng/tree/main/atomic_control
- Rollouts de evaluacion (rango de matrices): https://huggingface.co/Compositioner-Generalizer/shenfeng/resolve/main/comp_matrix_rank/evaluation/step-200/rollouts.jsonl
- Rollouts de evaluacion (GCD de polinomios): https://huggingface.co/Compositioner-Generalizer/shenfeng/resolve/main/comp_polynomial_gcd/evaluation/step-200/rollouts.jsonl
- Rollouts de evaluacion (control atomico): https://huggingface.co/Compositioner-Generalizer/shenfeng/resolve/main/atomic_control/evaluation/step-200/rollouts.jsonl
- Reportes de evaluacion: https://huggingface.co/Compositioner-Generalizer/shenfeng/blob/main/comp_matrix_rank/evaluation/step-200/report.json, https://huggingface.co/Compositioner-Generalizer/shenfeng/blob/main/comp_polynomial_gcd/evaluation/step-200/report.json, https://huggingface.co/Compositioner-Generalizer/shenfeng/blob/main/atomic_control/evaluation/step-200/report.json
- Digests de integridad: https://huggingface.co/Compositioner-Generalizer/shenfeng/blob/main/SHA256SUMS
