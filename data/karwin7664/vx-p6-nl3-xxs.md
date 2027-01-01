# karwin7664/VX-P6-NL3-XXS

## Resumen

VX-P6-NL3-XXS es una cuantización personalizada de tipo "non-linear 3-bit" (NL3_32) del modelo Qwen3.8-Flash-Next, publicada por el usuario karwin7664 y orientada a su motor de inferencia VoltaXceed. El modelo original es un transformer MoE de 48 capas y 512 expertos con top-k=10 (etiquetado como "qwen4exp") con 176.943.899.520 parámetros en total. La versión cuantizada reduce el tamaño a un shard de 46,52 GB en GPU (2,96 bpw sin la tabla PLE) más un segundo shard de 28,80 GB ("PLE") que reside en RAM y se mapea desde la caché de páginas del sistema.

El objetivo de esta ficha es ofrecer una alternativa ejecutable en configuraciones de 48 GB de VRAM (por ejemplo, 3×16 GB, 2×24 GB o 1×48 GB), incluyendo GPUs Volta (V100). Incorpora un borrador de decodificación especulativa de 1 capa (`mtp.vxd`, 1,89 GB) que el motor VoltaXceed detecta automáticamente y que, según la model card, proporciona una aceleración de decodificación de ~2,5× sin pérdida.

Su relevancia radica en que las cuantizaciones estándar GGUF no soportan los tipos `NL3_*` personalizados, por lo que este modelo requiere motores compatibles de la familia Xceed (VoltaXceed, CUDAXceed y sus forks por arquitectura). Es, por tanto, un modelo orientado a desarrolladores que quieran desplegar un MoE grande en hardware de gama alta pero con presupuesto de VRAM contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (48 capas, 512 expertos, top-k=10; etiqueta "qwen4exp") |
| Parametros totales | 176.943.899.520 (metadatos Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NL3_32 (tipo personalizado 51, empaquetado L4, 3-bit no lineal); imatrix incluida |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-1.0 (otra, ver license_link) |
| Formato de pesos | GGUF (shards: 00001-of-00002, 00002-of-00002) + `mtp.vxd` |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-Flash-Next, un transformer MoE con 48 capas y 512 expertos, con top-k=10 activos por token. La versión publicada por karwin7664 aplica una cuantización no lineal de 3 bits (NL3_32) sobre los pesos enrutados del MoE (19 capas en NL3_32 según la model card) y mantiene los pesos densos y de atención en la primera capa, todo empaquetado en un shard de 46,52 GB. Un segundo shard (28,80 GB) contiene la tabla PLE, que VoltaXceed mapea en memoria RAM desde la caché de páginas.

La decodificación especulativa se provideda mediante un `mtp.vxd` de 1 capa (Multi-Token Prediction, 1,89 GB, huella `5a393b88a1ee86be`) que el motor detecta automáticamente y usa como drafter. Según la model card, esto produce una aceleración de ~2,5× en decodificación sin pérdida (0 mismatches). No hay información detallada sobre el número de tokens de entrenamiento, composición del dataset, ni si se aplicó RLHF/DPO en esta ficha; esos detalles corresponden al modelo base Qwen3.8-Flash-Next.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, tag `conversational`).
- Razonamiento y soporte de MoE con 512 expertos y top-k=10 (etiqueta `qwen4exp`).
- Multilingüe limitado a inglés, coreano y chino (en, ko, zh).
- Decodificación especulativa mediante MTP (`mtp.vxd`) para acelerar la generación con 0 mismatches.
- Compatible con endpoints de la familia Xceed (`endpoints_compatible`).
- Cuantización imatrix optimizada para tamaños reducidos.
- No se documentan tool calling, agentes, visión, audio ni modo "thinking" en la información disponible.

## Casos de uso

- Despliegue en estaciones de trabajo con 48 GB de VRAM: el modelo encaja en configuraciones 3×16 GB (V100), 2×24 GB o 1×48 GB, lo que permite ejecutar un MoE grande sin depender de GPUs H100.
- Servicio conversacional multiusuario: con `vx serve --host 0.0.0.0 --port 8080` el modelo expone un endpoint HTTP compatible con la familia Xceed, adecuado para backends de chat en inglés, coreano y chino.
- Aceleración en inferencia de producción: la decodificación especulativa MTP integrada reduce la latencia de decodificación ~2,5× sin GPUs adicionales, útil para aplicaciones de generación larga.
- Evaluación y benchmarking de cuantizaciones no lineales: la versión NL3_32 permite comparar precisión frente a `VX-P6-NL3-CNY256` (55,5 GB) y frente a cuantizaciones GGUF estándar, útil para investigación en compresión de modelos.
- Investigación en GPUs Volta: VoltaXceed soporta V100 y Titan V en `sm_70`, por lo que este modelo permite prototipar sobre hardware legacy sin perder compatibilidad con MoE.
- Sistemas que requieren inglés/coreano/chino: útil para asistentes o traducciones en esos tres idiomas en entornos con presupuesto de VRAM controlado.
- Integración en pipelines con MTP: al detectarse automáticamente el `mtp.vxd`, se puede desplegar en entornos con despliegue por etapas (`--stages auto`) sin cambios en el código cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta la aceleración de decodificación de ~2,5× con 0 mismatches al usar `mtp.vxd`; no hay cifras de MMLU, HumanEval, GSM8K ni comparativas numéricas.

## Requisitos de hardware

- VRAM estimada: shard GPU de 46,52 GB (NL3_32, 2,96 bpw sin PLE) más headroom para KV cache y `mtp.vxd` (1,89 GB). El shard PLE (28,80 GB) se mapea desde RAM.
- Configuraciones objetivo: 3×16 GB (V100), 2×24 GB o 1×48 GB según la model card.
- GPUs recomendadas: V100/Titan V (sm_70), Quadro RTX 6000/8000, 2080 Ti, T4 (sm_75), A100/RTX 30 (sm_80/86), RTX 40/L40S (sm_89), H100/H200 (sm_90a), B200/B300/RTX 50 (sm_100a/103a/120a/121a).
- Consumer GPU: no cabe en una única GPU consumer moderna con menos de 48 GB; requiere multi-GPU o GPUs profesionales.
- Despliegue: VoltaXceed (`vx chat`, `vx serve --stages auto`) o CUDAXceed y sus forks por arquitectura (TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed). `llama.cpp` estándar NO soporta los tipos `NL3_*`.
- Latencia y throughput: no disponibles más allá de la aceleración ~2,5× con MTP.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-P6-NL3-XXS (esta ficha) | 176,9 B totales (MoE) | no disponible | ~2,5× decodificación con MTP | qwen-community-1.0 | GGUF NL3_32, requiere motor Xceed |
| VX-P6-NL3-CNY256 (misma serie) | 176,9 B totales (MoE) | no disponible | Mayor precisión y compatibilidad DFlash2 (según model card) | qwen-community-1.0 | GGUF NL3, 55,5 GB, requiere 64 GB+ VRAM |
| Qwen3.8-Flash-Next (base) | 176,9 B totales (MoE) | no disponible | Base sin cuantizar | qwen-community-1.0 | Pesos originales |
| Qwen3.8-Flash-Next-GSQ-RCO-GGUF (ISTA-DASLab) | 176,9 B totales (MoE) | no disponible | Cuantización GSQ-RCO estándar | qwen-community-1.0 | GGUF estándar |

## Limitaciones y advertencias

- La cuantización NL3_32 es de 3 bits no lineal y solo se decodifica de forma nativa en VoltaXceed; `llama.cpp` estándar no soporta los tipos `NL3_*`. Otros motores pueden no cargar los pesos.
- Los pesos PLE (28,80 GB) se mapean desde RAM; el rendimiento depende de la memoria del sistema y de la caché de páginas.
- Idiomas soportados limitados a en, ko, zh; no hay soporte declarado para castellano.
- Licencia `qwen-community-1.0` ("other"); es necesario revisar el enlace `LICENSE` antes de uso comercial.
- Riesgo de alucinación y sesgos: no hay información publicada en la model card; se recomienda evaluar con datos propios antes de producción.
- Dependencia directa del ecosistema Xceed (VoltaXceed ≥ v0.1.1); versiones anteriores del motor no cargarán el formato.
- No se publican benchmarks de calidad; la selección respecto a `VX-P6-NL3-CNY256` (mayor precisión) debe basarse en pruebas propias.
- Requiere verificar `SHA256SUMS.txt` antes de cargar los shards GGUF; no se documenta integridad más allá de esos checksums.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-P6-NL3-XXS
- Modelo base upstream: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Base cuantizada GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Motor principal CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork VoltaXceed (V100/Titan V): https://github.com/wjsghk7664/VoltaXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Simulador y setup de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Plantilla cloud y hardware gate: https://github.com/wjsghk7664/cudaxceed-cloud
- Vast.ai (despliegue 1-click): https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FVX-P6-NL3-XXS
- RunPod: https://runpod.io?ref=f5b5tjov
- X / Twitter: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
