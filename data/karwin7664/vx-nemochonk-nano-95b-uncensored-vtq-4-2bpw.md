# karwin7664/VX-NemoChonk-Nano-95B-Uncensored-VTQ-4.2bpw

## Resumen

VX-NemoChonk-Nano-95B-Uncensored-VTQ-4.2bpw es una cuantización GGUF v3 en formato VTQ 1.0 (lattice quantization) del modelo OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, que a su vez deriva de mistralai/NemoChonk-Nano-95B-A7B-Preview. Lo publica el usuario karwin7664 y está diseñado específicamente para ejecutarse en GPUs NVIDIA Volta (sm_70, como la Tesla V100 y la Titan V) y Turing (sm_75) mediante el motor VoltaXceed/CUDAXceed.

El modelo base emplea una arquitectura Mistral 5 con mezcla de expertos (MoE): 40 capas de tronco (28 MoE, 4 FFN densas y 8 solo de mezcla), 512 expertos enrutados con 10 activos, dimensión latente D_lat = 768, exp_ff = 4096 y una ventana de contexto de 1M de tokens. La cuantización reduce el peso a 4,2 bpw (4,37 bpw efectivos en el núcleo), con un tamaño de repositorio de 57,1 GB, lo que permite desplegar un modelo de escala 95B en hardware de gama alta con memoria limitada.

La relevancia de esta ficha radica en que es un ejemplo de cuantización especializada para arquitecturas antiguas (Volta), con soporte multimodal image-text-to-text, decodificación especulativa mediante MTP (multi-token prediction) y una variante "uncensored/abliterated" que elimina las restricciones de contenido del modelo original. La licencia es mistral-5-ecosystem-open-weight-license, que conviene revisar antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral 5 (transformer MoE): 40 capas de tronco (28 MoE, 4 FFN densas, 8 solo mezcla), 512 expertos enrutados, 10 activos, D_lat = 768, exp_ff = 4096, MTP para decodificación especulativa |
| Parametros totales | 95B (denominación del modelo base); metadatos del Hub: 1.669.615.616 parámetros de pesos completos (posiblemente solo una parte del modelo o un subconjunto) |
| Parametros activos | 7B (denominación A7B del modelo base) |
| Longitud de contexto | 1M tokens (según la model card) |
| Tipos de cuantizacion | VTQ 1.0 (VTQ_T4, 4,2 bpw MoE, 4,37 bpw efectivos), bloques de 128 elementos, layout uniforme 3D (768, 4096, 512) / (4096, 768, 512), sin metadatos ragged |
| Idiomas soportados | en, ko, zh, ja |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | GGUF v3 (VTQ 1.0) |
| Pipeline | image-text-to-text |
| Tamaño del repositorio | 57,1 GB |
| SQNR vs MXFP4 | up = 22,31 dB, down = 22,31 dB |

## Arquitectura y entrenamiento

El modelo base es una arquitectura Mistral 5 de tipo transformer con mezcla de expertos (MoE). El tronco tiene 40 capas: 28 son capas MoE con 512 expertos enrutados y 10 activos por token, 4 son capas FFN densas y 8 son capas solo de mezcla (mixer-only). La dimensión latente es D_lat = 768 y la dimensión de expansión de los expertos es exp_ff = 4096. Incluye un mecanismo MTP (multi-token prediction) que habilita decodificación especulativa, y soporte multimodal image-text-to-text (etiqueta pixtral en los tags).

La cuantización VTQ 1.0 se realiza directamente desde el formato MXFP4 del modelo upstream, sin calibración, decodificando los 28 expertos MoE del núcleo (14.336 expertos enrutados) y 1 capa MoE MTP (512 expertos enrutados) a bloques canónicos de 128 elementos en layout uniforme 3D, con poda de metadatos ragged desactivada (--no-ragged-dead-prune). El SQNR medido frente a la fuente MXFP4 es de 22,31 dB tanto en up como en down. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento en cuatro idiomas (inglés, coreano, chino y japonés).
- Capacidad multimodal image-text-to-text: procesa imágenes junto con texto (etiqueta pixtral).
- Decodificación especulativa mediante MTP (multi-token prediction), que acelera la generación.
- Modo "uncensored/abliterated": el modelo ha sido modificado para eliminar restricciones de contenido, lo que amplía el rango de respuestas pero introduce riesgos de seguridad.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: en, ko, zh, ja.
- Capacidades especiales: cuantización VTQ 1.0 optimizada para Tensor Cores de Volta (sm_70) y Turing (sm_75); ejecución mediante motores CUDAXceed/VoltaXceed/TuringXceed.

## Casos de uso

- Despliegue en GPUs Volta (Tesla V100, Titan V): el modelo está cuantizado específicamente para sm_70 y puede ejecutarse con VoltaXceed, aprovechando Tensor Cores nativos con 4,2 bpw y 57,1 GB de pesos, lo que permite servir un MoE de 95B en una V100 de 32 GB o 80 GB según el particionado.
- Atención al cliente multimodal: el pipeline image-text-to-text permite gestionar conversaciones que incluyen capturas de pantalla o documentos escaneados, con contexto de hasta 1M tokens para mantener historiales largos.
- Generación de código y asistencia técnica en entornos sin restricciones: la variante uncensored permite respuestas sin filtros temáticos, útil en investigación de seguridad o generación de contenido técnico sensible.
- Investigación en cuantización: el modelo sirve como caso de estudio de VTQ 1.0 con SQNR medido de 22,31 dB frente a MXFP4, útil para evaluar la pérdida de calidad en MoE de gran escala.
- Procesamiento de documentos multilingües: con soporte para inglés, coreano, chino y japonés, puede emplearse en pipelines de extracción y resumen de información en esos idiomas.
- Decodificación especulativa en producción: el MTP integrado permite reducir la latencia en generación autoregresiva, adecuado para aplicaciones interactivas donde la velocidad de respuesta es crítica.
- Prototipado de agentes multimodales: aunque el soporte de tool calling no está confirmado, la combinación de visión, contexto largo y MoE eficiente lo hace candidato para experimentos de agentes que interpretan imágenes y texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 57,1 GB en GGUF VTQ 4,2 bpw; se requiere al menos 60-64 GB de VRAM para cargar los pesos completos, más overhead de contexto KV (que con 1M de tokens puede ser considerable).
- GPU recomendadas: Tesla V100 (sm_70, 16/32 GB) y Titan V (sm_70) como objetivo primario; GPUs Turing (sm_75: Quadro RTX 6000/8000, 2080 Ti, T4) como compatibles; también Ampere (A100), Ada (RTX 40, L40S), Hopper (H100/H200) y Blackwell mediante los forks correspondientes de CUDAXceed.
- ¿Cabe en consumer GPU? No en una sola GPU de consumo con 24 GB; requeriría múltiples GPUs o cuantizaciones más agresivas no disponibles en esta ficha.
- Opciones de despliegue: CUDAXceed (hub unificado), VoltaXceed (Volta nativo), TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed; el formato GGUF v3 es compatible con llama.cpp/Ollama en teoría, pero la cuantización VTQ 1.0 requiere los motores Xceed para decodificación nativa.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| VX-NemoChonk-Nano-95B-Uncensored-VTQ-4.2bpw | 95B totales / 7B activos (MoE) | 1M | mistral-5-ecosystem-open-weight-license | Hugging Face (karwin7664) |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B / 7B activos | 1M | no disponible | Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B activos | 1M | no disponible | Hugging Face |
| Modelos MoE comparables de 95B (p. ej. Mixtral 8x7B, 47B) | ~47B / 13B activos | 32K-128K | Apache 2.0 / otros | Hugging Face |

No se dispone de datos de rendimiento comparativo (benchmarks) en la información proporcionada. La comparativa se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- La variante "uncensored/abliterated" elimina las restricciones de contenido del modelo original, lo que puede producir respuestas inapropiadas, peligrosas o sesgadas; no es apta para aplicaciones de cara al público sin filtros adicionales.
- Riesgo de alucinación inherente a los modelos de lenguaje de gran escala; la cuantización a 4,2 bpw puede incrementar ligeramente la pérdida de fidelidad respecto al modelo en precisión completa (SQNR de 22,31 dB frente a MXFP4).
- La ventana de contexto de 1M tokens es nominal; el rendimiento real en contextos muy largos puede degradarse y el coste de memoria KV es elevado.
- Idiomas soportados limitados a en, ko, zh y ja; no hay soporte declarado para español, lo que puede afectar a la calidad en castellano.
- La licencia mistral-5-ecosystem-open-weight-license es de tipo "other" y debe revisarse en el archivo LICENSE.md antes de cualquier uso comercial; no se garantiza compatibilidad con usos comerciales sin consulta legal.
- El formato VTQ 1.0 requiere motores específicos (CUDAXceed/VoltaXceed) para ejecución nativa; el soporte en herramientas estándar como llama.cpp u Ollama no está confirmado.
- Los metadatos del Hub indican 1.669.615.616 parámetros de pesos completos, lo que no coincide con la denominación de 95B del modelo base; conviene verificar la integridad de los pesos antes de producción.
- No hay información sobre tool calling ni capacidades de agente, por lo que no se recomienda asumir su disponibilidad sin pruebas.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-NemoChonk-Nano-95B-Uncensored-VTQ-4.2bpw
- Modelo base (uncensored): https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo base (preview): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed (Volta nativo): https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- VTQ (herramienta de cuantización): https://github.com/wjsghk7664/VTQ
- Simulador GPU interactivo: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Plantilla cloud GPU (Vast.ai): https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FVX-NemoChonk-Nano-95B-Uncensored-VTQ-4.2bpw
- RunPod: https://runpod.io?ref=f5b5tjov
- Plantilla cloud y hardware gate: https://github.com/wjsghk7664/cudaxceed-cloud
