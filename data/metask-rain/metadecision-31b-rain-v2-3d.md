# MeTask-Rain/MetaDecision-31B-Rain-v2.3d

## Resumen

MetaDecision-31B-Rain-v2.3d es un servicio de decisión especializado para el harness de evaluación JevBench, publicado por el usuario MeTask-Rain. No es un modelo entrenado desde cero, sino una combinación de dos piezas cargadas conjuntamente y nunca fusionadas: por un lado, el checkpoint oficial de Google `google/gemma-4-31B-it-qat-w4a16-ct` (cuantización W4A16 con `compressed-tensors`) como base, y por otro un adaptador LoRA en formato PEFT entrenado por el autor sobre la variante `qat-q4_0-unquantized` del mismo modelo base.

Su relevancia es acotada y muy específica: se trata de un artefacto reproducible orientado a ejecutar una tarea concreta de toma de decisiones dentro de JevBench, con un manifiesto SHA-256 que fija byte a byte los pesos, el tokenizador y el adaptador. La model card no documenta el conjunto de datos de entrenamiento, el número de tokens vistos ni los hiperparámetros del LoRA más allá del rango máximo (16).

El modelo hereda la arquitectura y el contexto de Gemma 4 31B, pero el despliegue documentado limita `max_model_len` a 6656 tokens y exige 80 GB o más de VRAM, validado únicamente con dos RTX 4090 en `tensor_parallel_size=2`. La licencia declarada es Apache 2.0, aunque el enlace de licencia apunta a los términos de Gemma 4 de Google, lo que conviene verificar antes de un uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 31B) con adaptador LoRA PEFT; base cuantizada W4A16 con `compressed-tensors` |
| Parámetros totales | 31B (heredados del modelo base; no se detalla el desglose) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 6656 tokens en el despliegue documentado (`max_model_len`); contexto nativo del modelo base no disponible |
| Tipos de cuantización | Base W4A16 (QAT oficial de Google); adaptador LoRA en precisión de entrenamiento; inferencia en `bfloat16` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con `license_link` a los términos de Gemma 4 de Google) |
| Formato de pesos | safetensors (`adapter_model.safetensors` para el LoRA; checkpoint base en safetensors con `compressed-tensors`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Gemma 4 31B en su variante instruct (`gemma-4-31B-it`), servida a través del checkpoint oficial de entrenamiento consciente de cuantización de Google en formato W4A16 con `compressed-tensors`. Sobre esa base se aplica un adaptador LoRA de rango máximo 16, entrenado por el autor sobre la variante `qat-q4_0-unquantized` del mismo modelo. Las dos piezas se cargan por separado en vLLM con `enable_lora=True` y se aplican en cada petición; no se fusionan en un único checkpoint.

No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF o DPO, ni los hiperparámetros del LoRA (salvo el rango). La innovación técnica destacable no está en el modelo en sí, sino en el empaquetado: un manifiesto `MODEL_MANIFEST.json` que fija por SHA-256 los ficheros pequeños, el tamaño del fichero de pesos y el hash completo de los dos ficheros del adaptador, y un servicio que rechaza cualquier otro peso, tokenizador, procesador o plantilla presente en la carpeta. El contenedor se ejecuta sin red (`--network none`) y con sistema de ficheros de solo lectura.

## Capacidades

- Generación de texto y toma de decisiones estructurada orientada al harness JevBench, que es el propósito declarado del modelo.
- Razonamiento y respuesta a instrucciones heredados del modelo base Gemma 4 31B instruct.
- Aplicación de un adaptador LoRA específico del dominio en cada petición mediante vLLM (`LoRARequest`).
- Servicio compatible con la API OpenAI de vLLM (`vllm/vllm-openai`), lo que permite integrarlo con clientes estándar.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (los idiomas no están declarados).
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Evaluación reproducible en JevBench: el modelo se puede desplegar con el commit exacto del harness (`bb05a335...`) y del código de servicio (`d3131323...`) para obtener resultados auditables de la tarea de decisión, gracias al pinning por SHA-256 de pesos y adaptador.
- Servicio de decisión interno con API compatible con OpenAI: al arrancar vLLM con `--entrypoint bash /pkg/serve.sh`, se expone un endpoint que puede consumirse desde aplicaciones existentes que ya hablen el protocolo de OpenAI.
- Despliegue en infraestructura multi-GPU de consumo: la configuración validada con dos RTX 4090 y `tensor_parallel_size=2` permite montar el servicio en estaciones de trabajo con GPUs de 24 GB, sin necesidad de A100/H100.
- Entornos con requisitos de aislamiento: el contenedor corre con `--network none`, `--read-only` y verificación de integridad al arranque, lo que encaja en pipelines de evaluación en los que no se quiere acceso a red ni escritura sobre el modelo.
- Reproducción de experimentos de adaptación LoRA: al estar el adaptador separado y en formato PEFT, se puede inspeccionar, sustituir o reentrenar sobre la misma base sin tocar el checkpoint de Google.
- Integración como componente de un pipeline mayor de decisión: el modelo puede actuar como clasificador/decisor dentro de un sistema que orqueste varios modelos, aprovechando la API de vLLM y el adaptador específico del dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: 80 GB o más de memoria de GPU por servicio. El modelo ocupa 23,3 GB (base) más 495 MB (adaptador) en disco.
- GPU recomendadas: compute capability 8.0 o superior y driver NVIDIA 580 o superior. Configuración validada: dos NVIDIA RTX 4090 con `tensor_parallel_size=2`. El despliegue en una sola GPU de 80 GB está marcado como no verificado.
- GPU de consumo: sí, en el caso validado de dos RTX 4090 (24 GB cada una), siempre que se use paralelismo tensorial a 2.
- Despliegue: vLLM 0.31.0 dentro de la imagen `vllm/vllm-openai@sha256:a4a4c043...` (Python 3.12.3, torch 2.13.0+cu130), con `enable_lora=True`, `max_lora_rank=16`, `gpu_memory_utilization=0.94` y `max_model_len=6656`. Requiere Docker con NVIDIA Container Toolkit.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MetaDecision-31B-Rain-v2.3d | 31B (base) + LoRA | 6656 tokens en despliegue | apache-2.0 (con enlace a términos de Gemma 4) | Hugging Face, 0 descargas, 0 likes |
| google/gemma-4-31B-it | 31B | no disponible | términos de Gemma 4 | Hugging Face (modelo base) |
| google/gemma-4-31B-it-qat-w4a16-ct | 31B | no disponible | términos de Gemma 4 | Hugging Face (checkpoint QAT oficial) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso ni validación por parte de la comunidad.
- No se documentan sesgos conocidos, pero al derivar de Gemma 4 hereda los del modelo base, que no se detallan aquí.
- Riesgo de alucinación: no cuantificado en la información disponible; el modelo está orientado a una tarea de decisión concreta y no se han publicado evaluaciones de fiabilidad.
- Contexto limitado a 6656 tokens en el despliegue documentado, muy por debajo del contexto nativo del modelo base (no disponible).
- Idiomas soportados no declarados: no se puede asumir un rendimiento multilingüe sin evaluarlo.
- La licencia declarada es Apache 2.0, pero el `license_link` apunta a los términos de Gemma 4 de Google; conviene verificar la compatibilidad para uso comercial antes de desplegar en producción.
- El despliegue en una sola GPU de 80 GB no está verificado; solo está validado el de dos RTX 4090.
- El servicio exige fijar commits y revisiones exactas (`CODE_COMMIT`, `HF_SERVICE_REVISION`, `MODEL_REVISION`, `HARNESS_COMMIT`) y rechaza cualquier fichero extra en la carpeta del modelo, lo que añade fricción operativa.
- El adaptador y la base no se fusionan: cualquier herramienta que espere un checkpoint único deberá adaptarse al flujo de vLLM con LoRA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MeTask-Rain/MetaDecision-31B-Rain-v2.3d
- Repositorio del modelo con pesos y adaptador: https://huggingface.co/MeTask-Rain/metask-jev-rain-31B-trained/tree/2feff076f07711fe2fefe7a6fdcedfe4132b773e
- Código del servicio (espejo en GitHub): https://github.com/chenyuwang166-oss/MetaDecision-31B-Rain-v2.3d
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Checkpoint QAT W4A16: https://huggingface.co/google/gemma-4-31B-it-qat-w4a16-ct
- Checkpoint QAT q4_0 sin cuantizar: https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-unquantized
- Harness JevBench: https://github.com/fstandhartinger/jevbench/tree/bb05a335bc809e61b20c0f745d25499a82b326fc
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
