# aktor-lab/Qwen4-35B-A3B-FITQ-5.00bpw

## Resumen

Qwen4-35B-A3B-FITQ-5.00bpw es una cuantizacion de 5.00 bits por peso (bpw) del modelo Qwen4-35B-A3B, publicada por aktor-lab. Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) que emplea la tecnica FITQ (trellis quantization) desarrollada por el propio autor, junto con un motor de inferencia propietario llamado TensorFold. El modelo base Qwen4-35B-A3B pertenece a la familia Qwen4 de Alibaba, con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun la nomenclatura A3B.

La relevancia de esta ficha radica en que la cuantizacion FITQ permite reducir el modelo a 44,17 GB en disco y 21,35 GiB residentes en GPU, lo que lo hace viable en tarjetas de 32 GB como la RTX 5090 o la RTX PRO 4500, asi como en DGX Spark. El autor reporta una degradacion controlada frente al checkpoint BF16: acuerdo top-1 del 94,37 % y top-5 del 99,80 % en su corpus de evaluacion interno, con una perplexity de 3,804 frente a 3,812 del modelo sin cuantizar.

La publicacion esta pensada para despliegue en hardware NVIDIA Blackwell (sm_120 y sm_121) y depende del motor TensorFold en un commit concreto, lo que limita su portabilidad a otros stacks de inferencia. La licencia es Apache-2.0 y el repositorio incluye 15 archivos que deben descargarse en su totalidad, ya que el motor carga la carpeta completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), familia Qwen4 |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | aproximadamente 3.000 millones (A3B) |
| Longitud de contexto | no disponible en la informacion proporcionada (el servidor de pruebas usa `--context 16384`) |
| Tipos de cuantizacion | FITQ 5.00 bpw (trellis), pack r4096, ruta de activacion A8 |
| Idiomas soportados | no disponibles (la evaluacion incluye un dominio "Multilingual") |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.fitq` (formato propietario de TensorFold), 44.169.242.560 bytes |
| Tamano del repositorio | 44,2 GB (15 archivos) |
| SHA-256 del peso | `33846eb957e7fec42d1242d90aa21d52ad71048823ff7cb5db580c3732b052b9` |
| Motor de inferencia | TensorFold, commit `76055ac6` (rama `qwen4-fitq`) |
| Hardware objetivo | NVIDIA Blackwell: sm_120 (RTX PRO 6000, RTX PRO 4500, RTX 50-series), sm_121 (DGX Spark) |
| Peso residente en GPU (trunk de texto) | 21,35 GiB |
| Cabecera MTP | packed4 MTP head (528 packed t4 + 13 exact) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con capas Mixture-of-Experts: de los 35.000 millones de parametros totales, solo unos 3.000 millones se activan por token, lo que reduce el coste computacional de inferencia manteniendo la capacidad del modelo completo. La model card no detalla la composicion del dataset de entrenamiento del modelo base, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esa informacion corresponde a la model card original de Qwen y no se incluye en esta ficha.

La innovacion principal de esta publicacion es la cuantizacion FITQ (trellis) a 5.00 bpw, que comprime los pesos a 44,17 GB en disco y 21,35 GiB en GPU. El pack r4096 garantiza que cada bloque Hadamard de entrada no supere los 4.096 elementos, y la ruta de activacion es A8. La cabecera MTP (multi-token prediction) packed4 se conserva y sirve de forma exacta, aunque el autor indica que es mas lenta que la decodificacion plana en TensorFold, por lo que recomienda usar el drafter DFlash2 (modelo aparte, `aktor-lab/Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw`) para decodificacion especulativa. Con ese drafter, la salida greedy coincide con la decodificacion greedy plana en 156 de 156 streams de 400 tokens.

## Capacidades

- Generacion de texto y conversacion multi-turno, con dominio "Chat" evaluado en la cuantizacion.
- Generacion de codigo, con dominio "Code" evaluado y forward KL de 0,0218 nats/token frente a BF16.
- Razonamiento matematico, con dominio "Math" evaluado y forward KL de 0,0218 nats/token.
- Salidas estructuradas (JSON, formatos definidos), con dominio "Structured" evaluado y forward KL de 0,0222.
- Tool calling / function calling, con dominio "Tools" evaluado y el mejor resultado de la cuantizacion (forward KL de 0,0113).
- Capacidades multilingues, con dominio "Multilingual" evaluado (el mas debil de la cuantizacion, forward KL de 0,0819).
- Decodificacion especulativa mediante drafter DFlash2 externo, con paridad estricta frente a greedy plano.
- Procesamiento multimodal: el repositorio incluye `preprocessor_config.json`, `processor_config.json` y `video_preprocessor_config.json`, lo que sugiere soporte de imagen y video en el modelo base, aunque la model card no lo detalla.
- Capacidad de "thinking mode": no confirmada en la informacion proporcionada.

## Casos de uso

- Despliegue en estaciones de trabajo con RTX 5090 (32 GB): el modelo cabe residente en 21,35 GiB, dejando margen para cache KV y contexto, lo que permite servir un asistente conversacional local con contexto de hasta 16K tokens.
- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno y su dominio "Chat" mantiene un forward KL bajo (0,0274) frente a BF16, adecuado para respuestas de produccion con supervision humana.
- Generacion de codigo en pipelines de CI/CD: el dominio "Code" es uno de los mejor preservados tras la cuantizacion, y el modelo puede integrarse como servicio de generacion o revision de codigo en un servidor TensorFold con contexto de 16K.
- Agentes con tool calling: el dominio "Tools" presenta la menor degradacion (0,0113 nats/token), lo que lo hace adecuado para orquestacion de funciones y agentes multi-paso en entornos controlados.
- Razonamiento matematico asistido: el dominio "Math" mantiene la calidad del BF16 con un forward KL de 0,0218, util para tutoria o resolucion de problemas paso a paso.
- Generacion de salidas estructuradas: el dominio "Structured" (0,0222) permite usar el modelo para rellenar formularios, generar JSON validado o extraer datos de documentos en flujos automatizados.
- Despliegue en DGX Spark (sm_121): el autor valida el modelo en este hardware con limite de reloj de 2.200 MHz, pensado para prototipado e investigacion en entornos de un solo nodo.
- Servicio de inferencia con decodificacion especulativa: combinado con el drafter DFlash2, se alcanzan 262,4 tok/s en code a c=1 en RTX 5090, frente a 182,0 tok/s en decodificacion plana, lo que mejora la latencia en cargas interactivas.

## Benchmarks y rendimiento

Evaluacion de la cuantizacion frente al checkpoint BF16, corpus v1 (32 x 2.048 = 65.504 predicciones, ruta A8):

| Dominio | Forward KL (nats/token) |
|---|---:|
| Chat | 0,0274 |
| Code | 0,0218 |
| Math | 0,0218 |
| Structured | 0,0222 |
| Tools | 0,0113 |
| Multilingual | 0,0819 |

Agregados sobre los seis dominios: acuerdo top-1 del 94,37 %, top-5 del 99,80 %, flips de alta confianza (p >= 0,9) del 0,039 %, perplexity 3,804 frente a 3,812 del BF16.

Comparativa entre tiers de cuantizacion (corpus v1):

| Tier | Tamano | Forward KL | Top-1 | Top-5 | Residente en GPU |
|---|---:|---:|---:|---:|---:|
| 6.00 bpw (no publicado) | 48,43 GB | 0,02479 | 95,03 % | 99,87 % | 25,30 GiB |
| 5.00 bpw (este repo) | 44,17 GB | 0,03065 | 94,37 % | 99,80 % | 21,35 GiB |
| 4.00 bpw | 40,01 GB | 0,03695 | 93,97 % | 99,71 % | 17,05 GiB |
| 3.50 bpw (no publicado) | 37,93 GB | 0,05186 | 92,76 % | 99,58 % | 15,12 GiB |

Rendimiento en RTX 5090 32 GB (sm_120), potencia limitada a 450 W, greedy, KV en FP8, sin cache de prompt, prompts de 8K tokens, 256 tokens de salida, servidor con `--context 16384 --parallel 8`:

| Carga | Plano c=1 | DFlash2 c=1 | Plano c=4 | DFlash2 c=4 | Plano c=8 | DFlash2 c=8 |
|---|---:|---:|---:|---:|---:|---:|
| Code | 182,0 | 262,4 | 285,0 | 313,3 | 320,4 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 21,35 GiB de pesos residentes en GPU para el trunk de texto, mas cache KV y buffers de activacion. Con contexto de 16K y KV en FP8, el margen sobre 32 GB es ajustado pero suficiente.
- GPU recomendadas: RTX 5090 (32 GB), RTX PRO 4500, RTX PRO 6000 (sm_120) y DGX Spark (sm_121). El autor menciona explicitamente estas tarjetas como objetivo.
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GB. En tarjetas de 24 GB no cabe con el contexto completo segun los datos de peso residente.
- Opciones de despliegue: exclusivamente TensorFold (commit `76055ac6`, rama `qwen4-fitq`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato `model.fitq` es propietario, por lo que no es portable a otros motores.
- Latencia y throughput: en RTX 5090, 182,0 tok/s en decodificacion plana a c=1 para code, y 262,4 tok/s con drafter DFlash2 a c=1. A c=4 se alcanzan 285,0 tok/s (plano) y 313,3 tok/s (DFlash2). A c=8, 320,4 tok/s en plano.
- Requisito de descarga: los 15 archivos del repositorio deben descargarse completos; el motor carga la carpeta entera. Verificar con `sha256sum model.fitq` contra el hash indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Motor |
|---|---|---|---|---|---|
| aktor-lab/Qwen4-35B-A3B-FITQ-5.00bpw | 35B totales, ~3B activos | no disponible | FITQ 5.00 bpw | Apache-2.0 | TensorFold (propietario) |
| aktor-lab/Qwen4-35B-A3B-FITQ-4.00bpw | 35B totales, ~3B activos | no disponible | FITQ 4.00 bpw | Apache-2.0 | TensorFold (propietario) |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales, ~3B activos | no disponible | BF16 | Apache-2.0 | Multiples motores |

La comparativa con modelos de otras familias (por ejemplo, otros MoE de 30-40B) no esta disponible en la informacion proporcionada. Los tiers 6.00 bpw y 3.50 bpw existen como resultados de evaluacion pero no estan publicados como repositorios.

## Limitaciones y advertencias

- Dependencia de un motor propietario: el formato `model.fitq` solo lo carga TensorFold, y el autor fija un commit concreto (`76055ac6`). Esto impide usar vLLM, llama.cpp, Ollama, TGI u otros stacks y limita la portabilidad y el soporte a largo plazo.
- Restriccion de hardware: solo funciona en NVIDIA Blackwell (sm_120 y sm_121). No hay soporte indicado para Ampere, Hopper ni GPUs de otros fabricantes.
- El dominio multilingue es el mas degradado por la cuantizacion (forward KL de 0,0819 frente a 0,0113 en Tools), por lo que no se recomienda para cargas multilingues exigentes sin validacion previa.
- Riesgo de alucinacion: no se documenta en la model card; el modelo base Qwen4-35B-A3B no incluye en esta ficha datos sobre sesgos o tasas de alucinacion.
- La cabecera MTP incluida sirve de forma exacta pero es mas lenta que la decodificacion plana; el autor recomienda el drafter DFlash2, que es un modelo adicional y anade complejidad operativa.
- Los datos de rendimiento se midieron con el motor en el commit `dd2cfe0a`, no con el commit fijado `76055ac6`, por lo que el throughput en el commit de referencia puede diferir.
- No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K), solo metricas de divergencia frente a BF16 en el corpus interno del autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion independiente por parte de la comunidad.
- La licencia Apache-2.0 permite uso comercial, pero la dependencia del motor TensorFold puede introducir condiciones adicionales no detalladas en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-FITQ-5.00bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2 recomendado: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw
- Tier 4.00 bpw: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-FITQ-4.00bpw
- Repositorio de recetas y receipts: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ
- Motor TensorFold (rama qwen4-fitq): https://github.com/aktor-lab/TensorFold/tree/qwen4-fitq
- Commit del motor fijado: https://github.com/aktor-lab/TensorFold/commit/76055ac6e318e0d630b9c8f12d1f575691ea5372
- Receipt de paridad estricta: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/fitq-5p00-strict-parity-dd2cfe0a-20261205/README.md
- Receipt de evaluacion y servicio: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/gb10-n1-fitq-5p00-r4096-mtp-serve-20261204/README.md
- Receipt de rendimiento en RTX 5090: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/rtx5090-fitq-5p00-dd2cfe0a-20261205/README.md
- Perfil del autor en Hugging Face: https://huggingface.co/aktor-lab
