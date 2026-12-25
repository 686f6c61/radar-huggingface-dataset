# ecogpt/humanizer-v195b-nvfp4

## Resumen

EcoHuman-1 (`v195b-nvfp4`) es un ajuste fino de tipo "humanizador de escritura" (writing humanizer) derivado de `mistralai/Mistral-Large-Instruct-2411`, desarrollado por Karsten Palmer (@karsten-ml) para EcoGPT. Se trata de un Transformer denso de 122.600 millones de parametros (etiqueta `ecogpt/humanizer-v195b-nvfp4`) cuyo objetivo es reescribir borradores generados por IA para que suenen a escritura humana, evitando a la vez la invencion de hechos, la alteracion de cifras o nombres propios y la desviacion de longitud respecto al original.

La relevancia del modelo radica en su enfoque de "Fidelity-Stealth Trilemma": busca evadir detectores comerciales de texto IA (GPTZero, Pangram, etc.) sin sacrificar fidelidad factual ni estructura. Segun la model card, ha sido entrenado mediante un proceso de SFT puro con reinicio de profundidad, DPO acotado con divergencia KL, "souping" lineal de pesos y GRPO con recompensa dorada restringuida y emparejamiento exacto de longitud (1.041x). Todo ello se apoya en un estudio de 195 iteraciones, mas de 106.000 llamadas a APIs de detectores comerciales en vivo y una auditoria externa HumanizerEval de diciembre de 2026.

El lanzamiento es una version cuantizada con receta hibrida NVFP4 + FP8 (estilo Unsloth-Dynamic-2.0 para Blackwell), que ocupa 79,64 GiB en disco, aproximadamente 3,08 veces mas compacta que BF16 en base decimal. Requiere vLLM 0.29.0 o superior sobre hardware Blackwell y un formato de prompt exacto sin bloque de sistema (sin "Le Chat") para reproducir los resultados certificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (no MoE) |
| Parametros totales | 122,6B declarados en la model card; metadatos del Hub: 79.274.520.576 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 4096 tokens en la configuracion de vLLM recomendada; longitud nativa del modelo base: no disponible en la informacion |
| Tipos de cuantizacion | NVFP4 + FP8 hibrido (compressed-tensors, PTQ; etiqueta "8-bit") |
| Idiomas soportados | Ingles |
| Licencia | "other" / MRL (modelo base: Mistral Research License) |
| Formato de pesos | safetensors (compressed-tensors) |
| Tamano del repositorio | 85,5 GB (79,64 GiB en disco segun la model card) |
| Modelo base | mistralai/Mistral-Large-Instruct-2411 |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un Transformer denso estandar, no Mixture-of-Experts, y todos sus parametros (122,6B segun la model card) se activan en cada paso. Hereda la arquitectura de Mistral-Large-Instruct-2411, con la peculiaridad de haber recibido un ajuste fino especifico orientado a la tarea de "humanizacion" de texto, que no es una tarea generativa abierta sino una transformacion controlada con restricciones duras de fidelidad y longitud.

El entrenamiento combino varias fases segun la model card: un "depth reset" con SFT puro sobre 1.997 ejemplos `[INST]`, un DPO acotado con penalizacion KL, una mezcla de pesos lineal (weight souping) entre checkpoints intermedios (`v191s1`) y una fase final de GRPO con recompensa dorada restringuida (`Constrained-Gold GRPO`, 297 grupos / 1.336 rollouts) que logra un emparejamiento de longitud dorado/negativo de 1,041x. Esto ultimo esta disenado para evitar que el modelo alargue o acorte artificialmente las reescrituras. El dataset de entrenamiento se construyo a partir de mas de 106.000 llamadas a detectores comerciales en vivo (104.749 validas de GPTZero 5.0b, 1.344 validas de Pangram 4.1), 257 comparativas Morph Prism fuera de muestra, 59.822 auditorias con citas verificadas de `openai/gpt-4.1` y 373 peticiones en vivo a servidores.

La cuantizacion hibrida NVFP4+FP8 es una compresion post-entrenamiento (PTQ) de precision mixta, orientada a hardware Blackwell (FP4 nativo en las capas adecuadas, FP8 en el resto). Segun la model card, el modelo fue entrenado con RL sobre una unica plantilla `[INST]` exacta sin system prompt, por lo que cualquier variacion del formato de prompt lo lleva fuera de distribucion y degrada sus tasas de evasion de detectores y su fidelidad.

## Capacidades

- Generacion de texto en ingles, orientada especificamente a la reescritura de estilo y voz (humanizacion).
- Conservacion de hechos, nombres propios, cifras, fechas, citas directas, URLs, placeholders y encabezados durante la reescritura, segun las instrucciones del prompt de entrenamiento.
- Mantenimiento de la estructura de parrafos, listas numeradas y vinetas originales.
- Control de longitud aproximada: el modelo fue entrenado para permanecer cerca de la longitud del borrador original (emparejamiento 1,041x en GRPO).
- Respeto de "hedges" y salvaguardas verbatim (por ejemplo, advertencias o matices prudenciales).
- No soporta, segun la informacion disponible: tool calling, function calling, razonamiento de multiples pasos como agente, vision, audio, ni capacidades multilingues.
- Comportamiento diferente del modelo base: no se debe usar con el system prompt "Le Chat" de Mistral-Large-Instruct, ni con prompts genericos de reescritura.

## Casos de uso

- Humanizacion de borradores de marketing: el modelo reescribe copy generado por IA manteniendo claims, cifras y nombres de producto verbatim para reducir la senal estadistica de texto sintetico.
- Edicion de articulos periodisticos asistida: se puede pasar un borrador generado por IA y obtener una reescritura con voz mas natural preservando citas directas, fechas y atribuciones.
- Preparacion de contenido para plataformas que penalizan texto IA (blogs, foros, newsletters): la reescritura mantiene la estructura y la longitud esperada para cumplir con los requisitos editoriales.
- Email y comunicaciones internas: reescribir borradores generados por IA para una audiencia concreta manteniendo remitentes, plazos y acciones solicitadas.
- Limpieza de resumenes y notas generadas por IA en flujos de productividad: el modelo conserva vinetas numeradas y hechos, y reduce marcas estilisticas tipicas.
- Normalizacion de voz editorial: aplicar un estilo coherente a textos generados por distintos modelos mediante una unica llamada al humanizador.
- Deteccion de infracciones en contenido intermedio: combinado con el detector emparejado EcoSlop-9B, sirve para evaluar en pipelines de confianza si un texto producido por el modelo sigue siendo detectable.

## Benchmarks y rendimiento

No se han publicado resultados tabulares de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card menciona evidencia empírica agregada (estudio de 195 iteraciones, 106.100 llamadas a APIs de detectores, 257 comparaciones Morph Prism fuera de muestra, 59.822 auditorias con citas, 373 peticiones en vivo y la auditoria externa HumanizerEval de diciembre de 2026 con 24 herramientas, 7 detectores y 1.200 reescrituras), pero no reporta numeros concretos de tasas de evasion o fidelidad en la informacion proporcionada. Consulte el informe tecnico en Zenodo (DOI 10.5281/zenodo.25583100) para las cifras detalladas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 80-85 GB en disco para los pesos en NVFP4+FP8; con overhead de activaciones y cache KV a 4096 tokens, se requieren del orden de 90-100 GB de VRAM (la model card recomienda `--gpu-memory-utilization 0.90`).
- GPUs compatibles: hardware NVIDIA Blackwell (por ejemplo, series B200/GB200) por el uso de NVFP4 nativo. En GPUs Hopper (H100/H200) el modelo no puede ejecutarse en su configuracion NVFP4 de forma nativa; en consumer GPUs de 24 GB (RTX 4090) no cabe en absoluto.
- Tamano de paralelismo: la model card propone `--tensor-parallel-size 1` en una GPU Blackwell; en configuraciones multi-GPU se puede aumentar tensor-parallel, aunque no se especifica cuantas GPUs requiere el modelo completo.
- Opciones de despliegue: vLLM >= 0.29.0 sobre Blackwell (via `compressed-tensors`), con `--enable-prefix-caching` y `--generation-config vllm`. No se mencionan llama.cpp, Ollama, TGI ni otras alternativas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| EcoHuman-1 (`ecogpt/humanizer-v195b-nvfp4`) | 122,6B densos | Hasta 4096 en la config recomendada | MRL / other | Hugging Face | Cuantizacion hibrida NVFP4+FP8 para Blackwell, orientado a humanizacion |
| Mistral-Large-Instruct-2411 (modelo base) | ~123B densos | No disponible en la informacion | Mistral Research License | Hugging Face | Modelo generalista; no esta entrenado para reescritura controlada con restricciones de fidelidad |
| EcoSlop-9B (`ecogpt/dualdet-v3-9b`) | 9B (segun nombre) | No disponible | EcoGPT Attribution License v1.0 | Hugging Face | Detector emparejado, no un humanizador equivalente |
| Otros humanizadores comerciales (GPTZero, Pangram, StealthGPT) | No disponibles | No disponibles | Servicio propietario | APIs de pago | No son open-weights; se usaron como referencia de evaluacion en el estudio |

## Limitaciones y advertencias

- Sesgo de dominio: el modelo esta entrenado y evaluado sobre la tarea especifica de reescritura y sobre un formato de prompt concreto. Fuera de ese formato, las tasas de evasion de detectores y la fidelidad caen significativamente (afirmacion explicita de la model card).
- Riesgo de alucinacion: aunque el prompt de entrenamiento exige conservar hechos, cifras y citas verbatim, el modelo es un Transformer generativo y no hay garantia formal de cero invenciones. Las auditorias con citas verificadas (59.822) sugieren un control razonable, pero no constituyen una garantia absoluta.
- Dependencia de hardware Blackwell: la cuantizacion NVFP4+FP8 no es portable a GPUs mas antiguas sin degradar el rendimiento o requerir recuantizacion; el tamaño total (~80 GB) excluye su uso en GPUs de consumo.
- Restricciones de licencia: la licencia es "MRL" (Mistral Research License) heredada del modelo base. Para uso comercial en produccion sera necesario revisar el archivo LICENSE del repositorio y los terminos de Mistral; no se detalla en la informacion si el fine-tune hereda plenamente las restricciones.
- Contexto limitado: 4096 tokens en la configuracion recomendada. Textos largos deben dividirse, lo que puede afectar a la coherencia global.
- Idioma unico: solo ingles; no hay soporte multilingue declarado.
- Dependencia de un formato de prompt exacto: usar `[INST] {INST_PARA}\n\n{draft}[/INST] ` (con espacio final) y los parametros de muestreo certificados (temperature 1.02, top_p 0.96, min_p 0.020, presence_penalty 0.09, stop `[INST]` y `</s>`). Cualquier desviacion invalida la calibracion.
- No es un modelo de proposito general: no se debe usar para razonamiento, codigo, matemáticas, agentes ni tool calling; el modelo base si lo permitia, pero el ajuste lo orienta casi exclusivamente a la reescritura.
- Uso etico: el proposito de evadir detectores comerciales puede entrar en conflicto con politicas academicas o editoriales. La model card no discute las implicaciones eticas; el juicio de uso es responsabilidad del integrador.
- No se han publicado cifras independientes validadas de rendimiento (benchmarks) fuera del propio estudio del autor y de la auditoria HumanizerEval citada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ecogpt/humanizer-v195b-nvfp4
- Informe tecnico (preprint Zenodo): https://doi.org/10.5281/zenodo.25583100
- Repositorio de codigo y figuras: https://github.com/kbdevs/research
- Detector emparejado EcoSlop-9B: https://huggingface.co/ecogpt/dualdet-v3-9b
- Perfil del autor: https://huggingface.co/karsten-ml
- EcoGPT (web): https://ecogpt.com/
- EcoGPT (version francesa): https://ecogpt.com/fr
- EcoGPT Carbon / huella de IA: https://www.ecogpt.co/
- Sobre EcoGPT Carbon: https://www.ecogpt.co/about
- GPT personalizado EcoGPT: https://chatgpt.com/g/g-674bac0e16e48191a362554505928abe-ecogpt
