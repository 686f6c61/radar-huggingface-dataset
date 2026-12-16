# mavis-ai/Gemma4-12B-Q4T

## Resumen

Gemma4-12B-Q4T es una cuantización derivada del modelo multimodal denso Gemma 4 12B de Google DeepMind, publicada por mavis-ai. Se trata de una build Q4T (K4 en las proyecciones MLP mediante códigos trellis y 6 bits en las proyecciones de atención) pensada para ejecutarse de forma local en Apple silicon, empaquetada junto con un drafter de decodificación especulativa (MTP) y un head de propuestas. No es un fine-tune: no se ha aplicado entrenamiento de ningún tipo y la cuantización es data-free, sin conjunto de calibración.

La relevancia de esta ficha está en su restricción de compatibilidad: los tensores MLP se almacenan en formato trellis (`.trellis`, `.suh`, `.svh`) y requieren los kernels de decodificación de Q.E.L.V.A.R.I., el motor de inferencia de R.E.V.I.S. (v1.3.4 o posterior). El modelo no funciona en `mlx-lm`, `mlx-vlm`, `transformers` ni vLLM. El modelo base tiene 48 capas (40 de atención de ventana deslizante de 1.024 tokens y 8 de atención completa), tamaño oculto 3840, MLP intermedio 15360, vocabulario 262144 y contexto de 262144 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (48 capas: 40 sliding-window attention + 8 full attention) |
| Parametros totales | 12B (modelo base Gemma 4 12B; recuento de parámetros sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262144 tokens (ventana deslizante de 1024 tokens en 40 capas) |
| Tipos de cuantizacion | Q4T: MLP K4 trellis + atención 6-bit affine (g64) + embeddings/head 8-bit affine (g64); norms y embedders en BF16; KV cache 8-bit en runtime |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4) |
| Formato de pesos | safetensors (core + 6 ficheros trellis), con drafter MTP Q8 y ProposalHead en `drafts/` |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 12B en su variante instruct (`google/gemma-4-12B-it`), un transformer denso multimodal con 48 capas, tamaño oculto 3840, MLP intermedio 15360 y vocabulario de 262144 tokens. La atención combina 40 capas de ventana deslizante (ventana de 1024 tokens) con 8 capas de atención completa, lo que permite un contexto efectivo de 262144 tokens con coste cuadrático limitado en la mayoría de capas. El modelo acepta texto, imágenes, vídeo y audio como entrada, aunque el motor Q.E.L.V.A.R.I. no acepta audio.

La cuantización Q4T es una receta fija y data-free: las proyecciones gate, up y down de las 48 capas (144 tensores) se codifican con trellis K4 (4 bits por peso, codebook MCG estilo EXL3, receta `v3-gss110`) con rotación Hadamard de 128 puntos y vectores de signo por canal (`suh`, `svh`); las proyecciones q/k/v/o se cuantizan a 6 bits affine con grupo 64 mediante `mx.quantize`; los embeddings y el LM head (atados) a 8 bits affine; y norms, `layer_scalar`, embedders de visión y audio se mantienen en BF16. No hubo calibración, redondeo Hessiano, importance matrix ni QAT. El paquete incluye un drafter MTP `Draft-Q8` (0,46 GB) y un `ProposalHead` (0,12 GB) para decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno (pipeline `image-text-to-text`).
- Procesamiento multimodal de imagen y vídeo como entrada; el audio está soportado por el modelo base pero no por Q.E.L.V.A.R.I.
- Contexto largo de hasta 262144 tokens con atención híbrida sliding-window/full.
- Decodificación especulativa mediante drafter MTP incluido en el paquete.
- Capacidad de cuantización agresiva (7,38 GB decimales, 6,9 GiB) manteniendo embedders de visión/audio en BF16.
- Soporte de tool calling, agentes o thinking mode: no disponible en la información proporcionada.

## Casos de uso

- Asistente local multimodal en Mac: el modelo está diseñado para R.E.V.I.S., un sistema operativo cognitivo local para IA multiagente en Apple silicon, donde Q.E.L.V.A.R.I. carga los tensores trellis y ejecuta inferencia sin salida a la nube.
- Análisis de documentos con imágenes en escritorio: gracias al contexto de 262144 tokens y a los embedders de visión en BF16, puede procesar capturas, diagramas o páginas escaneadas junto con texto largo en una sola ventana.
- Generación asistida con baja latencia en hardware de consumo: el drafter MTP Q8 (0,58 GB) permite decodificación especulativa, reduciendo el número de pasos de decodificación en tareas de generación larga.
- Prototipado de agentes multi-agente locales: R.E.V.I.S. está orientado a orquestación multi-agente; el modelo puede actuar como motor de razonamiento de uno o varios agentes en un entorno sin conexión.
- Evaluación de cuantizaciones trellis en investigación: el paquete incluye manifiestos (`q4t_manifest.json`, `q4t_sources.json`, `q4t-split-lineage.json`, `dense_affine_manifest.json`) y sumas SHA-256 que permiten reproducir y auditar el proceso de conversión.
- Despliegue en entornos con requisitos de privacidad: al ser 100 % local y con licencia Apache 2.0, es adecuado para pipelines donde los datos no pueden salir del dispositivo del usuario.
- Comparación de formatos Q6T/Q5T/Q4T: la receta T define un ancho por clase de módulo; este pack permite medir el impacto de K4 + 6-bit frente a variantes más anchas sobre el mismo checkpoint base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones multimodales, y los flags del conversor (`runtime_forward_verified`, `inference_test_run`) describen la verificación de bytes almacenados frente a la especificación, no una pasada forward de Q.E.L.V.A.R.I.

## Requisitos de hardware

- Tamaño de pesos: 7,38 GB decimales (6,9 GiB) para el modelo principal; 0,58 GB adicionales para el drafter MTP y el ProposalHead.
- VRAM/unified memory estimada: no disponible de forma explícita; el tamaño de pesos y el KV cache en 8 bits sugieren un perfil de memoria compatible con equipos Apple silicon de gama alta, pero no se publican cifras de pico.
- GPU recomendadas: Apple silicon (requisito de plataforma según la model card, con R.E.V.I.S. v1.3.4+). No se indica compatibilidad con A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en Apple silicon; no hay datos para GPUs NVIDIA/AMD.
- Opciones de despliegue: exclusivamente R.E.V.I.S. v1.3.4 o posterior con el motor Q.E.L.V.A.R.I. No es compatible con `mlx-lm`, `mlx-vlm`, `transformers` ni vLLM.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Ejecucion |
|---|---|---|---|---|---|
| mavis-ai/Gemma4-12B-Q4T | 12B (base) | 262144 | Q4T trellis + safetensors | Apache 2.0 | R.E.V.I.S. / Q.E.L.V.A.R.I. |
| google/gemma-4-12B-it | 12B | 262144 | BF16 safetensors | Gemma 4 license | transformers, vLLM, TGI |
| Variantes Q6T / Q5T del mismo pack | 12B (base) | 262144 | Trellis K6 / K5 + safetensors | Apache 2.0 | R.E.V.I.S. / Q.E.L.V.A.R.I. |

La diferencia principal frente al checkpoint oficial es el formato de pesos y el ecosistema de ejecución: el original corre en `transformers`/vLLM, mientras que esta build Q4T exige Q.E.L.V.A.R.I. La comparativa con otros modelos de 12B de terceros no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Compatibilidad muy restringida: los tensores trellis (`.trellis`, `.suh`, `.svh`) no se cargan en `mlx-lm`, `mlx-vlm`, `transformers` ni vLLM; solo funcionan en R.E.V.I.S. v1.3.4+.
- El motor Q.E.L.V.A.R.I. no acepta entrada de audio, aunque el modelo base sí la soporta.
- La cuantización es data-free y sin QAT; no se han publicado evaluaciones que cuantifiquen la degradación frente al BF16 original.
- El recuento de parámetros está marcado como no verificado en el repositorio; no debe inferirse tamaño de pesos o VRAM a partir de él.
- Los idiomas soportados no están declarados en la model card.
- La licencia declarada es Apache 2.0, pero el enlace apunta a la licencia de Gemma 4; conviene revisar los términos aplicables antes de uso comercial.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Los flags de verificación del conversor no equivalen a una pasada forward validada en Q.E.L.V.A.R.I.; la carga se realiza desde R.E.V.I.S. v1.3.4.

## Enlaces

- Hugging Face: https://huggingface.co/mavis-ai/Gemma4-12B-Q4T
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- X de mavis-ai: https://x.com/mavis_ai_jp
- Paper referenciado (arXiv): https://arxiv.org/abs/2607.02770
