# karwin7664/VX-P6-Uncensored-NL3-XXS

## Resumen
VX-P6-Uncensored-NL3-XXS es una cuantización GGUF de precisión mixta (denominada NL3_32, 2,96 bpw) del modelo Qwen3.8-Flash-Next en su variante sin censura (abliterated), publicada por el usuario karwin7664 (comunidad VoltaXceed). El modelo base es una arquitectura MoE de Qwen y este artefacto redistribuye los pesos en dos shards con un total de 176.943.899.520 parámetros según los metadatos del Hub, orientados a ejecutarse en GPUs Volta (V100) mediante el motor VoltaXceed y su ecosistema CUDAXceed.

El paquete está pensado para el tier de 48 GB de VRAM: el shard GPU ocupa 46,52 GB (2,96 bpw) y una parte de los pesos (PLE, en cuantización IQ4_NL) permanece residente en RAM con 28,80 GB. Es relevante porque demuestra que un MoE de gran tamaño puede servirse en 3× V100-16GB con NVLink usando decodificación especulativa (mtp.vxd) y cuantización no lineal de 3 bits propietaria. La model card reporta benchmarks de throughput e incluye soporte multilingüe limitado a inglés, coreano y chino, con licencia Qwen Community 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (base Qwen3.8-Flash-Next), con capa PLE y cabezal MTP para decodificación especulativa |
| Parametros totales | 176.943.899.520 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la tarjeta cita prefills verificados de 4K, 16K y 32K) |
| Tipos de cuantizacion | NL3_32 (2,96 bpw, tipo 51, 3 bits no lineal empaquetado en L4); pesos PLE en IQ4_NL |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-1.0 (etiquetada como "other") |
| Formato de pesos | GGUF (dos shards, repo de 77,2 GB) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura Mixture-of-Experts del Qwen3.8-Flash-Next base, al que se ha aplicado un proceso de abliteración (eliminación de rechazos) en la variante orcarouter/Qwen3.8-Flash-Next-Uncensored. Sobre esa base, el autor aplica una recuantización completa ("100% freshly quantized", `copied_from_base_models_bytes = 0`) a un formato propietario NL3_32 de 3 bits no lineales, con empaquetado L4, decodificado de forma nativa por el motor VoltaXceed (>= v0.1.1). Los pesos PLE quedan en IQ4_NL residentes en RAM.

La tarjeta menciona además soporte de decodificación especulativa mediante un fichero `mtp.vxd` (multi-token prediction) y la etiqueta "speculative-decoding". No se proporcionan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO, ya que este artefacto es únicamente una cuantización del modelo base. No se detalla la arquitectura interna del Qwen3.8-Flash-Next más allá de ser MoE.

## Capacidades
- Generación de texto conversacional en inglés, coreano y chino (pipeline text-generation, tag conversational).
- Razonamiento y generación de código inferidos de la familia Qwen (no detallados en la tarjeta).
- Soporte para decodificación especulativa con cabezal MTP (`mtp.vxd`).
- Compatible con endpoints y con el hub CUDAXceed y sus forks (VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed).
- Variante uncensored/abliterated que elimina mecanismos de rechazo del modelo base.
- Capacidad multilingüe limitada a en, ko, zh.

## Casos de uso
- Inferencia en GPU Volta/V100: el modelo está optimizado para servirse en 3× V100-16GB (48 GB) con VoltaXceed, permitiendo desplegar un MoE grande en hardware de segunda mano.
- Despliegue en clúster con NVLink: con 4× V100-16GB (TP-4+EP-4) la tarjeta reporta 272,70 tok/s de decodificación y prefill de hasta 5.863,5 tok/s en 16K, adecuado para batch de alto rendimiento.
- Servicio de chat multi-turno en inglés: contexto conversacional con prefills de 32K verificados, válido para asistentes con historial largo.
- Aplicaciones creativas o de investigación sin filtros editoriales: al ser una variante abliterated, encaja en proyectos que requieren menor moderación, siempre revisando riesgos de contenido sensible.
- Pipelines de generación en coreano y chino: cubre casos localizados en estos idiomas dentro del espacio de 3 lenguas soportadas.

## Benchmarks y rendimiento
La tarjeta reporta resultados de throughput medidos en V100-SXM2-16GB a 1.053 MHz, con 12 prompts de 512 tokens, KV en f16 y relax 0,30, sin mismatches:

| Hardware y modo | Decode (+ mtp.vxd) | Prefill S4 4K / 16K / 32K (tok/s) |
|---|---:|---:|
| 3× V100-16GB NVLink (48 GB, PP-3) | 187,24 tok/s | 1.421,7 / 2.965,2 / 3.528,2 |
| 4× V100-16GB NVLink (64 GB, TP-4+EP-4) | 272,70 tok/s | 4.511,9 / 5.863,5 / 5.841,5 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K y similares) en la información disponible.

## Requisitos de hardware
- VRAM estimada en inferencia: 46,52 GB para el shard GPU en el tier de 48 GB, más 28,80 GB de pesos PLE en RAM; la tarjeta indica un uso del 97,9 % de VRAM incluyendo MTP en 3× V100-16GB.
- GPUs objetivo: V100 SXM2-16GB (principal), Titan V; la familia CUDAXceed incluye forks para Turing, Ampere (A100), Ada (RTX 40/L40S), Hopper (H100/H200) y Blackwell (B200/RTX 50), por lo que es desplegable en esas arquitecturas mediante el fork correspondiente.
- GPU de consumo: no cabe en una GPU de consumo típica por requerir 48 GB mínimos de VRAM más 28,80 GB de RAM; solo sería viable con hardware de 48 GB+ como RTX PRO 6000 o configuraciones multi-GPU.
- Opciones de despliegue: VoltaXceed (nativo, >= v0.1.1) y CUDAXceed; llama.cpp estándar NO soporta los tipos NL3_*; la tarjeta ofrece plantillas de despliegue en Vast.ai y RunPod.
- Latencia y throughput: ver tabla de benchmarks (187,24 tok/s en 3× V100, 272,70 tok/s en 4× V100 con decodificación especulativa).

## Comparativa con modelos similares
No se proporcionan comparativas con otros modelos en la información disponible, más allá de la referencia interna a otra cuantización del mismo modelo: VX-P6-Uncensored-NL3-CNY256 (55,5 GB, mayor precisión, recomendado para 64 GB+ de VRAM, con compatibilidad completa con `vx-p6-ko-dflash2-gen3`).

## Limitaciones y advertencias
- Licencia qwen-community-1.0: conviene revisar el archivo LICENSE sobre restricciones de uso comercial y atribución.
- Al ser abliterated/uncensored, el modelo puede producir contenido sin las salvaguardas del base, con mayor riesgo de respuestas inapropiadas o sesgadas.
- Riesgo de alucinación propio de un modelo conversacional grande; no hay benchmarks de calidad que lo cuantifiquen.
- Soporte de idiomas limitado a inglés, coreano y chino; no hay indicación de destreza en español.
- Incompatibilidad con llama.cpp estándar: requiere VoltaXceed >= v0.1.1 o un fork CUDAXceed compatible, lo que restringe herramientas de despliegue estándar.
- Los pesos PLE permanecen en RAM (28,80 GB), por lo que el host debe disponer de memoria suficiente además de la VRAM.
- Los benchmarks reportados son de throughput en hardware específico (V100), no de calidad ni de latencia en general.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-NL3-XXS
- Cubo unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Simulador y setup GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Plantilla Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FVX-P6-Uncensored-NL3-XXS
- RunPod: https://runpod.io?ref=f5b5tjov
- Repo de plantilla cloud: https://github.com/wjsghk7664/cudaxceed-cloud
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante uncensored: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF intermedio: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
