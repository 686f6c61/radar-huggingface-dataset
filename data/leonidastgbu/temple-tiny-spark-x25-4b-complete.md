# LeonidasTGBU/Temple-Tiny-Spark-X25-4B-Complete

## Resumen

Temple-Tiny-Spark-X25-4B-Complete es un paquete de publicacion autonoma de un modelo de lenguaje de tipo causal, desarrollado por el usuario LeonidasTGBU bajo la etiqueta de proyecto "temple-models" y el ecosistema "runa-os". El modelo se presenta con la arquitectura personalizada `Spark2_5ForCausalLM` y un total de 4.112.079.360 parametros segun los metadatos del Hub, empaquetados en un unico shard de safetensors de 15,32 GiB. Se distribuye como bundle completo que incluye pesos, parches de motor para vLLM, kernels de serving, scripts auxiliares y artefactos de cuantizacion en "5-Trit" (H-Tern).

El principal punto de interes tecnico es su configuracion de atencion tipo MLA (Multi-Head Latent Attention) con un `max_position_embeddings` declarado de 1.048.576 tokens (1M) y un `rope_theta` de 1.000.000. El bundle incluye una "receipt" de serving que reporta pruebas de aguja en pajar (NIAH) a 200.000 tokens con recall de 1,0 (4 de 4 aciertos) y una compresion de cache KV de 31,03x frente a BF16 (de 27,466 GiB a 0,8851 GiB para el contexto completo). Todo ello se acompana de un "Engram v2 Cuckoo Cartridge" que declara una ganancia de NLL de 4,19 puntos.

El modelo es relevante ahora porque propone una combinacion poco habitual de contexto ultralargo, cache KV comprimida y cuantizacion de trit empaquetada, orientada a despliegue eficiente en GPU de consumo. No obstante, se trata de una publicacion con cero descargas y cero likes en el momento de la consulta, sin licencia declarada ni benchmarks publicados mas alla de las pruebas internas del propio autor, por lo que debe tratarse como un experimento no validado de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con MLA (Multi-Head Latent Attention), `model_type: spark2_5` (`Spark2_5ForCausalLM`) |
| Parametros totales | 4.112.079.360 (~4,1B) segun metadatos del Hub; la receipt interna declara `active_params_b: 8.224` (dato inconsistente con el recuento del Hub) |
| Parametros activos | No aplica: `is_moe: false` |
| Longitud de contexto | 1.048.576 tokens (`max_position_embeddings`); la configuracion de serving de ejemplo limita a 16.384 |
| Tipos de cuantizacion | Artefactos H-Tern de cuantizacion "5-Trit" empaquetada (`packed_5trit_kernel.py`); pesos base en BF16; no se documentan GGUF ni AWQ/GPTQ |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (1 shard, 15,32 GiB); requiere `trust_remote_code=True` |

Otros parametros de arquitectura declarados en la receipt: 36 capas (`num_hidden_layers: 36`, todas de atencion), `hidden_size` de 2560, 16 cabezas de atencion, 4 cabezas KV (GQA), `head_dim` de 256, `vocab_size` de 131.072, `mla_latent_d_c` de 256 y `mla_rope_d_r` de 64.

## Arquitectura y entrenamiento

El modelo emplea un transformer causal denso de 36 capas con atencion MLA: en lugar de cachear las claves y valores completos por token, proyecta hacia un espacio latente de dimension 256 (`mla_latent_d_c`) con una parte de RoPE de dimension 64 (`mla_rope_d_r`). La receipt adjunta reporta un perfil de compresion `k4v2_g128` con un ratio de 31,03x frente a BF16 (4.752 bytes por token frente a 147.456), lo que reduce el coste de cache KV a 0,8851 GiB para 1M de tokens frente a 27,466 GiB en BF16. Se declara un error maximo absoluto de 6e-08 en la prueba de absorcion MLA, lo que indica que la implementacion esta verificada numericamente a nivel de kernel, aunque no por terceros.

No se dispone de informacion sobre el corpus de entrenamiento: numero de tokens, composicion del dataset, fases de preentrenamiento, ajuste supervisado, RLHF o DPO. Tampoco se documenta si el modelo partio de un checkpoint base existente o de entrenamiento desde cero. La unica innovacion tecnica documentada algo mas alla de la arquitectura es el "Engram v2 Cuckoo Cartridge", un modulo externo enchufable que, segun el autor, reduce la NLL media de 4,539 a 0,348 en su evaluacion interna (`nll_gain` de 4,191), junto con kernel de cuantizacion de 5 trits empaquetados. Ambos deben considerarse resultados no replicados.

## Capacidades

- Generacion de texto conversacional en modo autoregresivo con la libreria `transformers` (pipeline `text-generation`).
- Razonamiento de contexto largo: la prueba interna de NIAH a 200.000 tokens con cuatro profundidades (0,1, 0,4, 0,7 y 0,95) obtiene 4 aciertos sobre 4.
- Extraccion de informacion en contextos densos: la receipt referencia un test adicional de NIAH sobre 256 UUIDs (resultado truncado en la documentacion disponible).
- Soporte de serving optimizado mediante plugin propio de vLLM (`temple_vllm_plugin`) y kernels de serving incluidos en el bundle.
- Cuantizacion a 5 trits empaquetados (H-Tern) con kernel dedicado.
- Modulo de memoria externa opcional ("Engram v2 Cuckoo Cartridge") acoplable al modelo preentrenado.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma documentada.
- Multilingue: no disponible.
- Vision, audio o modalidad alternativa: no disponible.
- Modo "thinking" explicito: no disponible.

## Casos de uso

- Analisis de repositorios completos y documentacion extensa: con 1.048.576 tokens de ventana nominal, el modelo puede ingerir un monorepo o una base de conocimiento entera en un unico prompt y responder preguntas que requieran referencias cruzadas entre ficheros muy alejados, siempre que el despliegue se configure con `max-model-len` acorde (el ejemplo oficial lo limita a 16.384).
- Recuperacion tipo "needle in a haystack" sobre registros largos: los resultados internos de NIAH a 200k sugieren utilidad para localizar datos concretos en logs de auditoria, expedientes o transcripciones extensas, aunque estas pruebas no han sido replicadas por terceros.
- Resumen y extraccion de clausulas en contratos o normativas: con contextos largos y cache KV comprimida, el coste en memoria de un contexto de cientos de miles de tokens cae aproximadamente 31x respecto a BF16, lo que hace viable procesar documentos legales completos en una sola pasada.
- Serving economico en GPU de consumo: la combinacion de 4,1B de parametros, cuantizacion de 5 trits y kernels empaquetados esta disenada para bajar el requisito de VRAM frente a un modelo BF16 equivalente; adecuado para entornos de investigacion con una sola GPU.
- Experimentacion academica conMLA y cuantizacion de trits: el bundle incluye scripts de referencia (`packed_5trit_kernel.py`, `dual_engram_coadapt.py`, `engram_cartridge_v2.py`) que permiten reproducir y extender los experimentos de cache latente y memoria externa.
- Investigacion sobre memoria externa desacoplada: el "Engram" actua como modulo enchufable con su propia metrica de evaluacion, util como punto de partida para estudiar tecnicas de aumento de conocimiento sin reentrenar los pesos.
- Prototipado de asistentes conversacionales anclados en corpus propios, siempre que se valide previamente la calidad de salida, ya que no hay licencia declarada ni evaluaciones independientes que garanticen su idoneidad en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay valores de MMLU, HumanEval, GSM8K u otros benchmarks estandar en la model card ni en los metadatos consultados. Las unicas cifras son las de autoevaluacion del autor dentro de la receipt de serving:

| Prueba interna | Metrica | Valor |
|---|---|---|
| NIAH a 200.000 tokens | Needle recall | 1,0 (4/4) |
| NIAH a 200.000 tokens | Error maximo RoPE en fp64 | 1,192e-07 |
| Compresion de cache KV (MLA) | Ratio frente a BF16 | 31,03x |
| Compresion de cache KV (MLA) | Memoria de contexto a 1M | 0,8851 GiB frente a 27,466 GiB |
| Engram v2 Cartridge | NLL base / con engram | 4,539 / 0,348 |
| Engram v2 Cartridge | Ganancia de NLL | 4,191 |

Estos datos provienen de un unico resultado de evaluacion generado por el propio autor en su maquina (`/home/templehorse/...`) y no han sido reproducidos de forma independiente. Ademas, existe una inconsistencia visible: la receipt declara 8,224B de parametros activos mientras que el Hub reporta 4,112B de parametros totales y `is_moe: false`, lo que sugiere que la receipt puede corresponder a un checkpoint distinto o a una version anterior.

## Requisitos de hardware

- VRAM en BF16: el shard de pesos ocupa 15,32 GiB, por lo que la inferencia en BF16 requiere en torno a 16-18 GiB de VRAM solo para pesos, mas overhead de activaciones y cache KV. Cabria en una A100 40GB, H100, RTX A6000 48GB o dos RTX 4090.
- Con cuantizacion de 5 trits empaquetada (H-Tern): el bundle incluye el kernel correspondiente, pero no se documenta el tamano resultante ni el ahorro de VRAM; no disponible.
- Cache KV: con MLA, 1M de tokens requiere aproximadamente 0,8851 GiB segun la receipt; exprimir el contexto completo de 1M sigue siendo inviable en GPUs de consumo por el coste de atencion, aunque el ejemplo de serving en vLLM se limita a `--max-model-len 16384`.
- GPU recomendadas: no se indican oficialmente. La receipt referencia `effective_device: cuda:0` y un directorio local con checkpoint `master_bf16_hf`.
- Cabe en GPU de consumo: si el despliegue en BF16 no entra en 24 GiB por el margen de activaciones; habria que recurrir a cuantizacion o a descarga por capas con `device_map="auto"`, que reparte los pesos entre GPU y CPU/RAM.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (necesario por codigo personalizado), vLLM con el plugin incluido (`engine_patches/temple_vllm_plugin`), script de arranque `run_with_engrams.py`. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; la receipt incluye un P4 roofline receipt sin cifras de tokens por segundo en la parte visible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye suficientemente evaluaciones publicas ni declaracion de licencia o idioma para contrastar de forma fiable este modelo con alternativas de tamano similar (4B) como Qwen3-4B, Llama-3.2-3B, Gemma-3-4B o Mistral-Ministral. Se indican a continuacion las diferencias estructurales conocidas, pero las filas de rendimiento y licencia no esta disponibles para el modelo evaluado:

| Aspecto | Temple-Tiny-Spark-X25-4B | Alternativas de ~4B (referencia general) |
|---|---|---|
| Parametros totales | 4,112B | 3-4B en modelos comparables de Qwen, Llama y Gemma |
| Contexto | 1.048.576 tokens | Habitualmente 32k-128k en configuracion base; 1M solo con extensiones |
| Arquitectura | MLA con cache KV comprimida | GQA estandar o MLA en modelos recientes de DeepSeek/Qwen |
| Licencia | No disponible | Apache 2.0, Llama Community o Gemma Terms segun familia |
| Benchmarks publicos | No disponibles | Publicados y replicados por la comunidad |
| Validacion comunitaria | 0 descargas, 0 likes, sin evaluaciones independientes | Amplia adopcion y herramientas de terceros |

## Limitaciones y advertencias

- Ausencia de licencia: la model card no declara licencia, lo que impide usar el modelo de forma comercial sin aclaracion expresa del autor; por defecto, los derechos serian reservados.
- Cero validacion externa: 0 descargas y 0 likes en el Hub, sin benchmarks publicos, sin revision por pares ni evaluaciones de terceros. Las cifras de NIAH y NLL provienen exclusivamente de una receipt del propio autor.
- Inconsistencia de parametros: metadatos del Hub indican 4,112B de parametros totales y `is_moe: false`, mientras que la receipt interna declara 8,224B de parametros activos. Este desajuste debe investigarse antes de confiar en la documentacion.
- Requisito de `trust_remote_code=True`: obligatorio en `transformers` y vLLM, lo que implica ejecutar codigo arbitrario del autor. Riesgo de seguridad no mitigado por revision comunitaria.
- Riesgo de alucinacion: no hay resultados de MMLU, HumanEval ni pruebas de factualidad; el modelo no ha sido alineado de forma documentada (sin mencion a SFT, RLHF ni DPO).
- Idiomas y dominio: no se declara cobertura linguistica; la aritmetica simple ("Explain why 17 is prime") es el unico prompt empleado en los ejemplos oficiales, lo que no demuestra calidad general.
- Dependencia de kernels e "engrams" no estandar: el rendimiento prometido depende de artefactos propios (`temple_vllm_plugin`, `packed_5trit_kernel.py`, `engram_cartridge_v2.py`) cuyo soporte y compatibilidad a largo plazo no estan garantizados.
- Transformaciones de contexto: las pruebas a 200k usan RoPE con `yarn_factor: 1.0`; no se documenta la estabilidad de la atencion a traves de toda la ventana de 1M.
- Tamano del repo: 17,3 GB, superior al de los pesos base, por la inclusion de parches, manifiestos y artefactos; hay que verificar los checksums (`sha256sum -c SHA256SUMS.txt`) antes de desplegar.
- Uso en produccion: no recomendado sin evaluacion propia de calidad, licencia y auditoria del codigo personalizado en ejecucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Tiny-Spark-X25-4B-Complete
- Perfil del autor: https://huggingface.co/LeonidasTGBU
- No se han encontrado en la busqueda web papers, blogs, repositorios independientes ni demos adicionales asociados a este modelo.
