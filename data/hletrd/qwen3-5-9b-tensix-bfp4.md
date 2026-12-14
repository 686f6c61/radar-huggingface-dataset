# hletrd/Qwen3.5-9B-Tensix-BFP4

## Resumen

Qwen3.5-9B-Tensix-BFP4 es una cuantizacion del modelo multimodal Qwen/Qwen3.5-9B, publicada por el usuario hletrd (Xylolabs), especificamente empaquetada para ejecutarse en aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El modelo base, desarrollado por el equipo Qwen de Alibaba, es un transformer multimodal de 9.000 millones de parametros orientado a agentes nativos multimodales, con soporte de imagen y texto (pipeline image-text-to-text).

La relevancia de esta ficha radica en que no se trata de una cuantizacion convencional para GPU, sino de un formato propietario de punto flotante en bloque (block floating point, bfloat4_b y bfloat8_b) empaquetado en teselas Tensix (TT-NN tiles) y consumible mediante el runtime tensix-runner. Esto permite desplegar un modelo de 9B en hardware NPU de Tenstorrent con tan solo 9,37 GB (BFP4) o 12,83 GB (BFP8) empaquetados, manteniendo divergencias KL medias de 0,03473 y 0,00074 respecto a BF16, respectivamente.

El repositorio incluye dos variantes (BFP4 y BFP8) en carpetas separadas, junto con metricas de rendimiento medidas en una placa TT-QuietBox 2 con un chip Blackhole. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-9B), con modulos de atencion, DeltaNet y MLP |
| Parametros totales | 9B (segun denominacion del modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) y BFP8 (bfloat8_b) en atencion, DeltaNet y MLP; resto en bf16/float32 |
| Idiomas soportados | no disponible (evaluacion KL sobre texto en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tensix tile bytes empaquetados (tensix_pack.json, quant4.json); safetensors en el repo; convertible a bf16 mediante tensix_bfp.packed |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B es un transformer multimodal que combina capas de atencion clasica con modulos DeltaNet (una variante de atencion lineal/estado recurrente) y capas MLP. La cuantizacion de Xylolabs aplica formato block floating point a los pesos de atencion, DeltaNet y MLP, dejando el resto en bf16/float32, y empaqueta el resultado en teselas Tensix nativas para su ejecucion en NPU.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base dentro de la informacion proporcionada. La innovacion tecnica destacable de esta publicacion es el pipeline de cuantizacion BFP con GPTQ (repo tensix-bfp-gptq) y el runtime tensix-runner, que permite inferencia eager decode en hardware Blackhole con validacion de fidelidad: 32 tokens greedy identicos a transformers sobre los mismos pesos, y PCC de al menos 0,99999 en las capas 0, 16 y 31.

## Capacidades

- Generacion de texto y razonamiento conversacional (heredadas del modelo base Qwen3.5-9B).
- Procesamiento de imagen y texto (pipeline image-text-to-text), aunque la torre de vision no se ejecuta aun en el dispositivo Tensix segun la model card.
- Soporte de plantilla de chat (chat template) evaluado en las metricas KL.
- Capacidades multilingues: evaluacion KL sobre texto en ingles y coreano, aunque no se detalla la lista completa de idiomas.
- Capacidades de agente y razonamiento multimodal nativo segun el titulo del paper del modelo base ("Towards Native Multimodal Agents").
- No se confirma en la informacion disponible soporte de tool calling, function calling ni modo thinking para esta variante cuantizada.

## Casos de uso

- Inferencia en NPU Tenstorrent: despliegue del modelo en placas Wormhole o Blackhole usando tensix-runner, aprovechando el formato BFP4 para minimizar huella (9,37 GB) en entornos con memoria limitada.
- Servicio de chat de baja potencia: con 52 W de consumo en decode BFP4 y 20,3 tok/s, es adecuado para asistentes conversacionales en edge o en centros de datos con restricciones energeticas.
- Prefill de prompts largos: 3.267 tok/s en pp512 permite procesar documentos o contextos extensos con latencia de primer token de ~157 ms.
- Evaluacion de cuantizacion: la variante BFP8 con KL de 0,00074 sirve como referencia casi sin perdida para validar pipelines o comparar contra BFP4 antes de desplegar en produccion.
- Investigacion en hardware alternativo: util para estudiar el comportamiento de modelos multimodales de 9B en aceleradores no-GPU y comparar throughput frente a soluciones CUDA.
- Generacion de texto en ingles y coreano: las metricas KL cubren ambos idiomas, por lo que es apto para aplicaciones en esos mercados, siempre con validacion adicional.
- Conversión a bf16 para transformers: mediante tensix_bfp.packed se puede desempaquetar el checkpoint y ejecutar en GPU/CPU convencional para tareas de evaluacion o fine-tuning ligero.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), un chip p300c, batch 1, decode eager sin MTP, relojes de fabrica, media de 3 ejecuciones:

| Metrica | BFP4 | BFP8 |
|---|---:|---:|
| Prefill pp512 (tok/s) | 3.267 | 3.282 |
| Primer token, prompt de 512 tokens (ms) | 156,7 | 156,0 |
| Decode tg128 (tok/s) | 20,3 | 22,7 |
| Decode a profundidad 4096 (tok/s) | 18,8 | 22,6 |
| Potencia en decode (W) | 52,0 | 60,9 |
| Tamano empaquetado (GB) | 9,374 | 12,833 |
| KL media a BF16 | 0,03473 | 0,00074 |

La KL se mide sobre 16.312 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat, con limite de 1,5 veces la referencia Q4_K_M. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix, familias Wormhole y Blackhole (probado en TT-QuietBox 2 con chip Blackhole p300c).
- VRAM: no aplica; requiere memoria del dispositivo Tensix. El checkpoint empaquetado ocupa 9,374 GB (BFP4) y 12,833 GB (BFP8).
- GPU: no soportado de forma nativa; para GPU convencional es necesario desempaquetar a bf16 con tensix_bfp.packed y usar transformers.
- Consumer GPU: no aplica en formato Tensix. Tras desempaquetar a bf16, un modelo de 9B requiere del orden de 18 GB en bf16 (estimacion estandar, no confirmada en la model card).
- Despliegue: tensix-runner (version e4361257 o posterior), TT-NN 0.83.0, KMD 2.12.0, firmware 19.15.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: ver tabla de benchmarks; primer token ~157 ms con prompt de 512 tokens, decode de 20-23 tok/s segun variante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-Tensix-BFP4 (este) | 9B | no disponible | Tensix BFP4, 9,37 GB | Apache 2.0 | KL 0,03473; 20,3 tok/s decode en Blackhole |
| Qwen3.5-9B-Tensix-BFP8 | 9B | no disponible | Tensix BFP8, 12,83 GB | Apache 2.0 | KL 0,00074; 22,7 tok/s decode |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | bf16 safetensors | Apache 2.0 | Referencia de fidelidad; requiere GPU/NPU compatible con transformers |
| Cuantizaciones GGUF Q4_K_M del base | 9B | no disponible | GGUF, CPU/GPU | Apache 2.0 | Referencia de KL usada por el autor (limite 1,5x) |

No se dispone de datos de benchmarks de tareas para comparar rendimiento cualitativo con alternativas de la misma categoria.

## Limitaciones y advertencias

- La torre de vision no se ejecuta aun en el dispositivo Tensix; solo se soportan prompts de texto en la NPU.
- El formato de pesos es propietario (teselas Tensix empaquetadas) y no es cargable directamente por transformers sin desempaquetar.
- Requiere versiones concretas de software (tensix-runner e4361257+, TT-NN 0.83.0, KMD 2.12.0, firmware 19.15.0); incompatibilidades de version pueden impedir la carga.
- La variante BFP4 introduce una divergencia KL media de 0,03473 frente a BF16, lo que puede degradar tareas sensibles a la precision; BFP8 es mas fiel (0,00074) a costa de mayor tamano y consumo.
- No se detalla la lista completa de idiomas soportados; la evaluacion se limita a ingles y coreano.
- No se han publicado benchmarks de tareas (MMLU, HumanEval, GSM8K) para esta variante, por lo que el rendimiento cualitativo no esta verificado de forma independiente.
- Riesgo de alucinacion y sesgos inherentes al modelo base Qwen3.5-9B; no se documentan mitigaciones especificas en esta publicacion.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso NOTICE con los cambios realizados.
- El recuento de parametros (9B) procede de la denominacion del modelo base y no esta verificado en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3.5-9B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Pipeline de cuantizacion tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog del modelo base Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Benchmarks completos: BENCHMARKS.md dentro del repositorio (ruta relativa ./BENCHMARKS.md)
