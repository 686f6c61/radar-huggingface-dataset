# cfkydev/Inkling-2-Mini-Looped-DFlash2

## Resumen

Inkling-2-Mini-Looped-DFlash2 es un checkpoint de tipo *drafter* (modelo borrador) para decodificacion especulativa por difusion de bloques, disenado especificamente para acelerar la inferencia de `thinkingmachines/Inkling-2-Mini`. Lo publica el usuario de Hugging Face `cfkydev` como release comunitario independiente, sin afiliacion con Thinking Machines, bajo licencia Apache 2.0.

El modelo no es un generador de texto autonomo: es un `DFlash2DraftModel` de 5 capas con backbone `qwen3` bidireccional y `hidden_size=2304`, que propone 15 tokens especulativos por cada paso de verificacion del modelo objetivo, usando bloques de 16 posiciones (1 token ancla + 15 slots enmascarados). Incorpora un controlador de bucle de recurrencia oculta con compuerta (`gated_hidden_recurrence`, `rank=64`, `max_loops=3`, `h_blend=0.5`) que refina las representaciones ocultas antes de emitir el borrador.

Su relevancia es practica: la decodificacion especulativa reduce la latencia de generacion cuando el drafter tiene alta tasa de aceptacion. Este checkpoint esta pensado para cargarse nativamente con `spark-plug` (no con `transformers.AutoModel`) sobre NVIDIA DGX Spark (GB10, `sm_121a`), con soporte de contexto de hasta 1.048.576 tokens en la configuracion de servicio de ejemplo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `DFlash2DraftModel`: backbone `qwen3` bidireccional de 5 capas, difusion de bloques |
| Parametros totales | 495.582.464 (~495,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en el checkpoint; el ejemplo de servicio usa `--max-model-len 1048576` para el modelo objetivo |
| Tipos de cuantizacion | no disponible (pesos en `bfloat16`) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (`model.safetensors`, ~991 MB) |

Parametros adicionales de arquitectura:

| Parametro | Valor |
|---|---|
| Hidden size | 2304 |
| Intermediate size | 6912 |
| Cabezas de atencion | 32 |
| Cabezas KV | 8 |
| Head dim | 128 |
| Block size | 16 (1 token ancla + 15 slots borrador) |
| Capas de tap del objetivo | [5, 23, 41, 48] |
| Controlador de bucle | `gated_hidden_recurrence` (rank=64, max_loops=3, h_blend=0.5) |
| Tokens especulativos por paso | 15 |
| Precision | bfloat16 |
| Tamano del repo | 1,0 GB |

## Arquitectura y entrenamiento

El checkpoint es un borrador de difusion de bloques (`DFlash2DraftModel`) construido sobre un backbone `qwen3` de 5 capas con atencion bidireccional, `hidden_size=2304`, `intermediate_size=6912`, 32 cabezas de atencion y 8 cabezas KV con `head_dim=128`. Opera con bloques de 16 posiciones: un token ancla y 15 slots enmascarados que el modelo rellena de forma paralela como borrador especulativo. Para condicionar la generacion, toma taps de las capas [5, 23, 41, 48] del modelo objetivo `thinkingmachines/Inkling-2-Mini`.

La innovacion principal es el controlador de bucle `gated_hidden_recurrence` con `rank=64`, `max_loops=3` y `h_blend=0.5`, que aplica recurrencia sobre el estado oculto con una compuerta de mezcla antes de producir el borrador. El modelo esta entrenado para emitir 15 tokens especulativos por cada paso de verificacion del objetivo. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de borradores especulativos: propone 15 tokens por bloque de 16 para verificacion por el modelo objetivo.
- Decodificacion especulativa por difusion de bloques con backbone bidireccional de 5 capas.
- Condicionamiento mediante taps de capas del modelo objetivo ([5, 23, 41, 48]).
- Refinamiento iterativo del estado oculto mediante bucle con compuerta (`max_loops=3`).
- No es un modelo de proposito general: no genera texto de forma autonoma ni ofrece tool calling, agentes, vision, audio ni modo de razonamiento.
- Capacidades multilingues: no disponibles (no aplica como modelo borrador).

## Casos de uso

- Aceleracion de inferencia de Inkling-2-Mini en produccion: el drafter propone 15 tokens por paso y el modelo objetivo los verifica en paralelo, reduciendo la latencia por token cuando la tasa de aceptacion es alta.
- Servicio de chat de baja latencia en DGX Spark: combinado con `dactyl-serve` y `--num-speculative-tokens 15`, permite atender hasta 16 secuencias concurrentes (`--max-num-seqs 16`) con contexto de hasta 1.048.576 tokens.
- Procesamiento de documentos largos: la configuracion de ejemplo con `--max-model-len 1048576` y `--enable-prefix-caching true` esta orientada a cargas con prefijos repetidos y ventanas muy extensas, donde la decodificacion especulativa amortiza el coste.
- Despliegue en entornos con memoria limitada: al ocupar ~991 MB en bfloat16, el drafter anade poca presion de VRAM sobre el modelo objetivo y puede convivir con el en una GB10 con `--gpu-memory-utilization 0.75`.
- Evaluacion de tecnicas de decodificacion especulativa: util como referencia reproducible para medir tasas de aceptacion y throughput con controladores de bucle oculto.
- Integracion en pipelines de servicio propios: al cargarse nativamente con `spark-plug` y exponerse via `dactyl-serve` en `0.0.0.0:8000`, se puede integrar como backend compatible con clientes HTTP existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1 GB para el drafter en bfloat16 (~991 MB de pesos), mas el modelo objetivo `thinkingmachines/Inkling-2-Mini` y el overhead de KV cache.
- GPU recomendadas: NVIDIA DGX Spark (GB10, `sm_121a`) es el entorno objetivo documentado; el ejemplo de servicio fija `--gpu-memory-utilization 0.75`.
- Compatibilidad con GPU consumer: no disponible; el repositorio `spark-plug` se describe como compilado para DGX Spark, sin datos sobre RTX 4090 ni otras consumer.
- Opciones de despliegue: `spark-plug` (binario `dactyl-serve`, con variable de entorno `DACTYL_DFLASH2_DIR` apuntando al checkpoint). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; dependen de la tasa de aceptacion del drafter frente al objetivo y no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Looped-DFlash2 | ~495,6 M | no disponible | Drafter especulativo para Inkling-2-Mini | Apache 2.0 | Hugging Face (`cfkydev`) |
| Otros drafters DFlash2 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Drafters EAGLE / Medusa para Qwen3 | no disponible | no disponible | Decodificacion especulativa | no disponible | no disponible |

No se dispone de datos publicados de alternativas comparables en la informacion proporcionada; la comparativa queda limitada a la categoria funcional (drafters de decodificacion especulativa).

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo objetivo `thinkingmachines/Inkling-2-Mini` y el runtime `spark-plug`; no se carga con `transformers.AutoModel`.
- Dependencia de hardware especifico: el flujo documentado asume NVIDIA DGX Spark (GB10, `sm_121a`); no hay garantia de funcionamiento en otras GPU.
- Sin datos de rendimiento: no se han publicado benchmarks, tasas de aceptacion ni mediciones de throughput.
- Sin datos de entrenamiento: se desconoce el dataset, el numero de tokens y si hubo RLHF/DPO.
- Sin informacion de sesgos ni de comportamiento multilingue: al ser un drafter, los sesgos dependen del modelo objetivo.
- Riesgo de alucinacion: el drafter puede proponer tokens incorrectos; la verificacion del objetivo los descarta, pero una tasa de aceptacion baja degrada el rendimiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; el checkpoint es un release comunitario no afiliado ni respaldado por Thinking Machines.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/cfkydev/Inkling-2-Mini-Looped-DFlash2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Runtime `spark-plug`: https://github.com/chafreaky/spark-plug
