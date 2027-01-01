# gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-Muse15Med-60p-Proc-split-v2-gbs256-lr1e-6-0.50ep

## Resumen

Skywork-Reward-V2-Llama-3.1-8B-DRRM-Muse15Med-60p-Proc-split-v2-gbs256-lr1e-6-0.50ep es un modelo de recompensa (*reward model*) especializado en el ambito medico, obtenido mediante ajuste fino supervisado del modelo base Skywork/Skywork-Reward-V2-Llama-3.1-8B, publicado por el usuario gyouk en Hugging Face. Su proposito es asignar una puntuacion escalar a pares o respuestas de texto, lo que permite ordenar candidatos generados por un modelo de lenguaje y servir como senal de recompensa en pipelines de aprendizaje por refuerzo (por ejemplo, PPO o DPO) o en procesos de seleccion de la mejor respuesta (*best-of-N*).

El modelo se entrena sobre un conjunto de datos especifico orientado a rubricas medicas (`DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-HolisticPairwise-Muse15Med-60p-Proc-split-v2`, configuracion `medical`) y utiliza una funcion de perdida de tipo Bradley-Terry para modelar preferencias. El ajuste alcanza el checkpoint-1050, equivalente a 0,50 epocas con un batch global de 256 y una tasa de aprendizaje de 1e-6, partiendo de una arquitectura Llama-3.1-8B (7.504.928.768 parametros). Es relevante para desarrolladores e investigadores que necesitan un componente de evaluacion o filtrado de respuestas medicas dentro de un sistema mayor de alineamiento o de generacion asistida por rubricas.

La informacion publicada es limitada: no constan datos de contexto, licencia, idiomas soportados ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformers, decoder-only) |
| Parametros totales | 7.504.928.768 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (max_length de entrenamiento: 16384) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de Skywork/Skywork-Reward-V2-Llama-3.1-8B, un modelo de recompensa basado en la arquitectura Llama-3.1-8B, con backbone en precision BF16 y una cabeza de puntuacion (`score.weight`) mantenida en FP32 para preservar la estabilidad numerica en el calculo de la recompensa. El ajuste fino se realiza sobre el conjunto de datos medical `DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-HolisticPairwise-Muse15Med-60p-Proc-split-v2` con una perdida de tipo Bradley-Terry, adecuada para el modelado de preferencias por pares.

Los hiperparametros documentados son: batch global de 256, tasa de aprendizaje de 1e-6 con estrategia coseno y un 5 % de *warmup*, *weight decay* de 1e-3 y longitud maxima de secuencia de 16384 tokens. El entrenamiento se detiene en el checkpoint-1050 (0,50 epocas, paso global 1050). No consta informacion sobre datos de RLHF, DPO adicional o innovaciones tecnicas especificas.

## Capacidades

- Puntuacion de pares de texto o de respuestas candidatas para modelar preferencias y calidad de contenido medico.
- Ordenacion de respuestas para filtros de tipo *best-of-N* o reranking en pipelines de generacion.
- Evaluacion bajo rubricas medicas: el dataset de entrenamiento apunta a un formato de rubricas (DRRM) y a una configuracion `medical`, lo que sugiere una funcion orientada a criterios clinicos o de calidad de informacion sanitaria.
- Funcion de recompensa para aprendizaje por refuerzo (PPO) o alineamiento con preferencias.
- Compatibilidad con `text-embeddings-inference` y con `endpoints_compatible`, lo que permite su servicio via endpoints estandar.
- Capacidad multilingue: no disponible.
- Soporte de tool calling, agentes, vision o audio: no disponible.

## Casos de uso

- Evaluacion de respuestas medicas en sistemas de QA clinica: el modelo asigna una puntuacion a respuestas candidatas generadas por otro LLM, permitiendo quedarse con la mas fiable y descartar las de menor calidad antes de mostrarla al usuario.
- Filtrado de datos de entrenamiento medico: puntuar pares (respuesta buena, respuesta mala) para construir o depurar datasets de instrucciones sanitarias.
- Componente de recompensa en pipelines RLHF: integrar la puntuacion en un ciclo de PPO para alinear un modelo generador con criterios medicos especificos.
- Reranking en sistemas de busqueda documental sanitaria: ordenar pasajes candidatos recuperados de una base clinica segun su relevancia y calidad mediante la puntuacion del reward model.
- Best-of-N en asistentes de triaje sanitario automatizado: generar N respuestas y seleccionar la de mayor recompensa, mejorando la consistencia de la salida sin cambiar el modelo generador.
- Investigacion en alineamiento con rubricas: el modelo sirve como referencia para estudiar la relacion entre predicciones bajo rubricas y evaluaciones humanas en el dominio medico.
- Control de calidad en generacion de resumenes clinicos: puntuar resumenes candidatos frente a la fuente para descartar los que peor puntuacion obtienen en la rubrica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15-16 GB solo para pesos (7,5 mil millones de parametros a 2 bytes), mas overhead de activaciones y KV cache.
- VRAM en FP16: similar a BF16 (aproximadamente 15-16 GB).
- GPU recomendadas: A100 (40/80 GB) o H100 para mayor throughput; una RTX 4090 (24 GB) es suficiente para inferencia en BF16/FP16 con secuencias moderadas.
- Cabe en GPU de consumo: si, en tarjetas con al menos 16 GB de VRAM (RTX 4080, RTX 4090, RTX A6000); en tarjetas de 8-12 GB se requeriria cuantizacion (no se documenta en la informacion disponible).
- Opciones de despliegue: transformers; text-embeddings-inference es compatible segun los tags; endpoints compatibles. No se documentan vLLM, llama.cpp ni Ollama, aunque la arquitectura Llama-3.1 es compatible con estas herramientas en principio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Skywork-Reward-V2-Llama-3.1-8B-DRRM-Muse15Med-60p-Proc-split-v2-gbs256-lr1e-6-0.50ep | 7.504.928.768 | no disponible (max_length 16384 en entrenamiento) | no disponible | Version especializada en dominio medico |
| Skywork/Skywork-Reward-V2-Llama-3.1-8B (modelo base) | no disponible en la informacion | no disponible | no disponible | Modelo de recompensa generalista del que deriva |
| Otros reward models de 8B | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo es un *reward model*: no esta pensado para generar texto libre, sino para emitir una puntuacion; usarlo como generador no es su proposito.
- Dominio restringido: el ajuste se realizo sobre una configuracion `medical`, por lo que su comportamiento fuera del ambito sanitario puede degradarse o sesgarse.
- Riesgo de alucinacion en los generadores que consumen la senal: el reward model puede premiar respuestas plausibles pero facticamente incorrectas si el dataset de preferencias no penaliza ese patron.
- Sesgos: el dataset de entrenamiento no esta descrito en detalle, por lo que los sesgos heredados del modelo base Llama-3.1 y del corpus de rubricas medicas no pueden evaluarse con la informacion disponible.
- Licencia no especificada: antes de usar en produccion o en contextos comerciales es necesario confirmar las condiciones con el autor y las del modelo base Skywork.
- Idioma: no se documenta soporte multilingue; no hay garantias de rendimiento en castellano u otros idiomas distintos del que predomine en el dataset de entrenamiento.
- Contexto de inferencia: aunque el entrenamiento usa un max_length de 16384, no se documenta la longitud de contexto soportada en inference.
- Checkpoint intermedio: se trata de un entrenamiento a 0,50 epocas; puede no estar completamente convergido.
- Sin benchmarks publicados: no se dispone de evidencia cuantitativa de rendimiento frente a alternativas.
- Trazabilidad: metadatos de descargas y likes a 0 en el momento de la ficha, lo que refleja un modelo muy reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-Muse15Med-60p-Proc-split-v2-gbs256-lr1e-6-0.50ep
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Llama-3.1-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/ChuGyouk/DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-HolisticPairwise-Muse15Med-60p-Proc-split-v2
- W&B Run: https://wandb.ai/chugyouk/verl-DRRM-rm-ft/runs/slpowz5f
