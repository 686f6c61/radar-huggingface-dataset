# Jesus096/Qwen3-0.6B-heretic-abliterated-uncensored

## Resumen

Qwen3-0.6B-heretic-abliterated-uncensored es una variante "abliterada" (sin rechazos) del modelo denso Qwen3-0.6B de Alibaba, publicada por el usuario Jesus096 en Hugging Face con fecha de creacion 27 de diciembre de 2026. El proceso de abliteracion se realizo con la herramienta Heretic v1.0.1, que elimina la direccion de rechazo del modelo mediante busqueda iterativa de configuraciones, priorizando una baja divergencia KL para preservar las capacidades originales.

El modelo conserva la arquitectura y el tamano del Qwen3-0.6B base, con 596.049.920 parametros totales (aproximadamente 0,6 mil millones) y un contexto indicado de 40k tokens sin RoPE adicional. Segun la model card, la tasa de rechazo se redujo de 49/100 en el modelo original a 6/100 tras la abliteracion, con una divergencia KL de 0.00 (calificada como "perfect" por el autor). Es relevante para desarrolladores que necesitan un modelo pequeno, desplegable en hardware muy modesto, y que no aplique filtros de rechazo en tareas creativas o generacion de contenido sensible.

El repositorio ocupa 1,2 GB y se distribuye en formato safetensors para la libreria transformers. La licencia, los idiomas soportados y los detalles de entrenamiento no estan documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformers denso (base: Qwen/Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 40.000 tokens (indicado en la model card, sin RoPE adicional) |
| Tipos de cuantizacion | No disponible en este repositorio (solo safetensors); la model card menciona soporte generico para GGUF/EXL2/AWQ/GPTQ/HQQ mediante repositorios de origen del autor del texto citado |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura transformer densa de Qwen3-0.6B, con 596 millones de parametros y un contexto de 40.000 tokens segun la model card. No se proporcionan datos sobre el numero de tokens de entrenamiento original ni sobre la composicion del dataset del modelo base.

Sobre el modelo base se aplico una abliteracion con Heretic v1.0.1, una herramienta que busca iterativamente la configuracion optima de eliminacion de la direccion de rechazo evaluando dos metricas: la divergencia KL respecto al estado original (para medir el dano al modelo) y la tasa de rechazo (para medir el grado de censura). Segun la model card, se obtuvieron 6/100 rechazos y una divergencia KL de 0.00, partiendo de 49/100 rechazos en el Qwen3-0.6B original. La model card advierte que una tasa de rechazo mas baja tiene como efecto secundario la mejora general del comportamiento, y que priorizar una KL baja evita el "danado cerebral" del modelo frente a optimizar unicamente la tasa de rechazo.

No hay informacion disponible sobre RLHF, DPO, datos especificos de post-entrenamiento ni innovaciones tecnicas adicionales.

## Capacidades

- Generacion de texto en modo conversacional, segun los tags y el pipeline declarado (`text-generation`).
- Capacidad de razonamiento y generacion general heredada del Qwen3-0.6B base, aunque no documentada explicitamente en la model card.
- Ausencia de rechazos en la mayoria de solicitudes (6/100 segun la model card), lo que permite generar contenido creativo o sensible.
- Generacion de contenido explicito o con lenguaje soez, aunque la model card advierte que en algunos casos requiere instrucciones adicionales ("usar estas palabras", "usa slang") para alcanzar el nivel esperado, porque el modo por defecto tiende a ser "tame".
- Compatibilidad con endpoints (tag `endpoints_compatible`) y text-generation-inference.
- No se documentan capacidades de tool calling, vision, audio ni modo thinking.

## Casos de uso

- Generacion creativa sin filtros (ficcion, guiones, terror, erotica): el modelo no aplica rechazos en la mayoria de prompts, lo que permite escribir escenas explicitas o violentas sin bloqueos; requiere indicar explicitamente el tono o vocabulario deseado para maximizar el resultado.
- Uso en entornos de bajos recursos (Raspberry Pi, portatil sin GPU, CPU): con 596 millones de parametros, el modelo cabe en 1-2 GB en cuantizaciones de 4 bits, lo que lo hace viable para prototipos y demos locales.
- Fine-tuning ligero e investigacion sobre alineacion: al ser un modelo abliterado con KL 0.00, sirve como base para estudiar los efectos de la eliminacion de la direccion de rechazo en modelos pequenos sin degradar el rendimiento.
- Chat y roleplay con personajes sin restricciones: la model card sugiere ajustes de muestreo (Smoothing_factor 1.5, rep pen 1.1-1.15) para mayor fluidez en conversaciones largas de rol.
- Generacion de texto en lote para datasets sinteticos: su tamano reducido permite procesar grandes volumenes de prompts en CPU o en una sola GPU consumer, con la ventaja de no filtrar tematicas por politicas de seguridad.
- Juguete educativo para estudiar tecnicas de abliteracion: el repositorio permite reproducir el flujo de Heretic sobre un modelo pequeno y comparar la tasa de rechazo y KL antes y despues del proceso.
- Asistentes conversacionales de nicho donde el rechazo del modelo base resulta molesto (escritura de ficcion adulta, generacion de insultos, humor negro): el modelo responde sin bloqueos, siempre con instrucciones de estilo adecuadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica metrica proporcionada por la model card es la tasa de rechazo y la divergencia KL:

| Metrica | Qwen3-0.6B original | Qwen3-0.6B-heretic-abliterated-uncensored |
|---|---|---|
| Refusal rate | 49/100 | 6/100 |
| KL divergence | — | 0.00 ("perfect" segun el autor) |

## Requisitos de hardware

- VRAM estimada: alrededor de 1,2 GB en precisión completa (fp16/bf16, 596M parametros); aproximadamente 300-500 MB en cuantizacion de 4 bits, aunque el repositorio solo contiene safetensors.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM (GTX 1050 Ti, RTX 3050, RTX 2060, etc.); tambien A100, H100 o L4 para despliegues con batching.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna; tambien en CPU.
- Opciones de despliegue: transformers (formato nativo), vLLM, TGI (`text-generation-inference`, tag presente), llama.cpp y Ollama requieren convertir a GGUF (no incluido en el repo, aunque la model card hace referencia a GGUF del autor del texto). La model card menciona KoboldCpp, oobabooga/text-generation-webui y Silly Tavern para uso conversacional.
- Latencia y throughput: no disponibles. Con 596M parametros en GPU consumer se espera decenas de tokens por segundo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado de rechazos | Disponibilidad |
|---|---|---|---|---|
| Qwen3-0.6B (base) | 596M | 40k (segun model card) | No disponible en este repo | 49/100 (segun model card) | Hugging Face oficial |
| Qwen3-0.6B-heretic-abliterated-uncensored | 596M | 40k (segun model card) | No disponible | 6/100 (segun model card) | Hugging Face (Jesus096) |
| Otros modelos abliterados de 0.5-1B (p. ej. variantes de Gemma/Llama) | ~0.5-1B | Variable | Variable | Variable | No disponible en la informacion |

No se dispone de datos de benchmarks comparativos entre el modelo abliterado y el Qwen3-0.6B original, por lo que no es posible afirmar diferencias de rendimiento en tareas estandarizadas.

## Limitaciones y advertencias

- La licencia no esta indicada en el repositorio; antes de usar en produccion conviene verificar la licencia del modelo base Qwen3-0.6B en el repositorio original (Qwen/Qwen3-0.6B) y consultar al autor del repo.
- El modelo esta abliterado: se han eliminado los mecanismos de rechazo, lo que implica mayor riesgo de generar contenido danino, ofensivo o inapropiado sin advertencia.
- Divergencia KL 0.00 declarada por el autor, pero no hay verificacion independiente ni benchmarks que confirmen que no se ha degradado el rendimiento del modelo base.
- Al ser un modelo de 0.6B parametros, la capacidad de razonamiento, conocimiento factual y seguimiento de instrucciones complejas es limitada en comparacion con modelos mayores; riesgo de alucinacion alto en tareas factuales.
- La model card advierte que, sin instrucciones adicionales, el modelo tiende a producir contenido "bland" (soso) incluso sin rechazar; requiere prompts con directrices explicitas para alcanzar niveles de intensidad altos.
- Contenido de la model card incluye enlaces promocionales y referencias a otros modelos del mismo autor del texto (DavidAU); no todos los recursos mencionados aplican directamente a este repositorio.
- No hay informacion sobre sesgos especificos del modelo abliterado frente al original.
- El contexto de 40k proviene de la model card, pero no se detalla la metodologia de evaluacion ni si se ha verificado en este repositorio en concreto.
- El ID del repositorio y las descargas/likes (0) indican un modelo nuevo y sin validacion comunitaria; usar con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jesus096/Qwen3-0.6B-heretic-abliterated-uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio de Heretic (herramienta de abliteracion): https://github.com/p-e-w/heretic
- Documentacion de gestion de expertos MoE citada en la model card (no aplica a este modelo denso): https://huggingface.co/DavidAU/How-To-Set-and-Manage-MOE-Mix-of-Experts-Model-Activation-of-Experts
- Guia de parametros de muestreo citada en la model card: https://huggingface.co/DavidAU/Maximizing-Model-Performance-All-Quants-Types-And-Full-Precision-by-Samplers_Parameters
- Coleccion de archivos fuente del autor del texto de la model card: https://huggingface.co/collections/DavidAU/d-au-source-files-for-gguf-exl2-awq-gptq-hqq-etc-etc-66b55cb8ba25f914cbf210be
