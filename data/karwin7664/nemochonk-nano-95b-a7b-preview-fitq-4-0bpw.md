# karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-4.0bpw

## Resumen

NemoChonk-Nano-95B-A7B-Preview-FITQ-4.0bpw es un checkpoint cuantizado del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario karwin7664 en Hugging Face. Se trata de una conversión automática al formato FITQ 1.0 (Fewest-Instruction Trellis Quantization), un formato de cuantización con trellis de 4.0 bits por peso (bpw) pensado para ser portable entre distintas arquitecturas de GPU CUDA (sm_70 en adelante), Metal de Apple y otros runtimes compatibles.

El objetivo declarado del paquete es ajustar el modelo base en un presupuesto de 64 GiB de VRAM con KV cache en bf16, manteniendo una longitud de contexto objetivo de 128k y un perfil de calidad "fast". El repositorio ocupa 50,5 GB y verifica la integridad del archivo con una comprobación SHA-256 mediante la herramienta `fitq verify`.

La relevancia actual radica en que permite ejecutar un modelo de tipología MoE (el nombre indica 95B en total y 7B activos) en hardware de 64 GiB mediante cuantización de 4,0 bpw, con un ecosistema de engines de inferencia (CUDAXceed y sus forks por arquitectura) publicados por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según nomenclatura del modelo base; detalles arquitectónicos no disponibles) |
| Parametros totales | 95B (según nomenclatura del nombre del modelo) |
| Parametros activos | 7B (según nomenclatura del nombre del modelo) |
| Longitud de contexto | 128k (objetivo declarado en la conversión) |
| Tipos de cuantizacion | FITQ 1.0 (trellis quantization), 4.0 bpw; FITQ-128 mencionado en la toolchain |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | FITQ 1.0 (`.fitq`), portable sobre CUDA sm_70+ / sm_80+ y Metal |

## Arquitectura y entrenamiento

El checkpoint es una cuantización del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo de tipo Mixture-of-Experts con 95B parámetros totales y 7B activos según la nomenclatura del nombre. No se dispone en la información proporcionada de detalles del número de capas, dimensión de expertos, número de expertos por token ni del mecanismo de atención empleado por el modelo base.

La innovación central de esta ficha es la cuantización FITQ 1.0 (Fewest-Instruction Trellis Quantization), aplicada mediante el conversor fitq-Volta y verificada con `fitq verify`. El formato almacena los pesos a 4,0 bpw en un tamaño efectivo de 50,49 GB y está diseñado para ser hardware-neutral dentro del ecosistema CUDAXceed. No hay información disponible sobre los datos de entrenamiento, RLHF, DPO ni procesos de alineación del modelo base.

## Capacidades

- Generación de texto (pipeline declarado: text-generation).
- Capacidades de razonamiento y código inferidas del modelo base Mistral; no se dispone de evaluación específica en esta ficha.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (el campo de idiomas no está cumplimentado).
- Modo de razonamiento explícito (thinking mode): no disponible.
- Capacidades de visión o audio: no disponibles; el pipeline declarado es únicamente de texto.
- Ejecución portable entre arquitecturas GPU (Volta, Ampere, Ada, Hopper, Blackwell) mediante los engines CUDAXceed.

## Casos de uso

- Inferencia de modelos MoE de gran tamaño en estaciones de trabajo con 64 GiB de VRAM: la cuantización a 4,0 bpw reduce el peso a 50,49 GB, permitiendo cargar un modelo de 95B parámetros con contexto de 128k en GPUs como RTX 6000 Ada, L40S o A100 80GB.
- Despliegue portable entre generaciones de GPU: el formato `.fitq` es hardware-neutral dentro del ecosistema CUDAXceed, lo que permite ejecutar el mismo checkpoint en V100 (sm_70), A100 (sm_80), RTX 40 (sm_89) o H100 (sm_90) sin reconvertir.
- Investigación en cuantización trellis: el checkpoint sirve como caso de estudio reproducible para evaluar la pérdida de calidad de FITQ 1.0 a 4,0 bpw frente al modelo base en bf16.
- Servicio de generación de texto con contexto largo: con 128k tokens de ventana objetivo, es adecuado para tareas de resumen de documentos extensos y análisis de código de gran tamaño.
- Validación de toolchain de cuantización: el repositorio incluye verificaciones de integridad SHA-256, útil para pipelines que requieren trazabilidad de artefactos cuantizados.
- Evaluación comparativa de engines: permite probar el rendimiento de los distintos forks de CUDAXceed (VoltaXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed) con el mismo checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Presupuesto de VRAM objetivo declarado: 64 GiB con KV cache en bf16 y contexto de 128k.
- Tamaño del repo: 50,5 GB (pesos cuantizados a 4,0 bpw).
- GPUs recomendadas: NVIDIA A100 80GB, H100/H200, RTX 6000 Ada, L40S, así como Blackwell (B200, B300, RTX PRO 6000, RTX 50).
- GPUs de generación anterior compatibles vía los forks del ecosistema: V100/Titan V (VoltaXceed), RTX 30 y A100/CMP 170HX (AmpereXceed), RTX 40 (AdaXceed), T4/2080 Ti/Quadro RTX (TuringXceed), H100/H200/GH200 (HopperXceed).
- ¿Cabe en una GPU de consumo?: con 64 GiB de requisito y 50,5 GB de pesos, no cabe en GPUs de consumo de 24 GB (RTX 4090) ni de 48 GB. Requiere al menos una GPU profesional de 64 GB o superior, o reparto en varias GPU.
- Opciones de despliegue: ecosistema CUDAXceed (hub principal y forks por arquitectura) y la librería `fitq`. No se mencionan vLLM, llama.cpp, Ollama ni TGI como compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-4.0bpw | 95B total / 7B activos (MoE) | 128k (objetivo) | FITQ 1.0, 4.0 bpw | mistral-5-ecosystem-open-weight-license | HF, 517 descargas |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B total / 7B activos (MoE) | no disponible | No cuantizado (pesos originales) | mistral-5-ecosystem-open-weight-license | HF |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de rendimiento para comparar con alternativas de la misma categoría.

## Limitaciones y advertencias

- No hay información sobre sesgos del modelo base ni evaluación de seguridad.
- Riesgo de alucinación: desconocido, sin benchmarks ni informes disponibles.
- La cuantización a 4,0 bpw con trellis implica una pérdida de precisión frente al modelo base en bf16; no se cuantifica dicha pérdida en la información disponible.
- El campo de idiomas no está cumplimentado, por lo que no se garantiza el soporte multilingüe.
- La licencia mistral-5-ecosystem-open-weight-license no es una licencia open source estándar; es necesario revisar `LICENSE.md` antes de cualquier uso comercial.
- El modelo depende de la librería `fitq` y del ecosistema CUDAXceed; no se declara compatibilidad con runtimes estándar como vLLM, llama.cpp u Ollama.
- El requisito de 64 GiB de VRAM limita su despliegue a GPUs profesionales o configuraciones multi-GPU.
- No se ha publicado información sobre evaluación de calidad, latencia ni throughput.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-4.0bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Toolchain fitq-Volta: https://github.com/wjsghk7664/fitq-Volta
- Plantilla cloud: https://github.com/wjsghk7664/cudaxceed-cloud
- Vast.ai (1-click): https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FNemoChonk-Nano-95B-A7B-Preview-FITQ-4.0bpw
- RunPod: https://runpod.io?ref=f5b5tjov
- X (Twitter): https://x.com/CudaXceed
- Sponsors: https://github.com/sponsors/wjsghk7664
