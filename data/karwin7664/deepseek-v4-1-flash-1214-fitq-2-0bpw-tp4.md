# karwin7664/DeepSeek-V4.1-Flash-1214-FITQ-2.0bpw-tp4

## Resumen

DeepSeek-V4.1-Flash-1214-FITQ-2.0bpw-tp4 es una cuantizacion checkpoint del modelo DeepSeek-V4.1-Flash-1214 (publicado por deepseek-ai) realizada por el usuario karwin7664 mediante el formato FITQ 1.0 (Fewest-Instruction Trellis Quantization). La cuantizacion reduce el modelo a 2.00 bits por peso efectivos (198,66 GB en disco) con una ventana de contexto objetivo de 128k, pensada para inference en configuraciones multi-GPU de 4 x 64 GiB (256 GiB totales) con KV cache en bf16.

Se trata de un checkpoint multimodal (pipeline image-text-to-text) orientado a conversacion, que hereda la licencia MIT del modelo base. La relevancia de esta publicacion radica en que permite ejecutar un modelo de la familia DeepSeek V4.1 en hardware consumer/prosumer de gama alta (cuatro GPUs de memoria) mediante un formato portable entre distintos niveles de arquitectura CUDA (sm_70+, sm_80+, Metal) con runtime propio (CUDAXceed y forks de arquitectura).

Los datos tecnicos disponibles son escasos: la model card del autor no detalla parametros del modelo base, idiomas soportados, composicion del entrenamiento ni resultados de benchmarks. Toda especificacion no publicada se marca explicitamente como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: DeepSeek-V4.1-Flash-1214; fitq, deepseek_v41) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 128k (objetivo declarado en la conversion) |
| Tipos de cuantizacion | FITQ 1.0 trellis quantization, 2.00 bpw efectivos; pack Engram opcional a 4.0 bpw; KV cache en bf16 |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | FITQ 1.0 (`.fitq`); tags adicionales: fp8 |

## Arquitectura y entrenamiento

El modelo es una derivacion cuantizada del checkpoint upstream deepseek-ai/DeepSeek-V4.1-Flash-1214. La cuantizacion se realizo con FITQ 1.0 (Fewest-Instruction Trellis Quantization) mediante la "EPYC2 FITQ Model Factory", con verificacion de integridad (`fitq verify PASS`, SHA-256 en `SHA256SUMS.txt`). El checkpoint cuantizado ocupa 198,66 GB a 2,00 bpw efectivos, con un presupuesto de VRAM objetivo de 4 x 64 GiB (256 GiB totales) y KV cache en bf16.

No se publica en la informacion disponible ningun detalle sobre la arquitectura interna del modelo base (transformer, MoE, SSM o hibrido), el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo tecnicas de RLHF, DPO o innovaciones como decodificacion especulativa. El tag `image-text-to-text` y la referencia a tablas Engram (el pack opcional a 4,0 bpw) sugieren componentes multimodales y de memoria estructural, pero sus parametros concretos no estan documentados en la ficha.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `image-text-to-text`, tag `conversational`).
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text).
- Inferencia portable entre arquitecturas NVIDIA CUDA `sm_70` (Volta), `sm_80/86` (Ampere), `sm_89` (Ada Lovelace), `sm_90a` (Hopper), `sm_100a/103a/120a/121a` (Blackwell) y Metal.
- Ejecucion en configuraciones tensor-parallel `tp4` (cuatro GPUs), segun el sufijo del nombre.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Thinking mode, vision detallada, audio: no disponible.

## Casos de uso

- Servicio de conversacion multimodal en infraestructura local: desplegar el checkpoint en cuatro GPUs de 64 GiB para atender peticiones de imagen y texto manteniendo contexto de 128k, adecuado cuando se opera en entornos con datos sensibles y sin salida a nube.
- VQA y descripcion de imagenes a escala: el pipeline image-text-to-text permite analizar lotes de documentos escaneados o capturas y generar descripciones o resumenes descartando la dependencia de APIs externas.
- Prototipado de asistentes sobre documentos largos: la ventana de 128k permite ingerir informes extensos o transcripciones completas en una sola peticion sin recuperacion previa.
- Investigacion sobre cuantizacion trellis: el checkpoint sirve para evaluar la perdida de calidad de FITQ a 2,00 bpw frente al modelo base FP8 (la model card reporta cos=0,99752 para el pack Engram de 4,0 bpw, no para el de 2,0 bpw), comparando tareas de generacion y multimodalidad.
- Servidores de inferencia en parques de GPU Ampere/Hopper/Blackwell: el soporte multi-arquitectura de CUDAXceed permite reutilizar el mismo checkpoint en nodos heterogeneos (A100, H100, B200, RTX 4090) sin reconvertir pesos.
- Despliegue en workstations de 4 x 64 GiB (p. ej. configuraciones con GPUs prosumer o de centro de datos): el presupuesto de 256 GiB con KV bf16 hace viable la inferencia local de un modelo que en FP8 requeriria aproximadamente el doble de memoria (~400 GB segun el ahorro del 50,8% declarado para el pack Engram).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 4 x 64 GiB (256 GiB totales) con KV cache en bf16, segun el presupuesto declarado en la model card; el peso en disco es de 198,66 GB.
- El pack Engram completo (model.fitq autoensamblado) ocupa aproximadamente 298,5 GB en disco.
- GPU recomendadas: H100/H200/GH200 (fork HopperXceed, nativo), B200/B300/RTX PRO 6000/RTX 50/DGX Spark (fork BlackwellXceed), RTX 40/L40S/RTX 6000 Ada (fork AdaXceed, nativo), A100/CMP 170HX/RTX 30 (fork AmpereXceed, nativo), V100/Titan V (fork VoltaXceed, nativo). Tambien Turing (T4, 2080 Ti) en modo portable.
- Cabe en consumer GPU: no en una unica GPU; si en configuraciones de cuatro GPUs de 64 GiB (por ejemplo, RTX PRO 6000 de 96 GB o GPUs de centro de datos con 64 GB). En una RTX 4090 (24 GB) o similar no cabe sin repartir el modelo entre varias unidades y asumir las limitaciones de memoria de dichas tarjetas.
- Opciones de despliegue: runtime propietario CUDAXceed (hub unificado) y forks de arquitectura: AmpereXceed, VoltaXceed, HopperXceed, AdaXceed, BlackwellXceed, TuringXceed. Herramientas asociadas: fitq-Volta (cuantizador/verificador) y fitq-engram-assembler (ensamblador del pack Engram, sin GPU ni PyTorch). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-FITQ-2.0bpw-tp4 | no disponible | 128k | FITQ 1.0, 2,00 bpw | MIT | Hugging Face (karwin7664) |
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | FP8 (tag del derivado) | MIT | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-1214-Engram-FITQ-4.0bpw | no disponible | no disponible | FITQ 1.0, 4,00 bpw | MIT | Hugging Face (karwin7664) |

El checkpoint de 2,00 bpw reduce el peso a 198,66 GB frente a los ~405 GB que supondria el pack Engram de 4,00 bpw (99,84 GB + base), a cambio de una calidad presumiblemente inferior (cos=0,99752 documentado solo para el pack de 4,0 bpw). No se dispone de alternativas cuantizadas comparables de terceros ni de cifras de rendimiento del modelo base en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al heredar el modelo base de deepseek-ai sin documentacion de dataset ni mitigaciones, deben asumirse los sesgos habituales de los modelos fundacionales.
- Riesgo de alucinacion: no cuantificado; la cuantizacion trellis a 2,00 bpw puede degradar la fidelidad en tareas de razonamiento y generacion factual respecto a FP8.
- Limitaciones de contexto e idioma: la ventana de 128k es un objetivo declarado de la conversion, no una garantia verificada; los idiomas soportados no estan documentados.
- Restricciones de licencia: MIT heredada del upstream; permite uso comercial con atribucion, pero conviene revisar el LICENSE completo del repositorio.
- Caveats de produccion: el modelo requiere el runtime CUDAXceed y no es directamente compatible con vLLM, llama.cpp u Ollama; el nombre `tp4` implica configuracion tensor-parallel de cuatro GPUs, por lo que un despliegue con menos unidades no es directo. La verificacion de integridad SHA-256 debe comprobarse tras la descarga (198,7 GB) antes de servir el modelo.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/karwin7664/DeepSeek-V4.1-Flash-1214-FITQ-2.0bpw-tp4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Pack Engram recomendado: https://huggingface.co/karwin7664/DeepSeek-V4.1-Flash-1214-Engram-FITQ-4.0bpw
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- fitq-Volta (cuantizador): https://github.com/wjsghk7664/fitq-Volta
- fitq-engram-assembler: https://github.com/wjsghk7664/fitq-engram-assembler
- X del proyecto: https://x.com/CudaXceed
- Sponsorship: https://github.com/sponsors/wjsghk7664
