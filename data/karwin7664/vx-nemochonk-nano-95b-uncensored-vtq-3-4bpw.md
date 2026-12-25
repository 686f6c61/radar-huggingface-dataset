# karwin7664/VX-NemoChonk-Nano-95B-Uncensored-VTQ-3.4bpw

## Resumen

VX-NemoChonk-Nano-95B-Uncensored-VTQ-3.4bpw es una cuantizacion GGUF v3 realizada con VTQ 1.0 (Volta Tensor-Core Lattice Quantization) a 3,4 bits por peso del modelo OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, derivado a su vez de mistralai/NemoChonk-Nano-95B-A7B-Preview. Lo publica el usuario karwin7664 y esta disenada especificamente para GPUs NVIDIA Volta (sm_70, Tesla V100 y Titan V) y Turing (sm_75), mediante el runtime VoltaXceed.

El modelo subyacente sigue la arquitectura Mistral 5 (mistral5), con 40 capas de tronco (28 MoE, 4 FFN densas y 8 solo mixer), 512 expertos enrutados con 10 activos, D_lat de 768, exp_ff de 4096 y una ventana de contexto de 1M de tokens. Incluye sidecars para decodificacion especulativa MTP de 3 tokens y vision Pixtral en BF16, por lo que cubre el pipeline image-text-to-text.

La relevancia de esta publicacion radica en que permite ejecutar un modelo MoE de gran tamano en hardware Volta, que carece de soporte nativo para FP4 o BF16 acelerado en Tensor Cores, mediante una cuantizacion mixta de 3,6592 bpw efectivos (43,541 GB en 3 shards) y una estrategia de proteccion de precisión para las proyecciones densas y parametros criticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral 5 (mistral5), transformer MoE hibrido con capas SSM y DSA; 40 capas de tronco (28 MoE, 4 FFN densas, 8 solo mixer), 512 expertos enrutados / 10 activos, D_lat = 768, exp_ff = 4096 |
| Parametros totales | 95B (según el nombre del modelo); 1.669.615.616 parametros de pesos completos reportados en metadatos del Hub |
| Parametros activos | 7B (A7B en el nombre del modelo base) |
| Longitud de contexto | 1M tokens (segun la model card del autor de la cuantizacion) |
| Tipos de cuantizacion | VTQ 1.0 (VTQ_T3 up / VTQ_T3P5 down) en bloques de 128 elementos; 3,6592 bpw efectivos; proyecciones densas en Q8_0 (323 tensores, avg SQNR 45,27 dB); ssm_alpha, ssm_beta e indexer DSA en BF16; RMS norms, routers, ssm_conv1d, ssm_a, ssm_dt.bias y wide_res_* en F32 |
| Idiomas soportados | en, ko, zh, ja |
| Licencia | mistral-5-ecosystem-open-weight-license (hereda del modelo base) |
| Formato de pesos | GGUF v3 (3 shards core + sidecar MTP + sidecar Vision en BF16) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Mistral 5 con 40 capas de tronco, de las cuales 28 son MoE, 4 son FFN densas y 8 son solo mixer. Cada capa MoE tiene 512 expertos enrutados con 10 activos, dimension latente D_lat de 768 y dimension de FFN de experto exp_ff de 4096. La arquitectura incorpora componentes SSM (ssm_alpha, ssm_beta, ssm_conv1d, ssm_a, ssm_dt.bias) y un indexer DSA, lo que indica un diseno hibrido entre atencion y mecanismos de estado. No hay informacion disponible en la model card sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La cuantizacion fue realizada por karwin7664 directamente desde el formato OCP MXFP4 del modelo upstream mediante conversion GPU directa a VTQ 1.0, en disposicion 3D uniforme (768, 4096, 512) / (4096, 768, 512) sin poda de expertos muertos ni metadatos ragged. Los 28 core MoE layers con 14.336 expertos enrutados y 1 capa MoE MTP con 512 expertos se convirtieron sin calibracion. El autor reporta SQNR medido de 16,17 dB hacia arriba y 18,93 dB hacia abajo frente a la fuente MXFP4. Se incluyen ademas un sidecar MTP de 3 tokens para decodificacion especulativa (27 tensores, 1,35 GiB) y un sidecar Pixtral Vision en BF16 (276 tensores, 3,11 GiB). La verificacion se realizo con `vx inspect` (layout check OK, binding de 1048 tensores, 0 desconocidos, 0 faltantes), comprobaciones independientes de cabecera GGUF v3 y ficheros SHA256SUMS.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla Mistral v15 Reasoning.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el sidecar Pixtral Vision.
- Razonamiento y modo thinking segun la plantilla de chat incluida.
- Capacidad MoE con 7B parametros activos por token, que reduce el coste de inferencia frente a un modelo denso de 95B.
- Decodificacion especulativa mediante el sidecar MTP de 3 tokens.
- Capacidades multilingues en ingles, coreano, chino y japones.
- Modelo afinado como uncensored/abliterated, lo que reduce el rechazo de peticiones.
- Compatible con el runtime VoltaXceed (`vx serve`, `vx inspect`) en GPUs Volta y Turing.

## Casos de uso

- Atencion al cliente automatizada en Volta: el modelo puede gestionar conversaciones multi-turno con una ventana de 1M tokens, lo que permite incluir historiales extensos y documentacion de producto sin truncado.
- Analisis de imagenes y documentos tecnicos: el sidecar Pixtral Vision en BF16 permite extraer informacion de capturas, diagramas y documentos escaneados junto con texto, usando un unico modelo.
- Despliegue economico en flota de Tesla V100: la cuantizacion VTQ 1.0 de 3,4 bpw esta disenada para sm_70, lo que permite reutilizar infraestructura Volta en produccion sin migrar a Ampere o Hopper.
- Generacion de codigo asistida: el modelo base Mistral 5 con 7B activos es adecuado para autocompletado y revisión de codigo, y su naturaleza uncensored reduce bloqueos en tareas tecnicas sensibles.
- Chat multilingue para mercados de Asia Oriental: al soportar coreano, chino y japones ademas de ingles, cubre casos de soporte y traduccion en esos idiomas.
- Razonamiento de cadena larga en investigacion: la ventana de 1M tokens permite procesar libros completos, repositorios o transcripciones extensas en un solo prompt, con el modo thinking activado.
- Prototipado de agentes multi-paso: la combinacion de MTP especulativo y MoE con 10 expertos activos reduce la latencia en bucles de agente, aunque no se menciona tool calling explicito en la informacion disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de calidad de cuantizacion:

| Metrica | Valor |
|---|---|
| SQNR up (MoE VTQ vs MXFP4) | 16,17 dB |
| SQNR down (MoE VTQ vs MXFP4) | 18,93 dB |
| SQNR medio proyecciones densas Q8_0 | 45,27 dB |
| SQNR minimo proyecciones densas Q8_0 | 41,07 dB |
| Bits por peso efectivos | 3,6592 bpw |
| Tamano core | 43,541 GB / 40,551 GiB en 3 shards |

## Requisitos de hardware

- VRAM estimada para inferencia: el core ocupa 43,541 GB (40,551 GiB); anadiendo el sidecar MTP (1,35 GiB) y el sidecar Vision (3,11 GiB) el total supera los 45 GiB, por lo que se necesita una GPU con al menos 48 GB de VRAM o configuracion multi-GPU.
- GPU recomendadas: Tesla V100 (16 GB no es suficiente; se necesita V100 con 32 GB en configuracion multi-GPU o Titan V combinadas), y en general Volta sm_70 y Turing sm_75 segun el diseno de VoltaXceed. Para Blackwell sm_120 el autor recomienda el modelo MXFP4 en CUDAXceed; para Ampere, Ada, Hopper, Blackwell y Metal recomienda los `.fitq` FITQ.
- Cabe en consumer GPU: no en una unica consumer GPU Convencional de 24 GB; seria necesario repartir los 3 shards entre varias GPUs o recurrir a versiones FITQ.
- Opciones de despliegue: `vx serve` y `vx inspect` de VoltaXceed son las herramientas nativas; no se indica soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| VX-NemoChonk-Nano-95B-Uncensored-VTQ-3.4bpw | 95B totales / 7B activos | 1M | mistral-5-ecosystem-open-weight-license | GGUF v3 VTQ; 0 descargas, 0 likes en el momento de la consulta |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B / 7B activos | no disponible | mistral-5-ecosystem-open-weight-license | Modelo base sin cuantizar |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B activos | no disponible | mistral-5-ecosystem-open-weight-license | Modelo upstream de Mistral |
| karwin7664/BX-NemoChonk-Nano-95B-Uncensored-MXFP4 | 95B / 7B activos | no disponible | mistral-5-ecosystem-open-weight-license | Variante MXFP4 para Blackwell sm_120 |
| karwin7664/NemoChonk-Nano-95B-A7B-Uncensored-FITQ-* | 95B / 7B activos | no disponible | mistral-5-ecosystem-open-weight-license | Variante FITQ portable (Ampere/Ada/Hopper/Blackwell/Metal) |

No hay datos de benchmarks que permitan comparar rendimiento numerico entre estas variantes.

## Limitaciones y advertencias

- El modelo es "uncensored"/"abliterated", lo que implica que las salvaguardas de contenido están reducidas o eliminadas; su uso en produccion orientada a usuarios finales requiere moderacion adicional.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados que midan fidelidad factica ni en el modelo base ni en la cuantizacion.
- La cuantizacion MoE a 3,4 bpw con SQNR de 16,17 dB hacia arriba puede degradar tareas que exigen alta precision numerica o de razonamiento; solo se mide la distancia respecto a MXFP4, no respecto al modelo original en BF16.
- Compatibilidad restringida a runtime VoltaXceed (sm_70 / sm_75); otros entornos deben usar las variantes MXFP4 o FITQ. No hay soporte documentado en llama.cpp, vLLM u Ollama.
- Idiomas soportados limitados a en, ko, zh y ja; no se menciona castellano ni otros idiomas europeos.
- Licencia heredada `mistral-5-ecosystem-open-weight-license` con restricciones que el usuario debe revisar en LICENSE.md; no se detallan clones exactos en la informacion disponible.
- Estado de verificacion: creado y actualizado el 2026-12-25, con 0 descargas y 0 likes; no hay evidencia comunitaria de funcionamiento en produccion.
- Ficheros divides: el checkout completo incluye los sidecars MTP y Vision, por lo que el repositorio ocupa 48,4 GB.
- Se recomienda verificar `SHA256SUMS.txt` tras la descarga antes de servir el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-NemoChonk-Nano-95B-Uncensored-VTQ-3.4bpw
- Modelo base OpenUncensored: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo upstream Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- VoltaXceed (runtime): https://github.com/wjsghk7664/VoltaXceed
- VTQ 1.0: https://github.com/wjsghk7664/VTQ
- Variante MXFP4: karwin7664/BX-NemoChonk-Nano-95B-Uncensored-MXFP4
- Variantes FITQ: karwin7664/NemoChonk-Nano-95B-A7B-Uncensored-FITQ-*
