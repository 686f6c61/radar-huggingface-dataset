# MicaQuant/DeepSeek-V4.1-Flash-1017-DSpark-MRE

## Resumen

DeepSeek-V4.1-Flash-1017-DSpark-MRE es un modulo drafter de decodificacion especulativa para el modelo DeepSeek-V4.1-Flash-1017, publicado por MicaQuant. No es un modelo generativo autonomo, sino el componente "DSpark" (arquitectura `dflash`) que propone tokens candidatos para que el modelo troncal (trunk) los verifique. El repositorio contiene una cuantizacion selectiva de ese drafter en formato GGUF, no el modelo principal.

La innovacion del artefacto es el metodo Mica Routed-Expert (MRE): en lugar de cuantizar uniformemente todos los tensores del drafter a 2 bits, solo se recomprimen los 9 tensores de expertos enrutados del MoE (el 95,53 % de los parametros) de MXFP4 a IQ2_XXS, mientras que los 69 tensores restantes (attention, expertos compartidos, cabezas Markov, routers, normas) se conservan a su precision original. El resultado pasa de 7,98 GB a 4,26 GB (-46,6 %), con una precision efectiva de 2,393 bpw y 14.225 millones de parametros.

Es relevante para quienes despliegan DeepSeek-V4.1-Flash-1017 en hardware limitado: al ser un modulo externo compatible con cualquier troncal GGUF del modelo base, permite acelerar la generacion por decodificacion especulativa con una huella de VRAM mucho menor, sin alterar la distribucion de salida verificada del modelo principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DSpark (`dflash`), drafter de decodificacion especulativa: 3 bloques con 128 expertos enrutados por bloque y cabeza Markov |
| Parametros totales | 14.225.362.146 (14,225 B) |
| Parametros activos | no disponible (estructura MoE de 128 expertos enrutados por bloque, sin dato de activacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Hibrida MRE: IQ2_XXS (expertos enrutados), Q8_0 (attention, expertos compartidos, routers), BF16 (cabezas Markov), F32 (normas, hyper-connections, confidence heads); 2,393 bpw efectivos |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`DSpark-MRE-IQ2_XXS.gguf`, 4,26 GB / 3,96 GiB) |

## Arquitectura y entrenamiento

El artefacto es un drafter de decodificacion especulativa de 3 bloques DFlash, cada uno con 128 expertos enrutados, mas una cabeza Markov para la prediccion de tokens candidatos. No se ha reentrenado: es una recomprobacion del drafter original `dspark-DeepSeek-V4.1-Flash-1017-Q8_0.gguf` de Unsloth, que parte de expertos enrutados en MXFP4 nativo. La model card no aporta datos sobre el entrenamiento original del drafter (tokens, composicion del dataset, RLHF/DPO).

El metodo MRE aplica cuantizacion selectiva por tipo de tensor. Los 9 tensores `ffn_{gate,up,down}_exps` (13.590 B parametros, 95,53 % del total) se recomprimen de MXFP4 (4,25 bpw, ~7,22 GB) a IQ2_XXS (2,0625 bpw, ~3,50 GB). Los 24 tensores de attention se mantienen en Q8_0 con normas y sinks en F32 (0,381 B, 8,591 bpw); los 9 de expertos compartidos en Q8_0 (0,106 B, 8,5 bpw); las 2 cabezas Markov en BF16 (0,066 B, 16 bpw); y 34 tensores de routers, hyper-connections, confidence heads y normas en F32/Q8_0 (0,082 B, 9,499 bpw). El desglose suma 78 tensores y 4.255,75 MB.

## Capacidades

- Generacion de tokens candidatos (drafting) para decodificacion especulativa sobre DeepSeek-V4.1-Flash-1017.
- Verificacion estricta por el modelo troncal: la compresion del drafter solo afecta a la tasa de aceptacion y la latencia, no a la distribucion de salida verificada.
- Compatibilidad como modulo externo con cualquier troncal GGUF de DeepSeek-V4.1-Flash-1017 (UD-IQ1_S, UD-IQ1_M, UD-Q2_K_XL, UD-Q4_K_XL, UD-Q8_K_XL, etc.).
- Integracion con motores `dflash` compatibles y con Project Maya (`maya-ds4 --dspark on`).
- Ajuste de memoria para GPU de consumo mediante variables `DS4_MARKOV_Q8` y `DS4_DRAFT_VRAM`.
- No es un modelo conversacional ni genera texto de forma autonoma; no dispone de tool calling, vision, audio ni modo thinking propios.

## Casos de uso

- Aceleracion de inferencia en produccion: usar el drafter junto a la troncal DeepSeek-V4.1-Flash-1017 para reducir latencia por token mediante decodificacion especulativa, manteniendo la calidad del output verificado.
- Despliegue en GPU de consumo de 16-32 GB: el drafter de 4,26 GB cabe junto a una troncal cuantizada, con `DS4_DRAFT_VRAM=32,24,16` para repartir expertos entre VRAM y CPU.
- Servicios de chat multi-turno: al reducir la latencia de generacion, mejora la experiencia en asistentes conversacionales que usan el modelo troncal.
- Generacion de codigo interactiva: menor tiempo hasta el primer token y mayor throughput en pipelines de autocompletado o agentes de codigo.
- Evaluacion comparativa de cuantizaciones: permite medir la tasa de aceptacion del drafter frente a la version Q8_0 original en distintas troncales.
- Experimentacion en investigacion: base para estudiar tecnicas de cuantizacion selectiva por tipo de tensor (MRE) en modulos de decodificacion especulativa.
- Despliegue con Project Maya: empaquetado en un pack `maya-ds4` con `--dspark on --dspark-conf 0.12 --suffix-draft 3`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de tamano y precision (7,98 GB a 4,26 GB, -46,6 %; 2,393 bpw efectivos), sin tasas de aceptacion ni latencias medidas.

## Requisitos de hardware

- VRAM estimada para el drafter: 4,26 GB en el fichero GGUF; en ejecucion depende de cuantos expertos se mantengan en VRAM.
- GPU recomendadas: no especificadas por el autor; la model card menciona GPU de consumo de 16-32 GB VRAM con reparto VRAM/CPU.
- Cabe en GPU de consumo: si, con 16-32 GB VRAM usando `DS4_DRAFT_VRAM=32,24,16` y `DS4_MARKOV_Q8=1`.
- Opciones de despliegue: Project Maya (`maya-ds4`) y motores `dflash` compatibles. No se menciona soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; dependen de la troncal y de la tasa de aceptacion del drafter.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Precision efectiva | Tamano | Licencia |
|---|---|---|---|---|---|
| DSpark-MRE-IQ2_XXS (este) | 14,225 B | GGUF | 2,393 bpw | 4,26 GB | MIT |
| dspark-DeepSeek-V4.1-Flash-1017-Q8_0 (Unsloth) | 14,225 B | GGUF | MXFP4 expertos + Q8_0/BF16 | 7,98 GB | MIT |
| Troncal DeepSeek-V4.1-Flash-1017 (GGUF) | no disponible | GGUF | variable (UD-IQ1_S a UD-Q8_K_XL) | no disponible | MIT |

La comparativa con otros drafters de decodificacion especulativa de terceros no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere una troncal DeepSeek-V4.1-Flash-1017 y un motor compatible (`dflash`/Project Maya); no funciona de forma aislada.
- La cuantizacion IQ2_XXS de los expertos enrutados puede reducir la tasa de aceptacion del draft, lo que aumenta la latencia efectiva aunque no degrade la salida verificada.
- No se han publicado tasas de aceptacion ni benchmarks de velocidad; el impacto real en rendimiento debe medirse en el entorno de despliegue.
- Sin datos de idiomas soportados ni de sesgos; al no generar texto de forma autonoma, el riesgo de alucinacion recae en el modelo troncal.
- El ajuste de VRAM/CPU (`DS4_DRAFT_VRAM`) requiere configuracion manual segun el presupuesto de memoria.
- Licencia MIT, sin restricciones conocidas para uso comercial, heredada del modelo base y del GGUF de origen.
- Fecha de publicacion del repositorio (2026-12-05) y bajo numero de descargas (537) y likes (2): ecosistema de validacion limitado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MicaQuant/DeepSeek-V4.1-Flash-1017-DSpark-MRE
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- GGUF de origen (Unsloth): https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF
- Project Maya (motor de inferencia): https://github.com/mw00/project-maya
