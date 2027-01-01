# karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-2.0bpw

## Resumen

NemoChonk-Nano-95B-A7B-Preview-FITQ-2.0bpw es un checkpoint cuantizado del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario karwin7664. Se trata de una conversión automática realizada con la herramienta FITQ 1.0 (Fewest-Instruction Trellis Quantization) en la denominada EPYC2 FITQ Model Factory, orientada a reducir el peso de un modelo de arquitectura Mixture-of-Experts (MoE) de 95B parámetros totales y 7B activos a un presupuesto de 24 GiB de VRAM.

El artefacto resultante ocupa 27,13 GB con una tasa efectiva de 2,01 bits por peso (bpw), lo que permite ejecutar un modelo de 95B parámetros en GPUs de consumo como la RTX 4090 de 24 GB o en aceleradores profesionales de gama media, algo inviable con los pesos originales en precisión completa o incluso en cuantizaciones de 4 bits. El contexto objetivo declarado es de 128k tokens con cuantización de la caché KV en q8.

Su relevancia radica en la portabilidad del formato: FITQ 1.0 se presenta como un formato neutral en cuanto a hardware, ejecutable en CUDA `sm_70+` y `sm_80+`, además de Metal, lo que abre la puerta a desplegar modelos MoE de gran tamaño en equipos de escritorio y servidores con memoria limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), derivada del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview; detalles internos no disponibles |
| Parametros totales | 95B (según el nombre del modelo) |
| Parametros activos | 7B (según el nombre del modelo) |
| Longitud de contexto | 128k tokens (objetivo declarado durante la conversión) |
| Tipos de cuantizacion | Trellis quantization FITQ 1.0 a 2,01 bpw efectivos; caché KV en q8 |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | FITQ 1.0 (`.fitq`); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El checkpoint es una cuantización del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, que por su nomenclatura corresponde a una arquitectura Mixture-of-Experts con 95B parámetros totales y 7B activos por token. No se dispone de información en la model card sobre el número de expertos, la profundidad, el mecanismo de atención ni la composición del dataset de entrenamiento del modelo original.

La conversión se ha realizado con FITQ 1.0 (Fewest-Instruction Trellis Quantization), un esquema de cuantización mediante retículas que reduce los pesos a 2,01 bpw efectivos, verificado con `fitq verify PASS` y un hash SHA-256 publicado en `SHA256SUMS.txt`. El proceso se ejecutó con el perfil `--quality fast` y un presupuesto de 24 GiB de VRAM con caché KV cuantizada en q8. No se documentan datos sobre post-entrenamiento (RLHF, DPO) ni innovaciones de decodificación especulativa.

## Capacidades

- Generación de texto autoregresiva, tarea principal declarada en el pipeline (`text-generation`).
- Razonamiento y procesamiento de instrucciones presumiblemente heredados del modelo base, aunque no se detallan en la model card.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; el campo de idiomas está vacío.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Ejecución portable en CUDA `sm_70+`, `sm_80+` y Apple Metal mediante los motores CUDAXceed y sus forks por arquitectura.

## Casos de uso

- **Despliegue local en equipos de 24 GB:** el checkpoint está dimensionado para caber en 24 GiB de VRAM con caché KV en q8, por lo que se puede ejecutar en una RTX 4090, RTX 3090 o L4 para asistencia de código o generación de texto sin depender de la nube.
- **Inferencia en servidores con memoria limitada:** al ocupar 27,13 GB en disco y alrededor de 24 GiB en VRAM, permite servir un MoE de 95B parámetros en nodos con A100 de 40 GB, L40S o RTX 6000 Ada, donde los pesos en fp16 no caben.
- **Evaluación e investigación de cuantización extrema:** el modelo sirve como banco de pruebas para medir la degradación de calidad de un MoE a 2 bpw frente al modelo base, útil para investigaciones sobre trellis quantization y sus límites.
- **Procesamiento de documentos largos:** el objetivo declarado de 128k tokens de contexto permite resumir o extraer información de documentos extensos, siempre que el motor y la VRAM disponible soporten esa longitud.
- **Prototipado multiplataforma:** gracias a la portabilidad del formato FITQ entre Volta, Ampere, Ada, Hopper, Blackwell y Metal, el mismo artefacto sirve para validar prototipos en estaciones de trabajo con V100, RTX 30/40/50 o Mac con Apple Silicon.
- **Integración en pipelines con CUDAXceed:** los repositorios CUDAXceed, AmpereXceed, HopperXceed y similares ofrecen soporte nativo del formato, lo que facilita incluirlo en flujos de generación de texto ya existentes en entornos CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la verificación de integridad (`fitq verify PASS`) y las métricas de tamaño y bitrate (2,01 bpw, 27,13 GB), sin métricas de calidad como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 24 GiB con caché KV en q8, según el presupuesto objetivo declarado en la conversión; el peso de los parámetros ronda los 27,13 GB en disco, por lo que se recomienda disponer de 24 GB o más de memoria de GPU.
- GPU recomendadas: RTX 4090 o RTX 3090 (24 GB) para uso en consumo; L4, L40S, A100 40 GB, H100 y RTX 6000 Ada para entornos profesionales; V100 (Volta) y T4 (Turing) aparecen como arquitecturas soportadas por los forks de CUDAXceed.
- Cabe en GPU de consumo: sí, en GPUs de 24 GB como la RTX 4090 o la RTX 3090, siempre que no se requiera el contexto máximo de 128k simultáneamente.
- Opciones de despliegue: motores CUDAXceed y sus forks por arquitectura (AmpereXceed, VoltaXceed, TuringXceed, HopperXceed, AdaXceed, BlackwellXceed). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- La model card menciona opciones de despliegue en la nube (Vast.ai y RunPod) mediante plantillas propias del ecosistema CUDAXceed.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-2.0bpw | 95B totales / 7B activos | 128k (objetivo declarado) | Sin benchmarks publicados | mistral-5-ecosystem-open-weight-license | Hugging Face, formato FITQ, motores CUDAXceed |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (modelo base) | 95B totales / 7B activos | No disponible | No disponible en la información proporcionada | mistral-5-ecosystem-open-weight-license | Hugging Face, pesos originales |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos de la misma categoría en la información proporcionada, por lo que la comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- **Riesgo de degradación por cuantización extrema:** 2,01 bpw es una tasa muy agresiva; no se publican evaluaciones de calidad que cuantifiquen la pérdida respecto al modelo base, por lo que el rendimiento real en tareas complejas es incierto.
- **Riesgo de alucinación:** heredado del modelo base y potencialmente amplificado por la cuantización; no hay datos específicos.
- **Idiomas no documentados:** el campo de idiomas está vacío, por lo que no se garantiza un rendimiento adecuado en castellano ni en otros idiomas distintos del inglés.
- **Restricciones de licencia:** hereda la licencia `mistral-5-ecosystem-open-weight-license`, que debe consultarse en `LICENSE.md` antes de un uso comercial; no es una licencia permisiva estándar tipo Apache 2.0.
- **Dependencia de un ecosistema concreto:** el formato `.fitq` solo es ejecutable con los motores CUDAXceed y sus forks, lo que limita la portabilidad a herramientas estándar como llama.cpp, vLLM o TGI.
- **Caveats de producción:** el checkpoint tiene 480 descargas y 0 likes, con fecha de creación en diciembre de 2026 y última actualización en diciembre de 2026; la documentación técnica del modelo base es escasa y no se detallan arquitectura interna, dataset ni post-entrenamiento.
- **Contexto de 128k:** es un objetivo de conversión, no una garantía de calidad; a longitudes máximas el consumo de memoria de la caché KV puede exceder el presupuesto de 24 GiB según el motor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-2.0bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Hub de motores CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuración de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta en X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Cuantizador fitq-Volta: https://github.com/wjsghk7664/fitq-Volta
- Plantilla de despliegue en la nube: https://github.com/wjsghk7664/cudaxceed-cloud
- Despliegue en Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FNemoChonk-Nano-95B-A7B-Preview-FITQ-2.0bpw
- Despliegue en RunPod: https://runpod.io?ref=f5b5tjov
