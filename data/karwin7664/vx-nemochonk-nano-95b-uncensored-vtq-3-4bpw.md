# karwin7664/VX-NemoChonk-Nano-95B-Uncensored-VTQ-3.4bpw

## Resumen

VX-NemoChonk-Nano-95B-Uncensored-VTQ-3.4bpw es una cuantización de tipo GGUF v3 realizada con VTQ 1.0 (Volta Tensor-Core Lattice Quantization) del modelo OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, que a su vez deriva del Mistral 5 / NemoChonk-Nano-95B-A7B-Preview de Mistral AI. El autor de la publicación es karwin7664 y el modelo está pensado de forma nativa para GPUs NVIDIA Volta (Tesla V100, Titan V, arquitectura sm_70) y Turing (sm_75), usando la familia de motores CUDAXceed/VoltaXceed y la herramienta de cuantización VTQ 1.0.

La arquitectura es un transformer híbrido de tipo MoE con 40 capas en el tronco principal (28 MoE, 4 FFN densas y 8 solo mixer), 512 expertos enrutados con 10 activos por token, dimensión latente D_lat = 768, FFN de experto de 4096 y una ventana de contexto de 1M tokens. Incluye además una capa MoE MTP para decodificación especulativa y capacidades multimodal image-text-to-text de tipo Pixtral.

La relevancia de esta publicación radica en que ofrece una versión abliterated/uncensored del modelo y, sobre todo, una cuantización de 3.6592 bpw efectivos que reduce el peso de núcleo a unos 43,54 GB (40,55 GiB) repartidos en 3 shards, permitiendo ejecutar un modelo de clase 95B MoE en GPUs con menos VRAM que su versión FP8/FP4 original. La licencia declarada es mistral-5-ecosystem-open-weight-license.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (Mistral 5 / mistral5): 40 capas troncales (28 MoE, 4 FFN densas, 8 solo mixer), 512 expertos enrutados con 10 activos, D_lat = 768, exp_ff = 4096, capa MTP MoE adicional para decodificación especulativa |
| Parametros totales | 95B en el modelo base declarado; metadatos de pesos completos del Hub: 1.669.615.616 |
| Parametros activos | A7B (7B activos por token, según el nombre del modelo base) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | VTQ 1.0 (Volta Tensor-Core Lattice Quantization), 3.4bpw nominal, 3.6592 bpw efectivo, bloques de 128 elementos, layout uniforme (768, 4096, 512) / (4096, 768, 512), VTQ_T3 up / VTQ_T3P5 down |
| Idiomas soportados | en, ko, zh, ja |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | GGUF v3 (3 shards, 43,541 GB / 40,551 GiB de núcleo) |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido de tipo Mixture of Experts de la serie Mistral 5. El tronco tiene 40 capas: 28 son MoE con 512 expertos enrutados y 10 activos por token, 4 son FFN densas y 8 son exclusivamente capas de mixer (atención). La dimensión latente es D_lat = 768 y la FFN de cada experto tiene salida 4096. Se añade una capa MoE MTP (multi-token prediction) con 512 expertos para decodificación especulativa. El pipeline declarado es image-text-to-text, compatible con componentes de tipo Pixtral para entrada de imágenes.

La cuantización la realiza VTQ 1.0, una herramienta de cuantización vectorial/lattice GGUF v3 sin calibración. Las 28 capas MoE del núcleo (14.336 expertos enrutados) y 1 capa MTP MoE (512 expertos) se convierten directamente desde el formato OCP MXFP4 de origen a bloques VTQ 1.0 de 128 elementos en layout uniforme (768, 4096, 512) / (4096, 768, 512), con `--no-ragged-dead-prune` y sin tensores de metadatos `ffn_exp_ff` irregulares. Se reporta una relación señal-ruido de cuantización (SQNR) medida de 16,17 dB para los tensores "up" y 18,93 dB para los "down" frente al MXFP4 de origen. No se dispone de información sobre datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) ni sobre el proceso de abliteration/uncensoring aplicado en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno en el pipeline image-text-to-text.
- Razonamiento multimodal: acepta entradas de imagen y texto (componente Pixtral del modelo base).
- Capacidad MoE con 512 expertos y 10 activos por token, orientada a eficiencia de inferencia.
- Capa MTP (multi-token prediction) que habilita decodificación especulativa.
- Multilingüe limitado a cuatro idiomas: inglés, coreano, chino simplificado y japonés.
- Modelo base "uncensored / abliterated": se ha eliminado o mitigado la capa de rechazo del modelo original.
- No se documenta soporte explícito de tool calling, function calling ni agentes en la información disponible.
- No se documenta modo de razonamiento extendido con etiquetas think ni capacidades de audio.

## Casos de uso

- Investigación en modelos sin censura (abliterated): evaluar el impacto de la eliminación de la capa de rechazo del modelo original sobre seguridad, tasas de falsos positivos y utilidad en dominios legítimos como análisis de contenido sensible o redacción creativa sin restricciones editoriales.
- Inferencia en GPUs Volta de segunda mano: el modelo está pensado para Tesla V100 y Titan V (sm_70), permitiendo ejecutar un MoE de clase 95B en entornos con GPUs de 16 o 32 GB mediante offloading y los motores VoltaXceed.
- Experimentación con decodificación especulativa: la capa MTP permite probar técnicas de speculative decoding sobre el propio modelo para reducir latencia por token.
- Aplicaciones de imagen y texto: el pipeline image-text-to-text (Pixtral) permite tareas de descripción de imágenes, extracción de información de capturas o documentos escaneados, con la salvedad de que el cuantizado a 3.4 bpw puede degradar la calidad multimodal.
- Evaluación comparativa de cuantizaciones: útil como referencia para comparar VTQ 1.0 frente a GGUF estándar (Q4, Q5) en cuanto a calidad y tamaño, dados los valores de SQNR reportados (16,17 dB up / 18,93 dB down).
- Investigación sobre arquitecturas MoE con contexto de 1M tokens: permite explorar recuperación de información a larga distancia sobre documentos extensos, aunque con la salvedad de la degradación de la cuantización.
- Despliegue en la nube: la model card ofrece plantillas de despliegue en Vast.ai y RunPod, lo cual facilita la evaluación rápida en GPUs remotas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos cuantitativos son de fidelidad de la cuantización: SQNR up = 16,17 dB y down = 18,93 dB frente al modelo MXFP4 de origen.

## Requisitos de hardware

- VRAM estimada para inferencia: el núcleo de pesos ocupa 43,541 GB (40,551 GiB) en 3 shards; con caché KV y overhead, se recomienda un mínimo de 48 GB de VRAM para inferencia sin offloading. Con offloading parcial es viable en configuraciones de 32 GB o incluso 24 GB a costa de latencia.
- GPUs recomendadas: Tesla V100 / Titan V (sm_70, soporte primario con VoltaXceed), Turing (Quadro RTX 6000/8000, 2080 Ti, T4; sm_75), Ampere (A100, RTX 30; sm_80/86), Ada (RTX 40, L40S; sm_89), Hopper (H100, H200; sm_90a) y Blackwell (B200, RTX 50; sm_100a/120a), todas mediante los forks correspondientes de CUDAXceed.
- Cabe en GPU consumer: no en RTX 4090/PRO 24 GB sin offloading; sí con offloading parcial (memoria de sistema). El formato está optimizado para GPUs de centro de datos Volta/Turing de 32 GB y superiores.
- Opciones de despliegue: motores CUDAXceed y forks (VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-NemoChonk-Nano-95B-Uncensored-VTQ-3.4bpw | 95B totales / 7B activos | 1M | GGUF v3, VTQ 1.0 3.4 bpw (3,6592 bpw efectivo), 43,54 GB | mistral-5-ecosystem-open-weight-license | Hugging Face, motores CUDAXceed |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B totales / 7B activos | 1M | MXFP4 (formato de origen, sin cuantizar a VTQ) | no disponible en la información | Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | 1M | Precisión original Mistral | Mistral (licencia de ecosistema, no detallada) | Hugging Face |

## Limitaciones y advertencias

- Modelo "uncensored" y "abliterated": la eliminación de la capa de rechazo puede producir contenido dañino, ofensivo o legalmente problemático; no apto para servicios expuestos al usuario final sin filtros adicionales.
- Alucinación: al ser una cuantización agresiva de 3.4 bpw sobre un modelo de 95B, la precisión puede degradarse respecto al original; los SQNR bajos (16,17 dB en tensores up) sugieren perdida notable de fidelidad numérica.
- Contexto de 1M tokens: la ventana nominal es enorme, pero la calidad de atención a larga distancia a 3.4 bpw no está verificada y podría degradarse.
- Idiomas: solo inglés, coreano, chino y japonés; no se declara soporte de español. El uso en castellano puede producir errores gramaticales o de vocabulario.
- Licencia: "mistral-5-ecosystem-open-weight-license" con campo "license: other"; debe revisarse el archivo LICENSE.md antes de cualquier uso comercial, ya que las condiciones no están detalladas en la información disponible.
- Requiere motores propios: la ejecución depende de CUDAXceed y sus forks; no se garantiza compatibilidad con el stack estándar (vLLM, llama.cpp, Ollama, TGI).
- El tamaño del repositorio es de 48,4 GB, lo que exige almacenamiento suficiente y ancho de banda para descargarlo.
- La capa de decodificación especulativa MTP no se ha evaluado en términos de throughput medido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-NemoChonk-Nano-95B-Uncensored-VTQ-3.4bpw
- Modelo base (uncensored): https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo base (preview Mistral): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Repositorio VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Repositorio TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Repositorio AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Repositorio AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Repositorio HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Repositorio BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Herramienta de cuantizacion VTQ: https://github.com/wjsghk7664/VTQ
- Simulador / setup interactivo de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Plantilla de despliegue en la nube: https://github.com/wjsghk7664/cudaxceed-cloud
- Perfil en X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
