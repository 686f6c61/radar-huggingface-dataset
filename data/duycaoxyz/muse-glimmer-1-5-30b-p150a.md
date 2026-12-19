# duycaoxyz/Muse-Glimmer-1.5-30B-p150a

## Resumen

Muse-Glimmer-1.5-30B-p150a es un paquete de pesos pre-cuantizados para TTNN que permite ejecutar el modelo base Muse-Glimmer-1.5-30B de Meta (52 capas, licencia Apache 2.0) y su modelo asistente DFlash2 de 5 capas sobre una unica tarjeta Tenstorrent Blackhole p150a con 32 GB de DRAM. Lo publica el usuario duycaoxyz y su proposito es evitar la descarga de los checkpoints BF16 originales (65 GB) y el proceso de cuantizacion, ofreciendo un arranque en aproximadamente 30 segundos.

El bundle incluye caches `.tensorbin` preconstruidas para las 52 capas del modelo objetivo (atencion y lm_head en BFP8, MLPs en BFP4, normas en BF16) y dos variantes de cache para el drafter DFlash2 (MLP en BFP8 o BFP4). La innovacion principal es la decodificacion especulativa nativa DFlash2, que acelera la generacion entre 1,35x y 6,45x segun la carga de trabajo, manteniendo paridad greedy exacta con la ejecucion sin drafter.

Es relevante porque demuestra inferencia de un modelo de 30B en un acelerador no-GPU con 32 GB, con soporte de contexto de hasta 128K tokens y un servidor compatible con la API de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (52 capas en el modelo objetivo; drafter DFlash2 de 5 capas) |
| Parametros totales | 30B (segun el nombre del modelo; desglose exacto no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 131.072 tokens (`--max-seq-len 131072`); benchmarks a 16K y 64K |
| Tipos de cuantizacion | BFP8 (atencion, lm_head, MLP del drafter), BFP4 (MLPs del objetivo, MLP del drafter), BF16 (normas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (embeddings/checkpoints en CPU) y `.tensorbin` (caches TTNN para Blackhole p150a) |

## Arquitectura y entrenamiento

El modelo objetivo es un transformer de 52 capas del que no se detallan en la informacion disponible datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO. El paquete distribuye el modelo con cuantizacion por bloques: atencion y `lm_head` en BFP8, MLPs en BFP4 y normas en BF16, con los `embed_tokens` residentes en CPU en formato safetensors.

La innovacion tecnica destacada es DFlash2, un mecanismo de decodificacion especulativa con un drafter de 5 capas que incluye un selector de bigramas en CPU (codebooks de 207 MB). Se ofrecen dos configuraciones del drafter: una con MLP en BFP8 (PCC de 0,9962 en 5 capas) y otra con MLP en BFP4 (PCC de 0,9526, ahorra 0,9 GB). El runtime exige `ttnn==0.84.0` en Blackhole p150a; las caches `.tensorbin` estan ligadas a esa version y firmware.

## Capacidades

- Generacion de texto autoregresiva con decodificacion greedy y modo de razonamiento (`reasoning_effort="low"` en los benchmarks).
- Razonamiento matematico basico (prueba de `17 * 23` en los benchmarks).
- Generacion de codigo estructurado (prueba de implementacion de LRU en Python).
- Redaccion de prosa tecnica.
- Manejo de contexto largo: pruebas de recuperacion tipo needle a 16K y 64K tokens, y soporte de hasta 128K.
- Servidor compatible con la API de OpenAI con streaming, razonamiento y tool calling ATEM.
- Decodificacion especulativa DFlash2 con paridad greedy exacta (100% de coincidencia token a token verificada en 96 tokens).
- Capacidades multilingues: no disponible.

## Casos de uso

- Servicio de generacion de texto autoalojado en acelerador Tenstorrent: el bundle arranca en unos 30 segundos y expone un endpoint OpenAI-compatible, adecuado para entornos sin GPU NVIDIA.
- Razonamiento y calculo asistido en produccion: el modelo resuelve operaciones cortas con hasta 48,94 tok/s en DFlash2 BFP8, util para tareas interactivas de baja latencia.
- Generacion de codigo en pipelines: soporta tool calling ATEM y puede integrarse en flujos de CI/CD para generar o revisar fragmentos de codigo Python.
- Analisis de documentos largos: con contexto de hasta 128K tokens y 21-25 tok/s en recuperacion needle a 16K-64K, sirve para resumen y preguntas sobre documentos extensos.
- Redaccion tecnica automatizada: genera prosa tecnica a 14,46 tok/s con DFlash2, suficiente para borradores y documentacion.
- Evaluacion de infraestructura de IA open source: como banco de pruebas de decodificacion especulativa y cuantizacion BFP4/BFP8 sobre Blackhole.
- Prototipado de agentes multi-paso: el servidor con streaming y tool calling permite construir flujos de agente sobre hardware Tenstorrent.

## Benchmarks y rendimiento

Medidos en una Blackhole p150a (32 GB), firmware 19.17.1.0, `tt-kmd 2.13.1`, `ttnn 0.84.0`, decodificacion greedy, `reasoning_effort="low"`.

| Carga de trabajo | Prompt / salida | Solo objetivo | DFlash2 BFP8 | DFlash2 BFP4 | Aceleracion |
|---|---:|---:|---:|---:|---:|
| Matematicas cortas (`17 * 23`) | 155 / 38 | 10,73 tok/s | 48,94 tok/s | 35,21 tok/s (ctx 128K) | 4,56x |
| Codigo estructurado (LRU en Python) | 168 / 256 | 10,73 tok/s | 20,77 tok/s | 19,83 tok/s | 1,94x |
| Prosa tecnica (Blackhole) | 171 / 256 | 10,73 tok/s | 14,46 tok/s | 14,24 tok/s | 1,35x |
| Texto repetitivo (linea x10) | 159 / 150 | 10,78 tok/s | 68,96 tok/s | 69,51 tok/s | 6,45x |
| Contexto largo 16K needle | 15.461 / 86 | n/a | 21,45 tok/s | 22,50 tok/s | ~2,1x |
| Contexto largo 64K needle | 64.759 / 64 | n/a | 22,54 tok/s | 25,15 tok/s | ~2,3x |

- Prefill por chunks en caliente: 2.008,1 tok/s con 15,5K tokens de prompt (7,70 s) y 1.769,3 tok/s con 64,8K tokens (36,60 s).
- Contexto de 128K: funciona en una p150a de 32 GB en ambos modos (32,27 tok/s en BFP8 y 35,21 tok/s en BFP4).
- Paridad greedy exacta: 100% de coincidencia token a token entre solo objetivo y DFlash2 en 96 tokens sobre las 52 capas.

## Requisitos de hardware

- VRAM/DRAM: 32 GB en una unica Tenstorrent Blackhole p150a; el bundle completo ocupa 24 GB en disco (16,8 GB de caches del objetivo, 2,7 GB de pesos del objetivo, 4,7 GB del asistente).
- GPU: no aplica; el modelo esta empaquetado para TTNN en Blackhole p150a. No se indica soporte en GPUs NVIDIA o AMD.
- Consumer GPU: no disponible; no hay indicacion de ejecucion en GPUs de consumo.
- Despliegue: runtime TTNN 0.84.0 con servidor OpenAI-compatible incluido en el repositorio `duycaoxyz/muse-glimmer-1.5-p150a`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 10,73 tok/s sin drafter; 14,24-69,51 tok/s con DFlash2 segun carga; prefill de 1.769-2.008 tok/s.
- Conexion: TB5/USB4, firmware 19.17.1.0 y `tt-kmd 2.13.1`.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoria en la informacion disponible. Como referencia interna, el propio paquete compara su ejecucion solo objetivo (10,73 tok/s) frente a DFlash2 (hasta 69,51 tok/s), con un incremento de 1,35x a 6,45x y un coste de 0,9 GB adicionales si se usa el drafter en BFP4 en lugar de BFP8.

| Configuracion | Throughput (matematicas) | Throughput (prosa) | Memoria extra | PCC 5 capas |
|---|---:|---:|---:|---:|
| Solo objetivo | 10,73 tok/s | 10,73 tok/s | 0 | n/a |
| DFlash2 BFP8 | 48,94 tok/s | 14,46 tok/s | 2,7 GB | 0,9962 |
| DFlash2 BFP4 | 35,21 tok/s | 14,24 tok/s | 1,8 GB | 0,9526 |

## Limitaciones y advertencias

- Las caches `.tensorbin` estan ligadas a `ttnn==0.84.0` y a Blackhole p150a; otra version exige regenerar caches desde los checkpoints originales de Meta.
- El modelo esta disenado exclusivamente para hardware Tenstorrent Blackhole p150a; no hay soporte declarado para GPUs.
- No se dispone de informacion sobre sesgos, idiomas soportados ni datos de entrenamiento del modelo base.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- El rendimiento depende de la carga: la aceleracion cae a 1,35x en prosa tecnica frente a 6,45x en texto repetitivo.
- La licencia Apache 2.0 del modelo base incluye un `USAGE_POLICY.md`; conviene revisarlo antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria.
- El drafter en BFP4 reduce la fidelidad (PCC 0,9526 frente a 0,9962), aunque mantiene paridad greedy verificada en la prueba publicada.

## Enlaces

- Hugging Face: https://huggingface.co/duycaoxyz/Muse-Glimmer-1.5-30B-p150a
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo asistente: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Repositorio de runtime: https://github.com/duycaoxyz/muse-glimmer-1.5-p150a
- Fundamentos p150a: https://github.com/Codys12/MuseGlimmer
- Referencia DFlash2 en tt-metal: https://github.com/tenstorrent/tt-metal/pull/68277
