# karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-2.25bpw

## Resumen

NemoChonk-Nano-95B-A7B-Preview-FITQ-2.25bpw es un checkpoint cuantizado del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario karwin7664 el 18 de diciembre de 2026. Se trata de una conversión automática al formato FITQ 1.0 (Fewest-Instruction Trellis Quantization) realizada en la supuesta infraestructura "EPYC2 FITQ Model Factory", con un presupuesto objetivo de 32 GiB de VRAM y un tamaño efectivo de 29,93 GB.

El modelo base es un Mixture-of-Experts (MoE) de 95B parámetros totales y 7B activos, según se desprende del sufijo A7B del identificador. La cuantización a 2,25 bits por peso permite teóricamente ejecutar un modelo de este tamaño en una GPU de 32 GB, lo que situaría el modelo en el rango de consumo de una RTX 5090 o similar, algo relevante para despliegues locales de modelos MoE de gran escala.

El repositorio tiene 413 descargas y 0 likes en el momento de la consulta. La licencia heredada del modelo base es la mistral-5-ecosystem-open-weight-license, con términos completos en el archivo LICENSE.md del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture-of-Experts) transformer, segun el sufijo A7B del identificador del modelo base; detalles concretos no disponibles |
| Parametros totales | 95B (segun identificador) |
| Parametros activos | 7B (segun identificador) |
| Longitud de contexto | 128k (contexto objetivo de la conversion FITQ) |
| Tipos de cuantizacion | FITQ 1.0 trellis quantization a 2,25 bpw; KV cache en q8 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" heredada del modelo base) |
| Formato de pesos | FITQ 1.0 (`.fitq`), portable entre CUDA sm_70+/sm_80+ y Apple Metal |

## Arquitectura y entrenamiento

El modelo base NemoChonk-Nano-95B-A7B-Preview es un Mixture-of-Experts de 95B parámetros totales con 7B activos por token. La model card no proporciona detalles sobre el número de expertos, el número de capas, los datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La conversión a FITQ 1.0 utiliza una cuantización trellis a 2,25 bits por peso, con un presupuesto de memoria de 32 GiB de VRAM y KV cache cuantizada a q8. Según la model card, el formato `.fitq` es determinista y hardware-neutral: el mismo archivo funciona en runtimes CUDA sm_80, sm_86, sm_89, sm_90, sm_100 y sm_120, y en Apple Metal, sin reconversión por arquitectura. La verificación de integridad (`fitq verify PASS`) está documentada con un hash SHA-256 parcial en el archivo SHA256SUMS.txt del repositorio.

## Capacidades

- Generacion de texto (pipeline text-generation declarado).
- Razonamiento y codigo: capacidades esperadas por ser un modelo Mistral de la familia NemoChonk, aunque no se documentan explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (idiomas no declarados en el repositorio).
- Capacidades especiales: no disponibles. La model card utiliza etiquetas think en su formato de chat, lo que sugiere un modo de razonamiento extendido, aunque no se detalla.

## Casos de uso

- Despliegue local de un MoE de 95B en una GPU de 32 GB: la cuantizacion a 2,25 bpw reduce el peso del modelo a 29,93 GB, lo que permite cargarlo en una unica GPU consumer de 32 GB (RTX 5090) o en un nodo de 32 GB VRAM, algo inviable con el checkpoint original en fp16.
- Investigacion sobre cuantizacion extrema: el modelo sirve como caso de estudio para medir la degradacion de calidad de un MoE de 95B a 2,25 bpw frente a cuantizaciones menos agresivas (4-8 bits).
- Inferencia en entornos con restricciones de memoria: el KV cache en q8 y el contexto objetivo de 128k permiten atender conversaciones largas dentro del presupuesto de 32 GiB VRAM.
- Evaluacion de portabilidad hardware-neutral: el formato FITQ 1.0 permite mover el mismo archivo entre A100, H100, RTX 40 y RTX 50 sin reconvertir, util en pipelines con hardware heterogeneo.
- Prototipado de aplicaciones con tool calling: si el modelo base lo soporta (no confirmado), el checkpoint cuantizado sirve para probar agentes locales antes de escalar a infraestructura mayor.
- Generacion de codigo en local: un modelo de 7B activos con 95B totales ofrece un buen equilibrio calidad/latencia en estaciones de trabajo con una sola GPU de 32 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni otros.

## Requisitos de hardware

- VRAM estimada para inferencia: 32 GiB (presupuesto objetivo de la conversion), con KV cache en q8 y contexto de hasta 128k.
- GPU recomendadas: RTX 5090 (32 GB) como opcion consumer de 32 GB; A100 40 GB, L40S 48 GB, H100 80 GB para mayor margen; RTX PRO 6000 Blackwell para workstation.
- Cabe en consumer GPU: si, en GPUs de 32 GB (RTX 5090) segun la especificacion del repositorio. No cabe en GPUs de 16 GB o 24 GB sin desbordar a RAM.
- Opciones de despliegue: motores Xceed del ecosistema CUDAXceed (CUDAXceed, AmpereXceed, VoltaXceed, TuringXceed, HopperXceed, AdaXceed, BlackwellXceed), con soporte para CUDA sm_70 a sm_121a y Apple Metal. No se documenta compatibilidad con llama.cpp, vLLM, Ollama ni TGI, ya que el formato `.fitq` requiere los motores propios.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Formato | Licencia |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-FITQ-2.25bpw (este) | 95B | 7B | 128k | FITQ 1.0 (2,25 bpw) | mistral-5-ecosystem-open-weight-license |
| NemoChonk-Nano-95B-A7B-Preview | 95B | 7B | no disponible | safetensors (fp16/bf16, presumible) | mistral-5-ecosystem-open-weight-license |
| Mistral MoE oficiales de ~90-100B (p. ej. Mixtral 8x7B, 47B totales) | 47B | 13B | 32k | safetensors / GGUF | Apache 2.0 (segun version) |
| DeepSeek-V2-Lite (16B MoE) | 16B | 2,4B | 32k-128k | safetensors / GGUF | Apache 2.0 |

Nota: la comparativa con modelos de la misma categoria cuantizados a 2 bpw no esta disponible en la informacion proporcionada. Los datos del checkpoint original NemoChonk no estan documentados en el repositorio.

## Limitaciones y advertencias

- Cuantizacion extrema (2,25 bpw): es previsible una degradacion notable de calidad frente al modelo base, aunque la model card no reporta mediciones de degradacion. No se realizaron benchmarks de calidad en la publicacion.
- Licencia restringida: hereda la mistral-5-ecosystem-open-weight-license, cuyos terminos no se detallan en el repositorio (referenciados en LICENSE.md). Es imprescindible revisar esa licencia antes de uso comercial.
- Dependencia de motores propios: el formato `.fitq` solo es consumible por el ecosistema CUDAXceed y sus forks, lo que limita la integracion con herramientas estandar (vLLM, llama.cpp, Ollama, TGI).
- Soporte de idiomas no documentado: no se declaran idiomas soportados, por lo que el comportamiento en castellano no esta verificado.
- Trazabilidad limitada: el autor karwin7664 no tiene likes ni historial visible de validacion comunitaria, y la verificacion de integridad solo se referencia por un hash parcial.
- Riesgo de alucinacion y sesgos: inherente al modelo base; no se documentan mitigaciones.
- Contexto de 128k: es el objetivo de la conversion, pero no se ha verificado empiricamente en este checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-2.25bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador de configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (@CudaXceed): https://x.com/CudaXceed
- Sponsors: https://github.com/sponsors/wjsghk7664
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Herramienta de cuantizacion fitq-Volta: https://github.com/wjsghk7664/fitq-Volta
- Especificacion del formato FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
