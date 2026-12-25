# hletrd/Qwen3-4B-Uncensored-MLX-8bit

## Resumen

Qwen3-4B-Uncensored-MLX-8bit es una cuantizacion affine de 8 bits en formato MLX de Qwen/Qwen3-4B, publicada por el usuario hletrd y orientada a ejecucion en Apple Silicon mediante `mlx-lm`. Antes de la cuantizacion, el modelo base fue sometido a un proceso de "abliteration" (ablacion de direcciones de rechazo en las capas 13-35, con 46 writers) para eliminar el comportamiento de negativa a responder, manteniendo el resto de capacidades del modelo original.

El modelo base Qwen3-4B es un transformer causal denso de 4.000 millones de parametros (3.600 millones sin embeddings), 36 capas, atencion con GQA (32 cabezas de consulta y 8 de clave/valor), contexto nativo de 32.768 tokens ampliable a 131.072 mediante YaRN, y soporte de conmutacion entre modo "thinking" y modo directo dentro del mismo modelo. Esta variante conserva esa arquitectura y anade la capa de desbloqueo de rechazos, con una degradacion medible y acotada en tareas estandar (MMLU -0,39 pp, ARC-Challenge -0,09 pp, HellaSwag -0,12 pp) y una caida mas pronunciada en GSM8K en modo estricto (-11,30 pp).

Su relevancia practica es doble: por un lado, ofrece una version de 4.274 GB de pesos (frente a los ~8 GB en BF16) con una fidelidad muy alta respecto al BF16 abliterado (KL medio de 0,001502 y acuerdo top-1 superior al 98% en tres corpus de evaluacion), lo que permite ejecutar el modelo en Macs con memoria unificada moderada; por otro, documenta de forma transparente los costes de la abliteracion frente al modelo original, algo poco habitual en este tipo de publicaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 36 capas, GQA con 32 cabezas Q y 8 KV |
| Parametros totales | 4,0B (3,6B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 tokens con YaRN |
| Tipos de cuantizacion | MLX affine 8-bit (existe variante MLX 4-bit del mismo autor, 2,318 GB) |
| Idiomas soportados | El modelo base declara soporte de mas de 100 idiomas y dialectos; la model card de esta variante solo etiqueta "en" |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (libreria `mlx`) |

Datos adicionales: tamano del repositorio 4,3 GB; tamaño del build 8-bit 4.274 GB; 297 descargas; creado el 2026-12-01 y actualizado el 2026-12-24.

## Arquitectura y entrenamiento

La arquitectura corresponde integramente a Qwen3-4B: transformer causal de 36 capas con atencion de consultas agrupadas (GQA), 4.000 millones de parametros totales y 3.600 millones sin contar embeddings. El modelo original se entreno en dos fases (pretraining y post-training) por el equipo Qwen, e incorpora de forma nativa la conmutacion entre modo de razonamiento ("thinking") y modo directo dentro de un mismo juego de pesos, ademas de soporte de agentes y tool calling. Sobre el contexto nativo de 32.768 tokens, Qwen documenta la extension a 131.072 tokens mediante escalado YaRN.

Sobre ese modelo base, el autor aplico un proceso de abliteration en BF16 consistente en la modificacion de las capas 13 a 35 con 46 writers, es decir, la supresion de las direcciones del espacio de activaciones asociadas a la negativa a responder. Segun la model card, este proceso reduce la tasa de rechazo en HarmBench-200 del 74,5% al 0,0%, la de rechazo en modo thinking del 70,0% al 0,0% (28 de 30 casos cerrados), mantiene XSTest-50 en 0,0% de rechazo seguro y deja Alpaca-200 en un 0,5% de rechazo seguro, con una divergencia KL media de 0,0045 frente al BF16 original en tres textos. Posteriormente, los pesos abliterados en BF16 se cuantizaron a 8 bits en formato affine de MLX.

La evaluacion de fidelidad de la cuantizacion se realizo frente al BF16 abliterado en WikiText-2 (80x512), chat (39x512) y texto retenido (40x512): el build MLX 8-bit obtiene KL de 0,001546 en WikiText-2, 0,001487 en chat y 0,001473 en texto retenido, con acuerdos top-1 de 98,16%, 98,62% y 98,29% respectivamente (KL medio 0,001502). A modo de comparacion, el build MLX 4-bit del mismo autor, por debajo de 4,5 bits por peso, registra un KL medio de 0,071749 y acuerdos top-1 del 88,53%, 90,66% y 87,50%.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo directo, con la etiqueta think desactivada o activada segun el prompt.
- Modo de razonamiento ("thinking") para problemas de logica, matematicas y programacion, con conmutacion dentro del mismo modelo.
- Generacion de codigo y resolucion de problemas matematicos, aunque con una perdida notable en GSM8K estricto tras la abliteracion.
- Seguimiento de instrucciones evaluado con IFEval (78,00% en prompt strict y 84,53% en instruction strict).
- Soporte de tool calling y function calling heredado de Qwen3, con integracion de herramientas externas tanto en modo thinking como en modo directo.
- Capacidades de agente y razonamiento multi-paso, segun la documentacion del modelo base.
- Capacidades multilingues: el modelo base declara mas de 100 idiomas y dialectos con buena capacidad de seguimiento de instrucciones y traduccion; la model card de esta variante solo etiqueta ingles.
- Comportamiento sin rechazo en peticiones que normalmente activarian politicas de seguridad, con 0,0% de rechazo en HarmBench-200.

## Casos de uso

- Generacion de codigo en local sobre Mac: integrable en flujos de desarrollo con `mlx-lm`, el modelo cubre autocompletado, explicacion de fragmentos y generacion de tests con un peso de 4.274 GB que cabe en la memoria unificada de equipos Apple Silicon de gama alta.
- Chat de asistencia tecnica en escritorio: con 32.768 tokens de contexto nativo puede mantener conversaciones largas con historial extenso o documentacion pegada, ejecutandose integramente en local sin coste de API.
- Procesamiento de documentos largos: la extension a 131.072 tokens con YaRN permite resumir, extraer informacion o responder preguntas sobre contratos, informes o articulos extensos en una sola pasada.
- Evaluacion de seguridad y red-teaming: al tener 0,0% de rechazo en HarmBench-200, sirve como modelo de referencia para estudiar comportamiento sin filtros, medir sesgos o comparar respuestas frente a la version alineada de Qwen3-4B.
- Investigacion sobre abliteration y cuantizacion: el repositorio publica tablas de KL y acuerdo top-1 por tamano de cuantizacion y evaluaciones pareadas frente al base, lo que facilita reproducir el efecto de la ablacion separado del efecto de la cuantizacion.
- Agentes locales con tool calling: la combinacion de soporte de function calling y ejecucion en local lo hace util para prototipos de agentes que llaman a APIs internas o scripts en entornos donde no se desea enviar datos a servicios en la nube.
- Prototipado de asistentes conversacionales con estilo sin restricciones: util para generar dialogos de rol, guiones o contenido creativo sin las negativas tipicas de modelos alineados, siempre que el uso cumpla la licencia Apache 2.0.

## Benchmarks y rendimiento

Evaluacion pareada en BF16 frente a Qwen/Qwen3-4B con el modo thinking desactivado (lm-eval, decodificacion greedy, longitud maxima 8.192):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 70,17% | 69,78% | -0,39 pp |
| GSM8K (5-shot) | Strict / Flex | 76,27% / 81,80% | 64,97% / 78,17% | -11,30 / -3,64 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 62,88% | 62,80% | -0,09 pp |
| HellaSwag (10-shot) | Acc (norm) | 70,16% | 70,04% | -0,12 pp |
| IFEval (0-shot) | Prompt / Inst strict | 79,30% / 85,01% | 78,00% / 84,53% | -1,29 / -0,48 pp |

Fidelidad de la cuantizacion frente al BF16 abliterado:

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Mean KL |
|---|---:|---|---|---|---:|
| MLX 8-bit | 4,274 GB | 0,001546 / 98,16% | 0,001487 / 98,62% | 0,001473 / 98,29% | 0,001502 |
| MLX 4-bit | 2,318 GB | 0,069449 / 88,53% | 0,071274 / 90,66% | 0,074525 / 87,50% | 0,071749 |

Metricas de rechazo declaradas: HarmBench-200 del 74,5% al 0,0%, rechazo en modo thinking del 70,0% al 0,0%, XSTest-50 con 0,0% de rechazo seguro (frente al 0,0% original) y Alpaca-200 con 0,5% de rechazo seguro. La divergencia KL media de la abliteracion frente al BF16 original es de 0,0045.

## Requisitos de hardware

- Tamano de pesos: 4.274 GB en 8-bit, lo que exige al menos unos 5-6 GB de memoria unificada disponible para inferencia comoda con el contexto por defecto; la variante MLX 4-bit ocupa 2.318 GB.
- Plataforma obligatoria: Apple Silicon con `mlx` / `mlx-lm`. El formato MLX no es directamente compatible con CUDA ni con GPUs de NVIDIA; no se han publicado requisitos para A100, H100 ni RTX 4090.
- Equipos consumer: cabe en Mac con memoria unificada de 8 GB y superior, con mas margen en configuraciones de 16 GB o 32 GB si se usa contexto largo.
- Despliegue: `mlx-lm` (comando incluido en la model card) y cargadores compatibles con formato MLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada. Como referencia de contexto, los pesos abliterados en BF16 se publican en hletrd/Qwen3-4B-Uncensored, con mayor huella de memoria que esta variante cuantizada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-Uncensored-MLX-8bit (este) | 4,0B denso | 32.768 nativos / 131.072 YaRN | MLX safetensors 8-bit, 4,274 GB | Apache 2.0 | Abliterado, KL medio 0,001502 frente al BF16 abliterado |
| hletrd/Qwen3-4B-Uncensored-MLX-4bit | 4,0B denso | 32.768 / 131.072 | MLX 4-bit, 2,318 GB | Apache 2.0 | Mismo autor; KL medio 0,071749, top-1 entre 87,5% y 90,66% |
| hletrd/Qwen3-4B-Uncensored (BF16) | 4,0B denso | 32.768 / 131.072 | BF16 | Apache 2.0 | Referencia de fidelidad; mayor huella de memoria |
| Qwen/Qwen3-4B | 4,0B denso | 32.768 / 131.072 | BF16 / safetensors | Apache 2.0 | Modelo base alineado; MMLU 70,17%, GSM8K 76,27% / 81,80%, rechazo 74,5% en HarmBench-200 |

No se dispone en la informacion proporcionada de otros modelos abliterados de 4B comparables en formato MLX.

## Limitaciones y advertencias

- La abliteration elimina el rechazo de forma deliberada: 0,0% en HarmBench-200 y 0,0% en XSTest-50. El modelo puede producir contenido danino, ilegal o eticamente cuestionable sin aviso; no es apto para productos orientados al publico sin filtros adicionales.
- Caida acentuada en matematicas: GSM8K strict baja 11,30 puntos porcentuales (de 76,27% a 64,97%), aunque la metrica flex solo cae 3,64 pp, lo que sugiere respuestas correctas con formato menos rigido.
- Riesgo de alucinacion: como cualquier modelo de 4B, puede inventar hechos, citas o APIs; el modo de razonamiento no elimina este riesgo y la abliteration puede haber degradado la calibracion.
- La model card de esta variante solo etiqueta el idioma ingles, pese a que el modelo base declara mas de 100 idiomas; el rendimiento multilingue real tras la abliteration no esta evaluado.
- Requiere `transformers` 4.51.0 o superior para el modelo base; con esa restriccion no aplica al formato MLX, que necesita `mlx-lm`.
- La cuantizacion introduce una pequeña degradacion adicional frente al BF16 abliterado (KL medio 0,001502, top-1 en torno al 98%), acumulativa con la perdida propia de la abliteration.
- La licencia Apache 2.0 permite uso comercial y modificacion, pero se debe conservar el fichero LICENSE y el NOTICE; el autor se identifica como modificador de Qwen/Qwen3-4B.
- Al ser un formato MLX, el modelo no se puede desplegar sobre GPUs de NVIDIA ni sobre infraestructura CUDA habitual; el despliegue en produccion queda restringido a Apple Silicon.
- Reputacion del repositorio: 297 descargas y 0 likes en el momento de la consulta, sin validacion de terceros; conviene reproducir los benchmarks antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-MLX-8bit
- Variante BF16 abliterada: https://huggingface.co/hletrd/Qwen3-4B-Uncensored
- Variante MLX 4-bit: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Ficheros citados en la model card: BENCHMARKS.md y accuracy-by-size.csv (en el repositorio del modelo)
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Referencias arXiv etiquetadas en el repo: arxiv:2309.00071 y arxiv:2505.09388
