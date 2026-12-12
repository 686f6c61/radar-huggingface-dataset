# mavis-ai/Gemma4-26B-ThinC-Q5T

## Resumen
Gemma4-26B-ThinC-Q5T es una cuantización sin datos (data-free) del fine-tune ThinkingCap gemma-4-26B-A4B-it de BottleCap AI, que a su vez deriva del modelo multimodal MoE Gemma 4 26B A4B de Google DeepMind. El pack lo distribuye mavis-ai para su plataforma R.E.V.I.S., un sistema operativo cognitivo local orientado a IA multiagente en Mac con Apple Silicon. No aporta entrenamiento nuevo: solo recomprime los pesos y empaqueta los drafters de decodificación especulativa del modelo original.

La arquitectura subyacente es un transformer MoE multimodal con 30 capas, tamaño oculto de 2816, 128 expertos enrutados (8 activos por token) y una ventana de contexto de 262 144 tokens. Acepta texto, imágenes y vídeo, y el fine-tune de BottleCap AI se centró en acortar la longitud del razonamiento del modelo. El pack Q5T almacena los expertos enrutados con codificación trellis de 5 bits y las capas densas, atención y embeddings en 8 bits afines con grupo 64, lo que reduce el peso a 19,36 GB.

Su relevancia es doble: por un lado, demuestra una ruta de cuantización agresiva sobre un MoE grande manteniendo routers, norma y torre de visión en BF16; por otro, el formato trellis exige kernels específicos y hoy solo funciona en el motor de inferencia integrado en R.E.V.I.S., no en mlx-lm, transformers ni vLLM. Es, por tanto, un artefacto muy especializado, atado a un runtime concreto.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Gemma 4 26B A4B): 30 capas, hidden size 2816, 128 expertos enrutados con 8 activos |
| Parametros totales | 10.794.915.406 (según safetensors del repo); la nomenclatura del modelo base indica 26B A4B |
| Parametros activos | 8 de 128 expertos enrutados por token (A4B en el nombre del modelo base) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q5T: expertos enrutados en 5 bits trellis (K5); MLP denso, atención y embeddings en 8 bits afines grupo 64 (N8); routers, torre de visión y proyección multimodal en BF16; KV cache en 8 bits en runtime |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con license_link a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (core + 6 shards de expertos trellis), más drafters MTP y DFlash en 8 bits afines |

## Arquitectura y entrenamiento
El modelo base es un transformer con mezcla de expertos (MoE) y capacidades multimodales: 30 capas, dimensión oculta 2816, 128 expertos enrutados con 8 activos por token, torre de visión y proyección multimodal. El fine-tune ThinkingCap de BottleCap AI, según su model card, modifica únicamente las capas lineales densas (las 115 proyecciones de atención y las 90 proyecciones de MLP denso); expertos enrutados, routers, normas, escalares de capa, embedding de tokens (LM head atado) y torre de visión son idénticos byte a byte a `google/gemma-4-26B-A4B-it`. El objetivo declarado del fine-tune es reducir la longitud del razonamiento.

Esta build de mavis-ai no aplica entrenamiento alguno: es una cuantización data-free (sin datos de calibración) del checkpoint de BottleCap AI, revisión `92b53c9b065d4710bbda9e5c84be751470386e7b`. Los expertos enrutados se almacenan como tensores con codificación trellis (`.trellis`, `.suh`, `.svh`) que requieren un cálculo de decodificación específico. El pack incluye los drafters de decodificación especulativa del modelo original: un drafter MTP en 8 bits (con ProposalHead) y un drafter de bloques DFlash en 8 bits, que suman 1,11 GB. El manifiesto del conversor registra `runtime_forward_verified: false`, es decir, la conversión verificó los pesos efectivos pero no una pasada forward completa en el motor.

## Capacidades
- Generación de texto conversacional y razonamiento con modo de pensamiento (el fine-tune acorta la longitud del razonamiento respecto al base).
- Entrada multimodal: texto, imágenes y vídeo, gracias a la torre de visión y la proyección multimodal conservadas en BF16.
- Procesamiento de contexto muy largo: hasta 262 144 tokens.
- Decodificación especulativa integrada mediante drafters MTP y DFlash, orientada a acelerar la generación en el runtime R.E.V.I.S.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: el pack está diseñado para R.E.V.I.S., un sistema multiagente local, aunque la model card no detalla capacidades agénticas específicas.
- Capacidades multilingües: no disponible.

## Casos de uso
- Asistentes locales multiagente en Mac con Apple Silicon: el pack está empaquetado para R.E.V.I.S., de modo que se usaría como modelo cognitivo local dentro de flujos de varios agentes que comparten contexto largo de hasta 262 144 tokens.
- Análisis de documentos e imágenes en local: al conservar la torre de visión en BF16, permite describir, extraer y razonar sobre capturas, diagramas o páginas escaneadas sin salir del equipo.
- Procesamiento de vídeo con contexto extenso: la entrada de vídeo junto con la ventana de 262 144 tokens permite resumir o consultar grabaciones largas en un único contexto.
- Razonamiento con presupuesto de tokens ajustado: el fine-tune ThinkingCap reduce los tokens de razonamiento (38,9 % de media según BottleCap AI), lo que resulta adecuado para entornos locales donde el throughput importa.
- Prototipado de pipelines de inferencia con decodificación especulativa: los drafters MTP y DFlash incluidos sirven para evaluar técnicas de aceleración sobre un MoE cuantizado.
- Investigación en cuantización trellis: el pack y sus manifiestos (`tcap-lineage.json`, `q4t_manifest.json`) permiten estudiar la recompresión de expertos MoE y la preservación byte a byte de routers y normas.
- Despliegue de privacidad estricta: al ejecutarse en local en el motor de R.E.V.I.S., encaja en escenarios donde los datos no pueden salir del dispositivo.

## Benchmarks y rendimiento
BottleCap AI reporta, según su model card y sin que mavis-ai los haya reproducido, una reducción media del 38,9 % de tokens de razonamiento (rango del 14 % al 69 % según benchmark) con una precisión media del 75,0 % frente al 75,2 % del modelo base. No se han publicado en la información disponible resultados de benchmarks por tarea (MMLU, HumanEval, GSM8K u otros) para este pack cuantizado.

| Metrica | ThinkingCap (fine-tune) | Gemma 4 26B A4B (base) |
|---|---|---|
| Tokens de razonamiento | -38,9 % de media (14 % a 69 % por benchmark) | referencia |
| Precision media | 75,0 % | 75,2 % |

## Requisitos de hardware
- Peso en disco: 19,36 GB decimales (18,0 GiB) más 1,11 GB de drafters; el repo completo ocupa 20,5 GB.
- VRAM/unified memory estimada: al menos los ~18 GiB de pesos más la KV cache en 8 bits; con contexto de 262 144 tokens la KV cache crece de forma significativa y exige equipos con memoria unificada amplia.
- GPU recomendadas: el pack está pensado para Apple Silicon (memoria unificada); no se documenta soporte en A100, H100 ni RTX 4090 porque el formato trellis no corre en vLLM, transformers ni mlx-lm.
- Cabe en GPU de consumo: no disponible para GPUs discretas; en Apple Silicon dependerá de la memoria unificada del chip, sin cifras publicadas.
- Opciones de despliegue: exclusivamente el motor de inferencia integrado en R.E.V.I.S.; no compatible con llama.cpp, Ollama, TGI, vLLM, mlx-lm ni mlx-vlm.
- Latencia y throughput: no disponibles; la decodificación especulativa con MTP y DFlash está orientada a mejorarlos, pero no se publican cifras.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma4-26B-ThinC-Q5T (este) | 10.794.915.406 en safetensors; base 26B A4B | 262.144 | Trellis Q5T, solo R.E.V.I.S. | Apache 2.0 | Hugging Face, runtime propietario |
| bottlecapai/ThinkingCap-gemma-4-26B-A4B-it | 26B A4B (MoE) | 262.144 | safetensors sin cuantizar | Apache 2.0 | Hugging Face |
| google/gemma-4-26B-A4B-it | 26B A4B (MoE) | 262.144 | safetensors | Licencia Gemma 4 | Hugging Face |

Frente al fine-tune original, este pack reduce el peso a 19,36 GB pero pierde portabilidad: el original se puede cargar en ecosistemas estándar, mientras que el Q5T queda atado a R.E.V.I.S. Frente al Gemma 4 base, hereda el recorte de razonamiento del fine-tune a costa de una precisión media ligeramente inferior (75,0 % frente a 75,2 % según BottleCap AI).

## Limitaciones y advertencias
- Compatibilidad restringida: los expertos trellis no funcionan en mlx-lm, mlx-vlm, transformers ni vLLM; solo en el motor de R.E.V.I.S., y la versión que soporta este pack no se indica en la model card.
- Verificación incompleta: el manifiesto del conversor marca `runtime_forward_verified: false`; no consta una pasada forward completa validada en el motor.
- Cuantización data-free: sin datos de calibración, el impacto en calidad por tarea no está medido ni publicado.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se documentan evaluaciones específicas de factualidad para este pack.
- Sesgos: no disponibles; no se publica análisis de sesgos del fine-tune ni del pack cuantizado.
- Idiomas: no se detalla la cobertura lingüística, lo que dificulta planificar despliegues multilingües.
- Licencia: Apache 2.0 para el pack, pero el modelo base remite a la licencia de Gemma 4 de Google; conviene revisar sus términos para uso comercial.
- Atribución: mavis-ai declara no ser propietario del modelo; los derechos quedan en BottleCap AI y Google, con cambios documentados en `NOTICE`.
- Madurez: 0 descargas y 0 likes en el momento de la ficha, creado en diciembre de 2026; sin evidencia de uso en producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/mavis-ai/Gemma4-26B-ThinC-Q5T
- Modelo base (fine-tune): https://huggingface.co/bottlecapai/ThinkingCap-gemma-4-26B-A4B-it
- Modelo original: https://huggingface.co/google/gemma-4-26B-A4B-it
- Pack Q5T previo de referencia: https://huggingface.co/mavis-ai/Gemma4-26B-MoE-Q5T
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- X de mavis-ai: https://x.com/mavis_ai_jp
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Paper referenciado (arxiv:2602.06036): https://arxiv.org/abs/2602.06036
- Paper referenciado (arxiv:2607.02770): https://arxiv.org/abs/2607.02770
