# LeonidasTGBU/Temple-Tiny-MiniCPM5-2B-Complete

## Resumen

Temple-Tiny-MiniCPM5-2B-Complete es un paquete de publicacion autocontenido construido sobre una arquitectura de tipo Llama (clase `LlamaForCausalLM`, 42 capas, 2048 dimensiones ocultas y 130.560 tokens de vocabulario) con aproximadamente 2.516 millones de parametros. Lo distribuye el usuario LeonidasTGBU bajo el paraguas de los tags `temple-models` y `runa-os`, como un bundle que no solo contiene los pesos en safetensors, sino tambien parches de motor para vLLM, kernels de serving, scripts de cuantizacion y sidecars de "engrams" (cartuchos de memoria entrenados que se acoplan en inferencia).

El problema que aborda es la extension de contexto y el almacenamiento de memoria asociativa: el bundle incluye una variante de atencion con latent multi-head (MLA) comprimido que reduce el KV cache de 43.008 bytes por token en bf16 a 2.520 bytes por token, una relacion de compresion de 17,07x, y reporta evaluacion de recall de aguja-en-pajar con 4/4 aciertos en posiciones de hasta 190.000 tokens. Ademas, la configuracion declara 131.072 posiciones maximas y un `rope_theta` de 1.000.000.

Su relevancia es experimental: se trata de un lanzamiento con 0 descargas y 0 likes, sin licencia declarada ni idiomas especificados, que documenta receipts de evaluacion (IFEval y GSM8K) y de rendimiento de serving. Es util como referencia de estudio de tecnicas de compresion de KV cache y engram-sidecars, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama (`LlamaForCausalLM`), 42 capas, hidden size 2048, 16 cabezas de atencion, 2 cabezas KV, head_dim 128 |
| Parametros totales | 2.516.756.480 (~2,52 B) |
| Parametros activos | no aplica (no es MoE; `is_moe: false`) |
| Longitud de contexto | 131.072 posiciones en configuracion; el receipt de serving valida 200.000 tokens con RoPE/yarn |
| Tipos de cuantizacion | bf16 (pesos publicados); artefactos cuantizados "H-Tern 5-Trit" incluidos en `htern/`; kernel de cuantizacion `packed_5trit_kernel.py` |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (1 shard, 4,69 GiB; repo total 5,7 GB), mas artefactos propios del bundle (kernels, `engine_patches/`, `engrams/`, `SHA256SUMS.txt`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de 42 capas con 16 cabezas de atencion y 2 cabezas KV (GQA con factor 8), `hidden_size` de 2048, `head_dim` de 128, `rope_theta` de 1.000.000 y vocabulario de 130.560 tokens. La suma de pesos reportada en el receipt de serving es de 5.033.557.128 bytes, coherente con un modelo bf16 de ~2,52 B de parametros y un archivo safetensors de 4,69 GiB.

Sobre esa base, el bundle incorpora componentes propietarios de LeonidasTGBU: `temple_vllm_plugin/` como plugin de vLLM, `serving_kernels/`, los scripts `engram_cartridge_v2.py`, `dual_engram_coadapt.py`, `packed_5trit_kernel.py` y `runa_flags.py`, y `runa/flags.toml`. Los sidecars de "engram" reportan metricas de NLL: el sidecar Quad/Tri-Donor (`engrams/quad/`) pasa con `base_nll=3,70443`, `true_engram_nll=3,378994` y `shuffled_hash_nll=3,683648`; el cartucho Cuckoo v2 (`engrams/v2/`) pasa con `base_nll=3,103563`, `plugged_nll=0,408722` y una ganancia de NLL de 2,694841. Se incluyen comprobaciones de MLA sub4 con `mla_latent_d_c=64` y `mla_rope_d_r=64`, diff maximo absoluto de absorcion 6e-08, y un chequeo de RoPE a 200.000 tokens con un unico buffer de 1.048.576 bytes y error maximo fp64 de 1,192e-07.

No se publica informacion sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset, ni sobre fases de RLHF, DPO o SFT. El nombre sugiere una derivacion de MiniCPM (etiquetada aqui como "MiniCPM5-2B"), pero la model card no documenta el procedimiento de mezcla ni el origen de los pesos base.

## Capacidades

- Generacion de texto conversacional (`pipeline: text-generation`, tag `conversational`).
- Razonamiento aritmetico de varios pasos: GSM8K con 0,7339 de exact match estricto (5-shot) y 0,7384 flexible.
- Seguimiento de instrucciones verificables: IFEval con 0,3623 de acierto estricto a nivel de prompt y 0,4892 a nivel de instruccion.
- Extension efectiva de contexto: recall de aguja-en-pajar 4/4 en profundidades 0,1/0,4/0,7/0,95 y posiciones 20k/80k/140k/190k.
- Cuantizacion de 5 trits mediante kernel empaquetado propio (`packed_5trit_kernel.py`), orientado a reduccion de huella en memoria.
- Integracion de sidecars de memoria ("engram cartridge" v2) que reducen la NLL al acoplarse, con coadaptacion dual documentada en scripts.
- Compatibilidad declarada con `text-generation-inference` y `endpoints_compatible`, y servicio via vLLM con plugin incluido.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Estudio academico de compresion de KV cache: el receipt `check1_mla_sub4_kv` demuestra una reduccion de 43.008 a 2.520 bytes por token (17,07x), lo que permite reproducir y auditar tecnicas de MLA latente en un modelo de 2,5 B.
- Evaluacion de sidecars de memoria asociativa: los engramas Cuckoo v2 rebajan la NLL de 3,10 a 0,41 en su conjunto de prueba, util como banco de pruebas de cartuchos de memoria intercambiables sin reentrenar los pesos.
- Pruebas de despliegue con vLLM: el bundle trae `temple_vllm_plugin` y comandos de `vllm serve` con `--max-model-len 16384` y `--gpu-memory-utilization 0.85`, adecuado para validar plugins personalizados en pipelines propios.
- Prototipos de conversacion multi-turno con contexto largo: con 131.072 posiciones declaradas y recall 4/4 a 190k tokens, sirve para experimentos de chat sobre documentos extensos en un solo pase.
- Razonamiento matematico de nivel escolar: GSM8K en ~0,73 permite usarlo como linea base de juguete en evaluaciones comparativas de modelos pequenos.
- Verificacion de integridad de artefactos: `SHA256SUMS.txt` y `sha256sum -c` permiten auditar cada archivo, util en entornos de investigacion con requisitos de reproducibilidad.
- Experimentos de cuantizacion 5-trit: los artefactos `htern/` y el kernel empaquetado servent para medir degradacion de calidad frente a bf16 en un modelo de 2,5 B.

## Benchmarks y rendimiento

Resultados publicados en el "Verified Evaluation Receipt" del bundle:

| Benchmark | Metrica | Valor | Error estandar | Tamano de muestra |
|---|---|---|---|---|
| IFEval | prompt-level strict acc | 0,3623 | 0,0207 | 541 |
| IFEval | prompt-level loose acc | 0,4140 | 0,0212 | 541 |
| IFEval | inst-level strict acc | 0,4892 | N/A | 541 |
| IFEval | inst-level loose acc | 0,5312 | N/A | 541 |
| GSM8K | exact_match strict (5-shot) | 0,7339 | 0,0122 | 1319 |
| GSM8K | exact_match flexible | 0,7384 | 0,0121 | 1319 |

No se proporcionan resultados de MMLU, HumanEval, MT-Bench ni otras pruebas. Los datos de serving reportados incluyen un throughput empirico de streaming de 827 GB/s en la comprobacion `check3_3x_tok_s_roofline` (el valor aparece truncado en el bundle), y la verificacion de MLA sub4 con perfil `k4v2_g128` y relacion de compresion de 2,194 en la sonda de perfil.

## Requisitos de hardware

- Inferencia en bf16: 4,69 GiB de pesos, por lo que encaja comodamente en cualquier GPU consumer con 8 GB o mas (RTX 3060 Ti/4060/4070/4080/4090) usando `device_map="auto"` con `torch.bfloat16`.
- Cuantizacion 5-trit: los artefactos `htern/` permiten reducir la huella respecto a bf16, aunque no se publica el tamano final ni la degradacion resultante.
- KV cache: en bf16 el modelo consume 43.008 bytes por token (8,011 GiB para contexto completo de 131k), lo que hace inviable atender contexto largo sin la ruta MLA sub4, que baja a 2.520 bytes por token (0,4694 GiB para el mismo tamano).
- GPUs recomendadas: para el contexto completo de 131k con KV cache bf16 se necesitan GPU de centro de datos con 24-80 GB (A10G, L4, A100, H100); con MLA sub4 el modelo cabe en GPU consumer de 12-16 GB.
- Opciones de despliegue: `transformers` (ejemplo en la model card), vLLM con `temple_vllm_plugin`, y `text-generation-inference` (tag declarado). No se menciona compatibilidad con llama.cpp, Ollama ni GGUF.
- Rendimiento: el receipt reporta 827 GB/s de streaming empirico sobre `cuda:0`; no se facilita latencia por token ni throughput en tokens/segundo.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa fiable: no se documentan modelos de referencia en la informacion proporcionada, ni la procedencia exacta de los pesos base. Como referencia estructural (no verificada contra el bundle), un modelo de 2,5 B con 42 capas y contexto de 131k se situaria en la franja de modelos pequenos con extension de contexto tipo Qwen2.5-3B o Llama-3.2-3B, pero no se han publicado en este bundle datos de MMLU, HumanEval ni comparativas directas.

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Temple-Tiny-MiniCPM5-2B-Complete | 2,52 B | 131.072 (200k validado en RoPE) | no disponible | 0 descargas, 0 likes |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no declarada: sin licencia explicita, no existe autorizacion clara para uso comercial ni para redistribucion; hay que contactar con el autor antes de cualquier despliegue.
- Idiomas no especificados: no se documenta cobertura multilingue; el IFEval y GSM8K sugieren evaluacion exclusivamente en ingles.
- Metadata de publicacion muy reciente (creado y actualizado el 2026-12-25, con 0 descargas y 0 likes): sin validacion externa ni comunidad que haya reproducido los receipts.
- Los receipts de evaluacion provienen del propio autor, sin enlace a trazas completas; el bloque JSON de IFEval y GSM8K aparece parcialmente truncado en la model card.
- La model card no documenta el dataset de entrenamiento ni si se aplico RLHF o DPO; el riesgo de sesgos no es evaluable.
- Fuerte dependencia de `trust_remote_code=True` y de codigo propietario en `engine_patches/`, lo que implica revisar el codigo antes de ejecutarlo en entornos de produccion.
- La evaluacion de 200k tokens se apoya en RoPE con factor yarn 1,0 y en el perfil MLA sub4; los resultados de recall 4/4 son sobre una unica configuracion de sonda, no un benchmark estandarizado.
- El rendimiento con cuantizacion 5-trit deja una calidad no caracterizada: no se publican metricas comparativas bf16 frente a trits empaquetados.
- Los sidecars de engram reportan ganancias de NLL muy grandes (de 3,10 a 0,41 en v2); conviene reproducirlas de forma independiente antes de asumir que se trasladan a tareas reales.

## Enlaces

- Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Tiny-MiniCPM5-2B-Complete
- Paper: no disponible
- Blog del autor: no disponible
- Repositorio de codigo: no disponible (los scripts y el plugin vLLM van dentro del propio repo de Hugging Face, en `engine_patches/`)
- Demos: no disponibles
