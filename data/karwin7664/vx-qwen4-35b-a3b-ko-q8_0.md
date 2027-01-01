# karwin7664/VX-Qwen4-35B-A3B-KO-Q8_0

## Resumen

VX-Qwen4-35B-A3B-KO-Q8_0 es una cuantización GGUF de 8 bits (Q8_0) del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el usuario karwin7664 dentro de su ecosistema de inferencia CUDAXceed. El modelo base es un transformer de mezcla de expertos (MoE) de aproximadamente 56.400 millones de parámetros totales, con unos 35.000 millones activos y un tamaño de shard de referencia de 49,7 GB en disco. Sobre el modelo base se ha fusionado un LoRA en coreano (magnitud 0,15) en las proyecciones densas y se ha incrustado el borrador MTP oficial del 7 de diciembre de 2026 en la capa `blk.40`, así como un vocabulario coreano de 64K (`qwen4_ko_vocab64k_ids.txt`).

La peculiaridad técnica del artefacto es que combina un núcleo de pesos en Q8_0 (38,13 GB, shard `00001-of-00002`) con un shard PLE en `IQ4_NL` (11,52 GB, shard `00002-of-00002`) pensado para residir en RAM del host, lo que permite repartir la carga entre VRAM y memoria del sistema. El modelo está optimizado para GPUs Volta (`sm_70`, como la V100) mediante el motor VoltaXceed, y mantiene compatibilidad nativa con `llama.cpp` estándar porque solo emplea tipos de tensor GGUF convencionales (Q8_0, BF16, F32, IQ4_NL).

Su relevancia radica en servir como referencia "teacher forcing" de calidad Q8_0 para la escalera de cuantizaciones `VX-Qwen4-35B-A3B-KO-FITQ-*` publicada por el mismo autor, además de ofrecer una ruta de despliegue en hardware Volta de gama alta, habitualmente descartado por falta de soporte de kernels MoE optimizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4, identificada como `qwen4exp`) con capa MTP embebida (`blk.40`) |
| Parametros totales | 56.376.690.560 (~56,4 B), segun metadatos del Hub |
| Parametros activos | ~35 B (denominacion A3B del modelo base; el desglose exacto de expertos no se detalla) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (nucleo), IQ4_NL (shard PLE), BF16 y F32 auxiliares |
| Idiomas soportados | ko, en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (2 shards: `00001-of-00002` y `00002-of-00002`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos con decodificacion especulativa integrada mediante una capa MTP (Multi-Token Prediction) en `blk.40`, actualizada al checkpoint oficial `Qwen/Qwen4-35B-A3B@e45bb95` del 7 de diciembre de 2026. Encima se ha fusionado un LoRA orientado al coreano con magnitud `m=0.15` en las proyecciones densas, y se ha incorporado un vocabulario coreano de 64.000 entradas (`qwen4_ko_vocab64k_ids.txt`) compatible con el proyecto hermano `Qwen4-35B-A3B-KO-DMTP-v3`.

No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similares. El autor describe la cuantizacion como "calibration-free" en el contexto de la escalera FITQ, y el artefacto principal usa exclusivamente tipos de tensor GGUF estandar (Q8_0, BF16, F32, IQ4_NL), lo que garantiza portabilidad entre el motor VoltaXceed y `llama.cpp`.

## Capacidades

- Generacion de texto conversacional en coreano, ingles y chino.
- Razonamiento multi-turno con instrucciones de sistema y seguimiento de contexto conversacional.
- Decodificacion especulativa mediante capa MTP embebida, con compatibilidad declarada con `Qwen4-35B-A3B-KO-DMTP-v3`.
- Ejecucion nativa en GPUs Volta (`sm_70`) mediante kernels coalesced Q8_0/BF16 y prefill `T64` del motor VoltaXceed.
- Compatibilidad con `llama.cpp` estandar al limitarse a tipos de tensor GGUF convencionales.
- Inferencia hibrida VRAM/RAM: el shard PLE de 11,52 GB puede residir en memoria del host.
- Endpoints compatibles (`endpoints_compatible` en los tags del repo).
- No se documenta soporte explicito de tool calling, function calling, vision ni audio en la informacion disponible.

## Casos de uso

- Atencion al cliente en coreano: el modelo esta afinado con LoRA en coreano y soporta conversaciones multi-turno con contexto conversational, adecuado para asistentes de soporte en mercados de habla coreana.
- Generacion de contenido editorial multilingue: con salida en ko, en y zh, resulta apropiado para localizacion de documentacion tecnica y contenidos de producto en esos tres idiomas.
- Despliegue en parques de GPUs Volta existentes: el soporte nativo de VoltaXceed permite reutilizar V100 de 16 GB o 32 GB que otros motores MoE modernos descartan, reduciendo coste de infraestructura.
- Servicio de referencia para evaluacion de cuantizaciones: al ser la referencia Q8_0 de la escalera FITQ, puede emplearse como linea base de calidad (`KL_mean`, `KL_med`, coincidencia de `argmax`) en pipelines internos de validacion de cuantizaciones alternativas.
- Inferencia con offload de PLE a RAM: en entornos donde la VRAM es limitada (1-2 V100 de 16 GB), el shard PLE de 11,52 GB en memoria del host permite servir el modelo con un host de al menos 16 GB de RAM adicional.
- Aceleracion mediante decodificacion especulativa: la capa MTP embebida en `blk.40` puede activarse para reducir la latencia por token en tareas de generacion larga, especialmente en bucle conversacional.
- Prototipado en `llama.cpp`: gracias a sus tipos de tensor estandar, cualquier desarrollador puede validar el modelo en local antes de migrar a VoltaXceed.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo proporciona metricas comparativas dentro de su propia escalera FITQ (`KL_mean`, `KL_med` y coincidencia de `argmax` frente a esta referencia `KO-Q8_0`), sin cifras absolutas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada: configuracion recomendada por el autor de `4× V100-16GB` (64 GB de VRAM, 0 misses), o `2× V100-32GB`.
- Configuraciones reducidas: `1×` o `2× V100-16GB` con offload en tres niveles de VoltaXceed y al menos 16 GB de RAM del host para el shard PLE de 11,52 GB.
- Núcleo de pesos en VRAM: 38,13 GB (shard `00001-of-00002`).
- GPU recomendadas: V100 (16 GB o 32 GB) es el objetivo principal; el ecosistema CUDAXceed declara forks para Turing, Ampere, Ada Lovelace, Hopper y Blackwell, pero no se detallan cifras de rendimiento para esas plataformas con este artefacto concreto.
- Cabe en GPU consumer: no se confirma en la informacion disponible; el tamaño del núcleo Q8_0 (38,13 GB) excede la VRAM de cualquier GPU consumer individual actual.
- Motores de despliegue soportados: VoltaXceed (`sm_70` nativo, kernels coalesced y prefill `T64`), `llama.cpp` estandar, y el hub unificado CUDAXceed y sus forks por arquitectura.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Autores declaran compatibilidad con plantillas de despliegue en Vast.ai y RunPod mediante el repositorio `cudaxceed-cloud`.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Cuantizacion | Licencia | Notas |
|---|---:|---:|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-Q8_0 | ~56,4 B | ~35 B | no disponible | Q8_0 + IQ4_NL (PLE) | apache-2.0 | Referencia Q8_0 con LoRA coreano y MTP embebido |
| Qwen/Qwen4-35B-A3B | no disponible | ~35 B | no disponible | BF16/F32 originales | no disponible | Modelo base oficial |
| VX-Qwen4-35B-A3B-KO-FITQ-* (escalera del mismo autor) | ~56,4 B | ~35 B | no disponible | FITQ calibrado (7 niveles) | apache-2.0 (presumible, no confirmado) | Cuantizaciones derivadas; el artefacto presente es su referencia de calidad |
| Qwen4-35B-A3B-KO-DMTP-v3 | no disponible | no disponible | no disponible | no disponible | no disponible | Modelo hermano compatible con el MTP embebido |

No se dispone en la informacion proporcionada de alternativas externas de terceros con las que comparar cifras absolutas de rendimiento.

## Limitaciones y advertencias

- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados que permitan estimar la tasa de alucinacion del modelo.
- Sesgos conocidos: no se documentan en la informacion disponible, pero el fine-tuning con LoRA en coreano puede introducir sesgos especificos de dominio.
- Cobertura de idiomas limitada a ko, en y zh: no se declara soporte de castellano u otros idiomas.
- Longitud de contexto no declarada en la tarjeta, por lo que el autor no garantiza ventanas largas.
- El shard PLE en `IQ4_NL` de 11,52 GB requiere al menos 16 GB de RAM del host adicional si no se aloja en VRAM, lo que eleva el requisito total de memoria.
- La cuantizacion Q8_0 no es sin perdida: aunque el autor la presenta como referencia, la fusion del LoRA y la cuantizacion pueden introducir desviaciones frente al modelo base original.
- La licencia apache-2.0 permite uso comercial, pero no se documenta la licencia del modelo base `Qwen/Qwen4-35B-A3B` en la informacion proporcionada, por lo que conviene verificarla antes de desplegar en produccion.
- El artefacto depende en gran medida del ecosistema CUDAXceed y sus forks por arquitectura para el rendimiento optimo; fuera de esos motores solo se garantiza `llama.cpp` estandar.
- La denominacion YAML del modelo base en la tarjeta (`base_model: Qwen/Qwen4-35B-A3B`) no incluye el commit `e45bb95` en el campo estructurado, aunque el texto si lo referencia, lo que puede dificultar la trazabilidad automatica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-Q8_0
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo hermano DMTP-v3: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v3
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Simulador GPU interactivo: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Plantilla cloud y hardware gate: https://github.com/wjsghk7664/cudaxceed-cloud
- Perfil del autor en X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
