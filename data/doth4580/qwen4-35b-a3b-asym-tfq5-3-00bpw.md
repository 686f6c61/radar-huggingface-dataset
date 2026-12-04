# doth4580/Qwen4-35B-A3B-Asym-TFQ5-3.00bpw

## Resumen

Esta ficha describe `doth4580/Qwen4-35B-A3B-Asym-TFQ5-3.00bpw`, una cuantizacion asimetrica sensible a la sensibilidad de los pesos del modelo base `Qwen/Qwen4-35B-A3B`. El trabajo lo firma el usuario `doth4580` y emplea una tecnica de trellis quantization de 16 estados (`L=16`) calibrada con el hessiano y con asignacion de bits distinta para cada una de las tres matrices del bloque SwiGLU (gate, up, down). El resultado es un contenedor nativo `TFP5`/`PWV5` de 30,75 GB (28,64 GiB) que comprime el modelo original en BF16 (113,68 GB) un factor de 3,70x.

El modelo base es un MoE hibrido con 40 capas que combina 30 capas Gated DeltaNet (recurrentes) y 10 capas QSA de atencion completa con contexto de hasta 1M tokens, ademas de 4-stream hyper-connections, embeddings por capa (PLE) de 128 dimensiones, un ViT de vision de 27 capas y un cabezal MTP nativo. La cuantizacion preserva intactos en BF16 todos los subespacios criticos no enrutados (embeddings, lm_head, atencion, routers, expertos compartidos, trunk MTP y ViT), y solo cuantiza las matrices de los expertos enrutados y la tabla PLE.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de cuantizacion de vanguardia (trellis asimetrico con ventana de 16 estados, inspirado en el paper SealKV) aplicada por primera vez a un MoE SwiGLU de tres matrices; por otro, ofrece una via practica para ejecutar un modelo de 35B con capacidades multimodales en hardware de gama alta para consumidores o en una unica GPU de 128 GiB. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido: 30 capas Gated DeltaNet (GDN) + 10 capas QSA de atencion completa, 4-stream hyper-connections, PLE 128-dim, ViT 27 capas, MTP nativo |
| Parametros totales | 3.325.242.003 (segun safetensors; el nombre del repo indica 35B-A3B, discrepancia no aclarada en la model card) |
| Parametros activos | No disponible (el nombre indica A3B, ~3B activos, sin confirmacion en la model card) |
| Longitud de contexto | Hasta 1M tokens (por las capas QSA de atencion completa) |
| Tipos de cuantizacion | Trellis asymmetrica de 16 estados (`L=16`), calibrada con hessiano (Hessian-LDLQ), formato nativo TFP5 v5 / PWV5 v5; matriz gate 2,50 bpw, up 3,00 bpw, down 3,50 bpw (media 3,00 bpw); PLE en NVFP4 4,50 bpw; resto en BF16 |
| Idiomas soportados | Ingles (en), chino (zh), codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (contenedor TFP5/PWV5), fichero `ple_ngram_nvfp4.bin` para la tabla PLE |

## Arquitectura y entrenamiento

El modelo base `Qwen4-35B-A3B` es un transformer hibrido que alterna 30 capas Gated DeltaNet (atencion recurrente lineal) con 10 capas QSA de atencion completa dispersa, lo que permite un contexto de hasta 1M tokens con coste cuadratico solo en una fraccion de las capas. Incorpora 4-stream hyper-connections para mezclar flujos residuales, una tabla de embeddings por capa (PLE) de 128 dimensiones con 160.003.584 filas, un ViT de 27 capas para entrada de imagen y un cabezal MTP (multi-token prediction) nativo. El bloque MoE usa 256 expertos con top-8 enrutamiento y SwiGLU de tres matrices (gate, up, down), mas un experto compartido con compuerta.

El proceso de cuantizacion de esta ficha se apoya en tres innovaciones tecnicas. Primero, la asignacion asimetrica de bits segun la sensibilidad de cada matriz: gate recibe 2,50 bpw porque su salida pasa por SiLU, que amortigua exponencialmente las preactivaciones negativas; up recibe 3,00 bpw porque entra linealmente cuando la compuerta esta abierta; down recibe 3,50 bpw porque proyecta directamente el producto bilineal de activaciones de cola pesada sobre el residual. Segundo, la calibracion con el hessiano en dos etapas, con un `H_SNR` medio de 22,39 dB (rango 21,6-26,0 dB) para down. Tercero, el uso de un codigo trellis con ventana de 16 estados (`L=16`) y decodificacion tipo Viterbi, empaquetado en el formato TFP5/PWV5 con soporte para Tensor Cores de arquitecturas Blackwell (GB10). El corpus de calibracion es de 384 secuencias de 1.024 tokens (393.216 tokens), sin solapamiento con el conjunto de evaluacion. No se especifican en la model card los datos de entrenamiento originales del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO).

## Capacidades

- Generacion de texto y razonamiento en ingles y chino, con soporte de modo thinking mediante etiquetas think.
- Generacion de codigo y llamadas a herramientas en formato XML `<tool_call>`.
- Razonamiento matematico (el conjunto de evaluacion incluye GSM8K).
- Capacidades multimodales de imagen a texto gracias al ViT de 27 capas conservado en BF16.
- Soporte de tool calling y function calling (formato XML nativo del modelo base).
- Razonamiento multi-paso y uso como agente, favorecido por el contexto de hasta 1M tokens.
- Decodificacion multi-token (MTP) para acelerar la generacion.
- Capacidades multilingues limitadas a ingles, chino y codigo.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con contexto muy largo (hasta 1M tokens) gracias a las capas QSA, lo que permite adjuntar historiales extensos o documentos de referencia sin truncar.
- Generacion de codigo en produccion: soporta tool calling en formato XML y puede integrarse en pipelines de CI/CD para autocompletar, revisar o transformar codigo, con la ventaja de que el modelo cuantizado ocupa 30,75 GB y cabe en una sola GPU de 128 GiB.
- Analisis de documentos con imagenes: al conservar el ViT en BF16, puede procesar capturas, diagramas o formularios escaneados y responder preguntas sobre ellos, util para extraccion de datos en back office.
- Razonamiento matematico asistido: con modo thinking y evaluacion especifica en GSM8K, es adecuado para tutoria o resolucion de problemas paso a paso en entornos educativos.
- Agentes autonomos multi-paso: el contexto de 1M tokens y el soporte de tool calling permiten construir agentes que planifican, ejecutan herramientas y revisan resultados en una sola ventana.
- Despliegue en estaciones de trabajo con GB10: el formato TFP5/PWV5 esta disenado para Tensor Cores Blackwell, de modo que un equipo con GB10 de 128 GiB puede ejecutar el modelo en local con la tabla PLE en memoria o en streaming por SSD.
- Prototipado e investigacion: al ser una cuantizacion del modelo base con licencia Apache 2.0, sirve para experimentar con tecnicas de cuantizacion trellis y comparar la escalera de calidades (2,33 a 4,00 bpw) publicada por el autor.

## Benchmarks y rendimiento

Los datos publicados por el autor son de fidelidad respecto al modelo en BF16, no benchmarks de tareas estandar. Se evaluan en FP64 log-softmax sobre 64 secuencias de 1.024 tokens (65.472 predicciones), con 0 solapamiento de 32-gramas con el corpus de calibracion, en cuatro dominios (prosa WikiText-2, codigo, matematicas y chat).

| Metrica | Este modelo (3,00 bpw) | BF16 de referencia | NVFP4 (RadixArk) |
|---|---|---|---|
| Perplejidad (PPL) | 6,1763 (ΔPPL -0,0848) | Gold BF16 | no disponible |
| KL(T=1.0) | 0,11060 nats | 0 | no disponible |
| KL(T=0.7) | 0,15587 nats | 0 | no disponible |
| Top-1 Agreement | 90,28% | 100% | no disponible |
| Tamano en disco | 30,75 GB | 113,68 GB | 46,92 GB |

Comparativa dentro de la propia escalera del autor:

| Version | bpw (gate/up/down) | Tamano | PPL | KL(T=1.0) | Top-1 |
|---|---|---|---|---|---|
| 4,00 bpw | 4,0/4,0/4,0 | 34,88 GB | 6,2198 | 0,07273 | 92,51% |
| 3,33 bpw | 3,0/3,5/3,5 | 32,13 GB | 6,2206 | 0,09584 | 91,15% |
| 3,00 bpw (esta) | 2,5/3,0/3,5 | 30,75 GB | 6,1763 | 0,11060 | 90,28% |
| 2,67 bpw | 2,0/2,5/3,5 | 29,48 GB | 6,1134 | 0,14763 | 88,74% |
| 2,33 bpw | 2,0/2,0/3,0 | 28,17 GB | 6,1805 | 0,17015 | 87,80% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 30,75 GB de pesos mas overhead de activaciones y cache KV; con contexto de 1M tokens la cache KV crece de forma significativa y puede requerir planificacion cuidadosa.
- GPU recomendadas: Blackwell GB10 con 128 GiB (objetivo de diseno del formato TFP5/PWV5); tambien cabe en A100 80 GB, H100 80 GB y RTX 6000 Ada 48 GB con margen para contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) solo con contexto corto y posiblemente offload parcial; en RTX 5090 (32 GB) con margen ajustado; en GPUs de 48 GB o mas sin problemas.
- Opciones de despliegue: el modelo usa `library_name: custom` y formato TFP5/PWV5, por lo que no es compatible directamente con vLLM, llama.cpp, Ollama o TGI sin un runtime especifico del autor. La model card menciona la opcion `--ple-offload ssd` para descargar la tabla PLE a disco.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (3,00 bpw) | 3,33B en safetensors (nombre indica 35B-A3B) | 1M | Apache 2.0 | Hugging Face | Cuantizacion trellis asimetrica, formato propietario |
| Qwen4-35B-A3B (BF16) | 35B-A3B | 1M | Apache 2.0 | Hugging Face | Modelo base sin cuantizar, 113,68 GB |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B-A3B | 1M | Apache 2.0 | Hugging Face | Cuantizacion NVFP4, 46,92 GB, 34,5% mayor que este |
| doth4580/Qwen4-35B-A3B-Asym-TFQ5-4.00bpw | 35B-A3B | 1M | Apache 2.0 | Hugging Face | Version de mayor fidelidad, 34,88 GB, Top-1 92,51% |

## Limitaciones y advertencias

- El campo de parametros totales en safetensors (3.325.242.003) no coincide con el nombre del repo (35B-A3B); esta discrepancia no se explica en la model card y debe verificarse antes de planificar el despliegue.
- El formato TFP5/PWV5 es propietario y requiere un runtime especifico; no funciona con las herramientas estandar de inferencia (vLLM, llama.cpp, Ollama, TGI) sin adaptacion.
- La cuantizacion introduce perdida de fidelidad: PPL 6,1763 frente al BF16 de referencia, con un Top-1 Agreement del 90,28%, lo que implica un 9,72% de discrepancias en la prediccion del siguiente token.
- El modelo base puede alucinar y heredar sesgos de sus datos de entrenamiento; no se documentan evaluaciones de sesgo ni de seguridad en la informacion disponible.
- Idiomas soportados limitados a ingles, chino y codigo; el castellano no esta entre los idiomas declarados.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo cuantizado en produccion.
- La tabla PLE en NVFP4 (4,50 bpw, SNR medio 21,21 dB) es la parte con menor fidelidad relativa y puede afectar a tareas que dependan fuertemente de los embeddings por capa.
- El contexto de 1M tokens es teoricamente alcanzable, pero la cache KV a esa longitud puede exceder la VRAM disponible en GPUs de consumo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/doth4580/Qwen4-35B-A3B-Asym-TFQ5-3.00bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version 4,00 bpw: https://huggingface.co/doth4580/Qwen4-35B-A3B-Asym-TFQ5-4.00bpw
- Version 3,33 bpw: https://huggingface.co/doth4580/Qwen4-35B-A3B-Asym-TFQ5-3.33bpw
- Version 2,67 bpw: https://huggingface.co/doth4580/Qwen4-35B-A3B-Asym-TFQ5-2.67bpw
- Version 2,33 bpw: https://huggingface.co/doth4580/Qwen4-35B-A3B-Asym-TFQ5-2.33bpw
- Cuantizacion NVFP4 de referencia: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Paper SealKV: https://arxiv.org/abs/2612.02036
- Paper adicional citado (arXiv 2611.22019): https://arxiv.org/abs/2611.22019
