# clownz/Qwen3.8-Flash-Next-FPX-1.8-ROCmFPX

## Resumen

Qwen3.8-Flash-Next-FPX-1.8-ROCmFPX es una cuantizacion de precision mixta del modelo base Qwen/Qwen3.8-Flash-Next (180 000 millones de parametros totales, de los cuales 125 740 millones corresponden al nucleo MoE y 51 200 millones a la tabla PLE externa en NVMe). La publica el usuario clownz con el objetivo de hacer caber el nucleo completo del modelo, junto con una cache KV de 32 768 tokens y un borrador especulativo DFlash2-Q8, en una unica GPU AMD de 32 GiB (Radeon AI PRO R9700, arquitectura gfx1201/RDNA4) con una ocupacion de VRAM del 99,99 % (31,28 GiB en GPU y 2,7 MiB en RAM del host).

El paquete usa el formato propietario ROCmFPX FPX-1.8 (aproximadamente 1,85 bits por peso en el nucleo, 29,33 GiB), calibrado con una matriz Hessiana de activaciones por neurona de 573 440 tokens que cubre el 99,93 % de los expertos (24 558 de 24 576). No es un modelo nuevo ni un fine-tuning: es una redistribucion cuantizada del modelo base con una receta de asignacion de bits por capa optimizada para inferencia en hardware AMD.

Su relevancia actual es practica: demuestra que un MoE de 180 000 millones de parametros puede servirse de forma casi integramente residente en VRAM en una sola GPU de consumo profesional de 32 GiB, con 90,9 % en HumanEval (base) y 86,6 % en HumanEval+ (strict), y velocidades de decodificacion de 134,4 tok/s con decodificacion especulativa activa y 74,8 tok/s sin ella.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida con atencion completa y atencion lineal/GDN, mas tabla PLE externa (arquitectura del modelo base Qwen3.8-Flash-Next; detalles de capas no disponibles en la informacion) |
| Parametros totales | 180 000 millones (125 740 millones de nucleo MoE + 51 200 millones de tabla PLE externa) |
| Parametros activos | No disponible |
| Longitud de contexto | 32 768 tokens (configuracion verificada en la cuantizacion; contexto nativo del modelo base no disponible) |
| Tipos de cuantizacion | FPX-1.8-Tuned: Q1_5_ROCMFPX (1,625 bpw, trellis vectorial 2D), Q2_0_ROCME8 (2,25 bpw, red E8 8D), Q4_0_ROCMI4 (4,25 bpw), Q6_0_ROCMFPX (6,5 bpw) y Q8_0 sin perdida; norma, routers, indexer en F32/BF16 |
| Idiomas soportados | No disponible |
| Licencia | Qwen Community License 1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (ROCmFPX pre-swizzled, Tile-16); requiere el motor ROCmFPX-Engine, no es compatible con llama.cpp ni vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un MoE de 180 000 millones de parametros con 48 capas de expertos de alimentacion directa, 12 capas de atencion completa, atencion lineal/GDN, modulos HC (hyper-connections), expertos compartidos, enrutadores MoE, un indexer y una tabla PLE (probablemente "per-layer embeddings") almacenada de forma externa. En esta cuantizacion, el nucleo de 125 740 millones de parametros reside en GPU y la tabla PLE (35,76 GiB en Q5_1 o 50,66 GiB en Q8_0) se carga en RAM del sistema (60 GiB o mas) sin consumir VRAM.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si el modelo base uso RLHF, DPO u otras tecnicas de alineacion. La innovacion tecnica de este repositorio es exclusivamente de cuantizacion: una asignacion asimetrica de bits guiada por la Hessiana de activaciones (573 440 tokens, cobertura de 24 558 de 24 576 expertos), con promocion especial de `blk.47.ffn_down_exps` (maximo de 235,2 antes de `lm_head`) a Q4_0_ROCMI4, y una escala de fase FP32 continua `2^{k/64}` por experto. La decodificacion especulativa se delega a un borrador externo DFlash2-Q8 (1,12 GiB) con paridad bit-exacta SHA-256 verificada frente a la decodificacion greedy sin especulacion.

## Capacidades

- Generacion de texto en modo base y con modo de razonamiento (Thinking Mode), con etiquetas think y control de presupuesto (`--think-budget 8192`, `--answer-tail 2048`).
- Generacion de codigo: 90,9 % en EvalPlus HumanEval base y 86,6 % en HumanEval+ strict, medido sobre la cuantizacion.
- Razonamiento multi-paso y cadenas de pensamiento con proteccion contra bucles (`--think-loop-guard`).
- Contexto largo verificado: 100 % de aciertos en Needle-in-a-Haystack a 4K, 16K y 24K tokens con cache KV en Q8_0.
- Decodificacion especulativa: hasta 150,8 tok/s con T=0,0 y 134,4 tok/s con T=0,6.
- Servidor compatible con la API de OpenAI en el motor ROCmFPX-Engine.
- Capacidades de atencion hibrida (completa en las 12 primeras capas, lineal/GDN en el resto) que reducen el coste de la cache KV.

## Casos de uso

- Servir un MoE de 180 000 millones en una sola GPU de 32 GiB: el caso principal; el modelo cabe casi por completo en VRAM (31,28 GiB) con la tabla PLE en RAM, lo que elimina la necesidad de paralelismo tensor o de nodos multi-GPU.
- Asistente de programacion en local: con 86,6 % en HumanEval+ strict y 134 tok/s de decodificacion, es adecuado para autocompletado de codigo y generacion de funciones integrado en un IDE.
- Analisis de documentos largos: la ventana verificada de 32K tokens y 100 % en Needle-in-a-Haystack a 24K tokens permiten resumir y consultar contratos, informes o expedientes sin fragmentar.
- Razonamiento con presupuesto controlado: los parametros `--think-budget` y `--answer-tail` permiten acotar el coste de generacion en modo razonamiento para agentes automatizados.
- Despliegue en servidor OpenAI-compatible interno: el motor expone `--server` en `127.0.0.1:8095`, con alias `qwen38-flash-next-fpx18`, para integrarlo en herramientas que ya hablan el protocolo de OpenAI.
- Investigacion sobre cuantizacion extrema: la receta FPX-1.8 es un objeto de estudio reproducible (checksum publico, peso por capa documentado) para comparar trellis vectorial, red E8 y cuantizacion escalar en GPUs AMD RDNA4.
- Evaluacion de sensibilidad de expertos: el reparto por capa (Q1_5 en gate/up, Q2_0 en down salvo la capa 47 en Q4_0, Q6_0 en `lm_head` y atencion) sirve de referencia para calibrar cuantizaciones de otros MoE con codigo abierto.

## Benchmarks y rendimiento

Medidos en 1x AMD Radeon AI PRO R9700 32 GiB (gfx1201) con ROCmFPX-Engine, `--ple engram-Q5_1`, `--ctx 32768 --kv-type q8_0 --batch 256`, con DFlash2-Q8 salvo indicacion contraria.

| Metrica | Pass-1 sin calibrar (29,14 GiB) | Pass-2b con Hessiana 573K (29,33 GiB) |
|---|---:|---:|
| Perplejidad mixta (`calib_600k.txt`, 32 canales) | 2,2091 +/- 0,0446 | 2,1737 +/- 0,0446 |
| Perplejidad de codigo en hold-out (`code_25k.txt`, 12 canales) | 2,3170 +/- 0,0875 | 2,3079 +/- 0,0882 |
| EvalPlus HumanEval (base, 164/164) | no disponible | 90,9 % (149/164) |
| EvalPlus HumanEval+ (strict, 164/164) | no disponible | 86,6 % (142/164) |
| Velocidad de decodificacion con DFlash2-Q8 | no disponible | 134,4 tok/s (T=0,6) / 150,8 tok/s (T=0,0) |
| Velocidad de decodificacion sin especulacion | no disponible | 74,8 tok/s |
| Prefill en contexto largo (4K-24K, en caliente) | no disponible | 1 786 - 1 844 tok/s (916 tok/s en frio, pp2048) |
| Needle-in-a-Haystack (KV Q8_0) | no disponible | 100 % a 4K, 16K y 24K |
| Paridad greedy exacta (spec=none vs dflash2) | no disponible | 100 % SHA-256 bit-exact |
| Residencia en VRAM (ctx=32768 + DFlash2-Q8) | 31 203,6 MiB | 31 278,9 MiB (2,7 MiB RAM host, 0 GiB PLE en VRAM) |

No se publican resultados de benchmarks estándar (MMLU, GSM8K, MT-Bench) en la informacion disponible, ni comparativas frente al modelo base o a otras cuantizaciones.

## Requisitos de hardware

- VRAM: 29,33 GiB de pesos en el formato FPX-1.8; con cache KV de 32K en Q8_0 y el borrador DFlash2-Q8 la ocupacion medida es de 31 278,9 MiB.
- GPU objetivo: AMD Radeon AI PRO R9700 de 32 GiB (RDNA4, gfx1201). El motor declara soporte para RDNA4 y Strix Halo.
- No hay soporte declarado para GPUs NVIDIA ni GPUs de consumo de 16-24 GiB: 29,33 GiB de pesos no caben en ninguna GPU de consumo habitual.
- RAM del sistema: 60 GiB o mas para la tabla PLE externa (35,76 GiB en Q5_1 o 50,66 GiB en Q8_0).
- Motor de despliegue: exclusivamente ROCmFPX-Engine (HIP/C++20, licencia MIT), en un commit con soporte de `Q1_5_ROCMFPX` para MoE y `Q5_1` para PLE. No hay soporte de vLLM, llama.cpp, TGI ni Ollama.
- Rendimiento: 134,4 tok/s con especulacion a T=0,6, 74,8 tok/s sin especulacion, prefill de 1 786-1 844 tok/s en caliente y 916 tok/s en frio (pp2048).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-FPX-1.8 (este) | 180B (125,74B nucleo) | 32K verificados | FPX-1.8, 29,33 GiB | HumanEval 90,9 %, HumanEval+ 86,6 % | Qwen Community License 1.0 | Hugging Face, 334 descargas |
| Qwen/Qwen3.8-Flash-Next (base) | 180B | no disponible | pesos completos | no disponible en la informacion | Qwen Community License 1.0 | Hugging Face, modelo oficial |
| unsloth/Qwen3.8-Flash-Next-GGUF | 180B | no disponible | GGUF (Q8_0, PLE Q5_1/Q8_0) | no disponible | Qwen Community License 1.0 | Hugging Face |
| incoai/Qwen3.8-Flash-Next-DFlash2 | borrador especulativo | no aplica | 1,12 GiB | hasta 1,8x de aceleracion en decodificacion | no disponible | Hugging Face |

No hay datos publicados en la informacion disponible para comparar frente a cuantizaciones de otros autores del mismo modelo base.

## Limitaciones y advertencias

- Compatibilidad de motor: no funciona con vLLM, llama.cpp, Ollama, TGI ni transformers; requiere ROCmFPX-Engine compilado con soporte de las capas `Q1_5_ROCMFPX` y `Q5_1` para PLE.
- Hardware restringido: solo GPUs AMD RDNA4/Strix Halo; no hay version para NVIDIA.
- Contexto: la ventana verificada es de 32K tokens; no se documenta el contexto nativo ni comportamiento por encima de 24K en las pruebas de aguja en el pajar.
- Repeticion con greedy: el autor advierte explicitamente de que `temperature=0.0` provoca bucles de repeticion en los modelos de razonamiento Qwen3.8; recomienda `temperature=0.6-1.0`, `top_p=0.95` y `top_k=20`.
- Riesgo de alucinacion: no evaluado en la informacion disponible; las metricas publicadas son de perplejidad, codigo y aguja en el pajar, no de fiabilidad factual.
- Sesgos e idiomas: no hay informacion sobre sesgos ni sobre el conjunto de idiomas soportados; la model card no detalla ninguno.
- Licencia: Qwen Community License 1.0; no se especifican en la informacion disponible las restricciones de uso comercial ni los umbrales que activan condiciones adicionales. Debe revisarse el archivo LICENSE antes de uso en produccion.
- Dependencia de componentes externos: la tabla PLE (35,76 GiB o 50,66 GiB en RAM) y el borrador DFlash2 (1,12 GiB) son repositorios separados; el modelo no funciona sin la PLE.
- Calidad por capa: la cuantizacion usa 1,625 bpw en gate/up de expertos, lo que reduce la perplejidad en 0,0354 puntos frente a una pasada sin calibrar, pero sigue siendo una cuantizacion de precision muy baja; no hay evaluacion de degradacion fuera de los benchmarks listados.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/clownz/Qwen3.8-Flash-Next-FPX-1.8-ROCmFPX
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor ROCmFPX-Engine: https://github.com/charlie12345/ROCmFPX-Engine
- GGUF de soporte (unsloth): https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Borrador especulativo DFlash2: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
