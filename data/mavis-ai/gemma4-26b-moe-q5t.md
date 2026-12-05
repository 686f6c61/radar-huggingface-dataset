# mavis-ai/Gemma4-26B-MoE-Q5T

## Resumen

mavis-ai/Gemma4-26B-MoE-Q5T es una cuantización de tipo Q5T del modelo multimodal Gemma 4 26B A4B desarrollado por Google, publicada por el usuario mavis-ai para su uso en R.E.V.I.S., un sistema operativo cognitivo local para Mac orientado a IA multiagente. Se trata de un derivado cuantizado sin datos de calibración (data-free) del checkpoint oficial, sin ningún tipo de fine-tuning, redistribuido bajo licencia Apache 2.0.

El modelo base es un transformer de mezcla de expertos (MoE) multimodal con 30 capas, tamaño oculto de 2816, 128 expertos enrutados con 8 activos y una longitud de contexto de 262144 tokens. Acepta texto, imágenes y vídeo como entrada. El repositorio contiene 10.794.915.406 parámetros en safetensors y ocupa 20,5 GB.

La particularidad de esta build es que los expertos enrutados se almacenan como tensores con codificación trellis (formatos `.trellis`, `.suh`, `.svh`), lo que requiere un decodificador específico. Por ello no funciona en `mlx-lm`, `mlx-vlm`, `transformers` ni vLLM: solo se ejecuta en R.E.V.I.S. v1.3.4 o superior, cuyo motor de inferencia incorpora los kernels necesarios. Incluye además drafters de decodificación especulativa (MTP y DFlash) empaquetados junto al modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Gemma 4), 30 capas, hidden size 2816, 128 expertos enrutados con 8 activos |
| Parámetros totales | 10.794.915.406 (safetensors); modelo base 26B A4B |
| Parámetros activos | 4B (según denominación A4B del modelo base) |
| Longitud de contexto | 262144 tokens |
| Tipos de cuantización | Q5T: expertos enrutados K5 (trellis 5 bits) + denso N8 (8-bit affine, group size 64); routers y torre de visión en BF16; KV cache 8-bit en runtime |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (core + 6 shards de expertos con codificación trellis); drafters en safetensors Q8 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 30 capas y 128 expertos enrutados de los que se activan 8 por token, con un tamaño oculto de 2816. La arquitectura es multimodal: incorpora una torre de visión y una proyección multimodal que se mantienen en BF16 en esta cuantización, y acepta texto, imágenes y vídeo como entrada.

Esta build no aplica entrenamiento de ningún tipo: es una cuantización data-free del checkpoint oficial `google/gemma-4-26B-A4B-it` (revisión `462a98a12e28e2cbcfccaf78fe41e3e50235e6ae`). La receta Q5T es fija y no depende de datos de evaluación: los expertos enrutados se codifican como trellis de 16x16 tiles con 5 bits por peso, codebook MCG, rotación Hadamard de 128 puntos y vectores de signo por canal; el resto de capas lineales (proyecciones de atención, MLP denso y embeddings, con LM head atado) se cuantizan a 8 bits affine con group size 64 mediante `mx.quantize`. Los routers, normas, escalares de capa y la torre de visión se conservan en BF16 porque la selección top-k de expertos es una decisión discontinua que no admite cuantización. No se empleó conjunto de calibración, redondeo Hessian, matriz de importancia ni quantización-aware training.

La build incluye drafters de decodificación especulativa: un drafter MTP `Draft-Q8` con su `ProposalHead` y un drafter de bloques `DFlash-Q8`, que suman 1,11 GB en total. El tokenizador es el publicado por Google más 70 piezas de etiquetas HTML (ids 168-237) procedentes del tokenizador SentencePiece de referencia, añadidas como tokens especiales desactivados.

## Capacidades

- Generación de texto y razonamiento multimodal: acepta texto, imágenes y vídeo como entrada (pipeline image-text-to-text).
- Procesamiento de imágenes y vídeo mediante torre de visión en BF16 y proyección multimodal.
- Conversación multi-turno con contexto de hasta 262144 tokens.
- Decodificación especulativa integrada mediante drafters MTP y DFlash, orientada a reducir latencia en Apple silicon.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: el modelo está diseñado para R.E.V.I.S., un sistema multiagente, aunque la model card no detalla capacidades específicas de agentes.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Agentes locales en Mac: el modelo se ejecuta íntegramente en local dentro de R.E.V.I.S. v1.3.4 o superior, lo que permite construir flujos multiagente sin enviar datos a la nube, aprovechando la cuantización Q5T para ajustarse a la memoria unificada de Apple silicon.
- Análisis de documentos con imágenes: gracias a la torre de visión y a los 262144 tokens de contexto, puede procesar capturas, diagramas o páginas escaneadas junto con texto largo en una sola pasada.
- Asistentes conversacionales de contexto largo: la ventana de 262144 tokens permite mantener conversaciones multi-turno con historiales extensos o documentos de referencia completos sin truncar.
- Procesamiento de vídeo para descripción y resumen: la entrada de vídeo del modelo base permite generar descripciones o extraer información de clips dentro de pipelines locales.
- Inferencia de baja latencia en Apple silicon: los drafters MTP y DFlash empaquetados permiten decodificación especulativa, adecuada para aplicaciones interactivas donde la latencia percibida es crítica.
- Investigación en cuantización trellis: el formato Q5T con expertos codificados en trellis y decodificador propio sirve como caso de estudio para evaluar técnicas de compresión data-free en modelos MoE multimodales.
- Despliegue de un asistente multimodal privado: al no requerir conexión externa y distribuirse bajo Apache 2.0, encaja en entornos con requisitos de privacidad donde no se permite el envío de imágenes o texto a servicios de terceros.

## Benchmarks y rendimiento

La model card indica que se publicarán comparativas con cuantización affine ordinaria tras una remedición, pero la información disponible está truncada y no incluye cifras concretas. Los números que se lleguen a publicar corresponden a arneses de investigación en GPU que decodifican los códigos de peso de esta familia, no al motor de R.E.V.I.S.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos ocupan 19,36 GB decimales (18,0 GiB); los drafters añaden 1,11 GB. Con KV cache de 8 bits en runtime, el consumo total supera los 20 GB, por lo que se requiere memoria unificada de al menos 24 GB y preferiblemente 32 GB o más para contextos largos.
- GPU recomendadas: el modelo está diseñado para Apple silicon (memoria unificada); no se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no se especifica; el formato trellis solo se decodifica en el motor de R.E.V.I.S., por lo que las GPU consumer convencionales no son una vía soportada.
- Opciones de despliegue: exclusivamente R.E.V.I.S. v1.3.4 o superior. No es compatible con vLLM, llama.cpp, Ollama, TGI, `transformers`, `mlx-lm` ni `mlx-vlm`.
- Latencia y throughput: no disponibles. La presencia de drafters de decodificación especulativa sugiere un enfoque en reducir latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mavis-ai/Gemma4-26B-MoE-Q5T | 10,79B en safetensors (base 26B A4B) | 262144 | Texto, imagen, vídeo | Apache 2.0 | Solo R.E.V.I.S. v1.3.4+ |
| google/gemma-4-26B-A4B-it (base) | 26B A4B | 262144 | Texto, imagen, vídeo | Apache 2.0 (licencia Gemma 4) | `transformers`, ecosistema estándar |
| Formatos Q4T / Q3T de la misma familia | Según formato | 262144 | Texto, imagen, vídeo | Apache 2.0 | Solo R.E.V.I.S. v1.3.4+ |

La comparativa con alternativas de otros fabricantes no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: los expertos en trellis requieren kernels específicos; el modelo no funciona en `mlx-lm`, `mlx-vlm`, `transformers` ni vLLM, lo que limita su portabilidad y lo ata al motor de R.E.V.I.S.
- Dependencia de un runtime propietario: el motor de inferencia que decodifica el formato trellis forma parte de R.E.V.I.S., un producto de mavis-ai, lo que condiciona el mantenimiento y la reproducibilidad a largo plazo.
- Verificación de forward incompleta: el manifiesto del conversor registra `runtime_forward_verified: false`; la conversión verificó los pesos efectivos, no una pasada forward completa en el motor.
- Cuantización data-free: al no usar calibración, la degradación respecto a BF16 no está caracterizada en la información disponible, y las comparativas con cuantización affine están pendientes de remedición.
- Riesgo de alucinación: no cuantificado en la información disponible, pero aplicable a cualquier modelo generativo multimodal; conviene validar salidas en producción.
- Sesgos: no documentados en la información proporcionada.
- Idiomas: no se especifica la cobertura lingüística; no asumir soporte multilingüe sin verificación.
- Licencia: se redistribuye bajo Apache 2.0, pero el modelo base remite a la licencia de Gemma 4 de Google (`license_link`); conviene revisar los términos del modelo original para uso comercial.
- Tokenizador modificado: se añadieron 70 piezas de etiquetas HTML al tokenizador publicado, lo que altera la tokenización respecto al original para esos fragmentos.
- Advertencia de titularidad: mavis-ai declara no tener derechos sobre el modelo; todos los derechos del modelo subyacente pertenecen a sus autores originales.

## Enlaces

- Hugging Face: https://huggingface.co/mavis-ai/Gemma4-26B-MoE-Q5T
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- X de mavis-ai: https://x.com/mavis_ai_jp
- Paper referenciado (arXiv:2602.06036): no disponible como enlace directo en la información proporcionada
- Paper referenciado (arXiv:2607.02770): no disponible como enlace directo en la información proporcionada
