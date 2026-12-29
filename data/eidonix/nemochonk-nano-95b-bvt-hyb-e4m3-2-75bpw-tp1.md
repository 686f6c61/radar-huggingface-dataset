# eidonix/NemoChonk-Nano-95B-BVT-HYB-E4M3-2.75bpw-TP1

## Resumen
NemoChonk-Nano-95B-BVT-HYB-E4M3-2.75bpw-TP1 es un checkpoint de safetensors aislado y agnostico de motor, publicado por el usuario eidonix, que cuantiza el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview con el formato BVT v3.3 HYB-E4M3-4K. Se trata de una arquitectura MoE de aproximadamente 95B parametros totales con unos 7B activos, segun la nomenclatura A7B del modelo base, cuantizada a 2,75 bits por peso (bpw) efectivos en las capas MoE enrutadas.

La relevancia del checkpoint radica en su huella: 46,4 GB en disco, 42,4 GiB de pesos residentes en FLARE core y 44,9 GiB de ocupacion total en GPU, todo ejecutable en una unica RTX PRO 6000 Blackwell de 96 GiB con TP=1. Ademas, el autor reporta una cache KV puramente en VRAM de 49,4 GiB (mas de 8 millones de tokens) y decodificacion especulativa con MTP-5.

El modelo base deriva de la familia Mistral, con licencia "other" y sin idiomas declarados en la ficha. La informacion disponible proviene exclusivamente de la model card del autor y de los metadatos de Hugging Face; no se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (28 capas enrutadas x 512 expertos) con encoder de vision y head MTP-5 |
| Parametros totales | ~95B (nomenclatura del modelo base; recuento sin verificar) |
| Parametros activos | ~7B (nomenclatura A7B del modelo base; sin verificar) |
| Longitud de contexto | No disponible en la ficha (prefill probado hasta 82.381 tokens con needle-in-a-haystack 3/3 PASS) |
| Tipos de cuantizacion | BVT v3.3 HYB-E4M3-4K (D=32), 2,75 bpw efectivos en MoE enrutada (W1 2,885 bpw, W2 2,591 bpw); menu de tasas 1,5-4,0 bpw; resto de capas en BF16/precision base; draft head en NVFP4 |
| Idiomas soportados | No disponibles |
| Licencia | other |
| Formato de pesos | Safetensors (HF/Mistral standalone) + bvt_manifest.json + codebook_lut_u16 [2048] + SHA256SUMS.txt |

## Arquitectura y entrenamiento
El checkpoint parte de NemoChonk-Nano-95B-A7B-Preview, un MoE con 28 capas que contienen 512 expertos por capa. La cuantizacion se aplica solo a los expertos enrutados: W1 a 2,885 bpw y W2 a 2,591 bpw, con una media efectiva de 2,7500 bpw. Capas densas, atencion, normalizaciones, embeddings, expertos compartidos, encoder de vision y lm_head se mantienen en precision base BF16 sin perdida. El head de draft MTP-5 se cuantiza a NVFP4.

La tecnica BVT v3.3 HYB-E4M3-4K emplea pares E4M3 con plegado de octantes (sign_xor_mode = "hyb_octant"), rotacion de Hadamard H128, Block-64 LDLQ exacto con plegado de ganancia escalar por experto (1-scalar expert gain folding) y una tabla de codigos E4M3 de 2048 entradas (codebook_lut_u16). La calibracion se realizo sobre trazas Tekken v15 con EidoCal v1.1.0 en modo BOS-clean --no-pack-raw-text.

Los kernels asociados son Pure-CuTeDSL bvt33 HYB-E4M3-4K en el fork eidonix-ai/flashinfer@bvt33-pair8k, integrados mediante eidonix-ai/flare-recipes (bvt_moe.py). No se detalla en la ficha el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades
- Generacion de texto autoregresiva con decodificacion especulativa MTP-5 (hasta 5 tokens de draft).
- Vision: el checkpoint incluye un encoder de vision en precision base.
- Manejo de contexto largo: prefill a 82.381 tokens con recuperacion needle-in-a-haystack 3/3 PASS.
- Ejecucion de MoE disperso con 512 expertos por capa y 28 capas.
- Capacidad de sirvido concurrente: el autor reporta hasta concurrencia 16 con 1.165,9 tok/s agregados.
- Soporte nativo en el stack FLARE (eidonix-ai/flare-recipes y flashinfer@bvt33-pair8k).
- No se declaran en la ficha capacidades de tool calling, function calling, agentes, multilingue ni modo thinking.

## Casos de uso
- Atencion al cliente de alta concurrencia: con hasta 1.165,9 tok/s agregados a c=16 en una sola GPU, el modelo puede gestionar sesiones simultaneas manteniendo una cache KV de 49,4 GiB sin offload a host.
- Analisis de documentos extensos: el prefill a 12.553 tok/s y la recuperacion needle-in-a-haystack a 82.381 tokens permiten procesar contratos, informes o repositorios completos en una sola pasada de 6,56 s.
- RAG con memoria de sesion: los 8.069.120 tokens de cache KV y 1.204 slots de snapshot compartido permiten cachear prefijos repetidos entre consultas del mismo corpus.
- Inferencia aislada en un solo acelerador Blackwell: para entornos con una unica RTX PRO 6000 de 96 GiB, el checkpoint cabe sin offload (44,9 GiB) y evita la complejidad de paralelismo tensor.
- Servicios de razonamiento matemático de baja latencia: el autor indica 243,4 tok/s en tarea matematica a c=1, adecuado para pipelines interactivos de resolución simbólica.
- Despliegue con aceleracion especulativa: el MTP-5 y el draft head NVFP4 ofrecen una alternativa a decodificacion estandar para reducir latencia por token en servidores de produccion.
- Evaluacion y experimentacion con cuantizacion extrema: util como caso de referencia para investigadores que comparan formatos sub-3 bpw sobre MoE con parallelismo TP=1.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). Los unicos datos de rendimiento publicados son de sistema en Blackwell SM120, TP=1 con flare 0.7.11:

| Metrica | Valor |
|---|---|
| Decode c=1 (agregado / por peticion) | 189,5 tok/s (243,4 tok/s en matematica) |
| Decode c=2 (agregado / por peticion) | 316,9 / 158,5 tok/s |
| Decode c=4 (agregado / por peticion) | 488,0 / 122,0 tok/s |
| Decode c=8 (agregado / por peticion) | 764,4 / 95,6 tok/s |
| Decode c=16 (agregado / por peticion) | 1.165,9 / 72,9 tok/s |
| Prefill 20.656 tokens | 11.031 tok/s, 1,87 s, needle PASS |
| Prefill 41.247 tokens | 12.220 tok/s, 3,38 s, needle PASS |
| Prefill 82.381 tokens | 12.553 tok/s, 6,56 s, needle PASS |

## Requisitos de hardware
- VRAM: 44,9 GiB de ocupacion total en GPU con 42,4 GiB de pesos residentes y 0 de offload a host; adicionalmente, la cache KV en VRAM puede alcanzar 49,4 GiB para 8,07M tokens.
- GPU recomendada: RTX PRO 6000 Blackwell de 96 GiB, unica configuracion documentada (SM120, TP=1).
- GPU de consumo: no es viable en tarjetas consumer de 24-48 GB por la huella de 44,9 GiB de pesos mas KV; no se documenta ningun caso en RTX 4090 u homologas.
- Opciones de despliegue: exportacion nativa via FLARE (eidonix-ai/flare-recipes) e kernels Pure-CuTeDSL en eidonix-ai/flashinfer@bvt33-pair8k con el comando ignition export. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill efectivo de 11.031-12.553 tok/s; decodificacion de 72,9 a 243,4 tok/s segun concurrencia y tarea.
- Paralelismo: TP=1 unico documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| eidonix/NemoChonk-Nano-95B-BVT-HYB-E4M3-2.75bpw-TP1 | ~95B (~7B activos, sin verificar) | No disponible (probado a 82k) | other | HF safetensors, 46,4 GB | Cuantizado a 2,75 bpw, TP=1 en Blackwell |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | ~95B (~7B activos, sin verificar) | No disponible | No disponible | Modelo base en HF | Precision original; referencia directa |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | Sin datos publicados en la informacion consultada |

## Limitaciones y advertencias
- Licencia "other": las condiciones concretas de uso comercial no estan indicadas en la ficha; deben revisarse antes de producir.
- El recuento de parametros (95B totales, ~7B activos) procede de la nomenclatura del modelo base y esta marcado en HF como no verificado.
- No se declaran idiomas soportados; no hay evidencia de calidad multilingue.
- Al ser una cuantizacion a 2,75 bpw en los expertos enrutados, es esperable una degradacion frente al modelo base; no se publican metricas de calidad que la cuantifiquen.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- El checkpoint depende de kernels y utilidades especificos (FLARE, flashinfer@bvt33-pair8k); la portabilidad fuera de ese stack no esta garantizada.
- El encoder de vision, los expertos compartidos y el lm_head no estan cuantizados, por lo que el ahorro de memoria se limita a las capas MoE enrutadas.
- La decodificacion especulativa MTP-5 puede introducir diferencias frente a decodificacion estandar; conviene validar en aplicaciones sensibles.
- Solo se documenta un formato de despliegue (FLARE); la ausencia de GGUF limita su uso en runtimes de consumo.

## Enlaces
- Hugging Face: https://huggingface.co/eidonix/NemoChonk-Nano-95B-BVT-HYB-E4M3-2.75bpw-TP1
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repo de recetas FLARE: https://github.com/eidonix-ai/flare-recipes
- Fork de flashinfer con kernels bvt33: https://github.com/eidonix-ai/flashinfer (rama bvt33-pair8k)
