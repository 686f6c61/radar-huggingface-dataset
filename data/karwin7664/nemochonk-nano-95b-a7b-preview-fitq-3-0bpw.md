# karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-3.0bpw

## Resumen

NemoChonk-Nano-95B-A7B-Preview-FITQ-3.0bpw es una version cuantizada del checkpoint base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario karwin7664. Se trata de un modelo de generacion de texto de arquitectura MoE (el sufijo A7B indica aproximadamente 7.000 millones de parametros activos sobre un total de 95.000 millones) que ha sido convertido al formato propietario FITQ 1.0 (Fewest-Instruction Trellis Quantization) con una tasa efectiva de 3,00 bits por peso, reduciendo el repositorio a 38,68 GB.

La relevancia de esta ficha radica en que el modelo esta disenado para ejecutarse en un presupuesto de 48 GiB de VRAM con KV cache en bf16 y una ventana de contexto objetivo de 128.000 tokens, lo que permite desplegar un modelo MoE de gran escala en GPU de gama profesional o consumer high-end. El formato FITQ 1.0 es portatil entre arquitecturas CUDA (sm_70 en adelante, sm_80+, Metal) mediante los motores CUDAXceed y sus forks por arquitectura, siempre que se utilice la toolchain fitq.

Al tratarse de una cuantizacion derivada, no incorpora datos de idiomas, benchmarks ni detalles de entrenamiento propios, que dependen del modelo original de Mistral AI y no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos); detalles internos no disponibles |
| Parametros totales | 95B (segun nomenclatura del modelo base) |
| Parametros activos | A7B (~7B, segun nomenclatura del modelo base) |
| Longitud de contexto | 128k (objetivo de la conversion) |
| Tipos de cuantizacion | FITQ 1.0 trellis, 3,00 bpw efectivos |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (heredada del modelo base) |
| Formato de pesos | FITQ 1.0 (`.fitq`), portatil en CUDA sm_70+/sm_80+ y Metal |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts de Mistral AI con 95.000 millones de parametros totales y aproximadamente 7.000 millones activos por token, disenado para ofrecer capacidad de modelo grande con coste de inferencia de modelo mediano. El checkpoint publica no es un entrenamiento nuevo, sino una cuantizacion post-entrenamiento realizada en EPYC2 FITQ Model Factory mediante FITQ 1.0 (Fewest-Instruction Trellis Quantization), una tecnica de cuantizacion en trellis que comprime los pesos a 3,00 bits por peso manteniendo, segun el autor, un objetivo de calidad fast y soporte de 128k tokens de contexto.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo original, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La integridad del archivo cuantizado esta verificada mediante SHA-256 (`7e0db43eb1545febbc11db1e...`) y el comando `fitq verify` reporta PASS.

## Capacidades

- Generacion de texto autoregresiva, pipeline text-generation.
- Razonamiento y capacidades propias del modelo base; no detalladas en la informacion disponible.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking o etiquetas think: no disponible.
- Vision, audio u otras modalidades: no disponible (el pipeline declarado es solo text-generation).

## Casos de uso

- Despliegue de un MoE de 95B en un unico nodo con 48 GiB de VRAM: el checkpoint 3,00 bpw permite cargar pesos y KV cache en bf16 en GPUs de 48 GB, algo inviable con los pesos en precision nativa.
- Inferencia en servidores con GPU H100, A100 80GB o RTX 6000 Ada: los motores CUDAXceed y sus forks por arquitectura (HopperXceed, AmpereXceed, AdaXceed) ofrecen compilacion nativa para ejecutar el formato `.fitq` sin reconversion.
- Evaluacion comparativa de calidad de cuantizacion a 3,00 bpw: util para investigadores que miden la degradacion del modelo frente al checkpoint original de Mistral AI en tareas de generacion.
- Procesamiento de documentos largos: la ventana objetivo de 128k tokens permite analisis de contratos, informes tecnicos o bases de codigo en una sola pasada.
- Prototipado de asistentes conversacionales con presupuesto de hardware restringido: el modelo cabe en GPUs de 48 GB, reduciendo el coste frente a alternativas densas de mayor huella de memoria.
- Despliegue mediante contenedores cloud: el autor incluye plantillas de despliegue en Vast.ai y RunPod con un gate de hardware de 5 segundos para verificar compatibilidad antes de arrancar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 48 GiB con KV cache en bf16, segun el presupuesto declarado por el autor; el repositorio ocupa 38,68 GB en disco.
- GPU recomendadas: H100 SXM5, H100 PCIe, H100 NVL, H200 y GH200 (HopperXceed, tier Primary); A100 80GB (AmpereXceed, tier Primary); V100 y Titan V (VoltaXceed, tier Primary); RTX 40, L40S y RTX 6000 Ada (AdaXceed, tier Compatible); B200, B300 Ultra, RTX PRO 6000 y RTX 50 (BlackwellXceed, tier Compatible, con sm_120a/121a nativo y sm_100a/103a portable).
- GPU consumer: el modelo no cabe en GPUs consumer de 24 GB; solo es viable en configuraciones multi-GPU o en modelos de 48 GB como RTX 6000 Ada o RTX PRO 6000.
- Opciones de despliegue: motores del ecosistema CUDAXceed (unified hub y forks por arquitectura) con la toolchain fitq-Volta. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (Mistral AI) | 95B totales / ~7B activos | no disponible | pesos nativos | mistral-5-ecosystem-open-weight-license | Hugging Face |
| karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-3.0bpw | 95B totales / ~7B activos | 128k objetivo | FITQ 1.0, 3,00 bpw | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Otros modelos MoE de ~100B con ~7B activos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Al ser una cuantizacion a 3,00 bpw, es previsible una degradacion de calidad frente al checkpoint original, aunque no se han publicado evaluaciones que cuantifiquen esa perdida.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; conviene verificar el comportamiento en castellano antes de produccion.
- Restricciones de licencia: la licencia `mistral-5-ecosystem-open-weight-license` heredada puede condicionar el uso comercial, la redistribucion y los requisitos de atribucion; es necesario revisar el archivo LICENSE.md antes de desplegar.
- Dependencia de toolchain propietaria: el formato `.fitq` no es compatible con ecosistemas estandar como llama.cpp, vLLM u Ollama, lo que limita la portabilidad real a los motores CUDAXceed.
- El repositorio pertenece a un usuario individual y no a una organizacion oficial de Mistral AI; conviene verificar integridad y procedencia antes de uso en entornos criticos.
- El uso de un presupuesto de 48 GiB de VRAM deja poco margen para batching en configuraciones de una sola GPU.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-3.0bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- Simulador y guia de configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Perfil en X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Plantillas cloud: https://github.com/wjsghk7664/cudaxceed-cloud
- Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FNemoChonk-Nano-95B-A7B-Preview-FITQ-3.0bpw
- RunPod: https://runpod.io?ref=f5b5tjov
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- fitq-Volta (cuantizador y verificador FITQ 1.0): https://github.com/wjsghk7664/fitq-Volta
