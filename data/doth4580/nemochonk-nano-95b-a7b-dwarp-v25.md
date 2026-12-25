# doth4580/NemoChonk-Nano-95B-A7B-DWarp-v25

## Resumen

NemoChonk-Nano-95B-A7B-DWarp-v25 es un modelo borrador (draft model) especializado en decodificacion especulativa para el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un MoE hibrido de 95.000 millones de parametros totales y 7.000 millones activos. Lo publica el usuario doth4580 en Hugging Face como adaptador derivado de `tlwu/NemoChonk-Nano-95B-A7B-UBTree`, con pesos modificados y anadidos que no forman un modelo generativo autonomo, sino un verificador auxiliar que acelera la inferencia del modelo base.

Su relevancia radica en que implementa la arquitectura DWarp v2.5, un especulador de difusion por bloques de 4 capas con condicionamiento de slot y muestreo tras la capa 0, calibrado para funcionar tanto en decodificacion voraz (T=0) como con temperatura mayor que cero. Se distribuye en dos formatos de precision dentro del mismo repositorio (BF16 y OPQSpec NVFP4) y esta disenado para ejecutarse con el motor VeloEngine sobre GPUs NVIDIA GB10 (DGX Spark) y RTX Blackwell.

El artefacto ocupa 1,4 GB en disco y su unico proposito es reducir la latencia de generacion del modelo base de 95B/7B activos mediante verificacion especulativa sin perdida, alcanzando hasta 127,2 tokens por segundo en configuraciones TP=4 segun las mediciones del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Especulador DWarp v2.5 de difusion por bloques, 4 capas, con DSA-Global, SoftCarry y condicionamiento post-L0 de slot y muestreo |
| Parametros totales | No disponible (el modelo base declarado es de 95B totales / 7B activos; el borrador no publica recuento propio) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible de forma independiente; el script de ejemplo de VeloEngine configura 262.144 tokens de secuencia maxima y 65.536 de salida maxima para el modelo base |
| Tipos de cuantizacion | BF16 (autoempaquetado a BF12 sin perdida), OPQSpec NVFP4 (prot=4, top-4 proyecciones sensibles a KL preservadas en BF16) |
| Idiomas soportados | No disponible |
| Licencia | mistral-research-license (otra) |
| Formato de pesos | safetensors (`model.safetensors` en BF16 de 1,09 GiB y `nvfp4.safetensors` de 215 MiB) |

## Arquitectura y entrenamiento

El borrador es un especulador de difusion por bloques de 4 capas denominado DWarp v2.5. Frente a la version previa, incorpora condicionamiento de slot y de muestreo despues de `layers[0]` mas RMSNorm (`nc_df2_v25_slot_cond`, `samp_mlp`, `edit_proj`), lo que evita que la norma del embedding de mascara domine la senal y preserva la paridad exacta en el paso 0 (coseno 0,999994). Ademas anade conciencia de temperatura mayor que cero y de DSA-Global para secuencias de mas de 2.500 tokens. El mecanismo SoftCarry y la verificacion Leviathan o de arbol permiten decodificacion especulativa exacta cuando la temperatura es mayor que cero.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. El autor indica que los pesos se inicializaron a partir de `tlwu/NemoChonk-Nano-95B-A7B-UBTree` y que la cabeza fue recalibrada por Stav Katsoulis (VeloEngine). La verificacion se declara 100% sin perdida en modo voraz (T=0).

## Capacidades

- Aceleracion de decodificacion especulativa del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` mediante difusion por bloques.
- Verificacion exacta sin perdida en decodificacion voraz (T=0).
- Verificacion exacta tipo Leviathan o de arbol cuando la temperatura es mayor que cero (T>0).
- Conciencia de DSA-Global para contextos largos superiores a 2.500 tokens.
- Soporte de precision dual en un mismo repositorio: BF16/BF12 y OPQSpec NVFP4.
- No es un modelo generativo autonomo: no se documentan capacidades de chat, codigo, matematicas, vision, tool calling ni agentes propias del borrador.

## Casos de uso

- Servicio de inferencia de baja latencia con VeloEngine sobre DGX Spark (GB10): el borrador se carga junto al modelo base mediante `--draft-dir` para reducir el tiempo por token en despliegues interactivos con `--max-seq-len 262144`.
- Atencion al cliente automatizada con conversaciones multi-turno largas: el modelo base tiene ventana de 262K configurada y el borrador mantiene la aceleracion incluso en rangos de 16K-32K tokens, donde el autor reporta entre 41,6 y 136,9 tok/s segun TP.
- Inferencia por lotes en produccion: con `--max-batch 32` y TP=4 se alcanzan 640,9 tok/s en modo T=1,0, adecuado para pipelines de generacion masiva.
- Despliegue en GPUs RTX Blackwell de consumo o estacion de trabajo: la variante NVFP4 ocupa 0,58 GiB de VRAM para el borrador y permite ejecutar aceleracion especulativa con `--df2-dtype nvfp4`.
- Investigacion en decodificacion especulativa con verificacion exacta a temperatura mayor que cero, usando la configuracion `--df2-block 6 --df2-tree 8 --df2-cand-sel on`.
- Evaluacion de motores de inferencia alternativos: el artefacto permite comparar el rendimiento de VeloEngine frente a otros motores sobre el mismo modelo base y borrador.

## Benchmarks y rendimiento

El autor publica mediciones con VeloEngine v0.9.0 en DGX Spark GB10. La tabla siguiente reproduce los datos de la model card; las columnas de "Solo prosa" y "Suite c=1" corresponden a configuraciones de concurrencia 1 y la de "Batch c=32" a concurrencia 32.

| Topologia | Modo del borrador | Solo prosa T=1,0 / T=0 | Suite c=1 T=1,0 / T=0 | Batch c=32 T=1,0 / T=0 | Contexto largo 16K-32K (T=1,0) |
|---|---|---|---|---|---|
| TP=1 | `--df2-dtype nvfp4` (0,58 GiB) | 33,3 / 38,3 tok/s | 48,8 / 53,7 tok/s | 273,1 tok/s (T=1,0) | 51,3 tok/s (2,5K DSA) |
| TP=1 | `bf12` por defecto (0,92 GiB) | 31,8 / 37,0 tok/s | 47,3 / 52,9 tok/s | 331,2 / 352,3 tok/s | 41,6-45,4 tok/s |
| TP=2 | `bf12` por defecto | 52,1 / 58,9 tok/s | 78,8 / 88,0 tok/s | 576,7 / 592,6 tok/s | 75,6-128,9 tok/s |
| TP=4 | `bf12` por defecto | 73,8 / 84,3 tok/s | 107,9 / 127,2 tok/s | 640,9 / 636,3 tok/s | 112,1-136,9 tok/s |

No se publican resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la informacion disponible. El modelo base se describe como un MoE hibrido GDP-J3 + DSA + Latent-MoE de 95B totales y 7B activos.

## Requisitos de hardware

- VRAM del borrador: 0,58 GiB en OPQSpec NVFP4 y 0,92 GiB en BF12 (autoempaquetado desde BF16 de 1,09 GiB). El consumo total de VRAM depende del modelo base de 95B y del pool de KV, que en el ejemplo se configura en 24 GB (`--kv-pool-gb 24`).
- GPU recomendadas: NVIDIA GB10 (DGX Spark) y NVIDIA RTX Blackwell, segun el autor.
- Configuraciones validadas: TP=1 en una sola GB10, TP=2 y TP=4 con nodos adicionales (`velo_inference --node --port 29500`).
- Opciones de despliegue: motor VeloEngine (`velo_inference`, antes `veloGB10`). El artefacto no documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido: de 31,8 a 84,3 tok/s en prosa segun TP y precision; hasta 640,9 tok/s en lote de 32 con TP=4.
- Concurrencia maxima configurada en el ejemplo: `--max-batch 32`.

## Comparativa con modelos similares

El unico comparable documentado es el especulador del que deriva el artefacto.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-DWarp-v25 | No disponible (4 capas de difusion por bloques) | Dependiente del base (262K configurados) | 33,3-640,9 tok/s segun TP y lote | mistral-research-license | Hugging Face, 0 descargas y 0 me gusta en el momento de la consulta |
| tlwu/NemoChonk-Nano-95B-A7B-UBTree | No disponible | No disponible | No disponible | No disponible | Hugging Face (upstream del backbone) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | No disponible, 262K en el ejemplo de ejecucion | No disponible sin borrador | mistral-research-license | Hugging Face |

No se han identificado otros borradores especulativos comparables dentro de la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` y, por la documentacion disponible, el motor VeloEngine; no hay soporte declarado para otros motores.
- Restricciones de licencia: `mistral-research-license` es una licencia de investigacion; el uso comercial requiere revisar `LICENSE.md` antes de produccion.
- El artefacto contiene pesos modificados y anadidos sobre el backbone upstream; los derechos de autor de ese backbone pertenecen a sus autores.
- Los rendimientos publicados se han medido exclusivamente en DGX Spark GB10 con VeloEngine v0.9.0; no hay datos en otras GPUs ni con otros motores.
- El recuento de parametros del borrador no esta verificado y el tamano del repo no debe interpretarse como el tamano del modelo base.
- Riesgo de alucinacion y sesgos: no documentados especificamente para el borrador, pero heredados del modelo base, para el que no se facilita informacion de sesgo en esta fuente.
- Soporte de idiomas no disponible en la ficha.
- Repositorio con 0 descargas y 0 me gusta en el momento de la consulta: no hay validacion comunitaria independiente.
- La compatibilidad futura con versiones de VeloEngine u otras ramas del modelo base no esta garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/doth4580/NemoChonk-Nano-95B-A7B-DWarp-v25
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Backbone speculativo upstream: https://huggingface.co/tlwu/NemoChonk-Nano-95B-A7B-UBTree
- Motor de inferencia VeloEngine: https://github.com/sf-stav/VeloEngine
- Script de instalacion de VeloEngine: https://raw.githubusercontent.com/sf-stav/VeloEngine/main/install.sh
