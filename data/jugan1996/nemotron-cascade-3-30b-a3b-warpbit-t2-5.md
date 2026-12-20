# Jugan1996/Nemotron-Cascade-3-30B-A3B-WarpBit-T2.5

## Resumen

Nemotron-Cascade-3-30B-A3B-WarpBit-T2.5 es una cuantizacion de 2,5 bits del modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B, publicada por el usuario Jugan1996 en Hugging Face bajo la libreria warpbit. El modelo original es un hibrido Mamba-2 + Attention con arquitectura MoE de 128 expertos, 31,4 mil millones de parametros totales y unos 3,2 mil millones activos, con una ventana de contexto de 1 millon de tokens. La cuantizacion reduce el peso en disco a 10,72 GiB y el pico de VRAM durante la decodificacion a 10,899 GiB, lo que permite ejecutar un modelo de 30B en GPUs de consumo de 12 GB.

La relevancia de esta ficha radica en que demuestra una via practica para servir modelos MoE hibridos de gran tamano en hardware asequible mediante kernels CUDA/HIP fusionados y grafos de captura de 52 capas, sin necesidad de compilar mamba-ssm. La cuantizacion emplea WarpBit v0.9 con 2,50 bits para los expertos enrutados y H4 (4,125 bits) para el backbone, manteniendo el estado SSM de Mamba-2 y los routers en BF16/FP32.

El publicador reporta 114,45 tokens por segundo en una NVIDIA L4 con B=1 y coincidencia bit-exacta de 20/20 tokens frente a la referencia de Hugging Face. La licencia es la NVIDIA Open Model License, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 + Attention + MoE (128 expertos, Top-6) |
| Parametros totales | 31,4 mil millones (31.4B) |
| Parametros activos | ~3,2 mil millones (~3.2B) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | WarpBit v0.9: 2,50 bits en expertos MoE enrutados; H4 (4,125 bits) en backbone; Q4 con desplazamiento de cono en embeddings; BF16/FP32 en estado SSM, normas y routers |
| Idiomas soportados | no disponible |
| Licencia | nvidia-open-model-license (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (bundles WarpBit), tamano en disco 10,72 GiB |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido que combina 23 capas Mamba-2 con 6 capas de atencion (NoPE GQA) y 23 capas MoE con 128 expertos enrutados y Top-6, mas expertos compartidos. Los expertos enrutados representan 29,37 mil millones de parametros (93,5 % del total). La cuantizacion WarpBit v0.9 aplica 2,50 bits con Rand-Sign H_128 y alineacion de 256 con relleno de ceros, con una relacion senal-ruido de cuantizacion (SQNR) de 14,00 dB en los expertos, mientras que el backbone usa H4 (4,125 bits) y los embeddings se mantienen en host con Q4 (SQNR de 19,71 dB, 0,00 GiB de VRAM).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La innovacion tecnica destacable de esta version cuantizada es el runtime de kernels fusionados de codigo unico para CUDA y ROCm/HIP: un paso Mamba-2 fusionado en B=1 (conv1d + recurrencia SSM vectorizada + RMSNorm agrupada) con ~24-25 microsegundos por capa, un router Top-6 fusionado con MoE y atencion GQA con KV estatica, todo capturado en un unico grafo CUDA de 52 capas. El autor reporta cuatro correcciones automaticas sobre el fallback en PyTorch puro de modeling_nemotron_h.py.

## Capacidades

- Generacion de texto conversacional en modo text-generation.
- Razonamiento (etiquetas think) y modo agentic-coding segun las etiquetas del repositorio.
- Codigo y tareas de programacion agentica, segun la etiqueta agentic-coding.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas no esta informado.
- Capacidades especiales: ventana de contexto de 1M tokens, arquitectura hibrida Mamba-2/Attention con MoE, ejecucion multi-GPU y soporte de multiples backends (CUDA, ROCm/HIP, Hygon DCU y aceleradores domesticos mediante SDK comercial).

## Casos de uso

- Asistente de codigo en estacion de trabajo local: con 10,899 GiB de pico de VRAM cabe en una RTX 3060, 4070 o 5070 de 12 GB, permitiendo autocompletado y generacion de codigo con contexto largo (hasta 1M tokens) sin depender de la nube.
- Agente autonomo de programacion: el modelo esta etiquetado como agentic-coding y soporta razonamiento con etiquetas think, adecuado para bucles de edicion y ejecucion de herramientas en pipelines locales.
- Procesamiento de documentos extensos: la ventana de 1M tokens permite analizar repositorios completos, expedientes o libros tecnicos en una sola pasada sin troceado agresivo.
- Servicio de atencion al cliente multi-turno: la combinacion de contexto largo y arquitectura MoE con solo ~3,2B activos ofrece respuestas rapidas en GPUs de consumo; el autor reporta 114,45 tok/s en L4.
- Despliegue en hardware AMD o domestico: los kernels HIP y el SDK nativo habilitan ejecucion en RX 7900 XTX, MI300X, Hygon DCU y aceleradores Ascend 910B2, util en entornos con restricciones de proveedor.
- Investigacion sobre cuantizacion extrema: sirve como referencia reproducible para evaluar tecnicas de 2,5 bits en modelos MoE hibridos, con logs de benchmark incluidos en el repositorio (warpbit_benchmark_l4.json).
- Prototipado de razonamiento en local: el modo de razonamiento con etiquetas think permite experimentar con cadenas de pensamiento sin coste de API.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento en una NVIDIA L4 de 24 GB (sm_89) con el mismo harness para las dos ediciones WarpBit:

| Metrica | WarpBit-H4 (24 GB) | WarpBit-T2.5 (12 GB) | Protocolo |
|---|---:|---:|---|
| Pesos en disco | 17,48 GiB | 10,72 GiB | Bundles safetensors |
| VRAM estatica cargada | 17,365 GiB | 10,611 GiB | torch.cuda.memory_allocated() |
| Pico de VRAM en decodificacion | 17,726 GiB | 10,899 GiB | Grafo de 52 capas |
| Tiempo de carga en frio (L4) | 11,31 s | 9,21 s | Carga por capas en streaming |
| Velocidad L4 B=1 (grafo 52L) | 58,33 tok/s | 114,45 tok/s | Sin mamba-ssm; paridad 20/20 |
| Velocidad sostenida 256 tokens | 57,96 tok/s | 112,50 tok/s | Igual protocolo |
| Baseline sin grafo (PyTorch) | 13,28 tok/s | 13,16 tok/s | Fallback HF de referencia |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los datos anteriores son exclusivamente de velocidad y memoria.

## Requisitos de hardware

- VRAM estimada para inferencia: 10,611 GiB estaticos y 10,899 GiB de pico en decodificacion con B=1 y grafo de 52 capas (edicion T2.5). La edicion H4 requiere 17,365 GiB estaticos y 17,726 GiB de pico.
- GPU recomendadas: NVIDIA RTX 3060, 4070 o 5070 de 12 GB o superior; T4, L4, A100 y H100. En AMD, RX 7900 XTX, W7900D, RX 9070 XT, MI250X y MI300X. Tambien Hygon DCU (gfx926/928/936) y aceleradores domesticos mediante SDK comercial.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o mas con la edicion T2.5.
- Opciones de despliegue: runtime propietario warpbit (comandos warpbit build o bash csrc/build.sh / build_hip.sh). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 114,45 tok/s en L4 para B=1 (112,50 tok/s sostenido); paso Mamba-2 fusionado de ~24-25 microsegundos por capa; carga en frio de 9,21 s en L4. La edicion T2.5 alcanza aproximadamente 8,70 veces la velocidad del fallback PyTorch sin grafo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Cascade-3-30B-A3B-WarpBit-T2.5 | 31,4B totales / ~3,2B activos | 1M | 114,45 tok/s en L4 (B=1) | nvidia-open-model-license | Hugging Face, runtime warpbit |
| Nemotron-Cascade-3-30B-A3B-WarpBit-H4 | 31,4B totales / ~3,2B activos | 1M | 58,33 tok/s en L4 (B=1) | nvidia-open-model-license | Hugging Face, runtime warpbit |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B (base) | 31,4B totales / ~3,2B activos | 1M | no disponible en la informacion proporcionada | nvidia-open-model-license | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2,50 bits con SQNR de 14,00 dB en expertos puede degradar la calidad frente al modelo base en tareas sensibles; el autor no publica evaluaciones de calidad.
- El runtime depende de kernels propietarios de WarpBit v0.9 y no es compatible con ecosistemas estandar como vLLM, llama.cpp u Ollama segun la informacion disponible.
- El soporte para aceleradores domesticos (Ascend 910B2, MetaX, Iluvatar, Moore Threads, Enflame) se realiza mediante un SDK comercial, lo que puede implicar costes o restricciones.
- La licencia nvidia-open-model-license impone condiciones al uso comercial; es necesario revisar sus terminos antes de desplegar en produccion.
- Los idiomas soportados no estan informados, por lo que no se puede garantizar cobertura multilingue.
- No hay informacion sobre sesgos, tasas de alucinacion ni datos de entrenamiento del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la validacion comunitaria.
- La fecha de creacion indicada (2026-12-20) es posterior a la fecha de consulta habitual; conviene verificar la integridad y procedencia de los archivos.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/Nemotron-Cascade-3-30B-A3B-WarpBit-T2.5
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Edicion hermana H4: https://huggingface.co/Jugan1996/Nemotron-Cascade-3-30B-A3B-WarpBit-H4
- Logs de benchmark: warpbit_benchmark_l4.json (incluido en el repositorio)
- Repositorio de codigo fuente de kernels: csrc/nemotron_fast_kernels.cu, csrc/f2_256s_dualpipe.cu, csrc/h4_kernels.cu (incluidos en el repositorio)
