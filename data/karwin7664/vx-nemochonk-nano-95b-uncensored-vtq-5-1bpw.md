# karwin7664/VX-NemoChonk-Nano-95B-Uncensored-VTQ-5.1bpw

## Resumen

VX-NemoChonk-Nano-95B-Uncensored-VTQ-5.1bpw es una cuantización en GGUF v3 del modelo OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, derivado a su vez de mistralai/NemoChonk-Nano-95B-A7B-Preview. Lo publica el usuario karwin7664 en Hugging Face y utiliza el método VTQ 1.0 (Volta Tensor-Core Lattice Quantization), una cuantización vectorial orientada a Tensor Cores de arquitectura Volta. El paquete pesa 68,8 GB en el repositorio y se distribuye en cuatro shards con 63,271 GB (58,926 GiB) de pesos del núcleo a 5,3173 bits por peso efectivos.

El modelo subyacente emplea la arquitectura mistral5, con 40 capas de tronco (28 MoE, 4 FFN densas y 8 solo mezcladores), 512 expertos enrutados por capa con 10 activos y 1 millón de tokens de contexto. La variante es de tipo imagen-texto-a-texto (pipeline image-text-to-text), está abliterada y sin censura, y soporta inglés, coreano, chino y japonés. Su relevancia radica en que permite ejecutar un modelo MoE de gran tamaño en GPU Volta (Tesla V100, Titan V) y Turing mediante kernels CUDA específicos del ecosistema CUDAXceed, algo no habitual en cuantizaciones GGUF genéricas dirigidas a sm_80 o superiores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mistral5 (MoE): 40 capas de tronco (28 MoE, 4 FFN densas, 8 solo mezcladores); D_lat 768, exp_ff 4096 |
| Parametros totales | 95B segun el identificador del modelo (dato no verificado en la model card) |
| Parametros activos | 7B segun el identificador del modelo (dato no verificado en la model card) |
| Longitud de contexto | 1M tokens (segun la model card) |
| Tipos de cuantizacion | VTQ 1.0 (VTQ_T5 up / VTQ_T5 down), bloques canonicos de 128 elementos, 5,1 bpw (5,3173 bpw efectivos) |
| Idiomas soportados | Ingles (en), coreano (ko), chino (zh), japones (ja) |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia `other`, con LICENSE.md en el repositorio) |
| Formato de pesos | GGUF v3, cuatro shards, 68,8 GB de repositorio |

## Arquitectura y entrenamiento

El núcleo es un transformer con mezcla de expertos de la arquitectura mistral5. El tronco tiene 40 capas: 28 con capas MoE, 4 con FFN densas y 8 con solo mezcladores. Las capas MoE usan 512 expertos enrutados con 10 activos por token, dimensión latente D_lat = 768 y expansión exp_ff = 4096. Además de las 28 capas MoE principales (14.336 expertos enrutados), existe una capa MoE MTP adicional con 512 expertos, lo que habilita decodificación especulativa (speculative decoding) mediante predicción multi-token. El modelo es multimodal, con soporte de texto e imagen (image-text-to-text).

La cuantización VTQ 1.0 se aplica sin calibración (calibration-free) sobre los pesos en OCP MXFP4 del modelo base. Todas las capas MoE, incluida la MTP, se convierten a bloques canónicos VTQ de 128 elementos en una disposición uniforme en tres dimensiones (768, 4096, 512) y (4096, 768, 512), sin metadatos irregulares de ffn_exp_ff (---no-ragged-dead-prune). El autor reporta una SQNR medida de 28,36 dB tanto en las proyecciones up como en down respecto al MXFP4 de origen. La model card no ofrece datos sobre tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO en el modelo base. La variante Uncensored deriva de una abliteración realizada por OpenUncensored sobre NemoChonk-Nano-95B-A7B-Preview.

## Capacidades

- Generación de texto conversacional en inglés, coreano, chino y japonés.
- Procesamiento de entradas multimodales de imagen y texto (pipeline image-text-to-text).
- Razonamiento multi-turno aprovechando una ventana de contexto de hasta 1M tokens.
- Decodificación especulativa mediante la capa MoE MTP integrada (tag speculative-decoding).
- Ejecución optimizada para Tensor Cores de Volta (sm_70) y Turing (sm_75), además de soporte en arquitecturas posteriores a través de los forks de CUDAXceed.
- Modelo abliterado y sin censura: el refinamiento de seguridad del modelo original ha sido eliminado deliberadamente.
- No se documenta en la model card soporte de tool calling, function calling ni agentes.

## Casos de uso

- Investigación en seguridad y alineamiento: el modelo permite estudiar el comportamiento de un MoE de gran tamaño tras eliminar el refinamiento de rechazo, en entornos controlados y con registro de salidas.
- Atención al cliente y conversaciones largas: la ventana de 1M tokens permite mantener historiales extensos y documentos de referencia en inglés, coreano, chino o japonés dentro de una única conversación.
- Ejecución de modelos gran escala en hardware heredado: con VTQ 1.0 y VoltaXceed, un centro con Tesla V100 o Titan V puede desplegar un MoE de 95B con 7B activos sin migrar a Ampere o superiores.
- Análisis de documentos largos: resumen y extracción de información sobre contratos, informes o corpus técnicos de hasta cientos de miles de tokens en los cuatro idiomas soportados.
- Prototipado multimodal: clasificación y descripción de imágenes junto con texto en pipelines de investigación, gracias a la entrada image-text-to-text.
- Evaluación de cuantización: comparar la calidad de VTQ 5,1 bpw frente a otras cuantizaciones del mismo modelo base (MXFP4, GGUF convencional) en tareas de generación libre y de razonamiento.
- Generación de conversaciones orientadas a contenido no restringido: redacción creativa o evaluación de modelos sin las capas de rechazo del modelo original, siempre sujeta a la licencia y a las obligaciones legales de uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta la fidelidad de la cuantización frente al MXFP4 de origen: SQNR de 28,36 dB en las proyecciones up y 28,36 dB en las proyecciones down.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial (el recuento de parámetros sin verificar del repositorio no permite inferir VRAM). Como referencia, los pesos del núcleo ocupan 63,271 GB (58,926 GiB) en cuatro shards; a ello se deben añadir la caché KV y las activaciones para el contexto de 1M tokens, lo que exige hardware de gama alta tipo servidor.
- GPU objetivo: Tesla V100 y Titan V (sm_70) en Volta; Quadro RTX 6000/8000, RTX 2080 Ti y T4 (sm_75) en Turing, mediante VoltaXceed o TuringXceed.
- Compatibilidad extendida: Ampere (A100, CMP 170HX, RTX 30), Ada Lovelace (RTX 40, L40S, RTX 6000 Ada), Hopper (H100, H200, GH200) y Blackwell (B200, B300, RTX PRO 6000, RTX 50) mediante los forks correspondientes de CUDAXceed.
- GPU de consumo: no cabe en una GPU de consumo única; requiere múltiples tarjetas o sistemas de servidor.
- Despliegue: los motores de CUDAXceed (VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed) y la herramienta de cuantización VTQ. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card ofrece plantillas de despliegue en la nube (Vast.ai y RunPod) y un simulador interactivo de configuración de GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-NemoChonk-Nano-95B-Uncensored-VTQ-5.1bpw | 95B totales / 7B activos (no verificado) | 1M | GGUF v3, VTQ 1.0 a 5,1 bpw | mistral-5-ecosystem-open-weight-license | Hugging Face, 4 shards, 68,8 GB |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B totales / 7B activos (no verificado) | 1M | Peso original del modelo base, formato no disponible | no disponible | Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos (no verificado) | 1M | Peso original, formato no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo es abliterado y "uncensored": no rechazará solicitudes que el modelo original filtraría, lo que incrementa el riesgo de generar contenido dañino, ilegal o sensible; su uso en producción exige moderación externa.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados que permitan estimar su fiabilidad en tareas de razonamiento o generación factual.
- La cuantización a 5,1 bpw introduce pérdida de calidad respecto al modelo base; la única métrica reportada es la SQNR de 28,36 dB, sin evaluación de tareas de extremo a extremo.
- Solo se declaran cuatro idiomas (inglés, coreano, chino y japonés); el comportamiento en castellano u otros idiomas no está garantizado.
- La licencia mistral-5-ecosystem-open-weight-license es una licencia `other`; es necesario revisar el LICENSE.md del repositorio antes de cualquier uso comercial.
- Los requisitos de memoria para explotar los 1M tokens de contexto no están documentados y, con 63,271 GB de pesos, el despliegue completo es inviable en hardware de consumo.
- El ecosistema de ejecución está restringido a los motores CUDAXceed y VTQ del autor; no se documenta soporte en vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- El recuento de parámetros del repositorio está marcado como no verificado; el tamaño de 95B/7B procede del identificador del modelo y no de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-NemoChonk-Nano-95B-Uncensored-VTQ-5.1bpw
- Modelo base (abliterado): https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo base original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Herramienta VTQ: https://github.com/wjsghk7664/VTQ
- Simulador de configuración de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta de X del proyecto: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Plantilla de despliegue en Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FVX-NemoChonk-Nano-95B-Uncensored-VTQ-5.1bpw
- RunPod: https://runpod.io?ref=f5b5tjov
- Plantilla y gate de hardware en la nube: https://github.com/wjsghk7664/cudaxceed-cloud
