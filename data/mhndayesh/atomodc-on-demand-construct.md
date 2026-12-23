# mhndayesh/AtomODC-on-demand-construct

## Resumen

Atom ODC (On-Demand Layer Construction) es un modelo de lenguaje de tipo transformer desarrollado por Mohannad Ayesh (usuario `mhndayesh`), publicado bajo licencia Apache 2.0 y entrenado desde cero. Su propuesta no es solo un modelo, sino una arquitectura de inferencia: en lugar de mantener las 32 capas en memoria de GPU, almacena tres bloques compartidos pequenos (Master Bases) junto a recetas por capa, y reconstruye cada capa de forma transitoria justo antes de ejecutarla, para disolverla despues.

El checkpoint principal es un modelo de aproximadamente 360M de parametros (etiquetado como `3b` por los 3.000 millones de tokens de entrenamiento) entrenado en precision BF16, con variantes base y con ajuste fino conversacional (ChatML SFT). Segun la model card, el cuerpo de 32 capas ocupa 79 MiB frente a los 600 MiB de un modelo denso equivalente (7,56 veces menos) y el archivo completo pesa 170 MiB frente a 690 MiB, sin usar cuantizacion.

Es relevante porque ataca el cuello de botella de memoria en despliegues de muchos usuarios concurrentes: mantiene 0 o 1 capa en VRAM en lugar de 32, lo que permite servir lotes grandes sin desbordar a RAM del sistema. Incluye kernels personalizados para NVIDIA (Triton/CUDA) y AMD (HIP/ROCm), con respaldo en PyTorch estandar y CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con On-Demand Layer Construction (ODC): 3 bloques compartidos (Master Bases) mas recetas por capa, 32 capas construidas de forma transitoria |
| Parametros totales | ~360M (checkpoint principal); no disponible el desglose exacto de parametros activos frente a almacenados |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 nativo sin cuantizacion; la model card indica que se puede apilar cuantizacion adicional (menciona FP8 para KV cache) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`), BF16; tamano de repo 0,7 GB |

## Arquitectura y entrenamiento

La arquitectura ODC desacopla el almacenamiento persistente de pesos de la computacion transitoria de capas. En lugar de guardar 32 capas densas, el modelo almacena 3 bloques compartidos pequenos (56,25 MiB en total, que caben en una cache L3 de 64 MB) mas recetas ligeras por capa. Durante la inferencia, el motor construye una capa, ejecuta el prompt a traves de ella, la disuelve y pasa a la siguiente. El motor tiene dos regimenes automaticos: regimen 1 (lotes pequenos, `B ≤ 8` fusionado o `B ≤ 32` no fusionado, KV en BF16) con grafo de GPU vectorial y cero materializacion de capas densas; regimen 2 (lotes mayores, `B > 8` fusionado) con un kernel fusionado que desempaqueta una capa (18,75 MiB) en 330 microsegundos, ejecuta GEMMs con WMMA/Tensor Cores para todos los usuarios del lote y sobrescribe esa capa para la siguiente. Los kernels son `atom_odc_fused_hip.py` en AMD RDNA4 (hiprtc) y `atom_odc_fused_triton.py` en NVIDIA CUDA, con respaldo en PyTorch/CPU.

El entrenamiento se realizo desde cero (`from-scratch`) con 3.000 millones de tokens en el checkpoint principal, y existe una linea base anterior de 500 millones de tokens. El checkpoint `chat_sft` incorpora un ajuste fino supervisado con formato ChatML descrito como "clean refusal-free". La model card no detalla la composicion del dataset ni si hubo RLHF o DPO. Se reportan perplejidades de validacion en cinco dominios: `5-Domain Val PPL = 5.623`, `OpenCode = 1.928`, `OpenMath = 2.385` para el base, y `Chat-Val PPL = 3.244` para el chat SFT.

## Capacidades

- Generacion de texto en ingles con pipeline `text-generation`.
- Razonamiento y matematicas basicas (perplejidad de validacion en dominio OpenMath de 2,385 en el base).
- Generacion de codigo (perplejidad de validacion en dominio OpenCode de 1,928 en el base).
- Conversacion multi-turno mediante el checkpoint con SFT en formato ChatML.
- Inferencia por lotes de gran tamano (benchmarks con 2.048 y 3.584 usuarios simultaneos).
- Ejecucion en GPU NVIDIA (CUDA/Triton) y AMD (ROCm/HIP), con respaldo en CPU.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Servicio de chat concurrente de bajo coste: el modelo mantiene 0 o 1 capa en VRAM, lo que permite atender miles de sesiones simultaneas en una GPU de 16 GB; segun la model card, 2.048 usuarios simultaneos en BF16 funcionan a mas de 13.700 tok/s donde un modelo denso equivalente agota la memoria.
- Despliegue en GPU de consumo: el checkpoint completo pesa 170 MiB y el cuerpo del modelo 79 MiB, por lo que cabe holgadamente en tarjetas de 8-16 GB junto con la cache KV de muchos usuarios.
- Prototipado e investigacion de arquitecturas de inferencia: el codigo y el paper permiten reproducir el motor ODC, comparar regimenes y experimentar con la construccion bajo demanda de capas.
- Educacion y demostraciones: el arranque en dos comandos (`pip install -r requirements.txt` y `python run_chat.py`) permite lanzar un chat local en minutos, util para talleres y pruebas de concepto.
- Generacion de codigo y matematicas en tareas acotadas: el base muestra perplejidades bajas en dominios OpenCode y OpenMath, adecuado para asistencia basica de programacion o ejercicios, no para produccion critica.
- Evaluacion comparativa de motores de inferencia: la model card ofrece un benchmark a tres bandas (ODC, denso pre-materializado en el mismo motor y SmolLM2-360M-Instruct) que sirve como referencia metodologica para medir memoria y throughput.
- Entorno AMD/ROCm: es una de las pocas implementaciones con kernels HIP para RDNA4, util para equipos que despliegan en GPUs AMD.

## Benchmarks y rendimiento

Los datos publicados en la model card son de rendimiento de inferencia y perplejidad, no de benchmarks estandar (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks estandar en la informacion disponible.

Benchmark de inferencia a tres bandas (1x AMD RX 9070 XT 16 GB, 32+128 tokens, binario unificado en MiB), comparando Atom ODC (169,62 MiB) con un denso pre-materializado en el mismo motor (690,24 MiB) y con HF SmolLM2-360M-Instruct (690,12 MiB):

| Metrica | Denso 360M | Atom ODC 360M |
|---|---|---|
| Cuerpo de 32 capas en BF16 | 600 MiB | 79 MiB (7,56x menor) |
| Tamano total del archivo | 690 MiB | 170 MiB (4,07x menor) |
| Capas en VRAM | 32 (600 MiB) | 0 a 1 (0-19 MiB) |
| 2.048 usuarios simultaneos (KV BF16) | OOM | 13.700+ tok/s |
| 3.584 usuarios cerca del limite de VRAM (KV FP8) | 5.865 tok/s | 11.137 tok/s (1,9x mas rapido) |

Regimen 1: 76,0 tok/s con 0,425 GiB de memoria. Regimen 2: desempaquetado de una capa (18,75 MiB) en 330 microsegundos, 6,8 veces mas rapido que PyTorch eager. Las proyecciones para modelos mayores (35B a ~9 GiB, 250B a ~60 GiB) son proyecciones teoricas de la arquitectura, no mediciones.

## Requisitos de hardware

- VRAM estimada: el cuerpo del modelo ocupa 79 MiB en BF16 y el checkpoint completo 170 MiB; en regimen 1 el consumo medido es de 0,425 GiB, mas la cache KV proporcional al lote y a la longitud de contexto.
- GPU recomendadas: el benchmark publicado usa una AMD RX 9070 XT de 16 GB; funciona en NVIDIA con CUDA/Triton y en AMD con ROCm/HIP; tambien hay respaldo en CPU.
- Cabe en cualquier GPU de consumo actual: 8 GB o mas son suficientes incluso con lotes grandes; con lotes pequenos basta con menos de 2 GB.
- Opciones de despliegue: motor propio `AtomODCGenerator` con `run_chat.py`; kernels fusionados HIP (AMD) y Triton (NVIDIA); respaldo en PyTorch estandar. No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 76,0 tok/s en regimen 1 (un usuario, 0,425 GiB); 13.700+ tok/s agregados con 2.048 usuarios simultaneos; 11.137 tok/s con 3.584 usuarios y KV en FP8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atom ODC 360M (chat SFT) | ~360M | no disponible | 13.700+ tok/s con 2.048 usuarios; PPL de chat 3,244 | Apache 2.0 | Hugging Face, PyTorch `.pt` |
| SmolLM2-360M-Instruct | 360M | no disponible en la informacion | OOM con 2.048 usuarios; 5.865 tok/s con 3.584 usuarios y KV FP8 | no disponible en la informacion | Hugging Face |
| Denso 360M pre-materializado (mismo motor) | ~360M | no disponible | OOM con 2.048 usuarios; 690 MiB de pesos | no disponible | interno del benchmark |

La comparativa se limita al eje de memoria y throughput del benchmark publicado; no hay datos de calidad de tarea (MMLU, HumanEval, GSM8K) para comparar.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Modelo de ~360M de parametros entrenado con 3.000 millones de tokens: la calidad de razonamiento, conocimiento factual y codigo sera limitada frente a modelos de mayor escala; el SFT se describe como "refusal-free", lo que implica menor filtrado de respuestas.
- Riesgo de alucinacion alto por tamano y datos de entrenamiento; no apto para tareas de alta precision sin verificacion.
- Longitud de contexto no documentada; no se puede asumir ventanas largas.
- No se documenta soporte de tool calling, agentes ni vision.
- Las cifras de 35B y 250B son proyecciones teoricas del autor, no mediciones; el unico checkpoint publicado es de ~360M.
- El proyecto tiene 0 descargas y 0 likes en Hugging Face y fue creado en diciembre de 2026: es un trabajo reciente y poco validado por la comunidad; conviene auditar el codigo antes de usarlo en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Los kernels personalizados (HIP/Triton) pueden requerir versiones concretas de drivers y de ROCm/CUDA; el respaldo en PyTorch es mas lento.

## Enlaces

- Hugging Face: https://huggingface.co/mhndayesh/AtomODC-on-demand-construct
- Repositorio GitHub: https://github.com/mhndayesh/AtomODM-on-demand-construct
- Paper (PDF, ODC Architecture v1.3): https://huggingface.co/mhndayesh/AtomODC-on-demand-construct/resolve/main/docs/ODC_Architecture_Paper.pdf
- Video explicativo (MP4): https://huggingface.co/mhndayesh/AtomODC-on-demand-construct/resolve/main/assets/atom_on_demand_explainer.mp4
- Diagrama de arquitectura: https://huggingface.co/mhndayesh/AtomODC-on-demand-construct/resolve/main/assets/arch_on_demand_construction.png
- Diagrama del motor de dos regimenes: https://huggingface.co/mhndayesh/AtomODC-on-demand-construct/resolve/main/assets/arch_two_regime_engine.png
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
