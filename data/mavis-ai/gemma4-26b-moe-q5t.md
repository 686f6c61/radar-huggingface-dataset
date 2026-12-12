# mavis-ai/Gemma4-26B-MoE-Q5T

## Resumen

Gemma4-26B-MoE-Q5T es una cuantización derivada del modelo multimodal Gemma 4 26B A4B de Google DeepMind, publicada por el autor mavis-ai. Se trata de una arquitectura MoE (mixture of experts) con 30 capas, tamaño oculto de 2816, 128 expertos enrutados de los cuales 8 están activos por token, y una ventana de contexto de 262.144 tokens. El modelo base es multimodal (texto, imágenes y vídeo) y esta versión mantiene el pipeline image-text-to-text.

La particularidad de esta build es su formato de cuantización Q5T: los expertos enrutados se almacenan como tensores con codificación trellis de 5 bits por peso, mientras que las proyecciones de atención, el MLP denso y los embeddings se guardan en 8 bits afines con grupo de 64. Los routers, las normas y la torre de visión se conservan en BF16. No se aplicó ningún tipo de entrenamiento ni calibración: es una derivación data-free del checkpoint oficial.

El modelo está empaquetado junto con sus drafters de decodificación especulativa (MTP y DFlash) y está pensado para ejecutarse en Apple Silicon a través de R.E.V.I.S., un sistema operativo cognitivo local para IA multiagente en Mac. Esta es una restricción importante: los expertos enrutados usan tensores `.trellis`, `.suh` y `.svh` que requieren kernels específicos, por lo que el modelo no funciona en mlx-lm, mlx-vlm, transformers ni vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (30 capas, hidden size 2816, 128 expertos enrutados, 8 activos) |
| Parametros totales | 10.794.915.406 (según safetensors del repo); el modelo base se denomina 26B A4B |
| Parametros activos | 8 de 128 expertos enrutados por token (A4B en el nombre del base) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q5T (expertos trellis 5 bits K5 + denso 8 bits afín N8, grupo 64); routers, normas y visión en BF16; KV cache en 8 bits en runtime |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (licencia del modelo base: Gemma 4 License) |
| Formato de pesos | safetensors (core + 6 shards de expertos trellis); drafters en 8 bits afín |
| Tamano del repo | 20,5 GB (pesos 19,36 GB decimales / 18,0 GiB) |
| Libreria | trellis |
| Pipeline | image-text-to-text |
| Entradas | texto, imágenes, vídeo |

## Arquitectura y entrenamiento

El modelo base Gemma 4 26B A4B es un transformer MoE multimodal de 30 capas con tamaño oculto 2816 y 128 expertos enrutados, de los cuales 8 se activan por token. Incluye una torre de visión y una proyección multimodal que en esta build se mantienen en BF16 sin cuantizar, junto con los routers (`router.proj`, `router.scale`, `router.per_expert_scale`) y las normas, ya que la selección top-k de expertos es una decisión discontinua que no admite cuantización sin degradar el enrutamiento.

Esta versión Q5T no aplica entrenamiento de ningún tipo: es una cuantización data-free del checkpoint oficial (revisión `462a98a12e28e2cbcfccaf78fe41e3e50235e6ae`). Los expertos enrutados se codifican como trellis de 16x16 tiles con 5 bits por peso y codebook MCG, con una rotación Hadamard de 128 puntos y vectores de signo por canal (`suh`, `svh`); la codificación minimiza el MSE sobre los pesos rotados, sin conjunto de calibración, redondeo Hessiano, importance matrix ni QAT. El ancho de experto 704 se almacena con padding a 768. El resto de capas lineales (atención, MLP denso y embeddings con LM head atado) se cuantizan a 8 bits afín con grupo 64 mediante `mx.quantize` con redondeo al más cercano. El bundle incluye además drafters de decodificación especulativa: un drafter MTP Q8 con su ProposalHead y un drafter de bloques DFlash Q8, que suman 1,11 GB.

Una innovación destacable es la modificación del tokenizer: se añadieron los 70 fragmentos de etiquetas HTML (ids 168-237) del tokenizer SentencePiece de referencia de Google como tokens añadidos con `special: false`, ya que el archivo publicado nunca producía esas piezas y codificaba `</div>` como tres tokens separados.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión de imágenes y vídeo (pipeline image-text-to-text, torre de visión en BF16).
- Razonamiento sobre código y matemáticas (heredado del modelo base, sin benchmarks publicados en esta build).
- Decodificación especulativa integrada mediante drafters MTP y DFlash para acelerar la inferencia.
- Capacidades multilingües: no disponible la lista concreta de idiomas.
- Soporte de tool calling y agentes multi-paso: no confirmado en la información disponible para esta build.
- Cuantización selectiva que preserva routers y visión en BF16 para mantener la calidad del enrutamiento y la percepción visual.

## Casos de uso

- Asistentes locales en Mac para IA multiagente: el modelo está diseñado para R.E.V.I.S., un sistema operativo cognitivo local en Apple Silicon, donde puede ejecutar tareas de agente con contexto largo de hasta 262.144 tokens sin depender de la nube.
- Análisis de documentos e imágenes en local: al aceptar entrada image-text-to-text, puede procesar capturas, diagramas o páginas escaneadas junto con texto en un flujo de trabajo privado en Mac.
- Procesamiento de vídeo con descripción y razonamiento: la entrada de vídeo permite resumir o responder preguntas sobre clips, útil en herramientas de accesibilidad o análisis de contenido.
- Conversaciones de atención al cliente con contexto extendido: la ventana de 262.144 tokens permite mantener historiales largos y documentos de referencia en una sola sesión.
- Generación asistida de código en entornos locales: con el drafter especulativo integrado, la latencia de generación se reduce, lo que lo hace adecuado para autocompletado o revisión de código en el escritorio.
- Investigación y experimentación con cuantización trellis: el repo incluye manifiestos (`q4t_manifest.json`, `q4t-split-lineage.json`) y checksums que permiten estudiar el proceso de conversión y la fidelidad de los pesos.
- Despliegue de privacidad crítica: al ejecutarse 100% en local en Apple Silicon, es apto para entornos donde los datos no pueden salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una sección de benchmarks pero el contenido proporcionado se interrumpe antes de mostrar cifras, por lo que no se reproducen números.

## Requisitos de hardware

- VRAM/unified memory estimada: pesos de 19,36 GB (18,0 GiB) más drafters de 1,11 GB; con KV cache en 8 bits el consumo adicional depende de la longitud de contexto.
- Hardware objetivo: Apple Silicon (Mac con memoria unificada); el formato trellis requiere los kernels del motor de inferencia de R.E.V.I.S. v1.3.4 o superior.
- GPU NVIDIA: no soportado actualmente (no funciona en vLLM, transformers ni mlx-lm/mlx-vlm).
- Opciones de despliegue: exclusivamente R.E.V.I.S. v1.3.4+ en Mac; no hay soporte para llama.cpp, Ollama, TGI ni vLLM.
- Latencia y throughput: no disponibles; la decodificación especulativa con MTP y DFlash está pensada para reducir la latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma4-26B-MoE-Q5T (esta build) | 10,79 B en safetensors (base 26B A4B) | 262.144 | Q5T trellis + N8 | Apache 2.0 | Solo R.E.V.I.S. en Apple Silicon |
| google/gemma-4-26B-A4B-it (base) | 26B A4B | 262.144 | BF16 | Gemma 4 License | transformers, vLLM, mlx, etc. |
| Otras builds Q4T/Q3T del mismo autor | mismo base | 262.144 | K4/N6 y K3/N6 | Apache 2.0 | Solo R.E.V.I.S. |

No se dispone de datos de benchmarks para comparar el rendimiento de esta cuantización frente al modelo base u otras alternativas.

## Limitaciones y advertencias

- Compatibilidad muy restringida: no funciona en mlx-lm, mlx-vlm, transformers ni vLLM; requiere R.E.V.I.S. v1.3.4 o superior con sus kernels trellis.
- Cuantización data-free sin calibración: aunque preserva routers y visión en BF16, no hay evaluación publicada que cuantifique la pérdida de calidad frente al modelo base.
- El manifiesto de conversión indica `runtime_forward_verified: false`, es decir, la conversión verificó los pesos efectivos pero no una pasada forward completa en el motor.
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones específicas en esta build.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; conviene validar el comportamiento multilingüe antes de usarlo en producción.
- Licencia: el repo se redistribuye como Apache 2.0, pero el modelo base tiene su propia Gemma 4 License; conviene revisar las condiciones de uso comercial del modelo original.
- El tokenizer fue modificado respecto al publicado por Google (70 piezas HTML añadidas); puede haber diferencias sutiles en la tokenización de HTML respecto a otras implementaciones.
- Solo 152 descargas y 0 likes en el momento de la consulta: ecosistema muy pequeño y poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mavis-ai/Gemma4-26B-MoE-Q5T
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- X del autor: https://x.com/mavis_ai_jp
- Paper referenciado (arxiv:2602.06036): https://arxiv.org/abs/2602.06036
- Paper referenciado (arxiv:2607.02770): https://arxiv.org/abs/2607.02770
