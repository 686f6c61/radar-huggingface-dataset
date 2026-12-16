# eightb/profile

## Resumen

`eightb/profile` es un repositorio de Hugging Face del autor `eightb` que, segun su model card, actua como catalogo unificado y punto de entrada del denominado "8b.is Sovereign AI Lab", una iniciativa que agrupa 45 repositorios entre los espacios de `PeetPedro` y `eightb`. No se trata de un modelo con pesos publicados en el propio repositorio, sino de una ficha agregadora que enlaza modelos companeros de distintos tamanos (desde 0,3 GB hasta 64 GB de RAM estimada) orientados a inferencia local, privada y sin dependencias de nube.

La propuesta tecnica se centra en la cuantizacion ternaria (1,58 bits por peso) y en un formato propietario llamado `omnispherepop`, junto con un runtime escrito en Rust `#![no_std]` y FASM que, segun el autor, ejecuta un transformer autorregresivo completo en 1.655 bytes de WebAssembly sin operaciones en coma flotante. El repositorio declara licencia MIT y la libreria `smart-tree`, con 0 descargas y 0 likes en el momento de la consulta.

Su relevancia actual es limitada pero informativa: documenta un enfoque poco convencional de "weight programming" de bajo nivel (bare-metal, sin Python, sin coma flotante) que puede interesar a desarrolladores que exploran inferencia en edge con presupuestos de memoria extremadamente reducidos, aunque la ausencia de pesos, benchmarks verificables de terceros y datos de entrenamiento detallados obliga a tratar sus cifras como afirmaciones del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio es un catalogo; los modelos enlazados incluyen transformers, MoE disperso y variantes ternarias) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (se menciona un modelo enlazado de 64K, `foundation64k-v5-muad-dib`, pero no aplica a este repo) |
| Tipos de cuantizacion | Ternaria 1,58 bits (`b1.58`), `1.60 bpw`, `3.20 bpw`, `kompress-ultra`, `1-bit`, `GGUF`, `MLX` (segun modelos enlazados) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible en este repositorio (los modelos enlazados usan safetensors, GGUF, MLX y `.8bq`) |

## Arquitectura y entrenamiento

El repositorio no publica una arquitectura propia ni pesos entrenados. La model card describe un ecosistema con dos componentes tecnicos principales: `omnispherepop` (v1.15.0), presentado como un toolkit de "weight programming" que incluye un transformer autorregresivo ensamblado a mano en FASM y compilado a WASM 1.0 de 1.655 bytes, y `phx` (v1.5.0), una capsula `#![no_std]` de 1.903 bytes para monologo interno y sustrato de seguridad. El autor afirma que ambos operan con `FP_OPS = 0`, es decir, sin instrucciones de coma flotante.

En cuanto a datos de entrenamiento, se enlaza el corpus `eightb/ultradogfood-unified` con 67.990 filas distribuidas en cuatro subconjuntos (`default`, `mandala_optical_lora`, `phx_monologue`, `kernel_sec_reasoning`). No se especifica el numero de tokens, la composicion detallada del dataset ni si hubo fases de RLHF o DPO. Las innovaciones tecnicas declaradas incluyen un MoE disperso con ahorro de peso de 13,82x y de computo del 75%, una `CavemanKvCache` con 11,64x de ahorro de RAM en KV-cache, y parches delta `.ospop.safetensors` 17,30x mas pequenos que, con 1,60 bpw, superan a QLoRA BF16 en perplejidad de validacion (3,420 frente a 3,527).

## Capacidades

- Generacion de texto autoregresiva mediante el transformer WASM de `omnispherepop`.
- Razonamiento con "monologo interno" visible mediante etiquetas think del sustrato `phx` (mencionado como PHX `0x62` internal monologue).
- Soporte de LoRA latente ternario ("Smart Glasses") para adaptacion de bajo rango sobre pesos de 1,58 bits.
- Ejecucion local sin egress a nube, sin Python y sin Cloudflare, segun la model card.
- Capacidades de codigo y sintesis profunda atribuidas a modelos enlazados (por ejemplo `nostd-rust-coder-ternary-engram-v1` y `Qwen3.8-27B-ColdFusion-Heretic-ManusDistill-v1`), no al repositorio `profile` en si.
- Soporte de tool calling y agentes atribuido a modelos enlazados como `Qwen3-30B-A3B-Agentic-ToolCaller`.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponibles en este repositorio (se menciona voz Burn-TTS en un modelo enlazado).

## Casos de uso

- Catalogo y descubrimiento de modelos: usar `eightb/profile` como indice curado para localizar el modelo companero adecuado segun presupuesto de RAM (de 0,3 GB a 64 GB) y rol (companero diario, educacion socratica, voz en edge, codigo profundo).
- Inferencia en edge con memoria minima: desplegar los modelos ternarios enlazados (0,5-1,1 GB) en dispositivos con menos de 2 GB de RAM disponible, aprovechando la cuantizacion `b1.58` y `1.60 bpw`.
- Auditoria de runtime bare-metal: emplear el transformer WASM de 1.655 bytes como referencia reproducible para validar paridad bit-exacta entre backends (V8, Rust `#![no_std]`, Metal, AArch64 `sdot`).
- Formacion socratica y repaso activo: los modelos `quantal-classroom-1.6` y `quantal-ternary` enlazados estan orientados a tutoria de primeros principios, utiles en entornos educativos sin conectividad.
- Diario privado de contexto largo: `foundation64k-v5-muad-dib` (GGUF 64K, 2,4 GB) permite conversaciones multi-turno extensas sin salida a red.
- Asistentes de codigo en Rust sin dependencias: `nostd-rust-coder-ternary-engram-v1` apunta a generacion de codigo Rust `#![no_std]`, adecuado para pipelines que no pueden incorporar toolchains Python.
- Prototipado de agentes locales con tool calling: `Qwen3-30B-A3B-Agentic-ToolCaller` sirve para orquestacion de herramientas en local, aunque requiere hardware de gama alta (hasta 64 GB de RAM estimada).

## Benchmarks y rendimiento

Los datos disponibles son afirmaciones del autor en la model card, no resultados de terceros:

| Prueba | Resultado declarado | Contexto |
|---|---|---|
| Bonsai FASM→WASM (`omnispherepop v1.15.0`) | 2.857,2 tok/s en V8; paridad 0-diff en 32 tokens frente a Rust `#![no_std]` | Transformer WASM de 1.655 bytes, `FP_OPS = 0` |
| Ultra-`p/q`-MoE + `CavemanKvCache` (`v1.13.0`) | 13,82x menos peso MoE; 75% de computo disperso ahorrado; 11,64x ahorro de RAM en KV-cache | Paridad en 4 backends `PHX-USP` |
| `8b-esmlx-quant` Metal 3 | 82,2 GB/s en GEMV `.8bq` de 27B sobre M1 Max; paridad bit-exacta 0-ULP | Metal == AArch64 `sdot` == Rust Oracle |
| MLX-QUANT-LORA-OmnispherePop | PPL de validacion 3,420 (1,60 bpw) frente a 3,527 (BF16 QLoRA); parches delta 17,30x menores | `eightb/qwen35-4b-ospop-phx-fieldscan-v1.4` |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 0,3 GB y 64 GB segun el modelo enlazado; el rango habitual de los modelos ternarios es 0,5-4,8 GB.
- GPU recomendadas: no se especifican GPU concretas; se cita Apple M1 Max (Metal 3) para el benchmark de 27B `.8bq`, y se menciona paridad con AArch64 `sdot` (ARM).
- Cabe en GPU consumer: si, en el caso de los modelos ternarios de 0,5-4,8 GB; los modelos de 27B-120B enlazados requieren 64 GB o mas.
- Opciones de despliegue: runtime propio en Rust `#![no_std]` y FASM→WASM (`omnispherepop`, `phx`), MLX para Apple Silicon, GGUF para modelos enlazados. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2.857,2 tok/s en V8 para el transformer WASM de 1.655 bytes; 82,2 GB/s de ancho de banda efectivo en GEMV de 27B sobre M1 Max.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos de referencia comparables con datos verificables de parametros, contexto o rendimiento. Los modelos citados en la model card pertenecen al mismo ecosistema del autor (`PeetPedro` y `eightb`) y no constituyen alternativas independientes.

## Limitaciones y advertencias

- El repositorio `profile` no contiene pesos ni modelo ejecutable; es un catalogo. No debe evaluarse como modelo en si.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso o validacion por la comunidad.
- Los benchmarks son afirmaciones del autor sin verificacion independiente; conviene tratarlos como no reproducidos.
- No se documentan datos de entrenamiento (tokens, composicion, RLHF/DPO), lo que impide evaluar sesgos y calidad.
- La licencia MIT cubre el repositorio, pero los modelos enlazados pueden tener licencias distintas que deben revisarse individualmente antes de uso comercial.
- Los modelos enlazados con nombres como "abliterated", "heretic" u "obliterated" sugieren ajustes que eliminan rechazos de seguridad; su uso en produccion requiere filtros adicionales.
- Idiomas soportados no disponibles: no se puede asumir buen rendimiento en castellano.
- La terminologia de la model card (por ejemplo "software is dead", "sovereign", "smart glasses") es promocional y no equivale a especificaciones tecnicas contrastadas.
- No se especifica compatibilidad con frameworks estandar de inferencia (vLLM, TGI, llama.cpp), lo que complica la integracion en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/eightb/profile
- Aplicacion unificada: https://kin.8b.is
- Aplicacion alternativa: https://kin.i1.is
- Toolkit `omnispherepop`: https://github.com/8b-is/omnispherepop
- Sustrato `phx`: https://github.com/8b-is/phx
- Dataset `ultradogfood-unified`: https://huggingface.co/datasets/eightb/ultradogfood-unified
- GitHub Sponsors: https://github.com/sponsors/8b-is
- Lovetta Lane: https://vaked.dev
- Modelos enlazados: https://huggingface.co/PeetPedro/qwen4_exp-8b-obliterated-abliterated-kompress-ultra, https://huggingface.co/PeetPedro/foundation64k-v5-muad-dib, https://huggingface.co/PeetPedro/quantal-classroom-1.6, https://huggingface.co/PeetPedro/quantal-ternary, https://huggingface.co/eightb/qwen35-4b-ospop-phx-fieldscan-v1.4, https://huggingface.co/PeetPedro/aurora-8b-voice-burn-rl, https://huggingface.co/PeetPedro/anonymus-1bit-gpt, https://huggingface.co/PeetPedro/Qwen3.8-27B-ColdFusion-Heretic-ManusDistill-v1, https://huggingface.co/eightb/nostd-rust-coder-ternary-engram-v1, https://huggingface.co/PeetPedro/qwen2.5-coder-32b-heretic-swe-sft, https://huggingface.co/PeetPedro/Qwen3-30B-A3B-Agentic-ToolCaller, https://huggingface.co/PeetPedro/gpt-oss-120b-heretic
