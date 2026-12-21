# doth4580/Qwen4-35B-A3B-VeloQ2-4.50bpw-bf16ple

## Resumen
`doth4580/Qwen4-35B-A3B-VeloQ2-4.50bpw-bf16ple` es un empaquetado de cuantizacion VeloQ2, creado por el usuario doth4580, del modelo base `Qwen/Qwen4-35B-A3B`. Se trata de una cuantizacion variable por experto (RTAQ) a 4,5212 bits por peso (bpw) en los expertos MoE enrutados, combinada con un nucleo denso, la torre de vision ViT y la tabla PLE/Engram almacenados en BF16 sin cuantizar en disco. El objetivo es reducir el peso en disco y en memoria de un modelo MoE hibrido de 35.000 millones de parametros (activos A3B) manteniendo la calidad del modelo original.

El modelo base emplea una arquitectura hibrida con 30 capas GDN, 10 capas QSA, hiperconexion de 4 flujos, tabla PLE de 128 dimensiones, ViT de vision de 27 capas y cabecera MTP.0 nativa, con 256 expertos y top-8, y una ventana de contexto de 1M tokens. El pack ocupa 69,3 GB en disco y esta pensado para ejecutarse en hardware Blackwell (GB10, RTX Blackwell) mediante la herramienta veloGB10, con un consumo de memoria en tiempo de ejecucion estimado por el autor en unos 49,3 GiB.

Su relevancia radica en que permite desplegar un modelo de 35B MoE con vision y contexto de 1M en GPUs de gama alta para consumidor o estaciones GB10, con perdidas de calidad muy bajas segun las metricas del autor (KL Top-20 de 0,04223, 97,2 % Top-1, +0,01 % de delta PPL). La licencia es Apache 2.0 y el modelo base es de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida MoE: 30x GDN + 10x QSA, SwiGLU, hiperconexion de 4 flujos, PLE/Engram de 128 dimensiones, ViT de vision de 27 capas, MTP.0 nativo |
| Parametros totales | 35B (segun el nombre del modelo base; el recuento no esta verificado) |
| Parametros activos | A3B (aproximadamente 3B activos, segun el nombre del modelo base) |
| Longitud de contexto | 1M tokens (segun la model card) |
| Tipos de cuantizacion | Expertos MoE en trellis bitshift Asym-TFQ5 con RTAQ variable (4,0-5,0 bpw, media 4,5212 bpw); denso en BF16 en disco, convertible a INT8_g128 o bf12 en tiempo de ejecucion |
| Idiomas soportados | Ingles, chino y codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (11 shards) y contenedores TFP5 v5 (.tffp5) para expertos MoE |

## Arquitectura y entrenamiento
El modelo base `Qwen/Qwen4-35B-A3B` es un transformer hibrido MoE con 30 capas GDN (atención lineal) y 10 capas QSA, hiperconexion de 4 flujos, una tabla PLE/Engram de 128 dimensiones, una torre ViT de 27 capas para vision y una cabecera MTP.0 nativa para decodificacion especulativa. Dispone de 256 expertos por capa con top-8 activos. El pack de cuantizacion no ha sido reentrenado: es una cuantizacion post-entrenamiento calibrada con el dataset `qwen4_calib_v2_512x1024.npy` (512 x 1024) contra la tabla PLE en BF16 original.

La innovacion principal del pack es la asignacion variable de tasa por experto (RTAQ) con niveles T0 (4,17 bpw), T1 (4,33 bpw) y T3 (5,00 bpw), que protege las capas frontera (L00, L01, L38, L39 y MTP.0 a 4,6719 bpw) y los 167 expertos criticos para la terminacion de etiquetas think (id 248069) a 5,00 bpw. Los expertos se almacenan en 41 contenedores binarios TFP5 v5 con un codebook de cuantiles gaussianos PWV5 v5 verificado por XXH64. El nucleo denso, el ViT y la tabla PLE se conservan en BF16 sin cuantizar en disco (6,19 GiB), y en tiempo de ejecucion se empaquetan a INT8_g128 (1,65 GiB) o bf12 segun el modo elegido, manteniendo `lm_head`, la capa 1 `.ple.*` y `mtp.fc_*` en bf12 sin perdida.

## Capacidades
- Generacion de texto y razonamiento multi-turno con ventana de contexto de hasta 1M tokens.
- Comprension de imagenes y texto (pipeline `image-text-to-text`) mediante la torre ViT de 27 capas.
- Generacion de codigo y matematicas (el autor reporta 100 % en Math y 100 % en Coding en algunos packs hermanos; en este pack, 83,3 % Agentic y 100 % Math en Werkbank 0.4.0).
- Modo de razonamiento con etiquetas think y terminacion controlada mediante expertos protegidos a mayor tasa de bits.
- Decodificacion especulativa nativa mediante la cabecera MTP.0 incluida en el pack, o mediante drafters externos DotH-DWarp-v2 o Dflash2.
- Soporte multilingue en ingles y chino, ademas de codigo.
- Capacidad de agente y razonamiento multi-paso (Agentic 83,3 % en Werkbank 0.4.0 segun el autor).
- No se menciona soporte explicito de tool calling o function calling en la informacion disponible.

## Casos de uso
- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 1M tokens) gracias a la ventana extendida, lo que permite mantener el historial completo de un cliente sin truncar.
- Analisis de documentos e imagenes: al soportar entrada image-text-to-text, puede procesar capturas, diagramas o documentos escaneados junto con texto para extraer informacion estructurada.
- Generacion de codigo en produccion: con soporte de ingles, chino y codigo, y un rendimiento del 100 % en Coding segun el autor en packs hermanos, es adecuado para asistentes de programacion integrados en IDE o pipelines de CI/CD.
- Razonamiento matematico y resolucion de problemas: el 100 % en Math en Werkbank 0.4.0 lo hace util para tutoria automatica o verificacion de calculos en entornos educativos.
- Agentes autonomos multi-paso: el 83,3 % Agentic permite desplegarlo en flujos de automatizacion que requieren planificacion y ejecucion de varias acciones encadenadas.
- Despliegue en estaciones de trabajo Blackwell (GB10) o RTX Blackwell: el pack esta optimizado para veloGB10 con unos 49,3 GiB de RAM en tiempo de ejecucion, lo que permite ejecutar un modelo de 35B MoE en hardware de gama alta para consumidor.
- Decodificacion especulativa de baja latencia: la cabecera MTP.0 incluida o los drafters externos (DotH-DWarp-v2 de 448 MiB o Dflash2 de 438 MiB) aceleran la generacion en escenarios interactivos.

## Benchmarks y rendimiento
Los datos provienen de la model card del autor y corresponden a Werkbank 0.4.0 (full-v2, T=1.0, top_p=0.95, top_k=20, DWarp-v2 sin perdida):

| Metrica | Valor |
|---|---|
| Werkbank 0.4.0 | 77,51 (44/57 resueltos) |
| Agentic | 83,3 % |
| Math | 100,0 % |
| Tokens por problema resuelto | 46.281 |
| KL Top-20 | 0,04223 |
| Top-1 | 97,2 % (empatado con Stock FP8) |
| Delta PPL | +0,01 % |
| H_SNR medio (ponderado por Hessian) | 30,86 dB |
| RAM en tiempo de ejecucion | ~49,3 GiB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM estimada para inferencia: ~49,3 GiB en tiempo de ejecucion con `--dense-dtype auto` (INT8_g128 denso + bf12 para PLE, capa 1 `.ple.*` y `lm_head`), segun el autor.
- Peso en disco: 69,3 GB (repo completo); el autor indica 17,54 GiB / 18,83 GB para los expertos MoE enrutados y 6,19 GiB para el nucleo denso BF16.
- GPU recomendadas: Blackwell GB10 y RTX Blackwell (el pack esta etiquetado para veloGB10 y rtx-blackwell). No se especifican modelos concretos como A100, H100 o RTX 4090 en la informacion disponible.
- Cabe en GPU de consumidor: si, en GPUs Blackwell con al menos ~50 GiB de memoria disponible; no se confirma compatibilidad con RTX 4090 (24 GB) en la informacion disponible.
- Opciones de despliegue: herramienta veloGB10 (libreria custom); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; el autor reporta 46.281 tokens por problema resuelto en Werkbank 0.4.0, pero no throughput en tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-VeloQ2-4.50bpw-bf16ple | 35B (A3B) | 1M | Werkbank 77,51; H_SNR 30,86 dB | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-VeloQ2-4.00bpw | 35B (A3B) | 1M | Werkbank 72,45; 100 % Coding; 32,49 GiB disco / ~29,4 GiB RAM | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-VeloQ2-3.67bpw-rt-bf16ple | 35B (A3B) | 1M | Werkbank 70,75; 100 % Multi-turn; 61,47 GiB disco / ~46,2 GiB RAM | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-VeloQ1-2.26bpw | 35B (A3B) | 1M | No disponible | Apache 2.0 | Hugging Face (24,84 GiB) |
| Qwen/Qwen4-35B-A3B (base BF16) | 35B (A3B) | 1M | Referencia sin cuantizar (105,85 GiB raw BF16) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias
- El recuento de parametros no esta verificado por Hugging Face; el tamano de 35B y A3B proviene del nombre del modelo base.
- La cuantizacion introduce perdidas minimas pero medibles: KL Top-20 de 0,04223 y delta PPL de +0,01 % frente al modelo original.
- El pack depende de la herramienta veloGB10 y de hardware Blackwell (GB10, RTX Blackwell); no se confirma funcionamiento en GPUs anteriores (Ampere, Hopper) ni en herramientas estandar como vLLM o llama.cpp.
- La calibracion se realizo con un dataset especifico (`qwen4_calib_v2_512x1024.npy`); el rendimiento en dominios muy distintos al de calibracion puede degradarse mas.
- El modelo solo soporta ingles, chino y codigo; no se garantiza calidad en otros idiomas.
- El autor reporta 0 descargas y 0 likes en el momento de la ficha; es un pack reciente y poco validado por la comunidad.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de seguridad o sesgos en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B tiene sus propios terminos que deben verificarse.

## Enlaces
- Pack en Hugging Face: https://huggingface.co/doth4580/Qwen4-35B-A3B-VeloQ2-4.50bpw-bf16ple
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack hermano 4.00bpw: https://huggingface.co/doth4580/Qwen4-35B-A3B-VeloQ2-4.00bpw
- Pack hermano 3.67bpw: https://huggingface.co/doth4580/Qwen4-35B-A3B-VeloQ2-3.67bpw-rt-bf16ple
- Pack VeloQ1 2.26bpw: https://huggingface.co/doth4580/Qwen4-35B-A3B-VeloQ1-2.26bpw
- Drafter DotH-DWarp-v2 NVFP4: https://huggingface.co/doth4580/Qwen4-35B-A3B-DotH-DWarp-v2-NVFP4
- Drafter DotH-DWarp-v2 BF16: https://huggingface.co/doth4580/Qwen4-35B-A3B-DotH-DWarp-v2
- Drafter Dflash2 NVFP4: https://huggingface.co/doth4580/Qwen4-35B-A3B-Dflash2-NVFP4
- Referencias arXiv citadas en tags: arxiv:2612.01389, arxiv:2612.02036, arxiv:2611.22019
