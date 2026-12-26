# clownz/Qwen3.8-Flash-Next-FPX-1.8-ROCmFPX

## Resumen

Qwen3.8-Flash-Next-FPX-1.8-ROCmFPX es una cuantizacion de precision mixta del modelo Qwen/Qwen3.8-Flash-Next, publicada por el usuario clownz. El modelo base es un MoE de 180.000 millones de parametros totales, de los cuales 125.740 millones pertenecen al nucleo MoE y 51.200 millones a una tabla PLE externa (NVMe). La cuantizacion comprime el nucleo a unos 29,33 GiB con un promedio de aproximadamente 1,85 bits por peso (bpw) mediante el formato propietario ROCmFPX FPX-1.8.

La relevancia de esta publicacion radica en que permite ejecutar el nucleo completo de un modelo de 125.740 millones de parametros activos en una unica GPU AMD Radeon AI PRO R9700 de 32 GiB (gfx1201, RDNA4), con una cache KV de 32K y un borrador especulativo DFlash2-Q8, manteniendo un 99,99 % de residencia en VRAM (31.278,9 MiB) y solo 2,7 MiB en RAM del host. El autor reporta una velocidad de decodificacion de 134,4 tok/s con decodificacion especulativa y un 90,9 % en HumanEval.

La cuantizacion se calibro con una matriz de Hessian por neurona de 573.440 tokens, con una cobertura del 99,93 % de los expertos (24.558 de 24.576), y requiere el motor ROCmFPX-Engine (MIT) para su ejecucion nativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (atencion completa + atencion lineal/GDN + SSM, con PLE externa) |
| Parametros totales | 180B (125,74B nucleo MoE + 51,20B PLE en NVMe) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (configuracion verificada con KV Q8_0) |
| Tipos de cuantizacion | ROCmFPX FPX-1.8 (Q1_5_ROCMFPX, Q2_0_ROCME8, Q4_0_ROCMI4, Q6_0_ROCMFPX, Q8_0, F32/BF16); ~1,85 bpw promedio, 29,33 GiB |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0) |
| Formato de pesos | safetensors (pre-swizzled Tile-16); PLE externa en GGUF (Q5_1 o Q8_0) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next combina capas de atencion completa (12 capas protegidas a Q6_0_ROCMFPX), capas de atencion lineal/GDN, componentes SSM (ssm_alpha, ssm_beta), inyeccion HC (hc_*_inject) y expertos compartidos. La cuantizacion mantiene el trunk de salida (output.weight / lm_head) y las 12 capas de atencion completa a 6,5 bpw; token_embd y las componentes SSM a Q8_0 sin perdida; y las normas, routers MoE e indexador en F32/BF16 exactos.

La receta de cuantizacion (FPX-1.8-573K-Opt) parte de los pesos Q8_0 del nucleo de unsloth/Qwen3.8-Flash-Next-GGUF con --skip-ple, dejando la tabla PLE externa en NVMe. Los expertos ffn_gate_exps y ffn_up_exps (48 capas, K=2560, 80,53B parametros) usan Q1_5_ROCMFPX (1,625 bpw, trellis vectorial 2D, Viterbi Beam-32 en GPU, ponderado por Hessian de 573K tokens con amortiguacion sqrt, pre-swizzle Tile-16). La capa final blk.47.ffn_down_exps (pico de valores atipicos max=235,2 antes de lm_head) se promueve a Q4_0_ROCMI4 (4,25 bpw). Las capas blk.0..46.ffn_down_exps (K=640, 39,43B parametros) usan Q2_0_ROCME8 (2,25 bpw, red E8 8D, escala de fase FP32 continua 2^{k/64} por experto). No se documentan datos de RLHF, DPO ni el numero total de tokens de entrenamiento del modelo base.

## Capacidades

- Generacion de texto y razonamiento en modo pensamiento (thinking mode), con guardas configurables de bucle y presupuesto de razonamiento (--think-loop-guard, --think-budget 8192, --answer-tail 2048).
- Generacion de codigo: el autor reporta 90,9 % en HumanEval y 86,6 % en HumanEval+ estricto con EvalPlus.
- Atencion de contexto largo verificada: 100 % de exito en needle-in-a-haystack a 4K, 16K y 24K tokens con KV Q8_0.
- Decodificacion especulativa opcional mediante el borrador DFlash2-Q8 (incoai/Qwen3.8-Flash-Next-DFlash2, 1,12 GiB), con ~1,8x de aceleracion y paridad exacta SHA-256 con la decodificacion greedy.
- Servidor compatible con OpenAI (endpoint HTTP via ROCmFPX-Engine, puerto 8095, alias configurable).
- Soporte de cuantizacion en red E8 y trellis vectorial para AMD RDNA4 y Strix Halo via HIP/C++20.
- No se documentan capacidades de tool calling, function calling, vision ni audio en la informacion disponible.

## Casos de uso

- Inferencia local de modelos de gran escala en estacion de trabajo AMD: un unico R9700 de 32 GiB ejecuta el nucleo de 125,74B parametros con 32K de contexto y cache KV Q8_0, adecuado para investigación y prototipado sin cluster.
- Generacion de codigo asistida en local: con 90,9 % en HumanEval y 134,4 tok/s de decodificacion, el modelo puede servir como backend de autocompletado o revision de codigo en un servidor OpenAI-compatible interno.
- Analisis de documentos largos (hasta 24K tokens verificados): el needle-in-a-haystack al 100 % a 24K permite resumir contratos, informes o repositorios en una sola pasada.
- Despliegue de agentes de razonamiento multi-paso: el thinking mode con presupuesto de tokens y guardas de bucle evita derivas en tareas deplanificacion; la decodificacion especulativa acelera respuestas largas.
- Sustitucion de infraestructura GPU costosa: al usar 0 GiB de VRAM para la PLE (residente en 60 GiB+ de RAM del sistema) y 31,28 GiB totales de VRAM, reduce el coste frente a configuraciones multi-GPU para el modelo base sin cuantizar.
- Evaluacion comparativa de cuantizaciones: los scripts de EvalPlus y perplexity permiten validar variantes de receta (Pass-1 vs Pass-2b) sobre el mismo hardware para elegir el equilibrio precision/velocidad.
- Servidor interno de codigo y chat en entornos con ROCm: el motor ROCmFPX-Engine (MIT) expone una API OpenAI-compatible utilizable por clientes existentes sin cambios de integracion.

## Benchmarks y rendimiento

Resultados reportados por el autor en 1x AMD Radeon AI PRO R9700 32 GiB (gfx1201), con --ple engram-Q5_1, DFlash2-Q8, contexto 32768, KV Q8_0, batch 256:

| Metrica | Pass-1 sin calibrar (29,14 GiB) | Pass-2b 573K-Hessian (29,33 GiB) |
|---|---:|---:|
| Perplejidad mixta (calib_600k.txt, 32ch) | 2,2091 ± 0,0446 | 2,1737 ± 0,0446 (-0,0354) |
| Perplejidad codigo fuera de muestra (code_25k.txt, 12ch) | 2,3170 ± 0,0875 | 2,3079 ± 0,0882 (-0,0091) |
| EvalPlus HumanEval (Base, 164/164) | — | 90,9 % (149/164) |
| EvalPlus HumanEval+ (Strict, 164/164) | — | 86,6 % (142/164) |
| Velocidad decode con DFlash2-Q8 (EvalPlus) | — | 134,4 tok/s (T=0,6) / 150,8 tok/s (T=0,0) |
| Velocidad decode base (spec=none) | — | 74,8 tok/s |
| Prefill contexto largo (4K-24K, caliente) | — | 1.786-1.844 tok/s (916 tok/s en pp2048 en frio) |
| Needle-in-a-haystack (KV=Q8_0) | — | 100 % a 4K, 16K y 24K |
| Paridad greedy exacta (spec=none vs spec=dflash2) | — | 100 % SHA-256 bit-exact |
| Residencia VRAM (ctx=32768 + DFlash2-Q8) | 31.203,6 MiB | 31.278,9 MiB (2,7 MiB RAM host, 0 GiB PLE) |

No se han publicado resultados comparativos frente a modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM minima verificada: 31,28 GiB para el nucleo cuantizado (29,33 GiB de pesos + cache KV 32K + DFlash2-Q8); el autor indica 99,99 % de residencia en VRAM con solo 2,7 MiB en RAM del host.
- GPU recomendada: AMD Radeon AI PRO R9700 de 32 GiB (gfx1201, RDNA4) o Strix Halo; el formato ROCmFPX es nativo para ROCm/HIP, no se reporta soporte en CUDA.
- PLE externa: requiere una tabla en GGUF (engram-Q5_1 de 35,76 GiB o engram-Q8_0 de 50,66 GiB) en disco NVMe o en 60 GiB+ de RAM del sistema; no ocupa VRAM.
- Borrador especulativo opcional: DFlash2-Q8 de 1,12 GiB.
- Motor de despliegue: ROCmFPX-Engine (C++20/HIP), build requerida con soporte Q1_5_ROCMFPX MoE y Q5_1 PLE; expone servidor OpenAI-compatible. No se reporta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia/throughput verificados: 134,4 tok/s (T=0,6) y 150,8 tok/s (T=0,0) con decodificacion especulativa; 74,8 tok/s sin ella; prefill 1.786-1.844 tok/s en contexto 4K-24K caliente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion/Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-FPX-1.8-ROCmFPX | 180B totales (125,74B nucleo + 51,20B PLE) | 32K (verificado) | FPX-1.8, safetensors 29,33 GiB | qwen-community-1.0 | 1x R9700 32 GiB (AMD) |
| Qwen/Qwen3.8-Flash-Next (modelo base) | 180B | no disponible | pesos originales (formato no especificado) | qwen-community-1.0 | no disponible (no cabe en 32 GiB sin cuantizar) |
| unsloth/Qwen3.8-Flash-Next-GGUF | 180B | no disponible | GGUF Q8_0 (nucleo) y PLE Q5_1/Q8_0 | qwen-community-1.0 | no disponible; el PLE Q5_1 ocupa 35,76 GiB |

No hay datos publicados de benchmarks comparativos frente a estos u otros modelos en la informacion disponible. La ventaja principal de esta cuantizacion es la reduccion del nucleo de 180B a 29,33 GiB con calidad medida en EvalPlus, a costa de depender de un motor especifico (ROCmFPX-Engine) y de una tabla PLE externa.

## Limitaciones y advertencias

- **Sesgos**: no documentados por el autor; al derivar del modelo base Qwen3.8-Flash-Next, hereda los sesgos de los datos de entrenamiento de dicho modelo.
- **Riesgo de alucinacion**: no se han publicado evaluaciones especificas; una cuantizacion a ~1,85 bpw del nucleo puede degradar la fidelidad en tareas de conocimiento factual, aunque la perplejidad y HumanEval se mantienen altas.
- **Idiomas**: no se disponen de datos sobre idiomas soportados; el modelo base es de Qwen, pero no se confirma cobertura multilingue en esta cuantizacion.
- **Licencia**: qwen-community-1.0 (Qwen Community License 1.0), que impone condiciones adicionales a la licencia Apache/MIT habituales; debe revisarse el archivo LICENSE antes de uso comercial.
- **Dependencia del motor**: el formato ROCmFPX FPX-1.8 requiere el ROCmFPX-Engine (MIT), con una build concreta que soporte Q1_5_ROCMFPX y Q5_1 PLE; no es compatible con ecosistemas CUDA ni con runners GGUF estandar para el nucleo.
- **PLE externa obligatoria**: el modelo no funciona sin la tabla PLE (35,76 GiB en Q5_1 o 50,66 GiB en Q8_0), que debe residir en NVMe/RAM y anade ~35-50 GiB de almacenamiento y tiempo de carga.
- **Muestreo**: el autor advierte de que temperatura 0,0 (greedy) provoca bucles de repeticion en los modelos de razonamiento de Qwen3.8; recomienda T=0,6-1,0, top_p=0,95, top_k=20.
- **Contexto maximo**: 32.768 tokens con KV Q8_0; no se documentan pruebas a contextos superiores.
- **Estado de la publicacion**: 0 descargas y 0 likes en el momento del registro; se recomienda verificar el SHA-256 (dcc78eb8c2a65ad4c87ed24186f0ceb1f17343c5321ad9ca273fd3847d4eb527) tras la descarga.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/clownz/Qwen3.8-Flash-Next-FPX-1.8-ROCmFPX
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Pesos GGUF de referencia (Q8_0 y PLE): https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Borrador especulativo DFlash2: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Motor ROCmFPX-Engine (MIT): https://github.com/charlie12345/ROCmFPX-Engine
- Licencia del modelo base: archivo LICENSE dentro del repositorio del modelo
