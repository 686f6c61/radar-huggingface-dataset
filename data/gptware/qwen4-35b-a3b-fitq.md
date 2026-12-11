# GPTware/Qwen4-35B-A3B-FITQ

## Resumen

Qwen4-35B-A3B-FITQ es un conjunto de ocho packs de cuantizacion FITQ del modelo base Qwen/Qwen4-35B-A3B, publicado por GPTware. No se trata de un modelo entrenado desde cero, sino de una redistribucion cuantizada del modelo de la familia Qwen4 con arquitectura Mixture-of-Experts (35B parametros totales, 3B activos segun el nombre). Cada pack es una carpeta autonoma con pesos en formato `model.fitq`, `config.json`, `fitq_stats.json` y `LICENSE`, servible directamente por el motor TensorFold.

La relevancia de esta publicacion reside en la granularidad del empaquetado: ocho variantes ordenadas por bits por peso neto (bpw), desde 3,386 bpw (15,02 GB de pesos en GPU) hasta 6,245 bpw (27,70 GB), con metricas de divergencia KL frente a BF16 en WikiText-2 y en un conjunto amplio de 11 dominios. Esto permite elegir un compromiso concreto entre calidad y huella de VRAM sin reentrenar ni recalibrar.

El formato FITQ combina codificaciones trellis de N bits para los pesos de expertos enrutados y para las capas densas, atencion, GDN, shared e indexer, con capas de 8 bits planos para el head, los embeddings y la torre de vision, dejando router y normalizaciones en BF16 exacto. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), modelo base Qwen4-35B-A3B; incluye capas GDN, indexer, torre de vision y tabla n-gram Engram |
| Parametros totales | 35B (modelo base); la tabla Engram anade 20,5B parametros |
| Parametros activos | 3B (segun denominacion A3B del modelo base) |
| Longitud de contexto | 65.536 tokens en el ejemplo de serving; validacion needle hasta 256K segun la model card |
| Tipos de cuantizacion | FITQ trellis-N bits (t3, t4, t6) y 8 bits plano; packs de 3,386 a 6,245 bpw netos |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.fitq` (formato FITQ propietario, motor TensorFold); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35B parametros totales y 3B activos, e incorpora componentes adicionales: capas GDN, un modulo indexer, una torre de vision y una tabla n-gram Engram de 20,5B parametros. GPTware no entrena ni afina el modelo; su aportacion es la cuantizacion: corpus de calibracion, generacion de codigos y codificacion de pesos.

El esquema FITQ distingue dos familias de capas. Los pesos de expertos enrutados se codifican con trellis de N bits (`tN`), mientras que las capas densas, atencion, GDN, shared e indexer usan trellis N (`dtN`) o 8 bits plano (`dp8`). El head se mantiene siempre en 8 bits plano, los embeddings y la torre de vision en filas de 8 bits, y router y normalizaciones en BF16 exacto. La tabla Engram de 20,5B parametros queda fuera del computo de bpw neto: se almacena en 8 bits dentro de cada pack (~20,8 GB) y el motor la consulta desde RAM de host o la copia a VRAM (~19,4 GiB), controlable con la variable `TF_QWEN4_ENGRAM_GPU=0`.

La evaluacion de calidad se realiza con divergencia KL a nivel de pack sobre la ruta PyTorch: WikiText-2 test (32 secuencias de 2048 tokens) y un conjunto held-out de 11 dominios, ambos frente a BF16. La decodificacion especulativa con el drafter DFlash2 es sin perdida: la salida greedy con drafts coincide token a token con la ejecucion sin drafts.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento de vision: el pack conserva la torre de vision en 8 bits, por lo que mantiene capacidades multimodales de imagen.
- Codigo y matematicas: capacidades del modelo base, no documentadas de forma especifica en la model card.
- Tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Decodificacion especulativa sin perdida mediante drafter DFlash2 externo.
- Serving multi-stream: el ejemplo de despliegue usa `--parallel 16`.
- Cache KV en int8 y cache de prompt configurable.

## Casos de uso

- Despliegue en GPU unica de gama profesional: el pack `et4-dt6` (19,04 GB de pesos) esta validado de extremo a extremo en el motor TensorFold y encaja en una RTX 6000 con margen para cache KV, lo que permite servir un MoE de 35B en una sola tarjeta.
- Entornos con VRAM muy limitada: el pack `et3-dt6` (15,02 GB) reduce la huella a costa de una KL de 0,0921 en WikiText-2, adecuado para prototipado o tareas de baja sensibilidad a la fidelidad.
- Serving de alta concurrencia: con `--parallel 16` y cache KV int8, el motor puede atender multiples streams simultaneos sobre el mismo pack, util para APIs internas de generacion de texto.
- Procesamiento de documentos largos: la validacion needle hasta 256K y el contexto configurable de 65.536 tokens permiten resumir o extraer informacion de contratos, informes o expedientes extensos.
- Pipelines multimodales: al conservar la torre de vision en 8 bits, el pack sirve para tareas de descripcion de imagenes o extraccion de informacion de capturas y documentos escaneados.
- Investigacion en cuantizacion: los ocho packs con sus KL publicadas y sus hashes sha256 permiten reproducir estudios de compromiso calidad/tamano sobre una misma familia de modelos.
- Evaluacion de motores de inferencia: la separacion entre calidad de pesos (KL) y validacion en motor permite comparar implementaciones sin confundir ambos factores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente proporciona metricas de divergencia KL frente a BF16 por pack:

| Pack | bpw neto | Pesos GPU | KL WikiText-2 | KL held-out 11 dominios |
|---|---:|---:|---:|---:|
| et3-dt6 | 3,386 | 15,02 GB | 0,0921 | 0,0689 |
| et3-dp8 | 3,486 | 15,46 GB | 0,0921 | 0,0689 |
| et4-dt6 | 4,294 | 19,04 GB | 0,0458 | 0,0349 |
| et4-dp8 | 4,394 | 19,49 GB | 0,0450 | 0,0352 |
| et4-dt8 | 4,430 | 19,65 GB | 0,0466 | 0,0360 |
| et6-dt6 | 6,109 | 27,10 GB | 0,0296 | 0,0238 |
| et6-dp8 | 6,209 | 27,54 GB | 0,0290 | 0,0236 |
| et6-dt8 | 6,245 | 27,70 GB | 0,0286 | 0,0230 |

Solo `et4-dt6` ha sido validado de extremo a extremo en el motor (suite de release: drafts sin perdida, needle hasta 256K, comprobaciones de tarea, estabilidad con 16 streams). El resto de packs comparten el mismo conjunto de kernels y su KL a nivel de pack, pero no han pasado las puertas de exactitud del motor individualmente.

## Requisitos de hardware

- VRAM de pesos: de 15,02 GB (`et3-dt6`) a 27,70 GB (`et6-dt8`), segun la columna de pesos GPU.
- VRAM adicional por la tabla Engram: ~19,4 GiB si se copia a VRAM; con `TF_QWEN4_ENGRAM_GPU=0` permanece en RAM de host (~20,8 GB en 8 bits).
- VRAM adicional por cache KV: no cuantificada en la informacion disponible; el ejemplo usa cache KV int8 con contexto de 65.536 y `--parallel 16`.
- GPU recomendadas: el ejemplo de serving apunta a una RTX 6000 (arquitectura `sm_120`); el patch FITQ es especifico para `sm_120`. No se documentan otras GPU validadas.
- Cabe en GPU consumer: no confirmado; los packs mas pequenos (15-19 GB de pesos) podrian caber en tarjetas de 24 GB, pero habria que sumar cache KV y, opcionalmente, Engram, por lo que no esta garantizado.
- Opciones de despliegue: exclusivamente TensorFold 1.3.10 con la serie de parches FITQ `sm_120`; el repositorio de recetas es `GPTwareAiTeam/Qwen4-35B-A3B-1RTX6000-FITQ-TensorFold`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento de tareas ni de modelos alternativos que permitan una comparacion rigurosa. Como referencia estructural, los packs se comparan entre si por bpw, tamano y KL (tabla anterior); el modelo base sin cuantizar es Qwen/Qwen4-35B-A3B, en BF16 y bajo Apache-2.0.

## Limitaciones y advertencias

- Solo un pack (`et4-dt6`) ha superado la validacion completa del motor; los otros siete no han pasado las puertas de exactitud por pack.
- Dependencia total del motor TensorFold 1.3.10 y del patch FITQ para `sm_120`; no hay ruta de inferencia alternativa documentada.
- El formato `model.fitq` no es compatible con ecosistemas estandar (safetensors, GGUF), lo que limita la portabilidad.
- La tabla Engram anade ~20,8 GB de almacenamiento y ~19,4 GiB de VRAM si se copia a GPU, fuera del computo de bpw; el presupuesto real de memoria es mayor que la columna de pesos.
- El repositorio completo ocupa ~337 GB; debe descargarse un unico pack con `--include`.
- La decodificacion especulativa requiere un drafter externo (DFlash2 de Morrowmake) y solo es sin perdida en modo greedy.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; son los heredados del modelo base Qwen4-35B-A3B.
- Idiomas soportados: no disponibles.
- Licencia Apache-2.0 permite uso comercial, pero cada pack incluye la `LICENSE` del modelo base y deben respetarse sus terminos.
- Los packs de menor bpw (et3) presentan una KL notablemente superior (0,0921 en WikiText-2), lo que puede degradar tareas sensibles a la fidelidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GPTware/Qwen4-35B-A3B-FITQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/Morrowmake/Qwen4-35B-A3B-DFlash2-FITQ-8.00bpw-Morrowmake
- Formato FITQ y decodificadores de referencia: https://github.com/Morrowmake/fitq
- Motor TensorFold: https://github.com/ashhart/TensorFold
- Repositorio de recetas, parches y scripts de serving: GPTwareAiTeam/Qwen4-35B-A3B-1RTX6000-FITQ-TensorFold (referenciado en la model card; no se proporciona URL directa)
