# 7ven7o/Ming-3.0-tts-tiny-Q4GB

## Resumen

Ming-3.0-tts-tiny-Q4GB es una cuantizacion del modelo de sintesis de voz inclusionAI/Ming-3.0-tts-tiny, publicada por el usuario 7ven7o. El modelo original es un sistema text-to-speech de tipo Mixture of Experts con 8.980 millones de parametros totales y 1.300 millones activos, desarrollado por inclusionAI. Esta version cuantizada tiene como objetivo reducir el consumo de VRAM por debajo de 4 GB en GPUs CUDA, manteniendo una velocidad de inferencia aproximadamente 1,5 veces mas rapida que tiempo real.

La cuantizacion emplea la libreria torchao (version 0.9.0) con subclases de tensor, aplicando uint3 con granularidad de grupo 128 a los expertos MoE (6.950 millones de parametros), uint4 con granularidad 64 a la atencion del LLM y a los expertos compartidos, int8 al Flow DiT y al agregador, y fp32 al decodificador AudioVAE en CPU. El checkpoint resultante ocupa 3,553 GB en GPU y 3,605 GB en CPU, con un pico de VRAM de 3,733 GB asignados y 4,453 GB reservados.

Es relevante porque demuestra que un modelo TTS MoE de casi 9.000 millones de parametros puede ejecutarse en GPUs de consumo con VRAM limitada mediante cuantizacion agresiva y kernels Triton especializados, sin renunciar a capacidades de control emocional por instruccion en ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con LLM, Flow DiT, Aggregator y AudioVAE |
| Parametros totales | 8.980 millones (8,98B) |
| Parametros activos | 1.300 millones (1,3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | uint3_g128 (expertos MoE), uint4_g64 (atencion LLM y expertos compartidos), int8 (Flow DiT y Aggregator), fp32 (AudioVAE decoder en CPU), bfloat16/fp32 (word embeddings y AudioVAE encoder en CPU) |
| Idiomas soportados | ingles y chino (segun muestras de audio de la model card) |
| Licencia | MIT |
| Formato de pesos | PyTorch torchao tensor subclasses (`gpu_weights.pt`, `cpu_weights.pt`) |

## Arquitectura y entrenamiento

El modelo base Ming-3.0-tts-tiny es un sistema TTS que combina un LLM con arquitectura MoE (8,98B totales, 1,3B activos), un Flow DiT para la generacion de audio, un Aggregator y un decodificador AudioVAE. La cuantizacion preserva esta estructura pero redistribuye los componentes entre GPU y CPU: los expertos MoE (6,95B) se cuantizan a uint3 con grupo 128, la atencion del LLM y los expertos compartidos a uint4 con grupo 64, el Flow DiT y el Aggregator a int8, el decodificador AudioVAE permanece en fp32 sobre CPU, y los word embeddings y el encoder AudioVAE se mantienen en CPU en bfloat16/fp32. El `lm_head` no utilizado se elimina, ahorrando 0,48 GB.

La innovacion tecnica principal de esta version cuantizada es el runtime incluido (`quant_runtime.py` y `fast_ops.py`), que activa automaticamente kernels Triton apilados para MoE, GEMV Triton para int8 y uint4, decodificacion fusionada de 1 token KDA/MLA, y un Flow DiT compilado con CUDA graphs (promovido a bf16 en tiempo de ejecucion). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto en ingles y chino.
- Control emocional mediante instrucciones en lenguaje natural (por ejemplo, `emotion="happy"` o `emotion="sad"`), con muestras de audio publicadas para ambas emociones en ambos idiomas.
- Generacion en modo `freeform` con instruccion de estilo (por ejemplo, "Speak in an excited, joyful, upbeat voice").
- Inferencia mas rapida que tiempo real: 6,9 segundos de audio generados en 4,46 segundos (0,65x factor de computo por audio).
- Ejecucion con huella de VRAM reducida (pico de 3,733 GB asignados) gracias a la cuantizacion y a la descarga de componentes a CPU.
- No se mencionan capacidades de tool calling, agentes, vision ni audio de entrada en la informacion disponible.

## Casos de uso

- Narracion de contenido en ingles y chino con control emocional: el modelo permite generar locuciones con tono alegre o triste mediante instrucciones, adecuado para audiolibros, podcasts y videos donde se requiere variacion expresiva sin multiples voces pregrabadas.
- Asistentes de voz en GPUs de consumo: con un pico de 3,733 GB de VRAM, puede desplegarse en tarjetas como RTX 3060 de 12 GB o RTX 4060 Ti de 16 GB, permitiendo prototipos de asistentes conversacionales locales sin infraestructura de datacenter.
- Generacion de voz para aplicaciones de accesibilidad: conversion de texto a voz en tiempo real (1,5x mas rapido que tiempo real) para lectores de pantalla o interfaces de asistencia en ingles y chino.
- Doblaje y localizacion de contenido: produccion de pistas de audio en ingles y chino con estilos emocionales controlados por instruccion, util para localizar videos o materiales formativos.
- Pruebas de integracion continua de pipelines TTS: el checkpoint cuantizado permite ejecutar pruebas automatizadas de sintesis de voz en runners con GPU modesta, validando la salida de audio sin requerir hardware de gama alta.
- Investigacion en cuantizacion de modelos MoE para audio: sirve como referencia reproducible de como aplicar uint3/uint4 con torchao a un modelo TTS MoE y medir el impacto en VRAM y velocidad, con pesos separados en GPU y CPU.
- Generacion de avisos y notificaciones habladas en dispositivos con recursos limitados: la descarga de componentes a CPU y el bajo pico de VRAM facilitan su integracion en estaciones de trabajo con una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de memoria y velocidad de inferencia:

| Metrica | Valor |
|---|---|
| Pesos en GPU (`gpu_weights.pt`) | 3,553 GB |
| Pesos en CPU (`cpu_weights.pt`) | 3,605 GB |
| VRAM cargada | 3,35 GB asignados |
| Pico de VRAM | 3,733 GB asignados / 4,453 GB reservados |
| Velocidad de inferencia en caliente | 0,65x computo/audio (~1,5x mas rapido que tiempo real; 6,9 s de audio en 4,46 s) |

## Requisitos de hardware

- VRAM estimada para inferencia: 3,733 GB de pico asignados y 4,453 GB reservados, segun la model card.
- GPU recomendadas: cualquier GPU CUDA con al menos 5 GB de VRAM libre; el objetivo declarado es funcionar en GPUs con 4 GB o menos.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070 (12 GB) o superiores. No se especifica compatibilidad con GPUs de 4 GB exactos.
- Requiere `torch==2.6.0`, `torchaudio==2.6.0`, `torchao==0.9.0`, `triton>=3.2.0`, `transformers==4.46.3`, `fla-core==0.4.2`, `x-transformers==2.7.4`, `einops`, `einx`, `soundfile` y `onnxruntime`.
- Opciones de despliegue: el runtime propietario `quant_runtime.py` del repositorio, que depende del codigo upstream `Ming-3.0-tts` (variable `MING_TINY_UPSTREAM_DIR`). No se menciona soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 6,9 segundos de audio en 4,46 segundos en inferencia en caliente (1,5x mas rapido que tiempo real).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| 7ven7o/Ming-3.0-tts-tiny-Q4GB | 8,98B totales / 1,3B activos | no disponible | MIT | Hugging Face (60 descargas) |
| inclusionAI/Ming-3.0-tts-tiny (base) | 8,98B totales / 1,3B activos | no disponible | MIT (segun tag del derivado) | Hugging Face |
| Otros modelos TTS comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos alternativos de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Solo se documentan muestras en ingles y chino; no hay evidencia de soporte para otros idiomas, incluido el castellano.
- La cuantizacion agresiva (uint3 en expertos MoE) puede degradar la calidad del audio respecto al modelo base; no se publican metricas objetivas de calidad (MOS, WER) que lo cuantifiquen.
- El checkpoint depende de un runtime propietario (`quant_runtime.py`, `fast_ops.py`) y de la version exacta de torchao (0.9.0) y del codigo upstream; cambios de version pueden romper la carga.
- Requiere kernels Triton y CUDA graphs, lo que limita el despliegue a GPUs NVIDIA CUDA; no se documenta soporte para CPU-only, ROCm ni Apple Silicon.
- Riesgo de alucinacion en el sentido de prosodia o pronunciacion incorrecta no documentado; no se proporcionan evaluaciones de fidelidad de la sintesis.
- La licencia MIT permite uso comercial, pero el modelo base y el codigo upstream deben verificarse por separado, ya que la model card no detalla restricciones adicionales del autor original.
- El modelo tiene solo 60 descargas y 0 likes, por lo que carece de validacion comunitaria amplia; conviene tratar el checkpoint como experimental.
- No se dispone de informacion sobre sesgos de voz (genero, acento, edad) ni sobre el dataset de entrenamiento, lo que dificulta evaluar riesgos de representacion.

## Enlaces

- Hugging Face: https://huggingface.co/7ven7o/Ming-3.0-tts-tiny-Q4GB
- Modelo base: https://huggingface.co/inclusionAI/Ming-3.0-tts-tiny
- Repositorio upstream: https://github.com/inclusionAI/Ming-3.0-tts
