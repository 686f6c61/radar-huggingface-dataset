# LeonidasTGBU/Temple-Tiny-Aion-2.3B-Complete

## Resumen

Temple-Tiny-Aion-2.3B-Complete es un paquete de publicacion autocontenido de un modelo de lenguaje causal de 2.289 millones de parametros (2,289 B) desarrollado por LeonidasTGBU dentro de la familia "temple-models" y el ecosistema "runa-os". Se distribuye como un bundle que incluye no solo los pesos en safetensors (4,26 GiB en un unico shard), sino tambien parches de motor para vLLM, kernels de serving, artefactos cuantizados en un formato propietario de 5 trits ("H-Tern") y sidecars de memoria denominados "engrams".

El modelo emplea una arquitectura propia denominada `AionInstructForCausalLM` (tipo `aion_instruct`), un transformer denso de 28 capas con hidden size de 2048, 24 cabezas de atencion, 8 cabezas KV (GQA) y head_dim de 128. La model card reporta innovaciones en atencion Multi-head Latent Attention (MLA) con compresion de KV cache de aproximadamente 31x, y evaluaciones de recuperacion de aguja en contexto de 200.000 tokens con recall 1.0.

El modelo resulta relevante para desarrolladores interesados en arquitecturas experimentales de codigo abierto con mecanismos de atencion latente y optimizaciones de inferencia empaquetadas junto a los pesos. No obstante, se trata de un lanzamiento inicial sin descargas ni likes, con licencia no especificada, lo que exige cautela antes de considerarlo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (`AionInstructForCausalLM`, tipo `aion_instruct`) con Multi-head Latent Attention (MLA) |
| Parametros totales | 2.288.831.488 (2,289 B) |
| Parametros activos | No aplica (no es MoE; `is_moe: false`) |
| Longitud de contexto | 32.768 tokens configurados (`max_position_embeddings`); evaluaciones reportadas hasta 200.000 tokens con factor YaRN 1.0 |
| Tipos de cuantizacion | Artefactos propietarios "H-Tern" de 5 trits (`packed_5trit_kernel.py`); bf16 como formato de referencia |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (1 shard, 4,26 GiB) + artefactos H-Tern |

Datos adicionales de la arquitectura reportados en la model card: `num_hidden_layers: 28`, `hidden_size: 2048`, `num_attention_heads: 24`, `num_key_value_heads: 8`, `head_dim: 128`, `rope_theta: 1000000.0`, `vocab_size: 200029`, `weight_bytes: 4577698688`. Dimensiones MLA: `latent_d_c: 256`, `rope_d_r: 64`.

## Arquitectura y entrenamiento

La arquitectura es un transformer causal denso de 28 capas, todas con atencion, con GQA de 24 cabezas de consulta y 8 de clave/valor, `head_dim` 128 y contexto configurado de 32.768 tokens. El bloque de atencion implementa Multi-head Latent Attention (MLA) con una dimension latente de 256 y dimension RoPE de 64; segun la documentacion del bundle, la compresion de KV cache en perfil `k4v2_g128` alcanza una ratio de 31,03x (3.696 bytes por token frente a 114.688 bytes en bf16), lo que reduce el consumo de KV de 21,36 GiB a 0,69 GiB a 200.000 tokens en la prueba reportada.

El modelo incluye sidecars de "engram" que actuan como modulos de memoria o adaptadores de contexto externos: la version v2 (cartucho Cuckoo) reporta un descenso de NLL de 3,218363 a 0,405534 (ganancia 2,812829) sobre el modelo base, y la variante quad/tri-donor reporta `base_nll=3.645441` frente a `true_engram_nll=3.415905`. No se dispone de informacion sobre el corpus de preentrenamiento, el numero de tokens procesados, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card no detalla el procedimiento de ajuste de instrucciones ni el origen de los datos.

## Capacidades

- Generacion de texto causal en modo conversacional (etiqueta `aion_instruct`, tag `conversational`).
- Razonamiento aritmetico de varios pasos: la evaluacion GSM8K reporta `exact_match` strict-match de 0,6012 y flexible-extract de 0,5997.
- Seguimiento de instrucciones: IFEval reporta precision strict a nivel de prompt de 0,4584 (stderr 0,0214), precision loose a nivel de prompt de 0,6340, precision strict a nivel de instruccion de 0,6055 y loose a nivel de instruccion de 0,7434.
- Contexto largo con recuperacion de informacion: prueba de needle-in-a-haystack a 200.000 tokens con profundidades 0,1/0,4/0,7/0,95 y posiciones 20k/80k/140k/190k, con 4 aciertos de 4 (recall 1,0) y aplicacion de RoPE validada.
- Integracion con `transformers` mediante `trust_remote_code` (codigo propio requerido).
- Soporte de serving via parche de vLLM provisto en el bundle (`temple_vllm_plugin`).
- Cuantizacion experimental de 5 trits mediante kernel empaquetado (`packed_5trit_kernel.py`).
- Mecanismos duales de "engram" (`engram_cartridge_v2.py`, `dual_engram_coadapt.py`) como adaptadores de memoria.
- Soporte de tool calling, agentes, vision, audio o capacidades multimodales: no disponible.

## Casos de uso

- **Serving de contexto largo en aplicaciones de analisis documental**: con la prueba de needle-in-a-haystack a 200.000 tokens y la compresion de KV cache de 31x, el modelo puede usarse para localizar informacion en documentos extensos siempre que se active el perfil MLA `k4v2_g128` y el plugin de vLLM provisto, que reduce el consumo de KV de 21,36 GiB a 0,69 GiB.
- **Prototipado de arquitecturas experimentales de atencion**: investigadores que quieran replicar o estudiar MLA con dimension latente 256 y compresion de KV pueden usar el bundle como referencia funcional, incluyendo los scripts de validacion de integridad y los receipts de roofline.
- **Evaluacion de cuantizacion de baja precision**: el kernel H-Tern de 5 trits permite medir degradacion de calidad y throughput frente a bf16 en un modelo de 2,3 B, util para decidir si la precision ternaria es viable en despliegues de borde.
- **Punto de partida para ajuste de instrucciones**: al incluirse pesos en safetensors con `AutoModelForCausalLM` y `torch_dtype=bfloat16`, se puede hacer fine-tuning con PEFT sobre el modelo base sin dependencias de kernels propietarios activados.
- **Banco de pruebas de sistemas de memoria externa ("engram")**: los cartuchos v2 y quad/tri-donor con metricas de NLL permiten experimentar con modulos de memoria acoplados al transformer y comparar ganancias frente al modelo sin engram (por ejemplo, la reduccion de NLL de 3,22 a 0,41 en el cartucho v2).
- **Verificacion de reproducibilidad en CI**: el bundle incluye `SHA256SUMS.txt` y scripts de comprobacion, por lo que puede integrarse en pipelines que verifiquen integridad de artefactos antes de desplegar en entornos de investigacion.
- **Evaluacion comparativa de tareas de razonamiento**: con resultados ya publicados en GSM8K (exact match ~0,60) e IFEval (prompt-level loose ~0,63), sirve como referencia de partida para comparar modelos de 2-3 B en aritmetica e instruccion.

## Benchmarks y rendimiento

Los datos provienen del "verified evaluation receipt" incluido en la model card:

| Benchmark | Metrica | Valor | Error estandar | Muestra |
|---|---|---|---|---|
| IFEval | prompt_level_strict_acc | 0,4584 | 0,0214 | 541 |
| IFEval | prompt_level_loose_acc | 0,6340 | 0,0207 | 541 |
| IFEval | inst_level_strict_acc | 0,6055 | no disponible | 541 |
| IFEval | inst_level_loose_acc | 0,7434 | no disponible | 541 |
| GSM8K | exact_match strict-match | 0,6012 | 0,0135 | 1.319 |
| GSM8K | exact_match flexible-extract | 0,5997 | 0,0135 | 1.319 |

Datos de evaluacion de contexto largo y KV cache (receipt "check1_mla_sub4_kv" y "check2_200k_rope_niah"):

| Prueba | Metrica | Valor |
|---|---|---|
| MLA compresion KV (`k4v2_g128`) | ratio de compresion | 31,03x |
| MLA KV | bytes/token bf16 vs MLA | 114.688 vs 3.696 |
| MLA KV a 200k tokens | GiB bf16 vs MLA | 21,362 vs 0,6884 |
| NIAH a 200.000 tokens | aciertos / recall | 4/4, 1,0 |
| RoPE a 200k | error maximo fp64 | 1,192e-07 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, MATH ni comparativas directas con otros modelos.

## Requisitos de hardware

- **VRAM estimada en bf16**: los pesos ocupan `weight_bytes: 4.577.698.688` (4,26 GiB). Con overhead de activaciones y KV cache de 32.768 tokens en bf16, la inferencia requiere aproximadamente 8-10 GiB, por lo que cabe en GPUs de consumo de 12-24 GiB.
- **Contexto largo**: en la configuracion estandar (bf16 KV) a 200.000 tokens el KV cache ocupa 21,36 GiB; activando el perfil MLA `k4v2_g128` baja a 0,69 GiB, lo que permite servir contextos extremos en GPUs consumer.
- **GPU recomendadas**: el receipt de roofline se ejecuto en `cuda:0` sin modelo de GPU especifico. Por tamano de pesos (4,26 GiB), son viables RTX 4090 (24 GiB), RTX 3090 (24 GiB), A100 (40/80 GiB), H100 (80 GiB) y L40S (48 GiB). No se reportan latencias ni throughput empiricos concretos, solo referencia a una comprobacion "3x tok/s roofline" sin cifra completa en el extracto disponible.
- **Cabe en GPU consumer**: si (RTX 4090, RTX 3090, RTX 4080 16 GiB, e incluso GPUs de 8-12 GiB con cuantizacion H-Tern o reduccion de contexto).
- **Opciones de despliegue**:
  - `transformers` con `trust_remote_code=True` y `torch_dtype=torch.bfloat16`.
  - vLLM con el plugin `engine_patches/temple_vllm_plugin` (`vllm serve ... --dtype bfloat16 --trust-remote-code --max-model-len 16384 --gpu-memory-utilization 0.85`).
  - Script de inferencia incluido: `python run_with_engrams.py --prompt "..."`.
  - llama.cpp, Ollama o TGI no estan documentados en la informacion disponible; el formato H-Tern requiere su kernel propietario.
- **Latencia y throughput**: no disponibles con cifras concretas en el extracto. El bundle menciona un receipt "check3_3x_tok_s_roofline" pero el dato aparece truncado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Temple-Tiny-Aion-2.3B-Complete | 2,289 B densos | 32.768 configurado / 200k evaluado | no disponible | HF (0 descargas, 0 likes) |
| Qwen2.5-1.5B / 3B | 1,5 B / 3 B densos | 32.768 nativo, 128k con RoPE scaling | Apache 2.0 (segun disponibilidad habitual) | HF, ampliamente adoptado |
| Llama 3.2 1B / 3B | 1,2-3,2 B densos | 128k | Llama Community License | HF, ampliamente adoptado |
| Gemma 2 2B | 2,6 B densos | 8k | Gemma Terms of Use | HF, ampliamente adoptado |

Nota: la comparativa se ofrece a titulo orientativo por tamano y categoria (modelos densos de 1-3 B). Los datos de rendimiento de los modelos alternativos no se han incluido en la informacion disponible; la comparativa de benchmarks con ellos queda como no disponible.

## Limitaciones y advertencias

- **Licencia no especificada**: la model card y los metadatos no indican licencia. No existe autorizacion explicita para uso comercial; hay que contactar al autor antes de cualquier despliegue en produccion.
- **Codigo remoto requerido**: el modelo necesita `trust_remote_code=True`, lo que implica ejecutar codigo Python del autor del repositorio. Debe revisarse y fijarse a un commit concreto antes de usarlo en produccion.
- **Repositorio recien creado**: 0 descargas y 0 likes; creado el 2026-12-25. Sin validacion independiente de terceros ni auditoria de los receipts reportados.
- **Formato propietario de cuantizacion**: H-Tern (5 trits) requiere el kernel `packed_5trit_kernel.py` y no es compatible con `llama.cpp` ni con herramientas estandar; el ecosistema de serving se limita al plugin incluido.
- **Idiomas no declarados**: no se especifican idiomas soportados; no se garantiza calidad en castellano ni en otros idiomas.
- **Riesgo de alucinacion**: como modelo causal de 2,3 B sin datos de RLHF/DPO documentados, es esperable un riesgo elevado de alucinacion, especialmente en tareas factuales y en contextos muy largos fuera del regimen evaluado.
- **Contexto configurado menor que el evaluado**: `max_position_embeddings` es 32.768; las pruebas de 200.000 tokens solo se han validado mediante el perfil MLA y un ajuste de RoPE (YaRN factor 1.0) documentado en el bundle. No esta garantizado el comportamiento a esas longitudes en todos los prompts.
- **Vocabulario grande (200.029 tokens)**: infla el embedding y puede producir comportamientos inestables en idiomas no representados en el vocabulario de instrucciones.
- **Evaluaciones con muestra reducida**: GSM8K con 1.319 ejemplos e IFEval con 541; los intervalos de confianza no cubren benchmarks de codigo, matematicas complejas ni comprension lectora.
- **Dependencia de sidecars "engram"**: los beneficios de NLL reportados se obtienen activando los cartuchos de engram; el modelo base sin ellos rinde peor (por ejemplo, NLL 3,22 frente a 0,41 en v2).

## Enlaces

- Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Tiny-Aion-2.3B-Complete
- Paper: no disponible
- Blog tecnico: no disponible
- Repositorio de codigo: no disponible
- Demo: no disponible
- Perfil del autor en Hugging Face: https://huggingface.co/LeonidasTGBU
