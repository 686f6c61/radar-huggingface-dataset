# LeonidasTGBU/Temple-Tiny-Qwen3-1.7B-Complete

## Resumen
Temple-Tiny-Qwen3-1.7B-Complete es un paquete publico de pesos y parches de inferencia construido sobre la arquitectura Qwen3, publicado por el usuario LeonidasTGBU dentro de la familia que el autor denomina "temple-models" y "runa-os". El artefacto principal es un checkpoint de 1.720.574.976 parametros en formato safetensors (3,20 GiB) con arquitectura `Qwen3ForCausalLM`, orientado a generacion de texto conversacional. El repositorio anade, ademas de los pesos, un conjunto de parches de motor (`temple_vllm_plugin`, `serving_kernels`, kernels de cuantizacion 5-trit), *sidecars* experimentales tipo "engram" y un manifiesto `SHA256SUMS.txt` con verificacion SHA-256 de todos los ficheros.

La propuesta tecnica relevante es la combinacion de un modelo denso de 1,7 B con modificaciones de inferencia documentadas en el README: atencion con compresion KV tipo MLA, RoPE con extension para contextos de 200.000 tokens en las pruebas del autor y cuantizacion trit (5-trit). Conviene senalar que muchas de estas afirmaciones provienen de "recibos" de ejecucion generados por el propio autor y no de evaluaciones independientes: no hay resultados publicados en benchmarks estandar (MMLU, HumanEval, GSM8K) ni informacion sobre el dataset de entrenamiento, y el repositorio acumula 0 descargas y 0 likes en el momento de la redaccion.

Por todo ello, la ficha debe leerse como documentacion de un experimento abierto y autoeditado mas que como un modelo listo para produccion: la licencia no esta declarada, los idiomas no estan declarados y los datos de rendimiento disponibles son internos al propio bundle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`Qwen3ForCausalLM`), 28 capas, atencion con GQA (16 cabezas Q, 8 cabezas KV, head_dim 128) |
| Parametros totales | 1.720.574.976 (~1,72 B) |
| Parametros activos | No aplica (modelo denso, `is_moe: false`) |
| Longitud de contexto | 40.960 tokens (`max_position_embeddings`); el README reporta pruebas de longitud de aguja en 200.000 tokens con RoPE escalado |
| Tipos de cuantizacion | bfloat16 (pesos principales); artefactos cuantizados experimentales "5-trit" incluidos en `htern/`; no se documenta soporte GGUF/AWQ/GPTQ |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (1 shard, ~3,20 GiB), libreria `transformers` con `trust_remote_code=True` |

Otros datos de arquitectura declarados: `hidden_size` 2048, `rope_theta` 1.000.000, `vocab_size` 151.936, `weight_bytes` 3.441.185.608.

## Arquitectura y entrenamiento
El modelo sigue la arquitectura Qwen3 en su variante pequena: pila decoder-only de 28 capas, `hidden_size` 2048, atencion con cabezas de clave/valor compartidas en relacion 2:1 (16 Q frente a 8 KV) y `head_dim` 128, con RoPE de base 1.000.000 sobre posiciones hasta 40.960. El paquete incluye parches de inferencia propios (`engine_patches/temple_vllm_plugin`, `serving_kernels`, `scripts/packed_5trit_kernel.py`) y modulos experimentales de memoria asociativa ("engram") en `engrams/v2/` y `engrams/quad/`. Segun los "recibos" del autor, la compresion KV invariant per token seria de 31,03x usando latent dim 256 y rope dim 64, y la decodificacion 5-trit aparece como artefacto opcional junto al kernel empaquetado.

No se dispone de informacion sobre datos de entrenamiento: no se indica numero de tokens, composicion del dataset, procesos de RLHF/DPO ni si el modelo parte de un checkpoint oficial de Qwen3 o ha sido ajustado sobre el. Los unicos valores de perdida que aparecen son internos a los sidecars: `base_nll` 3,680803 y `true_engram_nll` 3,092699 en `engrams/quad/`, y `base_nll` 3,442696 con `plugged_nll` 0,431375 (`nll_gain` 3,011321) en `engrams/v2/`. No hay documentacion metodologica publica que explique que significa cada medida.

## Capacidades
- Generacion de texto y conversacion multi-turno: etiquetado como `conversational` y `text-generation`.
- Razonamiento basico y respuesta a preguntas: el ejemplo de quickstart propone razonar por que 17 es primo; no hay evaluacion publica de razonamiento.
- Generacion de codigo: no se documenta ajuste especifico para codigo ni resultados de HumanEval.
- Tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles (los idiomas no estan declarados).
- Vision o audio: no soportados (modelo puramente de texto, `Qwen3ForCausalLM`).
- Modo "thinking": no documentado; se aprecian etiquetas think en el linaje Qwen3 pero el bundle no declara configuracion de thinking.
- Memoria experimental de tipo engram: sidecars `engrams/v2/` y `engrams/quad/` con verificacion `passed=True` segun el autor.
- Verificabilidad del paquete: manifiesto `SHA256SUMS.txt` con hashes de todos los ficheros.

## Casos de uso
- Prototipado rapido de asistentes conversacionales en estaciones de trabajo: 1,72 B en bfloat16 cabe en una GPU consumer de 8-12 GB y permite iterar sobre prompts y plantillas sin aprovisionar infraestructura cloud.
- Evaluacion de los parches propios del bundle (plugin vLLM, kernels 5-trit, engram): es el uso mas coherente con el contenido del repositorio, ya que permite reproducir los recibos de `check1`, `check2` y `check3` con un unico checkpoint.
- Pruebas de longitud de contexto larga: el autor documenta una prueba de longitud de aguja con `recall=1.0` en 200.000 tokens usando RoPE escalado; util como banco de pruebas para comparar configuraciones de atencion comprimida frente a bfloat16 clasico.
- Generacion de texto en entornos sin conexion: el formato safetensors y la carga con `transformers` permiten desplegar en local y auditar integridad con `sha256sum -c SHA256SUMS.txt` antes de ejecutar.
- Investigacion sobre cuantizacion de bajo bit: los artefactos 5-trit y el kernel `packed_5trit_kernel.py` sirven como caso de estudio reproductible de cuantizacion no entera, siempre que se valide la calidad resultante con evaluaciones propias.
- Fine-tuning de bajo coste como base experimental: con 28 capas y 2048 de dimension latente, un ajuste LoRA completo sobre una unica GPU resulta viable para dominios estrechos (soporte tecnico, clasificacion de tickets), aunque sin datos oficiales de calidad no se recomienda usarlo como base de producto.
- Servicio con vLLM en una unica GPU: el README documenta `vllm serve ... --max-model-len 16384 --gpu-memory-utilization 0.85`, lo que permite montar un endpoint compatible con OpenAI para demos internas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Las unicas metricas presentes son internas al bundle y generadas por el autor:

| Prueba (declarada en el README) | Valor |
|---|---|
| NLL base / NLL engram (`engrams/quad/`) | 3,680803 / 3,092699 |
| NLL de control con hash barajado | 3,6613 |
| NLL base / NLL plugged (`engrams/v2/`) | 3,442696 / 0,431375 |
| Ganancia NLL declarada | 3,011321 |
| Compresion KV bfloat16 frente a MLA sub4 | 31,03x |
| Prueba de longitud de aguja a 200.000 tokens | aciertos 4/4 (`needle_recall` 1,0) |
| Error maximo de RoPE en fp64 | 1,192e-07 |
| Diferencia maxima de absorcion MLA | 6e-08 |

No hay comparacion oficial con MMLU, HumanEval, GSM8K ni puntuaciones de arena; los valores anteriores no son comparables con benchmarks estandar de la comunidad.

## Requisitos de hardware
- VRAM para inferencia en bfloat16: aproximadamente 3,4 GB solo de pesos mas cache KV; con activaciones y sobrecarga del runtime, del orden de 4 a 6 GB para contextos moderados.
- Cache KV: el README cifra 114.688 bytes por token en bfloat16 (21,362 GiB para el contexto probado) frente a 3.696 bytes por token con la configuracion MLA sub4 (0,6884 GiB), aproximadamente 31x menos. Con 1,7 B de pesos y atencion clasica, los contextos largos son el principal consumidor de memoria, no los pesos.
- GPU recomendadas: consumer de 8-12 GB (RTX 3060 Ti, RTX 4070, RTX 3080, RTX 4070 Ti, RTX 4090) para uso interactivo; A10G, L4 o L40S para servicio; A100/H100 solo serian necesarias si se usan contextos de cientos de miles de tokens sin la compresion KV.
- Cabida en GPU consumer: si, en tarjetas de 8 GB en bfloat16 para contextos cortos y medio; con cuantizacion 5-trit o engram el margen aumenta, pero faltan mediciones de calidad y de velocidad publicadas.
- Opciones de despliegue: `transformers` (via `trust_remote_code=True`), vLLM con el plugin incluido en `engine_patches/temple_vllm_plugin`, y el script `run_with_engrams.py` del propio bundle. No se documentan integraciones con llama.cpp u Ollama porque no se distribuyen pesos GGUF.
- Latencia y throughput: el README menciona un "check3_3x_tok_s_roofline" orientado a lograr 3x tokens/s, pero el fragmento publicado se corta antes de mostrar cifras empiricas, por lo que no hay datos concretos de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Temple-Tiny-Qwen3-1.7B-Complete | 1,72 B densos | 40.960 tokens nativos; 200.000 en prueba del autor con RoPE escalado | no disponible | Hub de Hugging Face, 0 descargas, 0 likes |
| Qwen3-1.7B (modelo base de referencia) | 1,72 B densos | no se especifica en esta informacion para esta comparativa; comparar con la ficha oficial | licencia Qwen, tipicamente Apache 2.0 en esta familia | ampliamente disponible; no verificado en esta informacion |
| Gemma 2 2B | ~2,6 B | 8.192 tokens | licencia Gemma | ampliamente disponible |
| Llama 3.2 1B | 1,24 B densos | 128.000 tokens | licencia Llama 3.2 | ampliamente disponible |

La diferencia principal frente a las alternativas no es de calidad declarada, sino de embalaje: este bundle incorpora parches de motor, kernels y sidecars que los modelos de referencia no traen, a cambio de una opacidad total en licencia, datos de entrenamiento y evaluacion externa.

## Limitaciones y advertencias
- Licencia ausente: sin terminos declarados no puede asumirse uso comercial ni redistribucion; hay que contactar con el autor antes de cualquier despliegue en produccion.
- Idiomas no declarados: no hay forma de garantizar cobertura multilingue; en particular, el castellano no esta verificado.
- Datos de entrenamiento desconocidos: no se indica el corpus, los tokens vistos ni si hubo ajuste por preferencias (RLHF/DPO), lo que impide estimar sesgos o riesgo de alucinacion con fundamento.
- Riesgo de alucinacion: sin evaluaciones de veracidad ni de calibracion, es esperable un comportamiento similar a modelos pequenos de su clase, es decir, razonamiento fragil en tareas de varios pasos y matematica.
- Afirmaciones no verificadas por terceros: los valores de compresion KV, NLL y de prueba de longitud de aguja proceden de "recibos" generados por el propio autor; no hay reproduccion independiente ni articulo metodologico.
- Requiere `trust_remote_code=True`: la ejecucion implica codigo arbitrario del autor del repositorio; hay que auditar el contenido antes de cargarlo en entornos con datos sensibles.
- Inconsistencia de contexto: la configuracion declara 40.960 posiciones, mientras que la prueba de 200.000 tokens depende de una extension de RoPE aplicada por el parche; fuera de ese parche el comportamiento mas alla de 40.960 tokens no esta garantizado.
- Metadatos del Hub huerfanos: 0 descargas y 0 likes, sin ejemplos de la comunidad ni issues, lo que dificulta depurar problemas de carga o de tokenizer.
- Esquema del bundle sin documentar del todo: el recibo JSON del README aparece truncado, de modo que las pruebas numeradas 1 a 3 no son completamente auditables.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Tiny-Qwen3-1.7B-Complete
- No se han encontrado otros enlaces (papers, blogs, repositorios de codigo o demos) en la informacion proporcionada.
