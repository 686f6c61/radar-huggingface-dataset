# LeonidasTGBU/Temple-Tiny-Q389B-Complete

## Resumen

Temple-Tiny-Q389B-Complete es un paquete de publicacion autocontenido del modelo Temple-Tiny, identificado en los metadatos del Hub como un Transformer denso de la familia `qwen3_5_text` (`Qwen3_5ForCausalLM`) con 8.953.803.264 parametros y 32 capas. Lo publica el usuario LeonidasTGBU dentro de los proyectos etiquetados como `temple-models` y `runa-os`, con fecha de empaquetado del 25 de diciembre de 2026.

El modelo resuelve generacion de texto conversacional con una ventana de contexto nominal de 262.144 posiciones, combinada con una atencion multi-query latente (MLA) y un procedimiento de compresion de cache KV denominado `k4v2_g128` que reduce el consumo de KV de 32.768 a 1.056 bytes por token (relacion de compresion 31,03x en el recibo de serving). El repositorio, de 18,4 GB, no contiene solo pesos: incluye parches de motor para vLLM, kernels de serving, un manifiesto SHA-256 y dos sidecars "engram" (cuadruple/trivalente en `engrams/quad/` y cartucho v2 en `engrams/v2/`) con sus propias metricas de NLL.

Su relevancia practica es limitada pero especifica: se trata de un checkpoint de investigacion muy reciente (creado el mismo dia de esta ficha), con cero descargas y cero likes en el Hub, sin licencia declarada y sin idiomas declarados. Es un artefacto pensado para validacion tecnica de una infraestructura de serving y de un esquema de recuperacion por "engrams", no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso, `qwen3_5_text` (`Qwen3_5ForCausalLM`), 32 capas totales y 8 capas de atencion, MLA con `d_c`=256 y `d_r`=64 |
| Parametros totales | 8.953.803.264 |
| Parametros activos | No aplica (el recibo de serving indica `is_moe: false`) |
| Longitud de contexto | `max_position_embeddings` = 262.144; serving validado con `--max-model-len 16384` en el ejemplo y prueba NIAH a 200.000 |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el recibo menciona un kernel `packed_5trit_kernel.py` en el bundle, sin cuantizaciones GGUF declaradas) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Safetensors (1 shard, 16,68 GiB) |
| Tamano del repositorio | 18,4 GB |
| Hidden size | 4096 |
| Cabezas de atencion | 16 Q / 4 KV, `head_dim`=256 |
| Vocabulario | 248.320 tokens |
| `rope_theta` | 1.000.000 |
| Cache KV por token | 32.768 bytes en bf16; 1.056 bytes con `k4v2_g128` (compresion 31,03x) |
| Libreria | `transformers` (con `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo es un Transformer causal denso con 32 capas, de las cuales 8 son de atencion, `hidden_size`=4096, 16 cabezas de query y 4 de clave/valor con `head_dim`=256. La atencion es de tipo MLA (multi-head latent attention) con latente `d_c`=256 y componente RoPE `d_r`=64, con `rope_theta`=1.000.000. El bundle incorpora una ruta de servicio con submuestreo de KV (`sub4_profile: k4v2_g128`) que lleva la cache a 1.056 bytes por token; el recibo reporta una diferencia maxima por absorcion de 6e-08 y una prueba NIAH a 200.000 tokens con 4/4 aciertos y `yarn_factor`=1,0, con un error maximo de 1,192e-07 en RoPE en FP64.

El paquete tambien incluye dos mecanismos externos de tipo "engram": `engrams/quad/` (cuadruple/trivalente) con `base_nll`=3,844825, `true_engram_nll`=3,361149 y `shuffled_hash_nll`=3,808655, marcado como `passed=True`; y `engrams/v2/`, un cartucho Cuckoo con `base_nll`=2,951122, `plugged_nll`=0,302222 y ganancia de NLL de 2.648899, tambien validado. La composicion del dataset de entrenamiento, el numero de tokens vistos y si se aplicaron RLHF, DPO u otro postentrenamiento no estan disponibles en la informacion publicada.

Entre los parches de motor incluidos figuran `temple_vllm_plugin/`, `serving_kernels/`, `scripts/engram_cartridge_v2.py`, `scripts/dual_engram_coadapt.py`, `scripts/packed_5trit_kernel.py`, `scripts/runa_flags.py` y `runa/flags.toml`, junto con un recibo de roofline etiquetado `eval.fleet_200k_mla_3x_gate_v1`.

## Capacidades

- Generacion de texto conversacional en un unico turno y multi-turno (tag `conversational`).
- Seguimiento de instrucciones, medido con IFEval: 0,4288 en `prompt_level_strict_acc` y 0,5360 en `inst_level_strict_acc` sobre `sample_len`=541.
- Razonamiento aritmetico de varios pasos, medido con GSM8K 5-shot: 0,2229 en extraccion estricta y 0,8840 en extraccion flexible sobre 1.319 muestras.
- Contexto muy largo: ventana configurada de 262.144 tokens y prueba de recuperacion tipo needle-in-a-haystack a 200.000 tokens con recall 1,0 en cuatro profundidades (0,1; 0,4; 0,7; 0,95).
- Serving compatible con endpoints de tipo OpenAI, segun el tag `endpoints_compatible` y el plugin `temple_vllm_plugin`.
- Recuperacion aumentada mediante "engrams" (cartucho v2 y variante cuadruple) como complemento opcional sobre los pesos base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision, audio y agentes multi-paso: no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito: no disponible; la model card no menciona etiquetas think.
- Cobertura multilingue: no disponible (no se declaran idiomas).

## Casos de uso

- Validacion de una nueva ruta de serving con MLA y cache KV comprimida: usar `k4v2_g128` frente a bf16 en el mismo A100 con `--max-model-len 16384` para verificar que la absorcion de la latente no degrada la perplejidad (diferencia maxima reportada de 6e-08) antes de adoptar el esquema en produccion.
- Procesamiento de documentos muy largos: con 262.144 posiciones nominales y 1,056 bytes de KV por token, el modelo puede ingerir un libro completo en una ventana sin agotar la VRAM, algo imposible con cache bf16 (6,1 GiB solo de KV a 200.000 tokens).
- Recuperacion exacta sobre corpus extensos: la prueba NIAH a 200.000 tokens con recall 1,0 lo hace adecuado para tareas de extraccion de datos enterrados en contexto largo, siempre que se valide con datos propios.
- Investigacion sobre recuperacion externa por "engrams": los sidecars permiten comparar NLL base frente a NLL con cartucho conectado (2,951122 frente a 0,302222 en `engrams/v2/`), un escenario util para experimentos sobre memorias externas hash-indexadas en lugar de ampliar parametros.
- Generacion de texto conversacional en entornos de investigacion: el tag `conversational` y la compatibilidad con la API de vLLM permiten desplegarlo como endpoint interno para pruebas de evaluacion de usuarios.
- Reproduccion de evaluaciones comparables: IFEval y GSM8K 5-shot ya tienen recibos publicados, por lo que sirve como punto de partida para medir el efecto de cambios en el motor de inferencia sobre el rendimiento de razonamiento.
- Integracion en pipelines de `transformers`: con `trust_remote_code=True` y `device_map="auto"` se puede incrustar en scripts existentes para generar respuestas cortas (`max_new_tokens`=128 en el ejemplo oficial).

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Desviacion estandar | Muestras |
|---|---|---|---|---|
| IFEval | `prompt_level_strict_acc` | 0,4288 | 0,0213 | 541 |
| IFEval | `prompt_level_loose_acc` | 0,4399 | 0,0214 | 541 |
| IFEval | `inst_level_strict_acc` | 0,5360 | N/A | 541 |
| IFEval | `inst_level_loose_acc` | 0,5444 | N/A | 541 |
| GSM8K (5-shot) | `exact_match` strict-match | 0,2229 | 0,0115 | 1.319 |
| GSM8K (5-shot) | `exact_match` flexible-extract | 0,8840 | 0,0088 | 1.319 |
| NIAH sintetico | Recall a 200.000 tokens | 4/4 (1,0) | N/A | 4 posiciones |
| Engram cuadruple | NLL base / con engram / shuffled | 3,844825 / 3,361149 / 3,808655 | N/A | no disponible |
| Engram v2 | NLL base / plugged / ganancia | 2,951122 / 0,302222 / 2,648899 | N/A | no disponible |

No se han publicado resultados de MMLU, HumanEval, MBPP ni de benchmarks comparativos frente a terceros en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en `bfloat16`: los pesos ocupan 17.907.656.616 bytes (16,68 GiB), por lo que se necesitan aproximadamente 18-20 GiB solo para el modelo, mas cache KV y overhead. Con el ejemplo de la model card (`--gpu-memory-utilization 0.85`), dos GPUs de 24 GB o una A100 de 40/80 GB cubren la carga con holgura.
- Cache KV: 32.768 bytes por token en bf16 (6,104 GiB para 200.000 tokens); 1.056 bytes por token con `k4v2_g128` (0,1967 GiB para la misma longitud).
- GPU recomendadas: el recibo de serving indica `effective_device: cuda:0` sobre un A100; el ejemplo de vLLM del autor usa una configuracion de A100 (`p5_colab_a100_ship`). H100 es adecuada por rendimiento, pero no esta reportada en la informacion disponible.
- Encaje en GPU de consumo: no hay datos. Con 8,95 miles de millones de parametros en bf16, una RTX 4090 de 24 GB entra con margen ajustado y requiere reducir `max-model-len` o usar cuantizacion, que no se proporciona en el repositorio.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; vLLM con el plugin `engine_patches/temple_vllm_plugin`; inferencia directa con `run_with_engrams.py` y `requirements.txt`. No se mencionan llama.cpp, GGUF, Ollama ni TGI.
- Throughput y latencia: el recibo incluye un bloque `check3_3x_tok_s_roofline` con `empirical_stre...` truncado, pero el valor numerico no esta disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Temple-Tiny-Q389B-Complete | 8,95 B (denso, 32 capas, 8 de atencion) | 262.144 | IFEval strict 0,4288; GSM8K strict 0,2229 / flexible 0,8840 | No disponible | Publico en el Hub, 0 descargas |
| Alternativas de 8-9 B de la familia Qwen (p. ej. Qwen3 8B) | ~8 B | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha |
| Modelos con atencion MLA de imagenes similares | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para construir una comparativa rigurosa con modelos equivalentes; los valores de los modelos alternativos no deben asumirse.

## Limitaciones y advertencias

- Licencia no declarada: sin licencia explicita no hay permiso claro de uso comercial, redistribucion ni modificacion. No desplegar en produccion sin aclaracion del autor.
- Idiomas no declarados: no hay garantia de cobertura multilingue ni del comportamiento fuera del ingles, unico idioma implicito en los ejemplos de la model card.
- Riesgo de alucinacion: no publicados datos de calibracion, veracidad ni evaluaciones de factibilidad. Los 0,2229 de GSM8K en extraccion estricta indican que el formato de la respuesta es fragil aunque el valor sea correcto en el 88,40 % de los casos con extraccion flexible.
- IFEval en torno al 43-54 % indica seguimiento de instrucciones formato-dependiente mejorable.
- El repositorio exige `trust_remote_code=True`: ejecuta codigo incluido en el bundle y en los scripts de `engine_patches/`; auditar antes de servir en un entorno compartido.
- El bundle contiene scripts ejecutables (`engram_cartridge_v2.py`, `dual_engram_coadapt.py`, `packed_5trit_kernel.py`, `runa_flags.py`), un manifiesto `SHA256SUMS.txt`, kernels de serving y una licencia ausente; el riesgo de cadena de suministro es alto y conviene verificar el manifiesto antes de instalar.
- Fecha de subida identica a la consulta (25-12-2026), con cero descargas y cero likes: no existe evidencia externa de uso ni revision por terceros.
- Las metricas de "engrams" se basan en NLL su propia distribucion; no equivalen a mejora en tareas aguas abajo y no hay evaluaciones cruzadas publicadas.
- La compatibilidad de endpoints se declara solo como tag; el ejemplo de vLLM limita `--max-model-len` a 16384 aunque el maximo configurado sea 262.144, por lo que el uso real de contexto largo depende del kernel y de la memoria disponible.

## Enlaces

- [Hugging Face: LeonidasTGBU/Temple-Tiny-Q389B-Complete](https://huggingface.co/LeonidasTGBU/Temple-Tiny-Q389B-Complete)
- No se han encontrado otros enlaces (papers, blogs, repositorios de codigo o demos) en la informacion proporcionada.
