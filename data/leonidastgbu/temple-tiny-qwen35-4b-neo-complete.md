# LeonidasTGBU/Temple-Tiny-Qwen35-4B-Neo-Complete

## Resumen

Temple-Tiny-Qwen35-4B-Neo-Complete es un paquete de publicacion auto-contenido del modelo base Qwen3_5ForCausalLM, empaquetado por el autor LeonidasTGBU el 25 de diciembre de 2026 bajo las etiquetas `temple-models` y `runa-os`. Se distribuye como un unico shard de pesos safetensors de 7,83 GiB (10,3 GB de repositorio completo) junto con parches de motor, kernels de serving, scripts de cartuchos "engram" y artefactos cuantizados H-Tern de 5 trits. El modelo base tiene 4.205.751.296 parametros y una ventana de contexto nominal de 262.144 posiciones segun la configuracion incluida.

El interes practico radica en su combinacion de arquitectura tipo MLA (multi-head latent attention) con solo 8 capas de atencion de 32 totales, 16 cabezas de atencion y 4 cabezas KV con `head_dim` 256, lo que reduce drasticamente el coste de KV cache: el recibo de serving declara 1.056 bytes por token frente a 32.768 bytes en bf16 estandar, una compresion de 31,03x. Ademas incluye un cartucho engram v2 con ganancia de NLL declarada de 2,589 y un plugin de vLLM empaquetado.

Conviene tratarlo con cautela: la licencia y los idiomas no estan declarados, el autor no es un laboratorio conocido y las cifras de evaluacion proceden de un "recibo" generado por el propio autor, no de un leaderboard independiente. Es un modelo relevante ahora por su interes experimental en tecnicas de compresion de KV y engramas externos, mas que como sustituto de modelos frontier.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3_5ForCausalLM con MLA (multi-head latent attention), 32 capas totales y 8 capas de atencion |
| Parametros totales | 4.205.751.296 (~4,2 B) |
| Parametros activos | No aplica: `is_moe: false` |
| Longitud de contexto | 262.144 posiciones (`max_position_embeddings`), RoPE con `rope_theta` 1e6 |
| Tipos de cuantizacion | bf16 (pesos publicados), H-Tern de 5 trits (artefactos en `htern/`), sin cuantizaciones GGUF publicadas |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (1 shard, 7,83 GiB) |
| Dimension oculta | 2560 |
| Cabezas de atencion | 16 (4 cabezas KV), `head_dim` 256 |
| Vocabulario | 248.320 tokens |
| Dimension latente MLA | `d_c` 256, `d_r` 64 |
| Libreria | transformers (con `trust_remote_code=True`) |
| Descargas / likes | 210 / 0 |

## Arquitectura y entrenamiento

La configuracion declarada describe un modelo denso de 32 capas con `hidden_size` 2560, donde solo 8 capas son de atencion y el resto son capas de tipo feed-forward o recurrente; el fabricante no detalla la composicion exacta de las 24 capas no atencionales. El componente diferencial es la atencion MLA: proyecta claves y valores a latentes de 256 dimensiones mas una componente RoPE de 64, y la cacheaa con un perfil `k4v2_g128` que deja el coste de KV en 1.056 bytes por token. El recibo de serving reporta un `compression_ratio` de 31,03x respecto a bf16 y una prueba de aguja en pajar a 200.000 tokens con 4 aciertos de 4 (`needle_recall: 1.0`), ademas de un error maximo en fp64 de 1,192e-07 en la aplicacion de RoPE, sin factor YaRN.

El entrenamiento no esta documentado en la model card: no se indican tokens de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO o destilacion. Lo que si se detalla es un sistema de "engramas" o cartuchos externos indexados por hash: el sidecar `engrams/quad` reporta `base_nll=3.378386` frente a `true_engram_nll=3.236585` (con `shuffled_hash_nll=3.380177` como control), y el cartucho v2 Cuckoo reporta `base_nll=2.898826` y `plugged_nll=0.30936`, lo que implica una ganancia de NLL de 2,589. El paquete incluye tambien kernels de 5 trits empaquetados (`packed_5trit_kernel.py`) y un plugin de vLLM propio con la flag `eval.fleet_200k_mla_3x_gate_v1`.

## Capacidades

- Generacion de texto conversacional en formato de chat, con etiquetas think para razonamiento interno.
- Razonamiento matematico de varios pasos: GSM8K con `flexible-extract` de 0,8226 en 1.319 muestras.
- Seguimiento estricto de instrucciones: IFEval con 0,7172 en precision estricta a nivel de prompt y 0,7866 a nivel de instruccion.
- Ventana de contexto muy larga: configuracion de 262.144 tokens y recuperacion verificada de informacion enterrada a 200.000 tokens.
- Serving compatible con endpoint estilo OpenAI mediante el plugin de vLLM incluido.
- Capacidades multilingues: no disponible (los idiomas no estan declarados).
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Soporte de vision o audio: no disponible; el tipo de modelo es `text-generation` con encoder text-only.
- Cuantizacion experimental de 5 trits mediante kernel propio empaquetado.

## Casos de uso

- Evaluacion de compresion de KV cache: el recibo de serving acredita 1.056 bytes por token frente a 32.768 en bf16, lo que convierte al modelo en un banco de pruebas para arquitecturas MLA que aspiran a atender contextos de 200.000 tokens en una sola GPU.
- Recuperacion de informacion en documentos muy largos: con 262.144 posiciones y agujeros verificados a profundidades 0,1, 0,4, 0,7 y 0,95, sirve para prototipos de busqueda semantica dentro de repositorios legales o tecnicos extensos.
- Investigacion sobre memoria externa tipo engrama: el paquete incluye `engram_cartridge_v2.py` y `dual_engram_coadapt.py`, util para reproducir la reduccion de perplejidad declarada de 2,589 sin reentrenar pesos.
- Despliegue con razonamiento matematematico asistido: el resultado de 0,8226 en GSM8K con extraccion flexible permite usarlo como tutor o corrector paso a paso en entornos academicos donde no se requiera exactitud rigida.
- Generacion de texto conversacional con seguimiento de instrucciones: los 0,7866 de IFEval a nivel de instruccion lo hacen viable para asistentes con plantillas estrictas de formato.
- Experimentacion con cuantizacion no binaria: los artefactos H-Tern de 5 trits mas `packed_5trit_kernel.py` permiten medir perdida de calidad frente a bf16 en un modelo de 4,2 B.
- Serving compatible con clientes OpenAI: el plugin `temple_vllm_plugin` habilita `vllm serve` con `--trust-remote-code`, integrable en pruebas de carga y pipelines de inferencia internos.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Muestras | Desviacion estandar |
|---|---|---|---|---|
| IFEval | Prompt-level strict accuracy | 0,7172 | 541 | 0,0194 |
| IFEval | Instruction-level strict accuracy | 0,7866 | 541 | no disponible |
| IFEval | Prompt-level loose accuracy | 0,7505 | 541 | 0,0186 |
| IFEval | Instruction-level loose accuracy | 0,8153 | 541 | no disponible |
| GSM8K | Exact match (strict-match) | 0,0144 | 1.319 | 0,0033 |
| GSM8K | Exact match (flexible-extract) | 0,8226 | 1.319 | 0,0105 |
| GSM8K | Numero de shots | 5 | - | - |

Advertencia sobre la evaluacion: el resultado de GSM8K con extraccion estricta (0,0144) frente a extraccion flexible (0,8226) indica que el modelo no sigue el formato de respuesta esperado por el evaluador, por lo que su rendimiento "real" penalizado es practicamente nulo pese a acertar cuando el evaluador parsea libremente. No hay comparativas independientes disponibles.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 8,4 GB de pesos (8.411.558.400 bytes), mas KV cache reducida; el recibo mide 6,104 GiB de contexto en bf16 a longitud maxima frente a 0,1967 GiB con la compresion MLA sub4.
- GPU recomendadas: NVIDIA H100 o A100 80 GB para contextos de 200.000 tokens con margen; A10G o L40S 48 GB para despliegues de hasta 32.000 tokens.
- Consumer GPU: cabe en una RTX 4090 de 24 GB en bf16 con slots reducidos, ya que los pesos ocupan unos 8,4 GB y el KV cache MLA es ancho de 1.056 bytes por token.
- Despliegue: `transformers` con `trust_remote_code=True`, vLLM previa instalacion del plugin empaquetado (`pip install -e ./engine_patches/temple_vllm_plugin`), scripts propios `run_with_engrams.py`, y por la arquitectura MLA y los kernels personalizados el uso de llama.cpp u Ollama no esta documentado ni confirmado.
- Throughput y latencia: no hay cifras completas en la informacion disponible; el recibo menciona un bloque `check3_3x_tok_s_roofline` pero su contenido esta truncado y no permite citar valores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Temple-Tiny-Qwen35-4B-Neo-Complete | 4,2 B | 262.144 | GSM8K flex 0,8226; IFEval strict 0,7172 | no disponible | Hugging Face, 210 descargas |
| Modelos de la familia Qwen 4B | ~4 B | no disponible en esta ficha | no disponible | no disponible | Hugging Face |
| Llama 3.2 3B Instruct | 3,2 B | 128.000 (segun documentacion publica) | no disponible en esta ficha | Llama 3.2 Community | Hugging Face |
| Gemma 3 4B | ~4 B | no disponible en esta ficha | no disponible | Gemma Terms of Use | Hugging Face |

No se dispone de datos verificados en la informacion proporcionada para comparar cifras benchmark, licencia o contexto de las alternativas; las filas de terceros se incluyen solo como referencia de categoria y deben verificarse en sus fichas originales antes de citarse.

## Limitaciones y advertencias

- Licencia no declarada: sin terminos publicados no puede asumirse permiso de uso comercial; hay que contactar con el autor antes de produccion.
- Idiomas no documentados: los resultados multilingues son desconocidos y no debe asumirse cobertura en castellano.
- Resultado estricto de GSM8K de 0,0144: el modelo no respeta el formato de respuesta esperado y penaliza fuertemente en evaluaciones automaticas rigidas.
- Evaluaciones auto-reportadas: los recibos JSON los genera el autor, incluyen bloques truncados (`check3_3x_tok_s_roofline`) y no han sido replicados por terceros.
- Los datasets de entrenamiento no se describen, lo que impide evaluar sesgos, contaminacion de benchmarks o memorizacion.
- Requiere `trust_remote_code=True` tanto en transformers como en vLLM: implica ejecutar codigo de terceros en la carga del modelo.
- Arquitectura MLA y kernels de 5 trits experimentales: el soporte fuera del plugin del autor no esta garantizado y puede requerir parches manuales.
- Riesgo de alucinacion en contextos muy largos: la prueba de aguja con 4 de 4 aciertos es una verificacion minima y no garantiza calidad consistente a 200.000 tokens.
- Sin historial de mantenimiento ni comunidad (0 likes, 210 descargas): el proyecto puede quedar sin soporte.
- Este fichero no debe considerarse recomendacion de produccion sin validacion independiente de calidad y seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Tiny-Qwen35-4B-Neo-Complete
- Repositorio del paquete: safetensors, `engine_patches/`, `engrams/`, `htern/`, `SHA256SUMS.txt` dentro del propio repo.
- Paper o blog del autor: no disponible.
- Demos o Spaces: no disponible.
- Otros enlaces relevantes en la busqueda web: no disponible.
