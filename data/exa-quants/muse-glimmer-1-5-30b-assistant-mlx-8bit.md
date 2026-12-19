# exa-quants/Muse-Glimmer-1.5-30B-assistant-MLX-8bit

## Resumen

Muse-Glimmer-1.5-30B-assistant-MLX-8bit es una cuantizacion en 8 bits (formato MLX) del drafter DFlash 2 publicado por Meta Superintelligence Labs para el modelo Muse Glimmer 1.5 30B. No es un modelo generativo autonomo: es un modelo auxiliar de decodificacion especulativa que propone bloques de hasta 16 tokens (un ancla mas 15 propuestas) que el modelo objetivo valida en una sola pasada. El resultado es exactamente el mismo que ejecutar Muse Glimmer 1.5 sin asistencia, pero con menor latencia.

El drafter original tiene 5 capas de ventana deslizante y 2,8B de parametros, y lee las capas 1, 13, 25, 37 y 49 del modelo objetivo. Reutiliza los embeddings, la cabeza de salida y el tokenizador del modelo base. Esta version cuantizada ocupa 3,04 GB (frente a 5,54 GB en BF16) y esta pensada para usarse con oMLX 0.8.6 o superior en macOS con Apple Silicon.

Su relevancia practica es directa: permite acelerar la inferencia de Muse Glimmer 1.5 30B en equipos Apple sin cambiar la salida del modelo, reduciendo el coste de memoria del componente auxiliar a algo mas de 3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter DFlash 2 de 5 capas de ventana deslizante con selector de candidatos (no es un transformer completo ni una cabeza MTP) |
| Parametros totales | 2,8B (segun la model card del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Affine 8-bit con group size 64 en las 47 capas lineales; codebooks del selector, normas y kernels de convolucion en BF16 |
| Idiomas soportados | No disponible (hereda el tokenizador del modelo objetivo) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (3,04 GB; BF16 original: 5,54 GB) |

## Arquitectura y entrenamiento

El componente es un drafter de bloques DFlash 2: cinco capas con atencion de ventana deslizante que consumen representaciones intermedias del modelo objetivo (capas 1, 13, 25, 37 y 49) y generan un bloque de 16 tokens candidatos. Un selector de candidatos elige una trayectoria coherente entre los mejores candidatos, lo que mantiene la calidad de las propuestas. El drafter comparte con el modelo objetivo los embeddings, la cabeza de salida y el tokenizador, de modo que no necesita vocabulario propio.

El checkpoint cuantizado se construye a partir del drafter BF16 de Meta (el emparejado con el modelo BF16). Las 47 capas lineales (fc, atencion q/k/v/o, gate/up/down del MLP, proyecciones del kernel de convolucion y proyeccion del selector) se almacenan en affine 8-bit con grupo 64, con un error relativo maximo de peso del 0,9%. Los dos codebooks del selector de candidatos (2 x 202.048 x 256, 207 MB) y todas las normas y kernels base permanecen en BF16, byte a byte identicos a los de Meta. No se dispone de datos sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Decodificacion especulativa por bloques: propone hasta 15 tokens siguientes a un ancla, que el modelo objetivo verifica en una unica pasada.
- Aceleracion de inferencia sin alterar la salida: la precision del drafter solo afecta a la tasa de aceptacion, nunca al texto generado.
- Integracion con oMLX mediante el ajuste DFlash (no el ajuste MTP, porque no es una cabeza MTP).
- Compatibilidad con el modelo Muse Glimmer 1.5 30B en cualquier cuantizacion del objetivo.
- Soporte de function calling, agentes o razonamiento multi-paso: no disponible (depende del modelo objetivo, no del drafter).
- Capacidades multilingues: no disponible; hereda el tokenizador del modelo objetivo.

## Casos de uso

- Aceleracion de generacion de codigo en local en Apple Silicon: cargar Muse Glimmer 1.5 30B en oMLX con DFlash activado y este drafter como modelo auxiliar reduce el tiempo de respuestas largas de programacion manteniendo el texto identico.
- Asistentes conversacionales de baja latencia en equipos de sobremesa Mac: el drafter anade solo 3,04 GB de memoria y permite servir respuestas mas rapidas a usuarios interactivos.
- Pipelines de generacion por lotes en estaciones de trabajo Mac Studio: la mejora de throughput por token aceptado reduce el tiempo total de procesos de resumen o extraccion de informacion.
- Evaluacion y benchmarking de modelos: al garantizar salida identica al modelo objetivo, permite medir el impacto de la decodificacion especulativa sin contaminar resultados.
- Despliegue de agentes locales con contexto largo: al reducir la latencia por turno, hace viable ciclos multi-paso en hardware de consumo Apple.
- Prototipado de aplicaciones RAG en local: respuestas mas rapidas sobre documentos extensos sin necesidad de GPU dedicada.
- Entornos con restricciones de memoria: la version 8-bit (3,04 GB) y las alternativas 6-bit y 4-bit permiten ajustar el presupuesto de memoria del drafter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de aceptacion, speedup medido ni comparativas numericas con otros drafters.

## Requisitos de hardware

- VRAM/unified memory estimada: 3,04 GB para este drafter en 8-bit, adicionales a la memoria del modelo objetivo Muse Glimmer 1.5 30B.
- GPU compatibles: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX y oMLX 0.8.6 o superior. No es compatible con CUDA ni con GPUs NVIDIA.
- Cabe en equipos de consumo: si, en Mac con memoria unificada suficiente para el modelo objetivo mas ~3 GB del drafter; no aplica a GPUs consumer NVIDIA.
- Opciones de despliegue: oMLX (unico runtime documentado), con el ajuste DFlash activado y la cuantizacion del drafter desactivada al cargar, porque el checkpoint ya esta cuantizado.
- Latencia y throughput: no disponibles; la model card solo indica cualitativamente que la respuesta llega antes con la misma salida.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Memoria | Runtime | Licencia |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-assistant-MLX-8bit (este) | 2,8B | Affine 8-bit, grupo 64 | 3,04 GB | oMLX / MLX | Apache 2.0 |
| Muse-Glimmer-1.5-30B-assistant-MLX-6bit | 2,8B | 6-bit MLX | No disponible | oMLX / MLX | Apache 2.0 |
| Muse-Glimmer-1.5-30B-assistant-MLX-4bit | 2,8B | 4-bit MLX | No disponible | oMLX / MLX | Apache 2.0 |
| meta-models/Muse-Glimmer-1.5-30B-assistant (BF16) | 2,8B | BF16 | 5,54 GB | MLX / oMLX | Apache 2.0 |

No se dispone de datos de rendimiento comparativo entre estas variantes ni con drafters de otros fabricantes.

## Limitaciones y advertencias

- No es un modelo generativo autonomo: solo funciona como drafter emparejado con Muse Glimmer 1.5 30B en oMLX; no puede usarse para generar texto por si solo.
- No es compatible con Muse Glimmer 1.0, que tiene su propio drafter.
- Entrenado sobre el modelo original: con fine-tunes de Muse Glimmer 1.5 la tasa de aceptacion puede ser inferior, aunque la salida sigue siendo correcta.
- Requiere oMLX 0.8.6 o superior para el soporte de DFlash2; versiones anteriores no lo reconocen.
- Debe activarse en el ajuste DFlash, no en el ajuste MTP; es un drafter de bloques, no una cabeza MTP.
- Exclusivo de Apple Silicon y MLX: no hay soporte para CUDA, vLLM, llama.cpp ni Ollama.
- Politica de uso de Meta incluida: Muse Glimmer no esta destinado a menores de 18 anos.
- Riesgo de alucinacion y sesgos: no evaluables en el drafter; dependen del modelo objetivo, que no altera su salida por usar este componente.
- Idiomas y contexto: no disponibles en la informacion proporcionada.
- El recuento de parametros del repositorio no esta verificado; el tamano de 2,8B procede de la model card del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/exa-quants/Muse-Glimmer-1.5-30B-assistant-MLX-8bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Variante 6-bit: https://huggingface.co/exa-quants/Muse-Glimmer-1.5-30B-assistant-MLX-6bit
- Variante 4-bit: https://huggingface.co/exa-quants/Muse-Glimmer-1.5-30B-assistant-MLX-4bit
- oMLX (runtime): https://github.com/jundot/omlx
- Blog de DFlash 2: https://inco.ai/blog/dflash2/
- Politica de uso de Meta: USAGE_POLICY.md (incluida en el repositorio del modelo base)
