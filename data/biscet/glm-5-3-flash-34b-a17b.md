# biscet/GLM-5.3-Flash-34B-A17B

## Resumen

GLM-5.3-Flash-34B-A17B es un modelo de lenguaje de tipo mixture-of-experts (MoE) publicado por el desarrollador independiente Egor Prokhorov (biscet) como un experimento de compresión sobre el backbone de texto de Z.ai GLM-5.3-Flash. No es un modelo entrenado desde cero, sino un derivado podado: parte de los pesos del GLM-5.3-Flash original y aplica poda estructurada de expertos mediante REAP (expert saliency), conservando 24 de los 288 expertos enrutados en cada una de las 42 capas MoE. El resultado son 34.240 millones de parámetros totales, con unos 17.330 millones activos por token bajo un enrutamiento top-8.

El modelo se distribuye como un único fichero GGUF en cuantización Q5_K_M de 23,36 GiB, pensado para inferencia local con llama.cpp mediante la arquitectura `glm5-next`. Incorpora además tres transferencias de pesos (merges de LoRA y donantes: AZ con α=1, Geo3K con c=1 y RCO con c=1) sobre el modelo podado, con el objetivo declarado de estudiar cómo afectan la poda de expertos y las transferencias selectivas de pesos al razonamiento, el seguimiento de instrucciones y la finalización de respuestas.

Es relevante ahora porque documenta de forma transparente un pipeline de compresión agresiva sobre un MoE grande y porque su propia model card advierte de fallos conocidos: bucles de repetición, respuestas truncadas por límite de tokens y errores en tareas simples. En las pruebas del autor, solo 8 de 44 respuestas fueron correctas y completas, con 20 de 45 respuestas entrando en bucle. Se trata, por tanto, de una publicación experimental y de comunidad, no de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (backbone de texto de GLM-5.3-Flash), arquitectura GGUF `glm5-next`; atención híbrida KDA y KPool-DSA, hyper-conexiones con restricción de variedad (mHC) y capas MoE |
| Parametros totales | 34.242.727.918 (34,24 mil millones) |
| Parametros activos | Aproximadamente 17,33 mil millones con enrutamiento top-8, incluyendo pesos no enrutados |
| Longitud de contexto | 8.192 tokens en la configuración de evaluación reportada; no se especifica un máximo arquitectónico distinto |
| Tipos de cuantizacion | Q5_K_M (5 bits); el repositorio solo distribuye esta cuantización |
| Idiomas soportados | Ruso (ru) e inglés (en) |
| Licencia | MIT (con aviso de copyright original de Z.ai) |
| Formato de pesos | GGUF (fichero único, 25.081.554.496 bytes, unos 23,36 GiB) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del GLM-5.3-Flash original: un transformer MoE con atención híbrida KDA y KPool-DSA, hyper-conexiones con restricción de variedad (mHC) y 42 capas MoE. La intervención principal es una poda estructurada de expertos basada en estadísticas de saliencia publicadas para el modelo FP8 completo: de los 288 expertos enrutados por capa se retienen 24, y el router selecciona 8 expertos por token en cada capa. El mapa de expertos conserva los identificadores originales en el orden exacto de slots del GGUF.

Sobre el modelo podado se aplican tres transferencias de pesos documentadas en `recipe/merge.json`: un merge compartido de AZ (α=1), Geo3K (c=1) y RCO (c=1), este último afectando a 328 tensores. No se documenta un entrenamiento adicional con RLHF o DPO ni el volumen de tokens de preentrenamiento del modelo base; la model card describe el release como una base para estudiar el efecto de la poda y las transferencias selectivas, no como un modelo afinado para uso final. El fichero GGUF incluye tokenizer, plantilla de chat por defecto y las tres transferencias de pesos.

## Capacidades

- Generación de texto en inglés y ruso, con soporte declarado para matemáticas, Python y tareas generales.
- Razonamiento en modo directo (direct-answer); existe un modo de razonamiento (thinking mode) en la arquitectura, pero la evaluación reportada lo desactiva.
- Generación de código Python, verificado en la evaluación del autor ejecutando tests sobre las respuestas.
- Seguimiento de instrucciones en ruso, aunque con resultados muy deficientes en la evaluación publicada (0 de 14 en el subconjunto en ruso).
- Inferencia local mediante llama.cpp con la arquitectura `glm5-next`, incluyendo soporte de plantilla de chat Jinja.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Investigación sobre compresión de MoE: el modelo sirve como banco de pruebas para medir el impacto de la poda REAP y de las transferencias de pesos sobre razonamiento y finalización de respuestas, comparando configuraciones con y sin RCO.
- Reproducción de experimentos de poda: los ficheros `recipe/experts.json` y `recipe/merge.json` permiten reconstruir el pipeline y auditar qué expertos y tensores se modificaron.
- Inferencia local en hardware de consumo: con 23,36 GiB en Q5_K_M y arquitectura MoE, es viable en equipos con suficiente VRAM o con descarga parcial de capas a CPU mediante llama.cpp.
- Evaluación de robustez y detección de bucles: útil para estudiar fallos de generación (repetición, truncamiento por límite de tokens) en modelos podados.
- Docencia y divulgación: ejemplo práctico de cómo se documenta un release experimental con checksums, mapas de expertos y resultados de evaluación negativos.
- Pruebas de integración de llama.cpp: sirve para validar builds con soporte de `glm5-next`, atención KDA/KPool-DSA y mHC antes de desplegar modelos mayores de la misma familia.
- No se recomienda para atención al cliente, producción ni tareas donde se exija fiabilidad, dado el bajo porcentaje de respuestas correctas reportado.

## Benchmarks y rendimiento

La model card no incluye benchmarks estándar (MMLU, HumanEval, GSM8K). El autor publica una evaluación propia de 45 prompts de texto (matemáticas, Python, instrucciones en ruso y tareas generales), con contexto de 8.192 tokens, límite de generación de 512 tokens, `temperature=0`, `seed=42` y modo de razonamiento desactivado:

| Configuracion | Respuestas correctas y completas | Respuestas con bucles | Respuestas que alcanzan el limite de tokens |
|---|---:|---:|---:|
| Shared AZ + Geo3K | 8/44 | 23/45 | 23/45 |
| Control de recuantización con los mismos tensores | 6/44 | 23/45 | 24/45 |
| Shared AZ + Geo3K + RCO 0,25 | 7/44 | 24/45 | 27/45 |
| Shared AZ + Geo3K + RCO 1,0 | 8/44 | 20/45 | 21/45 |

El subconjunto en ruso obtuvo 0 de 14 en las configuraciones AZ+Geo3K y RCO 1,0. Las respuestas de Python se verificaron ejecutando tests. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero Q5_K_M ocupa 23,36 GiB; para cargarlo completo en GPU se necesitan al menos unos 24 GB de VRAM, más margen para el contexto de 8.192 tokens.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB, al límite). En GPUs de 16 GB o menos es necesario descargar capas a CPU con `-ngl`.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) con contexto moderado; en RTX 4080/4070 Ti (16 GB) solo con descarga parcial de capas.
- Despliegue: llama.cpp (`llama-server`) con soporte de `glm5-next`; el autor probó un build de ThunderLLM basado en llama.cpp. No se documenta soporte en vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles. La arquitectura MoE con 17,33 mil millones de parámetros activos sugiere un coste por token inferior al de un modelo denso de 34 mil millones, pero no se aportan medidas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-34B-A17B (este) | 34,24 mil millones | ~17,33 mil millones (top-8) | 8.192 en evaluación | MIT | GGUF Q5_K_M, comunidad |
| zai-org/GLM-5.3-Flash (base) | no disponible | no disponible | no disponible | no disponible | pesos originales de Z.ai |
| azampatti/GLM-5.3-Flash-AZ (donante) | no disponible | no disponible | no disponible | no disponible | usado como donante de merge |
| lapadatbogdan/GLM-5.3-Flash-Coder-RCO-152E-GGUF (donante) | no disponible | no disponible | no disponible | no disponible | GGUF, usado como donante |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Release experimental con fallos conocidos declarados por el autor: bucles de repetición, texto repetido hasta el límite de tokens y respuestas que terminan sin conclusión.
- Baja fiabilidad: solo 8 de 44 respuestas correctas y completas en la evaluación del autor; 20 de 45 entraron en bucle.
- Rendimiento nulo en ruso en la evaluación reportada (0 de 14), pese a declarar soporte de ese idioma.
- Seguimiento de instrucciones inconsistente y errores en tareas simples, según la propia model card.
- Riesgo de alucinación no cuantificado; la poda agresiva de expertos (de 288 a 24 por capa) puede degradar el conocimiento factual del modelo base.
- Solo se distribuye una cuantización Q5_K_M; no hay versiones FP16 ni otras precisiones para comparar.
- Requiere builds de llama.cpp con soporte de `glm5-next`; la compatibilidad con otras herramientas de inferencia no está documentada.
- Licencia MIT, lo que permite uso comercial, pero el aviso de copyright original de Z.ai debe conservarse; el uso en producción no está recomendado por la fiabilidad observada.
- El modelo es solo texto; no hay soporte de visión, audio ni tool calling documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/biscet/GLM-5.3-Flash-34B-A17B
- Descarga del GGUF Q5_K_M: https://huggingface.co/biscet/GLM-5.3-Flash-34B-A17B/resolve/main/GLM-5.3-Flash-34B-A17B-Q5_K_M.gguf?download=true
- Receta de merge: https://huggingface.co/biscet/GLM-5.3-Flash-34B-A17B/blob/main/recipe/merge.json
- Mapa de expertos: https://huggingface.co/biscet/GLM-5.3-Flash-34B-A17B/blob/main/recipe/experts.json
- Checksums SHA-256: https://huggingface.co/biscet/GLM-5.3-Flash-34B-A17B/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/biscet/GLM-5.3-Flash-34B-A17B/blob/main/LICENSE
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Estadísticas de saliencia de expertos: https://huggingface.co/patrickbdevaney/GLM-5.3-Flash-prune-vs-quant-matched-bytes#expert-saliency-and-masks-v4-calibration-pass
- Commit de soporte GLM5-Next en llama.cpp: https://github.com/ggml-org/llama.cpp/commit/649dcb1
- Implementación GLM5-Next en llama.cpp: https://github.com/ggml-org/llama.cpp/blob/master/src/models/glm5-next.cpp
- Donante AZ: https://huggingface.co/azampatti/GLM-5.3-Flash-AZ
- Donante Geo3K: https://huggingface.co/HollowMan6/GLM-5.3-Flash-Geo3K-RL-LoRA-step20
- Donante Coder RCO: https://huggingface.co/lapadatbogdan/GLM-5.3-Flash-Coder-RCO-152E-GGUF
