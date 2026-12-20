# EryriLabs/Ornith-1.5-35B-A3B-BigBang-MTP-GGUF

## Resumen

Ornith-1.5-35B-A3B-BigBang-MTP-GGUF es la coleccion de cuantizaciones GGUF del modelo EryriLabs/Ornith-1.5-35B-A3B-BigBang-MTP, un modelo de arquitectura Mixture of Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, construido sobre Qwen3.6-35B-A3B. El checkpoint original es un merge TIES de Ornith-1.5-35B-A3B y BigBang-v1 sobre la base Qwen3.6-35B-A3B, en el que la cabeza MTP (Multi-Token Prediction) sin entrenar de Ornith se sustituye por la cabeza MTP entrenada de Qwen3.6.

El aspecto diferencial de esta publicacion es la decodificacion especulativa funcional: segun el autor, la aceptacion del draft pasa de aproximadamente un 13 % con la cabeza aleatoria original a un 55-75 % con la cabeza entrenada, lo que se traduce en un incremento de velocidad de generacion de en torno al 29 % (de 131 a 169 tok/s en una RTX 3090 con Q4_K_M y draft Q8_0). El repo incluye cuantizaciones Q4_K_M, Q5_K_M, Q6_K y Q8_0, ademas de un draft separado de 2 GB y una variante Q4_K_M con la cabeza MTP embebida.

La relevancia practica es inmediata para quien quiera servir un MoE de 35B en una sola GPU de 24 GB con llama.cpp y aprovechar speculative decoding sin reentrenar nada. La licencia es MIT y el proyecto se presenta como una publicacion independiente de hobby e investigacion abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida (Qwen3.5-MoE hybrid arch) con cabeza MTP para decodificacion especulativa |
| Parametros totales | 35B (35B-A3B); metadatos del Hub para el repo GGUF: 1.861.761.536 |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de uso emplea `-c 4096`) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0; draft MTP en Q8_0; Q4_K_M con MTP embebido |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); pesos BF16 de referencia en safetensors en el repo principal |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MoE hibrida de la familia Qwen3.5-MoE, con 35B parametros totales y 3B activos por token, lo que permite un coste de inferencia por token comparable al de un modelo denso de ~3B pese a la capacidad total almacenada. El checkpoint es un merge TIES de Ornith-1.5-35B-A3B y BigBang-v1 sobre Qwen3.6-35B-A3B, realizado por EryriLabs (Dwain Barnes). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica destacable es el emparejamiento de la cabeza MTP: la cabeza placeholder sin entrenar de Ornith se reemplaza por la cabeza MTP entrenada de Qwen3.6, de modo que la decodificacion especulativa con draft deja de ser aleatoria y alcanza tasas de aceptacion del 55-75 %, con los valores mas altos en codigo. Los GGUF principales omiten deliberadamente los tensores MTP para mantener el tamano; el draft se distribuye por separado (`mtpdraft-Q8_0.gguf`, 2 GB) y se pasa con `-md`, o bien se usa la variante Q4_K_M embebida con layout `blk.40` al estilo stock. Requiere una version reciente de llama.cpp (probada con b10507+).

## Capacidades

- Generacion de texto conversacional multi-turno (tag `conversational`, `endpoints_compatible`).
- Razonamiento con modo thinking siempre activo (etiquetas think), por lo que conviene reservar un `max_tokens` generoso.
- Generacion de codigo, con la mayor tasa de aceptacion del draft especulativo en tareas de codigo.
- Decodificacion especulativa mediante cabeza MTP entrenada, con draft separado o embebido.
- Inferencia eficiente por token gracias a la activacion de solo ~3B parametros por paso.
- Compatibilidad con llama.cpp, LM Studio y Ollama en los GGUF no embebidos.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni agentes.

## Casos de uso

- Servicio local de chat en una sola GPU de 24 GB: con Q4_K_M (21,2 GB) cabe en una RTX 3090 o 4090 y ofrece ~131 tok/s sin draft y ~169 tok/s con el draft Q8_0, adecuado para asistentes interactivos de baja latencia.
- Generacion de codigo asistida en IDE o pipelines: la tasa de aceptacion del draft es maxima en codigo (55-75 %), de modo que la aceleracion especulativa beneficia especialmente a autocompletado y generacion de funciones.
- Despliegue en estaciones de trabajo con llama-server: la configuracion `-ngl 99 -c 4096 --jinja -fa on` con `-md` permite exponer un endpoint compatible con la API de OpenAI y consumirlo desde aplicaciones existentes.
- Prototipado de investigacion sobre speculative decoding: el repo permite comparar directamente el efecto de la cabeza MTP entrenada frente a la aleatoria original reutilizando el mismo tower.
- Evaluacion de merges TIES en produccion ligera: util para medir el comportamiento de un merge de dos modelos sobre una base Qwen3.6-35B-A3B en tareas reales antes de invertir en fine-tuning.
- Razonamiento con presupuesto de tokens amplio: al estar el modo thinking siempre activo, encaja en tareas de analisis y resolucion de problemas donde se prioriza calidad sobre latencia y se dispone de VRAM para Q6_K o Q8_0.
- Uso como draft de otros GGUF de Ornith-1.5: `mtpdraft-Q8_0.gguf` funciona como `-md` tambien con los GGUF stock de Ornith-1.5, al compartir tower.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento proporcionados son de velocidad de inferencia:

| Metrica | Valor |
|---|---|
| Throughput sin draft (RTX 3090, Q4_K_M) | 131 tok/s |
| Throughput con draft Q8_0 (RTX 3090, Q4_K_M) | 169 tok/s (+29 %) |
| Aceptacion del draft | 55-75 % (maxima en codigo) |
| Aceptacion con cabeza MTP aleatoria original | ~13 % |

## Requisitos de hardware

- VRAM estimada: Q4_K_M ~21,2 GB; Q5_K_M ~24,7 GB; Q6_K ~28,5 GB; Q8_0 ~36,9 GB; Q4_K_M embebido ~21,7 GB; draft MTP Q8_0 ~2,0 GB adicionales si se usa separado.
- GPU recomendadas: RTX 3090 o RTX 4090 (24 GB) para Q4_K_M con o sin draft; A100 40/80 GB, H100 o RTX 6000 Ada para Q6_K y Q8_0.
- Cabe en GPU consumer: si, Q4_K_M en 24 GB; Q5_K_M queda muy justo en 24 GB y Q6_K/Q8_0 requieren 32 GB o mas.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), LM Studio y Ollama para los GGUF no embebidos; la variante embebida esta pensada para herramientas que esperan la cabeza MTP dentro del fichero principal.
- Latencia y throughput: ~131 tok/s sin draft y ~169 tok/s con draft Q8_0 en una RTX 3090 con Q4_K_M; no hay datos para otras GPU.
- Requisito de software: llama.cpp b10507 o posterior (arquitectura Qwen3.5-MoE hibrida nueva).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-BigBang-MTP (GGUF) | 35B totales / 3B activos | No disponible | 169 tok/s con draft en RTX 3090; aceptacion 55-75 % | MIT | GGUF en este repo; BF16 en safetensors |
| Ornith-1.5-35B-A3B (stock) | 35B totales / 3B activos | No disponible | Cabeza MTP aleatoria (~13 % aceptacion) | No disponible | GGUF stock; compatible con el draft de este repo |
| Qwen3.6-35B-A3B | 35B totales / 3B activos | No disponible | No disponible | No disponible | Base del merge; pesos safetensors |
| BigBang-v1 | No disponible | No disponible | No disponible | No disponible | Componente del merge TIES |

## Limitaciones y advertencias

- Publicacion independiente de hobby e investigacion: se distribuye "AS IS", sin garantia de exactitud, fiabilidad, seguridad ni idoneidad para un proposito concreto.
- Riesgo de alucinacion: el autor advierte explicitamente de que los modelos de lenguaje pueden producir salidas inexactas, incompletas o sesgadas, y que nada generado constituye asesoramiento legal, medico, financiero ni de seguridad.
- Modo thinking siempre activo: sin desactivacion, lo que incrementa el consumo de tokens y exige `max_tokens` amplios.
- Contexto: no se documenta la longitud de contexto soportada; el ejemplo oficial usa 4096 tokens.
- Idiomas: no se especifica la cobertura linguistica.
- Software: requiere llama.cpp b10507+ por la arquitectura hibrida Qwen3.5-MoE; versiones anteriores pueden no cargar el modelo.
- MTP: los GGUF principales no incluyen tensores MTP por diseno; si se inspeccionan y no aparecen, no es un fallo. Para speculative decoding hay que usar el draft separado o la variante embebida.
- Licencia MIT en este repo, pero el autor recuerda que deben respetarse las licencias de los modelos base upstream (Ornith-1.5-35B-A3B, BigBang-v1, Qwen3.6-35B-A3B), no detalladas aqui.
- Sin datos de benchmarks de calidad, sesgos ni evaluaciones de seguridad en la informacion disponible.
- Descargas y likes del repo (1662 y 7) indican adopcion limitada; conviene validar el comportamiento en el caso de uso concreto antes de llevarlo a produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/EryriLabs/Ornith-1.5-35B-A3B-BigBang-MTP-GGUF
- Modelo base (safetensors BF16): https://huggingface.co/EryriLabs/Ornith-1.5-35B-A3B-BigBang-MTP
- Perfil del autor: https://huggingface.co/EryriLabs
