# muni501/Muse-Glimmer-1.5-30B-Hybrid-Int8-Int4

## Resumen

Muse-Glimmer-1.5-30B Hybrid Int8/Int4 es un checkpoint cuantizado de forma hibrida del modelo OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, publicado por el usuario muni501 y pensado exclusivamente para el runtime Xenithium (variante `muse_glimmer`). Su particularidad es que no aplica una cuantizacion uniforme: mantiene las proyecciones de atencion en GPTQ int4 con grupos de 128 y simetrico, mientras que las matrices SwiGLU del MLP (`gate_proj`, `up_proj`, `down_proj`) se almacenan en BF16 y se convierten a int8 por filas en el momento de la carga. Vision tower, embeddings, normas y `lm_head` permanecen en BF16.

El objetivo de esta mezcla es reducir la perdida de calidad del bake int4 puro sin renunciar a la atencion en 4 bits. Segun la propia model card, la divergencia KL frente al modelo BF16 original baja de 0,0384 (int4 completo) a 0,0094, con un acuerdo top-1 del 95,2 % frente al 91,7 % de la version int4. El precio es un descenso de rendimiento frente a int4 puro: 221 tok/s de decodificacion en un flujo unico frente a 305 tok/s, medidos en 2x Intel Arc Pro B70 32 GB con TP2.

Es relevante ahora porque documenta una tecnica de cuantizacion heterogenea poco habitual (MLP en int8 dinamico, atencion en int4 estatica) y porque el checkpoint no es cargable en `transformers` ni en vLLM estandar: solo el runtime Xenithium interpreta la combinacion de tensores BF16 con cuantizacion diferida y tensores GPTQ. El modelo tiene 52 capas y perfil multimodal (vision tower), y el repo ocupa 64,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con vision tower (52 capas; trunk `muse_glimmer`), atencion + SwiGLU MLP |
| Parametros totales | Nominalmente 30B segun el nombre del checkpoint; no verificado (recuento sin validar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (se han ejecutado benchmarks con prefill de 2K/8K/32K y decode a 32K) |
| Tipos de cuantizacion | GPTQ int4 g128 simetrico (atencion), int8 por filas aplicado en carga (MLP), BF16 (vision, embeddings, normas, `lm_head`), head opcional int4-rescore |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (BF16 + GPTQ `qweight`/`scales`/`qzeros`); runtime propietario Xenithium |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion pura, no un modelo reentrenado: deriva de OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored y su model card no describe datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO. La arquitectura subyacente es un transformer de 52 capas con SwiGLU en el MLP y un tower de vision que permanece en BF16 en todas las configuraciones, lo que confirma soporte multimodal.

La innovacion tecnica esta en el esquema de cuantizacion. Los pesos de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj` y `gate_proj` por capa) se hornean con GPTQ int4 g128 simetrico en los shards `model-00001..00006-of-00006.safetensors`. Las matrices del MLP se reparten en dos shards BF16 adicionales (`hybrid-gateup.safetensors`, `hybrid-down.safetensors`) que quedan fuera del indice `model.safetensors.index.json`; Xenithium detecta esos tensores extra y los cuantiza a int8 por filas al cargar. El selector de runtime es `XEN_MUSE_TRUNK=int8:mlp`, y el mismo build admite otras combinaciones (`attn`, `down`, `gateup`, `attn+down`, `attn+gateup`, o `int8` completo). Con el trunk seleccionado, el W4A8 de prefill sigue activo para las matrices de atencion int4, mientras que el MLP int8 denso lee activaciones BF16.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Capacidades multimodales: vision tower y projector en BF16, con `processor_config.json` incluido; es la parte del modelo que no se cuantiza en ninguna configuracion.
- Soporte de modo agente: los benchmarks incluyen una suite "agentic mix" con decodificacion especulativa (DFlash 2 drafter).
- Decodificacion especulativa: el autor documenta un drafter `muse-glimmer-1.5-30B-assistant` con `XEN_DRAFTER=1`, `XEN_DRAFTER_INT4=1` y `XEN_DRAFTER_TREE=0`.
- Razonamiento de multiples pasos y tool calling: no documentados explicitamente en la informacion disponible.
- Idiomas: no disponibles.
- Capacidades especiales: head opcional `lm_head-w4` con rescoring int4, prefill segmentado (`XEN_SEG_ROWS=16`), cableado int8 (`XEN_WIRE=int8`).

## Casos de uso

- Despliegue multimodal en hardware Intel Arc: el checkpoint esta validado en 2x Intel Arc Pro B70 32 GB con TP2, por lo que encaja en granjas de inferencia basadas en GPU Arc en lugar de CUDA.
- Punto de partida para comparar esquemas de cuantizacion: su tabla KLD/ppl frente a int4 puro y a int8 completo permite decidir dentro de Xenithium que configuración usar segun el compromiso calidad-latencia.
- Inferencia con vision a bajo coste: el tower de vision en BF16 mantiene las capacidades de imagen sin penalizacion de cuantizacion, y el MLP int8 reduce huella y latencia media en la parte de texto.
- Escenarios agente multi-turno: el autor reporta 201 tok/s en el "agentic mix" con decodificacion especulativa, lo que permite bucles de herramienta y razonamiento iterativo con latencias interactivas.
- Contexto largo con chunked prefill: con `XEN_PREFILL_CHUNK=4096` y prefill a 32K (2.936 tok/s), es viable procesar documentos largos o flujos de codigo extensos.
- Despliegue con cuantizacion selectiva segun requisitos: el build permite cambiar `XEN_MUSE_TRUNK` a `attn`, `down`, `gateup` o `int8` completo si se necesita mas calidad o mas velocidad, sin cambiar de checkpoint.
- Migracion desde vLLM: util como referencia de modelo no soportado por `transformers`/vLLM estandar que exige un runtime dedicado y hay que evaluar antes de adoptarlo.

## Benchmarks y rendimiento

Calidad (KLD en modo teacher-forced sobre 1.024 filas de docs/code, 8x128 tokens, referencia = fuente BF16):

| Modelo | KL mean | KL p99 | PPL (ref. 5,760) | Acuerdo top-1 |
|---|---:|---:|---:|---:|
| GPTQ int4 g128 (atencion + MLP) | 0,0384 | 0,365 | 6,024 | 91,7 % |
| Hybrid int8 MLP + int4 atencion (este repo) | 0,0094 | 0,082 | 5,821 | 95,2 % |
| Trunk int8 completo | 0,00125 | 0,0084 | 5,770 | 97,5 % |

Rendimiento (`xenithium-bench --suite quick`, 2x Intel Arc Pro B70 32 GB, TP2, KV int8, DFlash 2 drafter + vision, 0 peticiones fallidas):

| Metrica | int4 GPTQ | Hybrid int8 MLP | int8 completo |
|---|---:|---:|---:|
| Decode un flujo (mix de benchmark) | 305 tok/s | 221 tok/s | 193 tok/s |
| Agentic mix | 258 tok/s | 201 tok/s | 180 tok/s |
| Throughput a 1 / 4 / 8 flujos | 211 / 453 / 626 tok/s | 155 / 366 / 462 tok/s | 138 / 329 / 446 tok/s |
| Prefill 2K / 8K / 32K | 5.234 / 5.377 / 4.976 tok/s | 3.118 / 3.079 / 2.936 tok/s | 2.912 / 2.905 / 2.775 tok/s |
| Decode a contexto 32K | 312 tok/s | 110 tok/s | 92,5 tok/s |

No se publican resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- El directorio del checkpoint ocupa 61 GB segun la model card (64,6 GB en el repo), con dos shards BF16 extra para las matrices MLP.
- Configuracion validada por el autor: 2x Intel Arc Pro B70 de 32 GB con tensor parallelism 2 (TP2), KV cache int8 y DFlash drafter.
- No se indica si cabe en GPU de consumo; el esquema híbrido implica aproximadamente 61 GB de pesos, lejos de los 24 GB de una RTX 4090, por lo que se requiere multi-GPU o segmentacion adicional no documentada.
- Tiempo de carga: unos 30 s en el nodo de 175 GB de memoria (la cuantizacion a int8 del MLP en BF16 se hace durante la carga).
- Despliegue: solo mediante `scripts/start-server.sh` del runtime Xenithium; **no es cargable por `transformers` ni vLLM estandar**. No se documentan soporte en llama.cpp, Ollama o TGI.
- Latencia/throughput: los valores del apartado de benchmarks aplican a la configuracion 2x Arc Pro B70 32 GB; no hay datos para otros aceleradores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (KLD / decode) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPTQ int4 g128 (mismo base) | 30B (no verificado) | No disponible | 0,0384 KL p99 0,365; 305 tok/s en 1 flujo | No disponible | Si, dentro de Xenithium |
| Este repo (hibrido int8 MLP + int4 atencion) | 30B (no verificado) | No disponible | 0,0094 KL p99 0,082; 221 tok/s en 1 flujo | No disponible | Xenithium (rama `muse-int8-trunk`) |
| Trunk int8 completo (mismo base) | 30B (no verificado) | No disponible | 0,00125 KL p99 0,0084; 193 tok/s en 1 flujo | No disponible | Xenithium |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (BF16) | 30B (no verificado) | No disponible | Referencia (ppl 5,760) | No disponible | Hugging Face |

No hay modelos de terceros comparables documentados en la informacion disponible; la comparativa solo puede hacerse contra las variantes del mismo modelo base.

## Limitaciones y advertencias

- **Compatibilidad restringida**: no carga en `transformers` ni vLLM; requiere Xenithium (rama `muse-int8-trunk`, commits `7752cef` y `cf20729`). El repo no expone la licencia ni los idiomas soportados.
- **Licencia no disponible**: la model card no indica condiciones de uso comercial, y el modelo base procede de un repositorio "Uncensored", lo que amplia el riesgo legal en produccion.
- **Modelo derivado sin control de sesgos documentado**: no hay informacion sobre sesgos del modelo base ni del proceso de filtrado del mismo.
- **Riesgo de alucinacion**: no documentado; siendo una cuantizacion de un modelo 30B sin datos de evaluacion de fidelidad factual, no puede asumirse ausencia de alucinacion.
- **Perdida de calidad residual**: aun con 0,0094 de KL, la ppl pasa de 5,760 a 5,821 y el acuerdo top-1 es 95,2 %, no 100 %.
- **Coste de memoria y hardware**: 61 GB de pesos obligan a multi-GPU; la validacion solo cubre 2x Intel Arc Pro B70 con TP2.
- **Datos incompletos**: longitud de contexto no declarada en la model card (aunque se hayan hecho pruebas con 32K), tamano de parametros sin verificar, licencia e idiomas ausentes, y ausencia de benchmarks academicos.
- **Repositorio con 0 descargas y 0 likes**: no hay senales de uso en comunidad ni de mantenimiento continuado; conviene revisar los commits de la rama antes de adoptarlo en produccion.
- **Indexacion**: `model.safetensors.index.json` no lista los shards hibridos, por lo que cualquier cargador generico de safetensors puede ignorar las matrices MLP.

## Enlaces

- Hugging Face: https://huggingface.co/muni501/Muse-Glimmer-1.5-30B-Hybrid-Int8-Int4
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Documentacion del runtime y del drafter: no disponible mas alla de la model card y de los scripts `start-server.sh` y `xenithium-bench` referenciados en ella.
