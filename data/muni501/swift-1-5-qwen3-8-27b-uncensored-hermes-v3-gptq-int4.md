# muni501/Swift-1.5-Qwen3.8-27B-Uncensored-hermes-v3-GPTQ-Int4

## Resumen

Swift-1.5-Qwen3.8-27B-Uncensored-hermes-v3-GPTQ-Int4 es un checkpoint cuantizado a GPTQ INT4 de 27.356.728.560 parametros publicado por el usuario muni501 en Hugging Face. Se construye sobre la cadena de derivacion Qwen/Qwen3.8-27B (Apache-2.0) → post-entrenamiento Swift 1.5 de ukisai → ablacion "uncensored" de ajgazin → cuantizacion GPTQ de greglechin → bake INT4 de Launch80, sobre el que se aplica un adaptador LoRA de agente hermes (harness-hub/Qwen3.8-27B-hermes-adapted, r=32, alpha=64, 256 modulos). El resultado es un modelo de ~27B orientado a uso como agente con tool calling y sin los filtros de alineamiento del modelo base.

La relevancia tecnica del repositorio no esta en el modelo en si, sino en la documentacion honesta de un fallo de cuantizacion: el autor mide y demuestra que el delta de pesos del adaptador LoRA (0,125 % de la norma, ~1,2e-5 rms por elemento) queda por debajo del paso de cuantizacion INT4 (mediana de escalas 3,8e-3 en down_proj), de modo que solo sobrevive entre el 4,6 % y el 17,4 % del delta tras re-cuantizar. Por eso el cuerpo INT4 es efectivamente el Swift uncensored sin el adaptador, y el comportamiento hermes solo se obtiene cargando `lora-adapter/` en tiempo de ejecucion con vLLM.

El checkpoint ocupa 18,73 GB en disco, con 400 modulos cuantizados y 688 tensores densos en F16 (lm_head, embed_tokens, torre de vision y proyecciones GDN). La licencia es Swift Open License v1.0, no Apache-2.0, lo que condiciona el uso comercial. Los datos de validacion del autor se obtuvieron sobre Intel Arc Pro B70 con vLLM 0.30.0, no sobre GPU NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Qwen3.8-27B (64 capas, 16 de atencion completa; incluye proyecciones GDN y torre de vision) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens en el ejemplo vLLM; 256.000 en el ejemplo TensorFold (no confirmado como maximo oficial) |
| Tipos de cuantizacion | GPTQ INT4, group size 128, simetrica, `desc_act=false`, 400 lineales; lm_head, embed_tokens, torre de vision y `in_proj_a`/`in_proj_b` en F16 denso |
| Idiomas soportados | en (segun model card) |
| Licencia | swift-open-license-v1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors (GPTQ), mas LoRA en `lora-adapter/` |
| Tamano en disco | 18,73 GB |
| Tensores | 400 modulos cuantizados, 688 tensores densos, 0 duplicados entre shards, sin claves `mtp.*` |
| Herramienta de cuantizacion | gptqmodel 7.3.2 |
| Calibracion | 96 muestras de transcripciones agente/tool-call (8 prompts × 6 repeticiones × 2 formas de respuesta); el slice de wikitext-2 fallo al cargar y no se uso |
| Modelo base | ukisai/Swift-1.5-Qwen3.8-27b |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 27B derivado de Qwen3.8-27B, con 64 capas de las cuales 16 son de atencion completa, proyecciones GDN (gated delta network) y una torre de vision. El pipeline de construccion parte del checkpoint GPTQ INT4 de Launch80 (cuerpo + lm_head/MTP en INT4), que se desconvoluciona a BF16 con `gptqmodel 7.3.2` `dequantize_model` sobre una DGX Spark GB10 (CUDA, torch 2.15.0+cu132). Sobre ese BF16 se fusiona el LoRA `harness-hub/Qwen3.8-27B-hermes-adapted` (r=32, alpha=64, 256 modulos: 64 capas × down/gate/up mas las 16 capas de atencion completa × q/k/v/o) mediante `peft` `merge_and_unload`, con verificacion numerica por modulo (`cosine(merged − base, 2·B@A) = 0,69–0,81`). Finalmente se re-cuantiza a INT4 con group size 128, simetrica y `desc_act=false`, con `offload_to_disk`.

La innovacion documentada es negativa y por eso mismo valiosa: el autor mide que la fusion del adaptador no sobrevive a la cuantizacion. El delta del adaptador es del 0,125 % de la norma de pesos (~1,2e-5 rms por elemento, maximo ~9e-5), mientras que el paso de grupo INT4 tiene mediana 3,8e-3 en down_proj y 6,0e-3 en q_proj; solo se conserva entre el 4,6 % y el 17,4 % del delta (mediana ~11 %, 6 modulos muestreados), y el error de cuantizacion del cuerpo frente a su fuente BF16 es del 7,3–9,1 % relativo. El bloque MTP se descarto (2.384 tensores, sin claves `mtp.*`). El adaptador se distribuye aparte en `lora-adapter/` (sha256 0f6b706f…) para aplicarse en fp16 en tiempo de ejecucion.

## Capacidades

- Generacion de texto y razonamiento en ingles sobre una base Qwen3.8-27B.
- Comportamiento de agente y tool calling, aportado por el adaptador hermes (solo activo si se carga `lora-adapter/` en runtime).
- Capacidad multimodal de vision heredada de la arquitectura base (torre de vision presente y en F16), aunque la model card no documenta su uso.
- Razonamiento multi-paso en formato de transcripcion agente/herramienta: la calibracion se hizo con prompts de shell, puertos, systemd y notas.
- Modo "uncensored": ablacion que elimina parte de los filtros de alineamiento del modelo original.
- Soporte de decodificacion especulativa mediante el drafter `Launch80/Qwen3.8-27B-DFlash2-Int4-baked-drafter` (metodo `dflash`, 7 tokens especulativos) en la configuracion vLLM documentada.
- Capacidades multilingues: la model card solo declara `en`; no hay evidencia de soporte de otros idiomas.
- Etiquetas think: la model card menciona `--no-thinking` en el ejemplo de TensorFold, lo que implica que el modelo base soporta modo de razonamiento explicito.

## Casos de uso

- Agentes de automatizacion de operaciones: el adaptador hermes se entreno con transcripciones de shell, systemd y puertos, por lo que encaja en agentes que ejecutan comandos y leen salidas del sistema; requiere cargar el LoRA en vLLM.
- Tool calling en pipelines internos: con `--enable-lora` y `--max-lora-rank 32`, el modelo puede registrar herramientas y emitir llamadas estructuradas en un servidor vLLM propio.
- Procesamiento de documentos largos en ingles: la ventana de 131.072 tokens del ejemplo vLLM permite resumir o extraer datos de expedientes extensos en una sola pasada.
- Generacion de codigo y scripts de infraestructura: la calibracion orientada a terminales y la base Qwen favorecen la produccion de comandos y parches, aunque sin benchmarks publicos que lo cuantifiquen.
- Investigacion sobre cuantizacion: el repositorio sirve como caso de estudio reproducible de perdida de senal de un LoRA al re-cuantizar a INT4, con mediciones por modulo.
- Despliegue en hardware Intel: es uno de los pocos checkpoints documentados con vLLM 0.30.0 sobre Intel Arc Pro B70 y con imagen TensorFold para XPU, util para entornos sin NVIDIA.
- Experimentacion con contenido sin filtros: para investigacion de alineamiento y red teaming en ingles, asumiendo los riesgos legales y eticos de la licencia y del caracter uncensored.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta mediciones internas de cuantizacion: delta del adaptador del 0,125 % de la norma, retencion del 4,6–17,4 % tras INT4, error de cuantizacion del 7,3–9,1 % relativo y verificacion cualitativa en vLLM (logprobs de `curl` −0,5787 en base frente a −0,5134 con hermes; `The` −2,969 frente a −3,076). No hay MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: el cuerpo INT4 ocupa 18,73 GB en disco; con cache KV en fp8 y ventana de 131.072 tokens conviene reservar al menos 24 GB y, para contextos largos, 32–48 GB.
- GPU validadas por el autor: Intel Arc Pro B70 con vLLM 0.30.0 (`--quantization gptq --dtype float16 --kv-cache-dtype fp8 --enable-lora --max-lora-rank 32`), y DGX Spark GB10 (CUDA, torch 2.15.0+cu132) para la desconvolucion.
- GPU NVIDIA: no hay validacion publicada en la model card; GPTQ INT4 con group size 128 es compatible con kernels estandar de vLLM, pero el autor no aporta numeros en A100, H100 ni RTX 4090.
- Consumer GPU: por tamano (18,73 GB) encaja ajustadamente en RTX 4090 de 24 GB con contexto moderado; no se documenta prueba.
- Opciones de despliegue: vLLM ≥ 0.30 con `--enable-lora` y wrapper `punica_xpu`; imagen `tensorfold-xpu-b70:hermes-2026.11.24` con `serve`, `--context 256000`, `--prompt-cache-gib 0.25` y `--drafter`; TensorFold 1.3.4 sirve GPTQ INT4 pero no soporta adaptadores; Xenithium tampoco soporta adaptadores.
- Decodificacion especulativa: drafter `Launch80/Qwen3.8-27B-DFlash2-Int4-baked-drafter` con `num_speculative_tokens: 7`.
- Latencia y throughput: no disponibles; el autor advierte que LoRA sobre GPTQ con decodificacion especulativa en XPU no esta cubierto por sus mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Este checkpoint (muni501) | 27,36B | 131.072–256.000 (segun runtime) | GPTQ INT4 G128 + LoRA hermes | Swift Open License v1.0 | Cuerpo uncensored; el adaptador solo actua en runtime |
| ukisai/Swift-1.5-Qwen3.8-27b | no disponible | no disponible | BF16 (presumible) | Swift Open License v1.0 | Modelo base del post-entrenamiento; conserva el adaptador si se aplica en fp16 |
| ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-MTP | no disponible | no disponible | no disponible | "as upstream" | Ablacion uncensored con bloque MTP |
| greglechin/Swift-1.5-Qwen3.8-27B-Uncensored-GPTQ-Int4-sym-G128-MTP-BF16 | no disponible | no disponible | GPTQ INT4 G128 simetrica, MTP BF16 | SOL v1.0 (derivada) | Sin adaptador hermes; fuente del cuerpo INT4 |
| Qwen/Qwen3.8-27B | 27B (aproximado) | no disponible | BF16 | Apache-2.0 | Modelo original con alineamiento completo |

No hay datos de rendimiento comparativo entre estas variantes; la unica diferencia medida es la retencion del adaptador tras cuantizar.

## Limitaciones y advertencias

- El adaptador hermes no sobrevive al bake INT4: el cuerpo de este repo es efectivamente el Swift uncensored sin el LoRA. Cualquier evaluacion que inspeccione los pesos INT4 y concluya "no hay adaptador" esta leyendo el artefacto correctamente.
- Para obtener el comportamiento hermes hay que cargar `lora-adapter/` en runtime; TensorFold 1.3.4 y Xenithium no soportan adaptadores, por lo que en esas rutas el modelo no rinde como agente hermes.
- La calibracion se hizo con solo 96 muestras de transcripciones agente/tool-call; el slice de wikitext-2 fallo al cargar, lo que sesga la cuantizacion hacia ese dominio y puede degradar el rendimiento en texto general.
- El error de cuantizacion del cuerpo frente a su fuente BF16 es del 7,3–9,1 % relativo, no despreciable.
- Modelo "uncensored": la ablacion elimina parte de los filtros de alineamiento, con riesgo de generar contenido danino, sesgado o ilegal; no es apto para produccion orientada al publico sin moderacion adicional.
- Riesgo de alucinacion no cuantificado: no hay benchmarks que midan fidelidad ni tasas de error.
- Idiomas: solo se declara ingles; el rendimiento en castellano no esta verificado.
- Licencia Swift Open License v1.0 (no Apache-2.0 pese a la base Qwen): revisar condiciones de uso comercial antes de desplegar; la cadena de derivacion acumula varias licencias (Apache-2.0, SOL v1.0, "as upstream").
- La combinacion LoRA sobre GPTQ con decodificacion especulativa en XPU no esta validada por el autor; probar en la build concreta antes de confiar en ella.
- La validacion se hizo exclusivamente en Intel Arc Pro B70 y DGX Spark GB10; no hay numeros en NVIDIA.
- El repositorio tiene 88 descargas y 0 likes, sin senales de adopcion ni auditoria externa.

## Enlaces

- Hugging Face: https://huggingface.co/muni501/Swift-1.5-Qwen3.8-27B-Uncensored-hermes-v3-GPTQ-Int4
- Modelo base del post-entrenamiento: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- Ablacion uncensored: https://huggingface.co/ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-MTP
- Cuerpo GPTQ INT4 de origen: https://huggingface.co/greglechin/Swift-1.5-Qwen3.8-27B-Uncensored-GPTQ-Int4-sym-G128-MTP-BF16
- Bake INT4 de Launch80: https://huggingface.co/Launch80/Swift-1.5-Qwen3.8-27B-Uncensored-Int4-baked
- Adaptador hermes: https://huggingface.co/harness-hub/Qwen3.8-27B-hermes-adapted
- Drafter especulativo: https://huggingface.co/Launch80/Qwen3.8-27B-DFlash2-Int4-baked-drafter
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
