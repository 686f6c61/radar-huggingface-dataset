# hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-055

## Resumen

El modelo `hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-055` es un checkpoint de ajuste fino (fine-tuning) derivado de `Qwen/Qwen3-4B-Instruct-2507`, publicado por el usuario `hyu-nlp-eva5` el 28 de diciembre de 2026. Se trata de un modelo de generacion de texto de tipo transformer denso, con 4.411.424.256 parametros almacenados segun los metadatos del Hub, orientado a tareas del dominio de medicina y entrenado mediante un flujo de aprendizaje por refuerzo con rubricas online (veRL, identificado en el nombre como submódulo `online_qwen3-4b_dense_impl-verl`). El checkpoint corresponde al paso 55 (`step-055`) de la ejecucion `phase1-online-rubrics-medicine-full-dense-20260919-seed11`.

La relevancia del artefacto es acotada: no es un modelo base generalista, sino un experimento investigador intermedio (paso 55 de un entrenamiento RL) cuyo proposito es documentar la evolucion de una politica ajustada con recompensas de rubricas en el ambito medico. No hay informacion publica sobre su rendimiento, datos de entrenamiento detallados ni evaluaciones sistematicas, y la propia model card indica "Research use only".

Las horas de creacion y actualizacion son practicamente identicas (07:17:56 y 07:18:14 UTC del 28-12-2026), con 0 descargas y 0 likes, lo que sugiere un artifacto de investigacion recien subido y no curado. El repositorio ocupa 26,5 GB, consistente con un checkpoint BF16 unico mas los ficheros originales de veRL en el subdirectorio `original_checkpoint/`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507); detalles internos no disponibles |
| Parametros totales | 4.411.424.256 (segun metadatos del Hub, pesos completos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen3-4B-Instruct-2507 declara ventanas nativas de la familia Qwen3, pero no se documenta en este repositorio) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en BF16; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (campo `language` vacio; se asume herencia del modelo base, no documentado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); `original_checkpoint/` con ficheros nativos de veRL |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Libreria | transformers (`library_name: transformers`) |
| Pipeline | text-generation |
| Tamano del repositorio | 26,5 GB |
| Uso declarado | Research use only (segun model card) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint instruct de la familia Qwen3 de 4B parametros (`Qwen/Qwen3-4B-Instruct-2507`), que emplea una arquitectura transformer densa auto-regresiva con 4,41 miles de millones de parametros. No se introduce cambio arquitectonico conocido: el repositorio etiqueta los pesos como finetune del base_model indicado y conserva el formato estandar de la familia Qwen3, por lo que es cargable directamente con `transformers`. No hay informacion sobre configuraciones de RoPE, atencion, ni overrides respecto al modelo original.

El entrenamiento se realizo con veRL (framework de reinforcement learning para modelos de lenguaje), segun se deduce del nombre y de la existencia de `original_checkpoint/` con los ficheros nativos del entrenador. El run se identifica como `phase1-online-rubrics-medicine-full-dense-20260919-seed11`, lo que indica: (i) una fase 1 de entrenamiento, (ii) una metodologia de recompensas por rubricas online ("online rubrics") orientada a tareas medicas, (iii) un modelo denso ("full-dense"), (iv) fecha de inicio 2026-09-19 y (v) semilla 11. El checkpoint corresponde al paso 55. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF/DPO adicionales ni la funcion de recompensa exacta. No se documenta en la ficha ninguna innovacion tecnica (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto en un unico turno y conversacional (la ficha declara `text-generation` y `conversational` como tags; `conversational` se menciona en los metadatos del Hub aunque no aparecia explicitamente en el `pipeline_tag`).
- Razonamiento y respuestas orientadas a tareas medicas de acuerdo con la tematica del run (`rar-medicine`), sin evidencias publicas de evaluacion.
- Capacidad potencialmente heredada del modelo base Qwen3-4B-Instruct-2507 (generacion de codigo, matematicas, tool calling, seguimiento de instrucciones y modo "thinking"), pero no se documenta ni verifica para este checkpoint; debe considerarse "no disponible" a efectos praticos.
- Soporte multilingue: no documentado; el campo `language` esta vacio y solo se puede inferir herencia del modelo base.
- Sin capacidades declaradas de vision, audio, voz ni multimodalidad.
- No se documenta soporte explicito de function calling, agentes, ni multi-turno gestionado con estado; solo la marca conversacional.

## Casos de uso

- Experimentos de investigacion en RL con rubricas para dominio medico: el checkpoint permite reproducir o continuar la trayectoria de entrenamiento del run `phase1-online-rubrics-medicine-full-dense-20260919-seed11`, comparando la evolucion del paso 55 frente a checkpoints anteriores o al modelo base.
- Analisis de recompensas por rubricas en preguntas de medicina: sirve como politica para generar respuestas candidatas sobre las que un juez o sistema de rubricas puntua, en el marco de un pipeline de evaluacion offline.
- Punto de partida para ablaciones de curriculum: al ser un paso intermedio con semilla fija (seed 11), permite medir el efecto del paso 55 frente a checkpoints posteriores del mismo run.
- Generacion de datos sinteticos medicos para validacion de filtros o clasificadores: se pueden usar las salidas del modelo para construir conjuntos negativos/positivos en experimentos controlados de calidad de respuestas clinicas, siempre en entorno de investigacion.
- Comparacion de metodologias RL (rubricas online vs. basadas en preferencias humanas) cuando se empareje con checkpoints del mismo modelo base entrenados con otras tecnicas.
- Evaluacion de estabilidad de decodificacion en BF16 sobre el modelo Qwen3-4B-Instruct-2507: al publicarse en BF16 sin cuantizar, es util como referencia numerica frente a variantes cuantizadas del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay MMLU, HumanEval, GSM8K, MedQA, MedMCQA ni cualquier otra metrica reportada para este checkpoint, ni comparativa con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 9 GB para los pesos (4,41 x 10^9 parametros x 2 bytes) mas overhead de activaciones y KV-cache; estimado practico entre 10 y 14 GB para secuencias cortas y medias, dependiendo de la longitud de contexto efectiva (no documentada).
- GPU recomendadas: NVIDIA A100 (40/80GB), H100 y L40S para servir en BF16; tambien cabe en RTX 4090 (24GB) o RTX 3090 (24GB) con margen si no se exige contexto muy largo.
- Consumer GPU: si, en GPU con 16-24 GB (RTX 4080/4090/3090) en BF16; en GPUs de 8 GB seria necesario cuantizar a 8 bits o 4 bits (no se publican variantes pre-cuantizadas, habria que generarlas).
- Opciones de despliegue: `transformers` (libreria oficial declarada), `text-generation-inference` (tag `text-generation-inference` presente) y `endpoints_compatible` (metadato Hub). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI con cuantizacion.
- Latencia y throughput: no disponibles; al ser un 4B denso en BF16, los valores tipicos del modelo base (decenas de tokens/s por usuario en una GPU 24 GB) orientan la expectativa, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-055 | 4,41 B densos | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 (modelo base) | 4,41 B densos | no disponible en esta ficha (documentado en el card oficial) | no disponible en esta ficha | Apache 2.0 (segun Hub) | Hugging Face, ampliamente descargado |
| Qwen/Qwen3-4B (modelo preentrenado) | 4,41 B densos | no disponible en esta ficha | no disponible en esta ficha | Apache 2.0 (segun Hub) | Hugging Face |
| Otros checkpoints RL del mismo run `hyu-nlp-eva5` | 4,41 B densos | no disponible | no disponible | Apache 2.0 (presumible) | Hugging Face (no verificado) |

No hay datos publicos de rendimiento para comparar; la tabla se limita a disponibilidad y parametros.

## Limitaciones y advertencias

- Es un checkpoint intermedio del paso 55 de un run de RL, no un modelo final: no garantiza las propiedades del modelo base original y puede haber degradado capacidades generalistas o generado sesgos especificos del proceso de entrenamiento.
- Uso declarado "Research use only" en la model card: no se recomienda su despliegue en produccion ni como servicio sanitario real.
- Riesgo de alucinacion: un modelo de 4B ajustado en medicina puede producir recomendaciones clinicas plausibles pero falsas; no debe usarse para toma de decisiones medicas sin supervision profesional.
- Sesgos: no hay informes de sesgos, ni evaluacion de seguridad clinica, ni auditoria de datos; se desconocen sesgos por idioma, especialidad medica o demographicos.
- Contexto efectivo no documentado; el modelo base declara una ventana nativa de la familia Qwen3 pero este checkpoint no verifica su comportamiento en contextos largos tras el fine-tuning.
- Idiomas soportados no documentados; el campo `language` del Hub esta vacio. No se puede asegurar el rendimiento multilingue del modelo base.
- Licencia Apache 2.0 en el Hub, pero la model card indica "Research use only": existe una discrepancia que debe aclararse con el autor antes de cualquier uso comercial o clinico.
- Sin benchmarks publicados, sin auditoria de seguridad, sin version cuantizada oficial y con 0 descargas: es un artefacto de investigacion experimental, no estable ni validado.
- El repo ocupa 26,5 GB (BF16 completo mas el checkpoint veRL original): descarga y almacenamiento elevados para un modelo de 4B.

## Enlaces

- Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260919_rar-medicine_online_qwen3-4b_dense_impl-verl_s11_step-055
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- No se han encontrado otros enlaces (paper, blog, repositorio, demo) en la informacion proporcionada.
