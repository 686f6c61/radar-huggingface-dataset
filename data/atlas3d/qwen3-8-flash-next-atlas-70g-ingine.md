# Atlas3D/Qwen3.8-Flash-Next-atlas-70g-ingine

## Resumen

Qwen3.8-Flash-Next-atlas-70g-ingine es un checkpoint cuantizado del modelo Qwen3.8-Flash-Next (177B) publicado por Atlas3D para su propio motor de inferencia, `atlas-ingine`. El modelo base es un transformer de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen, y este checkpoint aplica una cuantizacion elastica que combina capas en NVFP4 (expertos MoE, embeddings y cabeza de salida) con capas en FP8 (atención, SSM, expertos compartidos y proyecciones PLE). El resultado pesa unos 101.9 GB en repositorio y declara 101.139.398.528 parametros reales en safetensors.

La relevancia del checkpoint es fundamentalmente practica: demuestra que un modelo de 177B puede ejecutarse en una unica GPU de 32 GB (Tesla V100-PCIE-32GB, `sm_70`) mediante una cache de expertos por niveles (`TieredExpertCache`) que mantiene 9.819 slots residentes en 25,28 GiB mientras el resto de pesos permanece en host. Segun la model card, la verificacion reportada se limita a una pasada forward de 48 capas y una decodificacion greedy de 8 tokens; no hay evaluacion de capacidades, contexto largo ni seguridad.

Es importante subrayar que este no es un modelo nuevo ni un fine-tuning: es una receta de cuantizacion con verificacion parcial. El autor explicita que la paridad reportada se mide contra una dequantizacion FP32 de un GGUF intermedio (`unsloth/Qwen3.8-Flash-Next-GGUF`, `UD-Q6_K_XL`), no contra los pesos BF16/FP16 originales, por lo que la deriva acumulada respecto al checkpoint upstream no esta cuantificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas SSM y atencion; cuantizacion elastica por capas (NVFP4 + FP8) |
| Parametros totales | 101.139.398.528 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (segun `config.json`); verificado solo hasta 8.192 (`--max-ctx 8192`) |
| Tipos de cuantizacion | NVFP4 (expertos MoE, `token_embd`, `output`), FP8 (326 capas densas/atencion/SSM/expertos compartidos/proyecciones PLE); sin tensores ATLAS3 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors (130 shards: 49 GPU + 81 host-only PLE) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un MoE de 177B con 48 bloques (`blk.0` a `blk.47`), que combina atencion con capas de espacio de estados (SSM) y expertos compartidos, ademas de proyecciones PLE (probablemente "parallel layer experts" o similar, segun la nomenclatura del autor). El checkpoint `atlas-70g` no entrena: solo cuantiza. La asignacion de precision es granular por capa: 144 capas de expertos (`ffn_{gate,up,down}_exps`) mas `token_embd` y `output` van en NVFP4 (146 capas), mientras que 326 capas densas, de atencion, SSM, expertos compartidos y proyecciones PLE van en FP8.

La innovacion tecnica central no esta en el modelo sino en el runtime: `atlas-ingine` implementa `TieredExpertCache`, que mantiene un subconjunto de expertos en VRAM (25,28 GiB, 9.819 slots en V100) y el resto en host, permitiendo ejecutar 177B en 32 GB. El manifiesto `atlas_elastic_manifest.json` (SHA-256 `b8b0f6f7…c3fca9`) lista 130 shards que suman 101.859.259.580 B, con 73.059.098.352 B en 49 shards GPU y 28.800.161.228 B en 81 shards PLE solo-host. No se documenta RLHF, DPO ni composicion del dataset de entrenamiento original en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline declarado: `text-generation`, `conversational`).
- Razonamiento y modo thinking: el `chat_template.jinja` conserva etiquetas think del modelo base, aunque su calidad no ha sido evaluada en este checkpoint.
- Tool calling y function calling: heredado del modelo base, no verificado en este checkpoint.
- Capacidades de agente y razonamiento multi-paso: teoricamente soportadas por el modelo base, sin evaluacion.
- Multilingue: potencialmente heredado del base, pero los idiomas no estan declarados.
- Vision: excluida explicitamente (sin `mmproj`), aunque el chat template retiene etiquetas de imagen/video del upstream.
- Audio: no disponible.

## Casos de uso

- Despliegue de un MoE de 177B en hardware de gama media: con `TieredExpertCache` el modelo cabe en una V100 de 32 GB, lo que permite servir un modelo grande en infraestructura antigua o de segunda mano sin recurrir a multi-GPU.
- Investigacion en cuantizacion elastica: util como referencia reproducible para estudiar el impacto de NVFP4 + FP8 por capas en la paridad de salidas frente a un oraculo FP32, con manifiesto y checksums publicados.
- Prototipado de asistentes conversacionales: el pipeline `text-generation` y el chat template permiten montar un endpoint compatible con OpenAI (`ingine-serve`) para pruebas de concepto, aunque el throughput (~6,29 tok/s en V100) limita su uso interactivo.
- Experimentacion con contextos largos: el `config.json` declara 262.144 tokens, lo que permite probar recuperacion en ventanas extensas, siempre que se asuma que solo se ha verificado hasta 8.192.
- Benchmarking de motores de inferencia: sirve como carga de trabajo realista para comparar `atlas-ingine` con vLLM, llama.cpp u otros en escenarios de cache por niveles.
- Educacion y divulgacion: el modelo card, con su seccion "What We Cannot Say" y sus kill conditions falsables, es un ejemplo didactico de documentacion honesta de limitaciones en cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica verificacion reportada es una pasada forward de 48 capas con top-1 `11751 = ' Paris'`, `cosine = 0.97572218`, `max_abs = 2.9197` y `rmse = 0.5587` frente a la dequantizacion FP32 de `UD-Q6_K_XL`. El throughput medido es de 6,29 tok/s en decodificacion greedy warm-cache de 8 tokens tras un prefill de 5 tokens en V100-PCIE-32GB, con 3,03 s de carga y 1,44 s de prefill.

## Requisitos de hardware

- VRAM estimada: 4,43 GiB para capas densas mas 25,28 GiB de cache de expertos en el perfil V100 verificado; el resto de pesos (81 shards PLE, ~28,8 GB) reside en host.
- GPU verificada: NVIDIA Tesla V100-PCIE-32GB (`sm_70`) con `TieredExpertCache` y 9.819 slots.
- GPU no verificadas: `sm_86`, `sm_89`, `sm_90`, `sm_120a`; `AllResident` en GPUs de 96 GB; `TieredExpertCache` en GPUs de 24 GB (todas marcadas como untested).
- Cabe en consumer GPU: no confirmado; el autor no ha probado en RTX 4090 ni similares.
- Multi-GPU: `INGINE_TP_SIZE > 1` no medido.
- Despliegue: motor propietario `atlas-ingine` (`ingine-serve` con API compatible OpenAI, smoke-tested solo en `atlas-56g`); no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 6,29 tok/s en decodificacion warm-cache en V100; throughput en frio y con batching no medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-atlas-70g-ingine | 101,1B (repo 101,9 GB) | 262.144 (verificado 8.192) | NVFP4 + FP8 elastica | qwen-community-1.0 | Hugging Face, motor atlas-ingine |
| Qwen/Qwen3.8-Flash-Next (base) | 177B | 262.144 | BF16/FP16 | qwen-community-1.0 | Hugging Face |
| unsloth/Qwen3.8-Flash-Next-GGUF (UD-Q6_K_XL) | 177B | 262.144 | GGUF Q6_K_XL | qwen-community-1.0 | Hugging Face, llama.cpp |

La comparativa se limita a variantes del mismo modelo base porque no se dispone de datos de benchmarks que permitan contrastar con otros MoE de tamano similar. El checkpoint `atlas-70g` reduce el peso a ~102 GB frente a los ~354 GB en BF16 del base, a costa de una paridad no medida contra el upstream.

## Limitaciones y advertencias

- Paridad no medida contra los pesos upstream: la comparacion es contra una dequantizacion FP32 de un GGUF intermedio, no contra BF16/FP16 original; la deriva acumulada es desconocida.
- Sin evaluacion de capacidades: no hay benchmarks de MMLU, HumanEval, GSM8K, perplexity, tool calling, multi-turno, contexto largo ni seguridad.
- Verificacion minima: solo una pasada forward de 48 capas y 8 tokens de decodificacion greedy; el autor declara `certifies_zero_unknowns: false`.
- Hardware no validado fuera de V100: `sm_86`, `sm_89`, `sm_90`, `sm_120a`, `AllResident` en 96 GB y `TieredExpertCache` en 24 GB estan sin probar.
- Servido HTTP directo no validado en estos pesos: `ingine-serve` solo se ha smoke-testeado en `atlas-56g`.
- Vision excluida: el chat template conserva etiquetas de imagen/video, lo que puede inducir a error si se envia contenido multimodal.
- Tags de ecosistema no tecnicos: `verified-ledger` y `atlas3` son metadatos de familia; este checkpoint no incluye runtime de Verified Ledger ni tensores ATLAS3.
- Licencia qwen-community-1.0: conviene revisar `LICENSE` antes de uso comercial; las restricciones concretas no se detallan en la informacion disponible.
- Idiomas no declarados: el soporte multilingue es incierto y no esta verificado.
- Throughput bajo: 6,29 tok/s en V100 limita su uso a prototipos o evaluacion, no a produccion interactiva.
- Sin logs crudos ni SHA del motor fijado: el repositorio no incluye transcripciones de paridad ni commit pinneado de `Atlas3DSS/atlas-ingine` (Quick Start sigue `main`).

## Enlaces

- Hugging Face: https://huggingface.co/Atlas3D/Qwen3.8-Flash-Next-atlas-70g-ingine
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- GGUF de origen: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Repositorio del motor: https://github.com/Atlas3DSS/atlas-ingine (referenciado en Quick Start, sin SHA pinneado)
- Paper, blog o demo: no disponible
