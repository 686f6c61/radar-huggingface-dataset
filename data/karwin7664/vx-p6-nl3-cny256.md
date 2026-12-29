# karwin7664/VX-P6-NL3-CNY256

## Resumen

VX-P6-NL3-CNY256 es una cuantización personalizada de 3 bits no lineal (tipos `NL3_32` / `NL3_8`, basada en column-Nyström de rango 256 y block-LDLQ) del modelo Qwen3.8-Flash-Next, publicada por el usuario karwin7664. El modelo original es un transformer MoE de 48 capas con arquitectura `qwen4exp` y 176.943.899.520 parámetros totales (metadatos del Hub), del que esta variante conserva los pesos densos y los 24.576 expertos enrutados en formato GGUF adaptado a kernels propios.

La relevancia de esta ficha radica en el enfoque de ingeniería: no es una cuantización estándar de llama.cpp, sino un formato propietario orientado a GPUs Volta (V100 / Titan V) mediante el runtime VoltaXceed. El repo incluye un borrador especulativo MTP (`mtp.vxd`, 1,89 GB) que permite decodificación especulativa sin GPUs adicionales y promete un 2,58× de aceleración en decodificación (de 114,5 a 295,5 tok/s) con 0 discrepancias.

El modelo está etiquetado para generación de texto y conversación en inglés, coreano y chino, con licencia `qwen-community-1.0` (categoría "other" en el Hub). Su punto fuerte es la densidad: los shards 1-3 ocupan 55,5 GB y caben íntegros en 64 GB de VRAM (por ejemplo, 4× V100-SXM2 de 16 GB o una GPU de 80 GB), con una tabla PLE de 28,8 GB residente en RAM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4exp`), 48 capas, configuración `512E-K10` |
| Parámetros totales | 176.943.899.520 (~177 B) |
| Parámetros activos | no disponible (MoE con 512 expertos, top-10 según `512E-K10`) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NL3_32 y NL3_8 (3 bits no lineal empaquetado en L4), más tabla PLE; tipos de tensor 51 y 53 |
| Idiomas soportados | inglés (en), coreano (ko), chino (zh) |
| Licencia | qwen-community-1.0 (categoría "other" en el Hub) |
| Formato de pesos | GGUF modificado con tipos NL3 propietarios; incluye `mtp.vxd` (1,89 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer de mezcla de expertos de 48 capas con 512 expertos y selección top-10 (`512E-K10`), identificado internamente con la arquitectura `qwen4exp`. Los detalles de entrenamiento del modelo base (número de tokens, composición del corpus, uso de RLHF o DPO) no están disponibles en la información proporcionada.

La innovación de esta variante está en la cuantización: 27 capas MoE enrutadas (`gate_up_proj`) se recuantizan mediante sketching de Hessiano con Nyström por columnas de rango 256, calibrado con 300.000 tokens multilingües y de código, combinado con diagonal exacta y block-LDLQ sobre codebooks escalares no lineales de 8 niveles. Este esquema, según el autor, preserva más precisión que una RTN uniforme de 3 bits y permite residir completamente en 64 GB de VRAM. Incluye además un borrador MTP (Multi-Token Prediction) de una capa, `mtp.vxd`, convertido de `Qwen3.8-Flash-Next-MTP-de4b8e4d` con cabeza `Q4_K`, que se detecta automáticamente en VoltaXceed para habilitar decodificación especulativa.

## Capacidades

- Generación de texto y conversación multi-turno en inglés, coreano y chino.
- Razonamiento y generación de código (el autor menciona 300K tokens de calibración multilingüe/código, pero no se detallan benchmarks).
- Decodificación especulativa mediante MTP integrada (`mtp.vxd`), activada automáticamente por el motor.
- Ejecución en GPUs Volta (V100 / Titan V) con kernels CUDA específicos para las arquitecturas sm_61 a sm_121a mediante el ecosistema CUDAXceed.
- Soporte MoE y Dense en los distintos forks del runtime (VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed).
- Etiquetado como `conversational`, `endpoints_compatible` y `text-generation`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso

- Inferencia de modelos MoE grandes en GPUs Volta heredadas: el formato NL3 y los kernels de VoltaXceed permiten ejecutar un modelo de ~177 B parámetros en 4× V100-SXM2 de 16 GB (64 GB totales) sin misses de expertos, un escenario inviable con cuantizaciones GGUF estándar en esas GPUs.
- Aceleración de decodificación con especulación integrada: el borrador `mtp.vxd` reduce el cuello de botella de ancho de banda de memoria en modelos MoE densos, alcanzando según el autor 295,5 tok/s frente a 114,5 tok/s en autoregresivo, sin necesidad de GPUs adicionales ni modelo draft separado.
- Despliegue con PLE en RAM: la tabla PLE de 28,8 GB se mapea en page-cache sin ocupar VRAM, lo que permite combinaciones heterogéneas de GPUs (16+16+32 GB) y maximiza el espacio de KV cache en inferencia de contexto largo.
- Evaluación comparativa de cuantizaciones experimentales: investigadores que estudien Nyström sketching o block-LDLQ pueden reproducir y comparar la calidad de NL3 frente a cuantizaciones estándar (Q4_K_M, etc.) en la misma familia de modelos.
- Investigación en decodificación especulativa MTP: el archivo `mtp.vxd` (fingerprint 5a393b88a1ee86be) permite estudiar el impacto de borradores de una capa en throughput y tasa de aceptación en modelos MoE.
- Aplicaciones conversacionales multilingües EN/KO/ZH en entornos con hardware Volta, siempre que se disponga de las GPUs y del runtime compatible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento aportado por el autor es el throughput de decodificación en 4× V100-SXM2 con NVLink:

| Medida | Valor | Configuración |
|---|---|---|
| Decodificación autoregresiva | ~114,5 tok/s | 4× V100-SXM2, sin MTP |
| Decodificación con `mtp.vxd` | ~295,5 tok/s (2,58×) | 4× V100-SXM2, con MTP, 0 mismatches |

No hay tablas de MMLU, HumanEval, GSM8K ni comparativas cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: los shards 1-3 (55,5 GB) contienen todos los pesos densos y los 24.576 expertos; caben en 64 GB totales con 0 misses de expertos. La tabla PLE (28,8 GB, shard 4) reside en RAM y se mapea por page-cache.
- GPU recomendadas: 4× V100-SXM2 de 16 GB con NVLink (64 GB), configuraciones 16+16+32 GB, o una única GPU de 80 GB. El runtime VoltaXceed apunta a sm_70 (V100 / Titan V); los forks CUDAXceed cubren sm_61 a sm_121a (Turing, Ampere, Ada, Hopper y Blackwell).
- GPU de consumo: no cabe en GPUs consumer de 24 GB (RTX 4090) al requerir ~55,5 GB de VRAM para los pesos en NL3; sería necesaria una configuración multi-GPU de gama alta o una GPU de 80 GB.
- Opciones de despliegue: VoltaXceed (>= v0.1.1) para V100/Titan V y forks CUDAXceed para otras arquitecturas. llama.cpp estándar NO decodifica los tipos NL3_32/NL3_8.
- Latencia y throughput: ~114,5 tok/s en autoregresivo y ~295,5 tok/s con MTP en 4× V100-SXM2; el borrador `mtp.vxd` (1,89 GB) se distribuye con tensor-parallel 4 (~0,48 GB por GPU).

## Comparativa con modelos similares

| Modelo | Parám. | Contexto | Cuantización | Licencia | Hardware objetivo | Rendimiento (decod.) | Disponibilidad |
|---|---|---|---|---|---|---|---|
| VX-P6-NL3-CNY256 | ~177 B (MoE) | no disponible | NL3_32/NL3_8 (3 bits no lineal) | qwen-community-1.0 | V100, 64 GB VRAM | ~295,5 tok/s (4× V100, con MTP) | HF, runtime propietario VoltaXceed |
| Qwen3.8-Flash-Next (base) | ~177 B (MoE) | no disponible | FP/BF16 | qwen-community-1.0 | GPU de 80 GB+ o multi-GPU | no disponible | HF |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF | mismo base | no disponible | GSQ-RCO GGUF | qwen-community-1.0 (heredada) | GPU con llama.cpp | no disponible | HF |

La comparativa con cuantizaciones GGUF estándar como GSQ-RCO resulta difícil: esta variante requiere un motor de inferencia específico y sus ventajas de velocidad y tamaño están documentadas solo por el autor.

## Limitaciones y advertencias

- Incompatibilidad con llama.cpp: los tipos de tensor NL3_32/NL3_8 (IDs 51 y 53) no se decodifican en herramientas GGUF estándar; el modelo depende del runtime VoltaXceed o de sus forks CUDAXceed.
- Taquigrafía de calidad: los datos de rendimiento y fidelidad de la cuantización (0 mismatches en MTP, 2,58× de aceleración) provienen exclusivamente del autor; no hay evaluaciones independientes ni benchmarks públicos.
- Licencia: `qwen-community-1.0` (categoría "other") impone condiciones que deben revisarse antes de uso comercial; no es una licencia permisiva estándar.
- Idiomas: soporte limitado a inglés, coreano y chino; no hay información sobre español u otros idiomas.
- Contexto: la longitud de contexto no está especificada; el tamaño de la tabla PLE en RAM consume recursos del host que pueden afectar a configuraciones de memoria reducida.
- Sesgos y alucinaciones: no hay documentación sobre sesgos del modelo base ni sobre el impacto de la cuantización NL3 en la tasa de alucinación.
- Hardware restringido: el formato está optimizado para arquitectura Volta (sm_70); en otras generaciones el rendimiento relativo puede variar y los kernels de dequantización no tienen validación pública fuera de los forks del autor.
- Reputación del publicador: el repositorio no tiene likes y el autor es un usuario individual, no una organización de referencia; conviene tratar la model card como documentación autoinformada.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-P6-NL3-CNY256
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuración de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Sponsor: https://github.com/sponsors/wjsghk7664
- VoltaXceed (fork para Volta): https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Cuantización GGUF de referencia: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
