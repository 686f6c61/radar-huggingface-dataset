# hermitdave/Qwen4-35B-A3B-RCO-7.5bpw

## Resumen

Qwen4-35B-A3B-RCO-7.5bpw es una cuantizacion de precision mixta del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario hermitdave. Se trata de un checkpoint de 35 mil millones de parametros totales con unos 3 mil millones activos por token (arquitectura MoE con 256 expertos enrutados y top-8), convertido a formato MLX con un esquema RCO (mixed-precision affine, group_size 64) que promedia 7,5 bits por peso. El resultado ocupa 54 GB en disco en el layout del runtime oMLX y 58,13 GB en el layout de texto de mlx-lm.

El modelo esta pensado para ejecutarse en Apple Silicon mediante el runtime oMLX 0.8.5 o superior (como modelo vision-lenguaje con Lightning MTP) o mediante mlx-lm con soporte para Qwen4 MoE (linea del PR #2140). La cuantizacion mantiene las capas lineales del transformer en 6 bits o mas (expertos a 6/8 bits, atencion a 8 bits, MTP/embeddings/lm_head a 8 bits) y solo baja a 2 bits las 128 shards PLE/n-gram (unos 21 GB), que en las configuraciones medidas se descargan a disco.

Su relevancia practica es que permite servir un MoE de 35B con capacidades de vision y decodificacion especulativa (MTP) en un equipo con 64 GB de memoria unificada, algo que la version completamente residente no consigue en ese mismo hardware. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE condicional para generacion (`qwen4_exp` VLM, `qwen4_moe`), 40 capas + 1 capa MTP |
| Parametros totales | 35B (recuento sin verificar por Hugging Face) |
| Parametros activos | ~3B (256 expertos enrutados, top-8) + cabeza MTP de 1 capa |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | RCO mixed-precision affine, group_size 64 (shards PLE group 32), imatrix-weighted LSQ refit; media 7,5 bpw (7,5000 DP); 522 grupos a 8 bits y 54 a 6 bits |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | MLX packed affine, safetensors, layout runtime oMLX (34 shards, 3259 claves) |

Otros datos tecnicos: tamano oculto 2048; composicion de cuantizacion con expertos 43 tensores a 6 bits y 37 a 8 bits, atencion 205 tensores a 8 bits, embeddings/lm_head/MTP a 8 bits, PLE/n-gram 128 tensores a 2 bits y mapa de clip de 576 tensores; tamano del repo 58,1 GB.

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 40 capas, tamano oculto 2048 y 256 expertos enrutados con activacion top-8, lo que da unos 3B parametros activos sobre 35B totales. Incorpora una capa adicional de MTP (multi-token prediction) que actua como cabeza de decodificacion especulativa, y un torre de vision que lo convierte en un modelo vision-lenguaje (pipeline `image-text-to-text`). La variante `qwen4_exp` anade ademas mecanismos PLE/n-gram (tablas de embeddings de n-gramas) que en esta cuantizacion se almacenan aparte en 128 shards a 2 bits.

Esta ficha corresponde exclusivamente a la cuantizacion, no al entrenamiento del modelo base. El autor no documenta en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO; esos datos corresponden a la model card de Qwen/Qwen4-35B-A3B y no estan disponibles en la informacion proporcionada. La innovacion tecnica de esta publicacion es el esquema de cuantizacion: precision mixta con suelo de 6 bits en las lineales del transformer, refit LSQ ponderado por imatrix, escalas y sesgos en BF16 nativo, y soporte de offload de las tablas PLE a SSD con paginacion por token (~50 KB/token) y compresion del KV cache mediante Turboquant (4 u 8 bits).

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 35B con ~3B parametros activos.
- Procesamiento de vision: pipeline `image-text-to-text`, con `Qwen4VLProcessor` y preprocesador de video incluidos; las peticiones de imagen funcionan a traves de `/v1/chat/completions` con partes `image_url` de OpenAI.
- Decodificacion especulativa mediante la cabeza MTP (profundidad fija 1 en oMLX), orientada a mejorar el throughput.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.
- Ejecucion en Apple Silicon mediante MLX, con offload selectivo de pesos a disco y compresion de KV cache.

## Casos de uso

- Inferencia local de un VLM de 35B en un Mac con 64 GB: cargando el checkpoint en oMLX con offload de PLE a SSD y KV a 4 bits, se obtiene un modelo vision-lenguaje funcional en hardware de consumo de Apple, sin GPU dedicada.
- Descripcion y analisis de imagenes en local: el procesador `Qwen4VLProcessor` permite enviar imagenes por la API compatible con OpenAI y obtener respuestas de texto, util para prototipos de inspeccion visual o accesibilidad.
- Procesamiento de video: el preprocesador de video incluido permite alimentar secuencias de frames al modelo para tareas de comprension temporal, dentro de los limites de contexto no documentados.
- Servicio de chat compatible con OpenAI: oMLX expone `/v1/chat/completions`, de modo que el modelo se puede integrar como backend en aplicaciones existentes que ya usan el formato de OpenAI, incluidas las peticiones multimodales.
- Experimentacion con cuantizacion de precision mixta: el checkpoint sirve como referencia reproducible para estudiar el impacto de bajar solo las tablas PLE a 2 bits mientras se mantienen las lineales a 6/8 bits, con metricas de fidelidad publicadas (PPL de WikiText-2 y KL frente al profesor BF16).
- Evaluacion de decodificacion especulativa en MLX: la cabeza MTP con profundidad 1 permite medir ganancias de throughput frente a decodificacion autoregresiva estandar en Apple Silicon.
- Prototipado de asistentes multimodales sin conexion: al ser Apache 2.0 y ejecutarse en local, encaja en escenarios con requisitos de privacidad donde no se pueden enviar imagenes a servicios en la nube.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la informacion disponible son metricas de fidelidad de la cuantizacion, no benchmarks de capacidad del modelo base.

| Metrica | Resultado |
|---|---|
| WikiText-2 PPL (corpus completo, 199.902 tokens, 98 chunks, ctx 2048) | 7,3378 |
| KL frente al profesor BF16 (8 filas de 510 tokens, 4.080 tokens) | 0,0421079 |
| Top-1 frente al profesor BF16 | 91,642% |
| PPL del profesor BF16 en la misma muestra | 9,3727 |
| PPL del cuantizado en la misma muestra | 9,5049 |
| Umbrales de aceptacion | PPL < 7,3416 y KL < 0,0435 (ambos superados) |

La model card menciona una tabla de evaluacion zero-shot (limite de 400 por tarea, IC del 95%) que aparece truncada en la informacion proporcionada; sus valores no estan disponibles. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware medido: Apple M3 Max con 64 GB de memoria unificada, oMLX 0.8.5, macOS 26.
- Checkpoint en disco: 54 GB en layout oMLX (~21 GB de shards PLE/n-gram + ~33 GB de expertos enrutados, atencion, embeddings, MTP y vision); 58,13 GB en layout de texto de mlx-lm.
- Configuracion completamente residente (PLE + KV activos): no cabe en 64 GB; las peticiones devuelven HTTP 500 `METAL ... Insufficient Memory`. Requiere mas de 64 GB (no medido).
- Configuracion medida: offload de PLE a SSD + KV a 4 bits o 8 bits; residente ~33 GB mas KV y paginas PLE; minimo 64 GB. La variante KV 4 bits fue la mas rapida en TPS; la de 8 bits da un TPS ligeramente inferior con menos compresion.
- Offload de expertos (`moe_expert_offload_enabled`, fraccion residente 0,25): soportado por el modelo pero no medido para esta cuantizacion de 7,5 bpw; usar solo si la RAM es la restriccion limitante.
- mlx-lm carga el checkpoint completamente residente (sin ajustes de offload): presupuestar el nivel de mas de 64 GB.
- GPU dedicadas (A100, H100, RTX 4090): no aplicables; el formato MLX packed affine y el layout oMLX estan orientados a Apple Silicon.
- Opciones de despliegue: oMLX 0.8.5+ con `model_type_override: vlm`, `trust_remote_code: true` y `mtp_enabled: true`; mlx-lm con soporte de Qwen4 MoE (linea del PR #2140) y carga de shards por indice.
- Penalizacion de decodificacion por offload de PLE: pequena con page cache caliente; mayor con cache fria o almacenamiento lento.
- Latencia y throughput exactos en TPS: no disponibles en la informacion proporcionada (solo se indica que KV 4 bits fue la configuracion mas rapida medida).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-RCO-7.5bpw (este) | 35B totales, ~3B activos | no disponible | 7,5 bpw RCO mixed-precision, MLX | apache-2.0 | Hugging Face, 39 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos | no disponible | BF16 original | apache-2.0 | Hugging Face (modelo base) |
| Checkpoint mlx-lm de texto del mismo autor | 35B totales, ~3B activos | no disponible | 7,5 bpw, layout texto (58,13 GB) | apache-2.0 | Hugging Face |

No se dispone en la informacion proporcionada de datos de benchmarks comparables frente a otras cuantizaciones del mismo modelo base ni frente a modelos de tamano similar, por lo que la comparacion de rendimiento no esta disponible.

## Limitaciones y advertencias

- El recuento de parametros de Hugging Face esta sin verificar; no debe usarse para inferir tamano de pesos ni VRAM.
- La configuracion completamente residente no cabe en 64 GB de memoria unificada; es obligatorio usar offload de PLE y compresion de KV en ese hardware.
- El offload de PLE a SSD anade latencia de decodificacion dependiente del estado de la page cache y de la velocidad del almacenamiento.
- El offload de expertos esta soportado pero no medido para esta cuantizacion de 7,5 bpw.
- Requiere `trust_remote_code: true` tanto para el modelo como para el tokenizer, lo que implica ejecutar codigo personalizado del repositorio.
- La ruta de texto en mlx-lm exige una build con soporte de Qwen4 MoE (linea del PR #2140) y carga de shards por indice; las builds estandar pueden no cargar el checkpoint.
- La cuantizacion a 2 bits de las tablas PLE/n-gram puede degradar tareas que dependan intensamente de esos n-gramas; las metricas de fidelidad publicadas se limitan a WikiText-2 y a una muestra de 4.080 tokens para el KL.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser una cuantizacion, hereda los del modelo base Qwen/Qwen4-35B-A3B.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada.
- Idiomas soportados y longitud de contexto: no disponibles; conviene consultar la model card del modelo base antes de usarlo en produccion multilingue o con contextos largos.
- Licencia Apache 2.0: permite uso comercial, pero el codigo de procesamiento incluido proviene de archivos `Qwen4VLProcessor` prestados, cuya procedencia y condiciones conviene verificar.
- El modelo tiene solo 39 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/hermitdave/Qwen4-35B-A3B-RCO-7.5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- PR de mlx-lm con soporte de Qwen4 MoE: https://github.com/ml-explore/mlx-lm/pull/2140
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Runtime oMLX: no disponible en la informacion proporcionada
