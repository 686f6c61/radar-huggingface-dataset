# Hanlard/ProtScribe-RL-Stage1

## Resumen

ProtScribe-RL-Stage1 es el punto de control de la primera etapa de aprendizaje por refuerzo (RL condicionado a recuperación de conocimiento) del proyecto ProtScribe, un modelo de 9.000 millones de parámetros desarrollado por Hanlard que transforma una descripción en lenguaje natural de una función proteica deseada en una secuencia de aminoácidos válida. Se construye sobre el backbone multimodal Qwen3.5-9B y forma parte de la trayectoria de entrenamiento descrita en el preprint "Toward Bounded Recursive Self-Improvement in Protein Design" (bioRxiv, doi:10.64898/2026.12.01.770703).

El modelo resuelve el problema del diseño condicional de proteínas: dado un conjunto de descriptores funcionales en el vocabulario InterPro/GO (familias, dominios, superfamilias estructurales), genera una secuencia novel que satisface esos requisitos. Es relevante porque los autores publican cuatro checkpoints intermedios de la misma trayectoria (CPT, SFT, RL-Stage1, RL-Stage2) para que el efecto del currículo de entrenamiento pueda inspeccionarse etapa por etapa, y porque esta etapa concreta alcanza la mejor novedad de secuencia de la familia (34,01) y una recompensa funcional ProTrek de 23,74, superior a la del SFT (+8,82 puntos).

Arquitectura transformer densa de 9B parámetros en bf16, con contexto heredado de Qwen3.5-9B (longitud exacta no especificada en la información disponible), licencia Apache 2.0 y pesos en safetensors. Aunque el backbone es de tipo visión-lenguaje, solo la ruta de lenguaje está entrenada para el diseño de proteínas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa (backbone Qwen3.5-9B, `Qwen3_5ForConditionalGeneration`) |
| Parametros totales | 9.475.349.744 (~9,5B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3.5-9B) |
| Tipos de cuantizacion | No disponibles en la informacion proporcionada (pesos publicados en bf16) |
| Idiomas soportados | Ingles (segun metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, 18,9 GB en disco) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 9B parámetros inicializado desde Qwen3.5-9B, un checkpoint visión-lenguaje completo (`Qwen3_5ForConditionalGeneration`) del que solo se entrena la ruta de lenguaje para la tarea de diseño de proteínas. La carga debe hacerse con `AutoModelForImageTextToText` (o con vLLM usando `language_model_only=True`), ya que la clase text-only `AutoModelForCausalLM` no coincide con los prefijos de pesos almacenados.

La trayectoria de entrenamiento consta de cuatro etapas: preentrenamiento continuado sobre un corpus anotado automáticamente de ~60.000 millones de tokens, ajuste fino supervisado sobre diseños filtrados por verificador, RL condicionado a recuperación (esta etapa) y RL composicional que construye nuevos prompts a partir de los puntos de conocimiento que el checkpoint anterior todavía falla. En esta etapa, para cada punto de conocimiento el currículo recupera datos de entrenamiento relevantes y construye prompts de RL a partir de ellos, de modo que el modelo opera dentro de la distribución de recuperación. La recompensa la proporciona ProTrek, R(x, k), y la política se optimiza hacia una mayor fidelidad funcional. Esta release corresponde al paso 1.450 de la ejecución de Stage-1 (74k pasos de RL / 70k prompts en total según la Tabla 3 del paper).

## Capacidades

- Generación de secuencias de proteínas a partir de descripciones funcionales en vocabulario InterPro/GO (familias, dominios, superfamilias estructurales).
- Salida de una única secuencia de aminoácidos en mayúsculas, decodificada con temperatura 0,6 / top-p 0,95 y `max_tokens=2048`.
- Conversación de un solo turno (single-turn chat) mediante plantilla de chat incluida (`chat_template.jinja`).
- Generación de grupos de candidatos para cribado computacional posterior (plegamiento con ESMFold/AlphaFold, puntuación con ProTrek, filtrado por validez y novedad).
- Capacidades heredadas del backbone Qwen3.5-9B (visión-lenguaje) presentes en los pesos, aunque solo la ruta de lenguaje está entrenada para diseño de proteínas.
- Soporte de tool calling, agentes o modo thinking: no documentado para esta tarea en la información proporcionada (la plantilla de chat admite el parámetro `enable_thinking`, pero no se describe su uso para diseño de proteínas).
- Capacidades multilingües: limitadas al inglés según los metadatos del modelo.

## Casos de uso

- Diseño condicional de proteínas a partir de anotaciones funcionales: dado un conjunto de descriptores InterPro/GO, el modelo genera una secuencia novel que satisface esos requisitos; es el uso principal del checkpoint y para el que fue entrenado.
- Generación de grupos de candidatos para cribado downstream: producir diez candidatos por prompt (configuración de ProteinArena) y filtrarlos con ESMFold para pLDDT, ProTrek para función y un pipeline de anotación para recuperación InterPro.
- Investigación sobre bucles de entrenamiento fundamentados en verificadores: el checkpoint sirve para estudiar cómo una recompensa basada en un modelo (ProTrek) moldea la distribución de secuencias generadas y su novedad.
- Exploración de diversidad estructural: al priorizar novedad (34,01, la mejor de la familia), es adecuado para generar propuestas alejadas de secuencias conocidas antes de un cribado estructural.
- Análisis de currículos de RL en generación científica de secuencias: comparar este checkpoint con SFT y RL-Stage2 permite aislar el efecto de cada etapa sobre validez, pLDDT, recuperación InterPro y novedad.
- Prototipado de asistentes de diseño proteico en investigación académica: integrado en un pipeline que reciba descripciones funcionales y devuelva secuencias candidatas para revisión humana, sin uso experimental directo.

## Benchmarks y rendimiento

Datos de la model card (métricas de ProteinArena sobre 870 prompts, diez candidatos por prompt, temperatura 0,6 / top-p 0,95, `max_tokens=2048`):

| Modelo / etapa | Recompensa validacion ProTrek (x100) | SR | Rep5 | pLDDT | InterPro | Novedad |
|---|---|---|---|---|---|---|
| ProtScribe-CPT | +3,23 a +7,01 sobre base | 93,07 | 0,46 | 78,35 | 69,66 | 27,67 |
| ProtScribe-SFT | 14,92 | 100,00 | 0,56 | 77,69 | 78,11 | 29,29 |
| **ProtScribe-RL-Stage1** | **23,74** | 99,89 | 0,66 | 71,19 | 68,09 | **34,01** |
| ProtScribe-RL-Stage2 | 29,18 | ~99 validez | no disponible | 75,8 (grupo dificil) | no disponible | no disponible |
| Datos de laboratorio (referencia) | 28,44 | -- | -- | -- | -- | -- |
| Claude Opus 5 (0813) (referencia) | 25,24 | 79,89 | 1,12 | 76,23 | 75,90 | 34,05 |

Este checkpoint presenta la mejor novedad de la familia (34,01) y una ganancia de +8,82 puntos de recompensa funcional sobre SFT, a costa de un pLDDT más bajo (71,19) y menor recuperación InterPro que el checkpoint SFT.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: ~19 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomienda al menos 24 GB.
- GPU profesionales recomendadas: A100 (40/80 GB), H100, L40S; también válidas A10G o L4 para lotes pequeños con cuantización.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bf16 con `device_map="auto"` y lotes pequeños; en GPUs de 16 GB o menos sería necesaria cuantización (no se publican pesos cuantizados en el repo).
- Opciones de despliegue: transformers con `AutoModelForImageTextToText`; vLLM con `language_model_only=True` para servir. No se documentan pesos GGUF ni soporte de llama.cpp/Ollama en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Recompensa ProTrek (x100) | Novedad | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ProtScribe-RL-Stage1 | 9,5B | no disponible | 23,74 | 34,01 | Apache 2.0 | Hugging Face |
| ProtScribe-SFT | 9,5B (misma base) | no disponible | 14,92 | 29,29 | Apache 2.0 | Hugging Face |
| ProtScribe-RL-Stage2 | 9,5B (misma base) | no disponible | 29,18 | no disponible | Apache 2.0 | Hugging Face |
| Claude Opus 5 (0813) (referencia del paper) | no disponible | no disponible | 25,24 | 34,05 | propietaria | API |

La comparación con modelos de proteínas de otros desarrolladores (por ejemplo, modelos de lenguaje proteico específicos) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No apto para uso clínico, terapéutico, relevante para bioseguridad ni para uso en laboratorio húmedo sin revisión independiente; no sustituye la caracterización experimental.
- El modelo prioriza novedad sobre plausibilidad estructural: su pLDDT (71,19) es inferior al del checkpoint SFT (77,69) y su recuperación InterPro (68,09) también es menor, lo que indica que algunas secuencias generadas pueden plegar peor o no recuperar la función anotada.
- Riesgo de alucinación funcional: la recompensa proviene de un modelo (ProTrek), no de datos experimentales, por lo que el modelo puede explotar sesgos del verificador.
- Entrenado y evaluado en inglés y en el vocabulario InterPro/GO de los prompts de entrenamiento; el rendimiento fuera de esa distribución de descriptores no está caracterizado.
- Solo se entrena la ruta de lenguaje; las capacidades visión-lenguaje del backbone no están garantizadas ni documentadas para esta tarea.
- La licencia Apache 2.0 permite uso comercial, pero las restricciones de uso previsto (no clínico, no biosafety, no wet-lab sin revisión) deben respetarse como advertencia de responsabilidad.
- Es un checkpoint intermedio (paso 1.450 de Stage-1); para el mejor rendimiento de la familia, la model card remite a RL-Stage2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hanlard/ProtScribe-RL-Stage1
- Colección ProtScribe: https://huggingface.co/collections/Hanlard/protscribe-9b-protein-design-6b10f41faeef5d8f199d549d
- Checkpoint CPT: https://huggingface.co/Hanlard/ProtScribe-CPT
- Checkpoint SFT: https://huggingface.co/Hanlard/ProtScribe-SFT
- Checkpoint RL-Stage2: https://huggingface.co/Hanlard/ProtScribe-RL-Stage2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Preprint (bioRxiv): https://www.biorxiv.org/content/10.64898/2026.12.01.770703v1
- DOI del paper: https://doi.org/10.64898/2026.12.01.770703
