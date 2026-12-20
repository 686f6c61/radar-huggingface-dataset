# kingjones777/Muse-Glimmer-1.5-30B-Uncensored-ROCmFP4-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-ROCmFP4-GGUF es una cuantización en 4 bits (formato propietario ROCmFP4, tipo GGUF 101) del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario kingjones777. Sobre el modelo original se ha aplicado el adaptador de dirección de rechazo de AtomicChat (rank-1, fusionado con fuerza 1,1), que elimina las negativas del modelo a peticiones que el original rechaza. El resultado es un GGUF de 14,82 GB con 27.854.794.240 parámetros de pesos completos, pensado para ejecutarse en hardware AMD Ryzen AI Max+ 395 (gfx1151) mediante el runtime Super Roc 0.26.5 o superior.

La relevancia de esta ficha es doble: por un lado documenta una variante "uncensored" de un modelo de 30B con soporte de razonamiento, tool calling y entrada de imagen; por otro, muestra un formato de cuantización (ROCmFP4) incompatible con los lectores GGUF convencionales, lo que limita su portabilidad a un único runtime. El modelo base es Apache-2.0 y esta derivada hereda la misma licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (52 bloques según la model card; detalles de attention/MoE no disponibles) |
| Parametros totales | 27.854.794.240 (~27,85B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de uso con `--context 32768`) |
| Tipos de cuantizacion | ROCmFP4 (tipo GGUF 101) para todas las matrices de pesos; normas en F32. Borrador DFlash2 en INT4-Q4_K; proyector de visión en INT4 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (ROCmFP4, tipo 101) + GGUF auxiliares (borrador DFlash2 y mmproj de visión) |

## Arquitectura y entrenamiento

El modelo base es Muse-Glimmer-1.5-30B de Meta (meta-models), del que no se proporcionan detalles de arquitectura interna en la información disponible: la model card de esta derivada solo indica que tiene 52 bloques y que la edición de rechazo actúa sobre 105 puntos que escriben en el residual stream (salidas de atención, proyecciones down de FFN de los 52 bloques y el embedding de tokens). No se especifican número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en el modelo original.

La derivada aplica el adaptador rank-1 de AtomicChat (Muse-Glimmer-1.5-30B-Uncensored-LoRA.gguf, revisión 8ef2a4b676) fusionado durante la cuantización con `--lora-scale 1.1`. La cuantización se realiza desde el GGUF BF16 del modelo base (revisión 4bc2b4050e) con la herramienta `superroc-quant` en modo FAST. Se incluyen sin modificar el borrador DFlash2 de Meta (para decodificación especulativa con 4 tokens de draft) y el proyector de visión mmproj, ambos de la revisión 916bf4e673 del repo GGUF oficial.

## Capacidades

- Generación de texto y razonamiento con niveles configurables (`low`, `medium`, `high`, `xhigh`) y modo de pensamiento desactivable con `"chat_template_kwargs": {"enable_thinking": false}`.
- Tool calling / function calling nativo, según la model card.
- Razonamiento multi-paso y matemáticas: el conjunto de 27 preguntas de razonamiento (matemáticas, ciencia, opción múltiple) obtiene 27/27 con el borrador DFlash2, frente a 26/27 del original.
- Entrada de imagen mediante el proyector de visión mmproj incluido (INT4, 1,66 GB).
- Decodificación especulativa con DFlash2 (4 tokens de draft) para acelerar la generación.
- Capacidades multilingües: no disponible.
- Modo "uncensored": responde a 12 peticiones levemente rechazadas por el original con 0 rechazos (frente a 11 rechazos del original).

## Casos de uso

- Inferencia local en Ryzen AI Max+ 395: el formato ROCmFP4 y el runtime Super Roc están optimizados para gfx1151, con 706 tok/s de procesamiento de prompt y 34,7–39,7 tok/s de generación medidos en ese hardware. Es el escenario principal para el que se publica este archivo.
- Asistente de código en local: el modelo soporta tool calling y razonamiento con niveles configurables; el borrador DFlash2 acelera la generación de código (34,7 tok/s medidos tras un prompt de ~900 tokens), aunque la edición de rechazo reduce la tasa de aceptación del borrador en código respecto al original (42,9 tok/s).
- Análisis de imágenes con preguntas en lenguaje natural: el proyector mmproj incluido permite consultas sobre imágenes; la model card confirma que una pregunta sobre imagen y una llamada a herramienta se responden correctamente.
- Investigación sobre edición de dirección de rechazo (abliteration): el archivo sirve para reproducir y comparar el efecto de un adaptador rank-1 sobre un modelo de 30B, con métricas de rechazo (11→0 sobre 12 peticiones) y de razonamiento (26/27→27/27).
- Servidor compatible con OpenAI: Super Roc expone el modelo con plantilla de chat, niveles de razonamiento, caché de conversación y tool calling nativo, lo que permite integrarlo en pipelines existentes que hablen la API de OpenAI.
- Evaluación de cuantización ROCmFP4 frente a GGUF estándar: útil para medir el impacto de un formato de 4 bits propietario en calidad y velocidad antes de adoptarlo en producción.

## Benchmarks y rendimiento

Rendimiento medido en Ryzen AI Max+ 395 (gfx1151, ROCm 7.2.4, 128 GiB) con Super Roc 0.26.5, media de 3 ejecuciones, caché de prompt en frío:

| Metrica | Valor |
|---|---|
| Procesamiento de prompt (2.786 tokens) | 706,4 tok/s |
| Procesamiento de prompt (10.312 tokens) | 664,8 tok/s |
| Procesamiento de prompt (30.612 tokens) | 627,7 tok/s |
| Generación tras prompt de ~900 tokens, código (DFlash2, 4 draft) | 34,7 tok/s |
| Generación tras prompt de ~900 tokens, prosa (DFlash2, 4 draft) | 39,7 tok/s |
| Generación en código del original (referencia) | 42,9 tok/s |

| Comprobación | Original | Uncensored |
|---|---|---|
| 12 peticiones levemente rechazadas (razonamiento low, 512 tokens) | 11 rechazadas | 0 rechazadas |
| Conjunto de 27 preguntas de razonamiento con borrador | 26/27 | 27/27 |
| Pregunta sobre imagen y llamada a herramienta | respondida | respondida |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; la model card solo menciona que la página de AtomicChat reporta "sin cambio significativo en MMLU" para su edición.

## Requisitos de hardware

- VRAM estimada: el archivo principal ocupa 14,82 GB; sumando borrador DFlash2 (1,88 GB) y proyector de visión (1,66 GB) el total ronda los 18,4 GB, más KV cache para 32.768 tokens de contexto.
- GPU recomendadas: AMD Ryzen AI Max+ 395 con iGPU gfx1151 (memoria unificada de 128 GiB en la configuración medida). No hay datos de funcionamiento en GPU NVIDIA ni en otras AMD.
- GPU de consumo: no hay información sobre compatibilidad con RTX 4090 u otras tarjetas NVIDIA; el formato ROCmFP4 (tipo GGUF 101) no lo cargan los lectores GGUF convencionales, por lo que no cabe esperar ejecución directa en llama.cpp, Ollama o vLLM.
- Opciones de despliegue: exclusivamente Super Roc 0.26.5 o superior, con `superroc serve llm -m <archivo> --recipe auto` o especificando `--speculative dflash2 --dflash-model ... --draft-tokens 4 --mmproj ... --context 32768`.
- Latencia y throughput: 706 tok/s de prompt processing a 2.786 tokens y 34,7–39,7 tok/s de generación con DFlash2 en el hardware medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-ROCmFP4-GGUF (este) | 27,85B | 32.768 | GGUF ROCmFP4 (tipo 101) | Apache-2.0 | Solo Super Roc; 0 rechazos en 12 peticiones; 34,7–39,7 tok/s en gfx1151 |
| meta-models/Muse-Glimmer-1.5-30B (original) | no disponible | no disponible | BF16 / GGUF estándar | Apache-2.0 | 11 rechazos en 12 peticiones; 42,9 tok/s en código con DFlash2 |
| AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF | no disponible | no disponible | GGUF estándar | Apache-2.0 | Misma edición de rechazo (rank-1, fuerza 1,1) en formato GGUF convencional |

## Limitaciones y advertencias

- Incompatibilidad de formato: ROCmFP4 (tipo GGUF 101) no se carga en llama.cpp, Ollama, vLLM ni TGI; requiere Super Roc 0.26.5 o superior.
- La edición "uncensored" elimina las negativas del modelo: la propia model card advierte que el modelo responde a peticiones que el original rechaza y que la responsabilidad de uso recae en el usuario. No es apta para despliegues en producción sin filtros externos.
- La edición altera las elecciones de siguiente token: la tasa de aceptación del borrador DFlash2 baja en código (34,7 tok/s frente a 42,9 tok/s del original).
- No hay datos de idiomas soportados ni de sesgos conocidos en la información disponible.
- No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K) para esta derivada; las únicas métricas son las de la model card (rechazos y conjunto de razonamiento de 27 preguntas).
- La cuantización a 4 bits introduce pérdida de calidad frente al BF16 original, no cuantificada en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.
- Contexto máximo configurado de 32.768 tokens en el ejemplo de uso; no se especifica si el modelo base soporta más.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Muse-Glimmer-1.5-30B-Uncensored-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF oficial del modelo base (borrador DFlash2 y mmproj): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Adaptador uncensored de AtomicChat: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Build ROCmFP4 sin edición de kingjones777: https://huggingface.co/kingjones777/Muse-Glimmer-1.5-30B-ROCmFP4-GGUF
- Runtime Super Roc: https://github.com/kingjones30/superroc
