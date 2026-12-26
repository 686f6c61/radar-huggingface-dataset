# Grawnch/Hy4.1-Flash-2.25bpw-Weave

## Resumen

Hy4.1-Flash-2.25bpw-Weave es una cuantizacion de 2,25 bits por peso (esquema WV-v8.1, tecnología QTIP-V3) del modelo multimodal tencent/Hy4.1-flash, publicada por el usuario Grawnch para su ejecución con el runtime wv-serve (wv-runtime-binaries). El checkpoint empaquetado ocupa 81,0326 GiB, frente a los 184,3 GB del repositorio completo, y está orientado a GPUs con arquitectura sm120 (Blackwell).

El modelo base es un transformer multimodal con visión SigLIP2-SO400M, MRoPE 3D, 42 capas, atención Gated-MLA/DSA, Latent-MoE y un módulo Engram cuantizado a Q4_G32, además de un drafter especulativo isowreath_par incluido en el paquete. La ficha se centra en la versión cuantizada, pensada para reducir requisitos de memoria manteniendo capacidades de image-text-to-text y conversación con ventana de hasta 32.768 tokens.

Su relevancia actual radica en que permite desplegar un modelo multimodal de gran tamaño en GPUs de consumo/estación con 80-96 GB de VRAM mediante cuantización agresiva y decodificación especulativa integrada, algo relevante para desarrolladores que quieren evaluar modelos sin infraestructura de centro de datos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con MRoPE 3D, Gated-MLA/DSA, Latent-MoE, 42 capas y módulo Engram Q4_G32; ViT SigLIP2-SO400M; drafter especulativo isowreath_par |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; no debe inferirse del tamaño de pesos) |
| Parametros activos | No disponible (arquitectura Latent-MoE, sin cifra publicada) |
| Longitud de contexto | Hasta 32.768 tokens (--max-seq 32768 en el quickstart) |
| Tipos de cuantizacion | 2,25 bpw Weave WV-v8.1 (QTIP-V3); módulo Engram en Q4_G32; checkpoint etiquetado como 8-bit |
| Idiomas soportados | No disponible |
| Licencia | other (licencia del modelo base tencent/Hy4.1-flash; condiciones no detalladas) |
| Formato de pesos | safetensors empaquetado para runtime Weave (wv-serve) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base tencent/Hy4.1-flash, un transformer multimodal de 42 capas con codificador visual SigLIP2-SO400M, codificación posicional MRoPE en tres dimensiones, mecanismos de atención Gated-MLA y DSA, capas Latent-MoE y un módulo Engram. La versión publicada por Grawnch aplica una cuantización de 2,25 bits por peso con el formato Weave WV-v8.1 (QTIP-V3), manteniendo el módulo Engram en Q4_G32. El paquete incluye un drafter especulativo isowreath_par para acelerar la decodificación.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni sobre si el modelo base utilizó RLHF o DPO. Tampoco se detallan innovaciones de entrenamiento adicionales; la innovación principal de este checkpoint es la propia cuantización WV-v8.1 y el runtime asociado, no el entrenamiento del modelo.

## Capacidades

- Generación de texto multimodal image-text-to-text: toma imágenes y texto como entrada y produce respuestas conversacionales.
- Conversación multi-turno con ventana de contexto de hasta 32.768 tokens.
- Procesamiento de imágenes mediante el codificador SigLIP2-SO400M.
- Decodificación especulativa integrada mediante el drafter isowreath_par, orientada a mejorar el rendimiento de inferencia.
- Ejecución optimizada para GPUs sm120 (Blackwell) mediante el runtime wv-serve.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Modo de razonamiento (etiquetas think), visión extendida o audio: no disponible.

## Casos de uso

- Descripción y análisis de imágenes en aplicaciones de accesibilidad: el modelo acepta imagen y texto y genera descripciones conversacionales; su ventana de 32.768 tokens permite incorporar varias imágenes y contexto textual extenso en una misma conversación.
- Asistencia en revisión de capturas de pantalla y documentación técnica: un desarrollador puede enviar capturas de errores o diagramas junto con preguntas concretas y obtener respuestas multi-turno, aprovechando el pipeline image-text-to-text.
- Prototipado de asistentes conversacionales multimodales en GPUs de estación con 80-96 GB de VRAM: el checkpoint de 81,0326 GiB empaquetado y el runtime wv-serve permiten desplegar una demo local sin infraestructura de centro de datos.
- Evaluación comparativa de técnicas de cuantización: sirve como referencia práctica para medir la degradación de calidad y el rendimiento de un esquema de 2,25 bpw frente al modelo base tencent/Hy4.1-flash.
- Investigación en decodificación especulativa: el drafter isowreath_par incluido permite estudiar el impacto del speculative decoding en latencia y throughput en entornos controlados.
- Procesamiento por lotes de pares imagen-texto en pipelines de extracción de información: el modelo puede recibir conjuntos de imágenes con instrucciones textuales y generar respuestas estructuradas según el prompt, siempre que la tarea no requiera tool calling.
- Despliegue en entornos con GPUs Blackwell (sm120): el tag sm120 indica optimización para esta generación de GPUs, adecuado para usuarios que disponen de hardware reciente de NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint empaquetado ocupa 81,0326 GiB; la inferencia requiere al menos ese espacio más la memoria de trabajo para KV cache con contexto de hasta 32.768 tokens, por lo que se recomienda una GPU con 96 GB o más.
- GPU recomendadas: GPUs sm120 (Blackwell), como RTX PRO 6000 Blackwell (96 GB) o B200; no se documenta soporte para A100, H100 ni otros modelos.
- GPU de consumo: no cabe en GPUs consumer convencionales (24 GB o menos); solo en tarjetas de consumo con 80 GB o más como la RTX 4090 no es viable por su límite de 24 GB.
- Opciones de despliegue: wv-serve del repositorio Grawnch/wv-runtime-binaries; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; se menciona la decodificación especulativa con isowreath_par como mecanismo de aceleración, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hy4.1-Flash-2.25bpw-Weave (este) | No disponible | 32.768 tokens | other | Hugging Face (runtime Weave) |
| tencent/Hy4.1-flash (base) | No disponible | No disponible | No disponible | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible |

No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 2,25 bpw puede degradar la calidad respecto al modelo base; no hay benchmarks publicados que cuantifiquen la pérdida.
- Licencia "other": no se detallan las condiciones de uso comercial; es necesario consultar la licencia de tencent/Hy4.1-flash antes de usar en producción.
- El modelo solo se ejecuta con el runtime wv-serve; no hay conversión documentada a formatos estándar como GGUF o vLLM.
- Optimizado para GPUs sm120; el rendimiento en otras arquitecturas no está verificado.
- Idiomas soportados no declarados; no se puede asumir cobertura multilingüe.
- Riesgo de alucinación no evaluado y sin datos de seguridad o sesgos publicados.
- Repositorio con 0 descargas y 0 likes; comunidad mínima y soporte limitado.
- El alcance del recuento de parámetros no está verificado; no deben inferirse tamaños de pesos ni VRAM a partir de esa etiqueta.
- La información sobre tool calling, agentes y razonamiento multi-paso es inexistente, por lo que no debe asumirse su soporte.

## Enlaces

- Hugging Face: https://huggingface.co/Grawnch/Hy4.1-Flash-2.25bpw-Weave
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Runtime binario: https://huggingface.co/Grawnch/wv-runtime-binaries
