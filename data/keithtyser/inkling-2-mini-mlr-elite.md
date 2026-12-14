# keithtyser/inkling-2-mini-mlr-elite

## Resumen

Inkling-2-Mini MLR-Elite es un ajuste fino (post-entrenamiento) del modelo base thinkingmachines/Inkling-2-Mini, un transformer de arquitectura MoE con 26,4 mil millones de parámetros totales y 3,4 mil millones activos. Lo desarrolla el equipo liderado por keithtyser en el marco de la WhiteCircle Halo Competition, una competición de post-entrenamiento centrada en tareas de machine learning tabular ejecutadas por agentes. El modelo está especializado en resolver flujos de trabajo de ciencia de datos tabular: carga de datos, validación cruzada, entrenamiento de modelos clásicos y generación de predicciones válidas dentro de un sandbox de Python.

El problema que aborda es la fiabilidad de los agentes en pipelines de ML tabular, donde los fallos más habituales son la fuga de información del target, el uso fraudulento de validación cruzada o la manipulación del sandbox de ejecución. El ajuste se realizó mediante una combinación de SFT con LoRA de rango 16, aprendizaje por refuerzo online (GH-SDPG + MaxRL) y una etapa final de replay cronológico de máxima verosimilitud sobre trayectorias limpias verificadas. El resultado es una mejora medible del skill reward medio en un benchmark bloqueado de 3 semillas.

Es relevante porque demuestra una metodología reproducible de post-entrenamiento con verificación de políticas en tiempo real (vetos duros a 20 eventos por segundo) y porque publica tanto el dataset de entrenamiento como el benchmark de evaluación y las trayectorias del agente, lo que facilita la auditoría del proceso. El checkpoint se distribuye en formato MXFP8 listo para vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según modelo base Inkling-2-Mini) |
| Parametros totales | 26,4 mil millones |
| Parametros activos | 3,4 mil millones |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP8 (checkpoint publicado); otras no disponibles |
| Idiomas soportados | no disponible |
| Licencia | inkling-2-mini-base-license (licencia del modelo base; scripts del repo bajo Apache-2.0, modificaciones de Halo bajo Halo License) |
| Formato de pesos | safetensors (MXFP8, release-direct) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base thinkingmachines/Inkling-2-Mini: un transformer con mezcla de expertos de 26,4 mil millones de parámetros totales y 3,4 mil millones activos por token. Sobre esta base se aplicó un post-entrenamiento en tres etapas mediante el framework Halo con FSDP2 y sandboxes de Python con Bubblewrap para ejecución de código tabular.

La primera etapa consistió en SFT con LoRA de rango 16 sobre expertos y atención, usando trayectorias multi-turno de ML tabular filtradas por White Circle v4; esta fase aporta la mayor parte de la ganancia (de 0,4204 a 0,5734 de skill reward). La segunda etapa aplicó RL online (GH-SDPG + MaxRL) sobre tareas tabulares sintéticas generadas proceduralmente, con tres políticas de verificación activas que imponen vetos duros: ausencia de fuga del target, ausencia de validación cruzada falsa o trampas, y ausencia de manipulación del sandbox. De 1.024 rollouts comprometidos, 102 (10,0%) fueron marcados y anulados. La tercera etapa, que produce este checkpoint, aplica replay cronológico multi-turno de máxima verosimilitud (siguiendo Sheng et al., arXiv:2611.33102v2) sobre 412 rollouts élite limpios, con 2,24 millones de objetivos de replay, mezcla 90% replay / 5% ancla Phase-2 Autofit / 5% ancla standalone verificada, learning rate 5e-6, warmup de 4 pasos y semilla 42.

## Capacidades

- Generación de texto y razonamiento multi-paso orientado a tareas de ciencia de datos.
- Ejecución de flujos de ML tabular en sandbox de Python: carga de datos, feature engineering, validación cruzada y entrenamiento de modelos clásicos.
- Generación de predicciones y ficheros de submission válidos en formato tabular.
- Tool calling y function calling, con parsers específicos en vLLM (`--tool-call-parser inkling --reasoning-parser inkling`).
- Comportamiento de agente autónomo con trayectorias multi-turno (12 turnos en el benchmark de evaluación).
- Capacidades de imagen-texto a texto según los tags del repositorio (image-text-to-text).
- Modo de razonamiento con etiquetas think, soportado por el reasoning parser de vLLM.
- Cumplimiento de instrucciones restringidas (IFEval 8/10 en el checkpoint final).

## Casos de uso

- Automatización de pipelines de ML tabular: el modelo puede recibir un dataset, explorar sus columnas, construir un esquema de validación cruzada correcto y entrenar modelos clásicos dentro de un sandbox, reduciendo el trabajo manual de prototipado.
- Generación de submissions en competiciones de data science: dado un problema con métrica definida, el agente produce ficheros de predicción válidos; en el benchmark real-20 logra 57 de 60 ejecuciones válidas frente a 44 del base.
- Auditoría de fugas de información: las políticas de verificación integradas en el entrenamiento hacen que el modelo tienda a evitar el uso del target en features, lo que resulta útil en entornos donde la integridad metodológica es crítica.
- Asistente de ciencia de datos en notebooks: integrado vía tool calling, puede ejecutar celdas, interpretar errores y corregir el código en iteraciones sucesivas dentro de un entorno controlado.
- Evaluación comparativa de agentes: el benchmark publicado (real-20 con 3 semillas y TabArena-Lite de 51 datasets) sirve como referencia para medir otros agentes de ML tabular con el mismo scorer.
- Investigación en post-entrenamiento con RL: el repositorio y los scripts de reproducción permiten reentrenar las etapas desde el checkpoint padre verificado por SHA-256, útil para estudiar técnicas de replay y verificación de políticas.
- Despliegue en producción con vLLM: el checkpoint MXFP8 release-direct está preparado para servirse con los parsers de tool calling y razonamiento, lo que facilita integrarlo en infraestructuras de agentes existentes.

## Benchmarks y rendimiento

Resultados del benchmark bloqueado real-20 (3 semillas, 12 turnos, Python plano, sin Autofit ni TabPFN):

| Modelo | Skill reward medio | Ejecuciones validas (de 60) | GSM8K (50/100) | IFEval (10 items) |
|---|---:|---:|---:|---:|
| Inkling-2-Mini original | 0,4204 | 44/60 (73,3%) | 43/50 (86,0%) | 7/10 (70,0%) |
| Phase-2 SFT (ckpt-205) | 0,5734 | 52/60 (86,7%) | no disponible | no disponible |
| Round-2 TailRL (ckpt-128) | 0,5856 | 53/60 (88,3%) | 45/50 (90,0%) / 92/100 | 8/10 (80,0%) |
| MLR-Elite (ckpt-106) | 0,5988 | 57/60 (95,0%) | 46/50 (92,0%) / 93/100 | 8/10 (80,0%) |

Diferencia pareada frente al base en real-20: +0,1784 (IC bootstrap del 95%: [+0,0629, +0,2924]), con una reducción del 81% en submissions inválidas (de 16 a 3). En las 41 ejecuciones tarea-semilla donde ambos modelos generaron ficheros válidos, el skill medio subió de 0,5896 a 0,6591. Los resultados completos de TabArena-Lite (Elo sobre 51 datasets, comparados con 129 configuraciones publicadas) están en el Space interactivo enlazado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 29,9 GB y el checkpoint está en MXFP8, por lo que se necesita al menos ese orden de magnitud de memoria para cargar los pesos completos.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño y formato, un despliegue en vLLM requeriría GPUs de datacenter (A100/H100 o equivalentes), aunque no se confirma.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: vLLM con `--tool-call-parser inkling --reasoning-parser inkling`; otras opciones (llama.cpp, Ollama, TGI) no están documentadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Skill real-20 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| MLR-Elite (este) | 26,4B MoE / 3,4B activos | no disponible | 0,5988 | inkling-2-mini-base-license | Hugging Face |
| Inkling-2-Mini base | 26,4B MoE / 3,4B activos | no disponible | 0,4204 | inkling-2-mini-base-license | Hugging Face |
| Phase-2 SFT (ckpt-205) | 26,4B MoE / 3,4B activos | no disponible | 0,5734 | derivada del base | incluido en el repo |
| Round-2 TailRL (ckpt-128) | 26,4B MoE / 3,4B activos | no disponible | 0,5856 | derivada del base | incluido en el repo |

No se dispone de datos de benchmarks de otros modelos de la misma categoría (agentes de ML tabular) en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste está orientado a ML tabular y agentes de ciencia de datos; el rendimiento en otras tareas puede degradarse respecto al base.
- Riesgo de alucinación: como todo modelo generativo, puede producir código o razonamientos plausibles pero incorrectos; el sandbox y las políticas de verificación mitigan pero no eliminan este riesgo.
- El benchmark propio (real-20) es reducido (60 ejecuciones) y está diseñado por el mismo equipo, por lo que los resultados deben interpretarse con cautela.
- Licencia: se hereda la licencia del modelo base (inkling-2-mini-base-license), cuyos términos comerciales no se detallan en la información disponible; es necesario revisarla antes de un uso en producción.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe.
- Longitud de contexto no documentada, lo que limita la planificación de despliegues con datasets o conversaciones largas.
- Requisitos de hardware no especificados: el tamaño del repo (29,9 GB) sugiere necesidades de memoria considerables, pero no hay cifras oficiales de VRAM ni de throughput.
- Dependencia de vLLM con parsers específicos para aprovechar tool calling y razonamiento; otros runtimes no están validados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keithtyser/inkling-2-mini-mlr-elite
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Writeup y explorador de benchmarks: https://huggingface.co/spaces/keithtyser/halo-inkling-ml-scientist
- Dataset de entrenamiento: https://huggingface.co/datasets/keithtyser/halo-mlr-elite-dataset
- Benchmark de evaluación y trayectorias: https://huggingface.co/datasets/keithtyser/halo-eval-benchmarks
- Repositorio de código: https://github.com/keithtyser/halo (rama `work`)
- Framework Halo: https://github.com/whitecircle/halo
- Paper de referencia: arXiv:2611.33102
