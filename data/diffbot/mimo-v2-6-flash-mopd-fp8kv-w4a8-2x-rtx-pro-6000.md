# diffbot/MiMo-V2.6-Flash-MOPD-FP8KV-W4A8-2x-RTX-PRO-6000

## Resumen

MiMo-V2.6-Flash-MOPD es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Xiaomi, con 309B parámetros totales y 15B activos por token. Admite entrada multimodal (texto, imagen, vídeo y audio) y se distribuye con licencia MIT. El repositorio aquí descrito no contiene los pesos originales, sino una receta de servicio optimizada para ejecutar el checkpoint oficial en dos tarjetas RTX PRO 6000 Blackwell (96 GB cada una, PCIe, sin NVLink) mediante vLLM con tensor-parallel 2.

La aportación principal de esta receta es una combinación de cuantización y kernels personalizados: caché KV en FP8 (E4M3) para las capas de atención DiffKV, expertos MXFP4 con activaciones FP8 sobre Marlin (W4A8), correcciones al kernel Triton de DiffKV de vLLM y un kernel CUDA de atención para prefill escrito específicamente para sm_120. El resultado declarado es 2,1× la velocidad de decodificación y 1,6× la de prefill respecto a la imagen estándar de vLLM sobre el mismo hardware, con una ventana de contexto de 512K tokens.

Es relevante para equipos que quieran desplegar un MoE multimodal de gran tamaño en hardware profesional Blackwell sin clúster de datacenter, aprovechando decodificación especulativa (DFlash con 3 tokens de borrador), una capa de KV en CPU para despliegues multiagente y correcciones al parser de tool calls en streaming.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención DiffKV (capas globales y locales), decodificación especulativa DFlash; cuantización MXFP4 en expertos y FP8 en capas densas |
| Parametros totales | 309B |
| Parametros activos | 15B |
| Longitud de contexto | 512K tokens (desde 2026-10-12; los benchmarks se tomaron a 256K) |
| Tipos de cuantizacion | MXFP4 (expertos, checkpoint oficial), FP8 E4M3 (capas densas y caché KV), W4A8-FP8 sobre Marlin (activaciones FP8) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Pesos oficiales de Xiaomi (no redistribuidos en este repositorio); runtime vLLM con parches y kernels propios |

## Arquitectura y entrenamiento

El modelo base es un MoE de 309B parámetros con 15B activos, con expertos en MXFP4 y capas densas en FP8 tal como los publica Xiaomi. La atención combina capas DiffKV (locales) con 9 capas globales, lo que motiva buena parte del trabajo de optimización de esta receta. El pipeline es any-to-any: acepta texto, imagen, vídeo y audio como entrada.

Sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no se proporciona información en la documentación disponible. La innovación técnica de este repositorio es de inferencia: caché KV en FP8 para DiffKV (la imagen estándar de vLLM solo admite bf16), W4A8-FP8 en los expertos sobre Marlin, split-KV para el paso de verificación de la decodificación especulativa, tiles de prefill anchos, un kernel CUDA de atención de prefill para las capas globales (1,34× el kernel Triton) y un kernel de decodificación MoE para lotes pequeños (8-32 tokens enrutados) sobre el layout FP4 de b12x, mantenido como backend híbrido opcional.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventanas de hasta 512K tokens.
- Entrada multimodal completa: texto, imagen, vídeo y audio (los cuatro modos habilitados en la configuración por defecto).
- Tool calling / function calling, con parser específico para MiMo en vLLM y correcciones para streaming (coincidencia entre argumentos en streaming y no streaming; preservación de cadenas con aspecto numérico como `"0017"`).
- Decodificación especulativa con el drafter DFlash a 3 tokens de borrador.
- Flujos multiagente: la capa de KV en CPU de vLLM permite abanicos de 20 agentes con 3 turnos cada uno.
- Capacidad de contexto largo verificada con pruebas needle a 29K y 336K tokens.
- Idiomas soportados: no disponible.

## Casos de uso

- Despliegue de un MoE multimodal de 309B en dos GPU profesionales: la receta permite servir el modelo completo con los cuatro modos de entrada en 2× RTX PRO 6000 Blackwell, sin necesidad de un nodo de 8 GPU.
- Atención al cliente con contexto largo: la ventana de 512K y la caché KV en FP8 (pool de 479K tokens con todos los encoders cargados) permiten conversaciones multi-turno con historiales extensos y documentos adjuntos.
- Procesamiento de documentos con imagen y audio: al aceptar imagen, vídeo y audio, sirve para extraer información de capturas, transcripciones y material audiovisual en un mismo pipeline.
- Agentes autónomos con tool calling: el parser corregido garantiza coherencia entre respuestas en streaming y no streaming, lo que es crítico para orquestadores que consumen argumentos de herramientas en tiempo real.
- Abanico multiagente: con 20 agentes × 3 turnos completados en 76,8 s en la configuración por defecto, encaja en sistemas de investigación o automatización con muchos agentes concurrentes sobre prompts de unos 46K tokens.
- Generación de código y razonamiento en producción: el rendimiento sostenido de decodificación (plano de 2K a 46K de contexto, 131 tok/s a 180K) permite usarlo en asistentes de código con repositorios largos en contexto.
- Evaluación comparativa de infraestructura: la receta y los scripts de benchmark permiten medir el impacto de cada optimización (split-KV, W4A8, kernels propios) sobre el mismo hardware.

## Benchmarks y rendimiento

Medidos en 2× RTX PRO 6000 Blackwell Max-Q a 300 W, PCIe, TP2, con prompts de ≈46K tokens y ratio prefill:decode de 61:1, con un proceso lateral de ≈2,5 GB/GPU residente.

| Configuración | Prefill 46K, 1 stream (tok/s) | TTFT 46K | Decode 46K, 1 stream | 46K, 4 streams: prefill / decode | 100K, 4 streams: prefill / decode | Abanico 20 agentes | GSM8K-200 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Base (imagen estándar) | 6.230 | 7,4 s | 87-94 | 12.588 / 263 | – | 346 s | 98,0% |
| + split-KV para verificación | 6.130 | 7,5 s | 156-164 | 12.340 / 335 | – | 344 s | 98,5% |
| + 3 tokens de borrador en vez de 7 | 6.160 | 7,4 s | 168-175 | 12.320 / 386 | – | – | – |
| + tiles de prefill anchos, KV en CPU | 8.460 | 5,4 s | 158-175 | 16.873 / 385 | – | 97,9 s | 98,5% |
| + todos los modos de entrada, KV en FP8 | 8.210 | 5,6 s | 180-188 | 16.413 / 397 | – | 92,0 s | 98,5% |
| + un programa por verificación completa | 8.337 | 5,5 s | 187-191 | 16.608 / 412 | 13.334 / 348 | 92,3 s | 99,0% |
| + W4A8-FP8 MoE (Marlin) | 9.532 | 4,8 s | 184-199 | 18.964 / 411 | 14.757 / 367 | 80,7 s | 98,5% |
| + kernel CUDA de atención de prefill (por defecto) | 10.177 | 4,5 s | 189-193 | 20.514 / 416 | 16.840 / 366 | 76,8 s | 98,0% |

Configuraciones medidas que no aportaron mejora: MoE MXFP4 de b12x en solitario (+15% prefill, −45% decode a 4 streams), MTP en lugar de DFlash, chunks de prefill de 8192 tokens (pool de KV de 467K a 293K), FlashInfer/all-reduce personalizado (reducciones de 32 MB limitadas por PCIe; NCCL ya está en el suelo del enlace), kernels fused-attention 192×128 SM120 de FlashInfer (inalcanzables desde los wrappers 0.6.18/0.7.0), FP8 QKᵀ en el kernel de atención (−8% tiempo, 7× error) y 2 CTAs/SM para este último (spills).

## Requisitos de hardware

- VRAM: 2× RTX PRO 6000 Blackwell de 96 GB (192 GB totales), suficiente para el checkpoint MXFP4/FP8 con pool de KV de 479K tokens en FP8 y todos los encoders cargados.
- GPU compatibles: arquitectura Blackwell sm_120 (RTX PRO 6000). Los kernels personalizados están escritos para sm_120; no se documenta compatibilidad con A100, H100 ni RTX 4090.
- No cabe en GPU de consumo: 309B parámetros con expertos MXFP4 y capas densas FP8 exceden cualquier tarjeta consumer actual.
- Interconexión: PCIe sin NVLink; las reducciones de 32 MB están limitadas por el enlace y NCCL ya opera en el mínimo del mismo.
- Despliegue: vLLM con imagen personalizada (`vllm/vllm-openai:mimo-v26-x86_64-cu130` como base más parches), tensor-parallel 2, decodificación especulativa DFlash, capa de KV en CPU de vLLM. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Rendimiento: 10.177 tok/s de prefill a 46K y 189-193 tok/s de decode a 1 stream; 20.514 / 416 tok/s a 4 streams en 46K; 131 tok/s de decode a 180K de contexto; TTFT de 4,5 s a 46K.
- Reproducibilidad: todo el material está en `recipe/` (build de imagen, launcher, parches de vLLM, kernels, tests y scripts de benchmark); los logs crudos están en `results/`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MiMo-V2.6-Flash-MOPD (esta receta) | 309B totales / 15B activos | 512K | MIT | Pesos oficiales en XiaomiMiMo; runtime en este repo | Multimodal any-to-any, optimizado para 2× RTX PRO 6000 |
| MiMo-V2.6-Flash-RL | no disponible | no disponible | no disponible | Hugging Face (XiaomiMiMo) | Variante alternativa compatible con la misma receta |
| Imagen estándar de vLLM para MiMo V2.6 | 309B / 15B | 262K (en el setup medido) | MIT (modelo) | `vllm/vllm-openai:mimo-v26-x86_64-cu130` | Solo texto, KV en bf16, 6.230 tok/s prefill y 87-94 tok/s decode en el mismo hardware |

No se dispone de datos de benchmarks de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no redistribuye los pesos: es una receta de runtime y cuantización; hay que descargar el checkpoint oficial de Xiaomi por separado.
- Los kernels personalizados están escritos para sm_120 (Blackwell); no hay garantía de funcionamiento en otras arquitecturas.
- El rendimiento medido depende del hardware concreto (300 W por tarjeta, PCIe sin NVLink, proceso lateral de 2,5 GB/GPU); los números pueden no trasladarse a otros entornos.
- Los benchmarks se tomaron a 256K de contexto aunque la ventana anunciada es de 512K; el rendimiento a 512K no está medido.
- El parser de tool calls en streaming tiene una limitación conocida: un valor de cadena que contenga un opener de parámetro sin cerrar termina en el opener en ambos modos; la corrección garantiza coherencia entre streaming y no streaming, no la preservación del valor completo.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Idiomas soportados: no disponibles; conviene validar el comportamiento multilingüe antes de usarlo en producción.
- La licencia MIT del modelo permite uso comercial, pero debe verificarse por separado la licencia de los pesos y de los componentes de terceros incluidos en la imagen (vLLM, kernels de b12x, FlashInfer).

## Enlaces

- Repositorio de la receta: https://huggingface.co/diffbot/MiMo-V2.6-Flash-MOPD-FP8KV-W4A8-2x-RTX-PRO-6000
- Modelo base (recomendado): https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-MOPD
- Variante RL: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL
- Imagen base de vLLM: `vllm/vllm-openai:mimo-v26-x86_64-cu130`
- Issues y PRs de vLLM citados: #58019 (parser MiMo), #62443 y #62254 (correcciones de parser), #62252 (issue de cadenas numéricas)
