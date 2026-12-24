# Honkware/Muse-Glimmer-1.5-30B-exl3-HQ-4.00bpw

## Resumen

Muse-Glimmer-1.5-30B-exl3-HQ-4.00bpw es una cuantización de 4 bits del modelo fundacional multimodal Muse-Glimmer-1.5-30B, publicado por el usuario Honkware bajo el formato EXL3 de ExLlamaV3. El modelo original lo desarrolla meta-models y procesa entradas de texto e imagen (pipeline image-text-to-text), con una ventana de contexto declarada de hasta 1 millón de tokens. El objetivo de esta publicación es ofrecer una variante de 4,00 bits por peso que reduzca la demanda de VRAM a aproximadamente 12,7 GiB, frente a los 50,5 GiB de la referencia BF16, sin renunciar en exceso a la fidelidad de la distribución de salida.

Técnicamente el paquete utiliza el método HonkQuant (`honkquant_v1`) sobre el códec EXL3 (`mul1`), con un promedio de 4,01 bpw en las capas del transformador, 6,00 bpw en el `lm_head` y la torre de visión, y embeddings en BF16. La cuantización se calibra con 128 muestras de 4.096 tokens de dominios variados y balanceo de escalas en FP16. La relevancia de esta ficha radica en que el modelo puede ejecutarse en GPU de consumo de gama alta (por ejemplo, RTX 4090 de 24 GB) manteniendo un contexto largo y capacidad multimodal.

La licencia del repositorio es Apache-2.0, pero el autor indica explícitamente que el uso y la licencia siguen los del modelo base `meta-models/Muse-Glimmer-1.5-30B`; la cuantización no añade restricciones adicionales. La información disponible se limita a la model card del repositorio, por lo que varios datos de entrenamiento y arquitectura del modelo original no están disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer multimodal texto-imagen; detalles internos no publicados en la informacion disponible) |
| Parametros totales | 8.876.366.208 segun metadatos del Hub (el nombre comercial indica 30B; discrepancia no aclarada en la informacion disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1M tokens segun la model card |
| Tipos de cuantizacion | EXL3, 4.00 bpw (promedio 4.01 bpw en capas, 6.00 bpw en `lm_head` y vision, embeddings BF16) |
| Idiomas soportados | en |
| Licencia | apache-2.0 (el autor remite a la licencia de `meta-models/Muse-Glimmer-1.5-30B`) |
| Formato de pesos | safetensors con cuantizacion EXL3 (libreria exllamav3) |
| Metodo de cuantizacion | HonkQuant (`honkquant_v1`), codebook `mul1` |
| Tamano del repo | 17.8 GB |
| VRAM estimada | 12.7 GiB (inferencia) |
| Pipeline | image-text-to-text |
| Variante de pesos | exl3, 4-bit, base_model:quantized |

## Arquitectura y entrenamiento

La información disponible no describe en detalle la arquitectura interna del modelo base. Se sabe que es un modelo multimodal texto-imagen con pipeline `image-text-to-text`, con atención completa en las capas cuantizadas, MLP denso y una ventana de contexto declarada de 1 millón de tokens. El repositorio cuantizado contiene 260 tensores de atención completa (rango 4.0-5.0 bpw, media 4.25), 156 tensores de MLP denso (rango 3.5-5.0 bpw, media 3.95) y un `lm_head` a 6.00 bpw. Los embeddings se mantienen en BF16 y el autor indica que el códec es `mul1` sin modificaciones sobre el stock de `exllamav3`.

En cuanto al entrenamiento del modelo base, la model card no publica número de tokens, composición del dataset ni si se aplicó RLHF/DPO, por lo que esos datos se consideran no disponibles. La innovación técnica de esta publicación no reside en el modelo sino en el proceso de cuantización: calibración multi-dominio con 128 muestras de 4.096 tokens, balanceo de escalas en FP16 y una receta de construcción denominada HonkQuant. La evaluación de fidelidad se realizó con `exllamav3/eval/qbench.py` sobre `wikitext-2-raw-v1` (32 secuencias de 2.048 tokens), además de evaluaciones a 2K, 16K y HumanEval.

## Capacidades

- Generación de texto multimodal: acepta entradas de texto e imagen (pipeline image-text-to-text).
- Razonamiento y conversación multi-turno: soporta el modo conversacional declarado en los tags.
- Ventana de contexto de 1 millón de tokens, apta para documentos extensos y conversaciones largas.
- Decodificación especulativa DFlash-2 mediante TabbyAPI (servidor OpenAI-compatible).
- Inferencia directa a través de ExLlamaV3 (`exllamav3 >= 1.6.8`) y text-generation-webui (loader ExLlamaV3).
- Capacidad de generación de código: HumanEval en BF16 78.8 % y 77.5 % con esta cuantización, según las cifras de la model card.
- KV cache cuantizada: métricas publicadas para Q6_6 y Q4_4.
- Idiomas: inglés únicamente (tag `en` y lista de idiomas `en`).
- Tool calling / function calling: no se indica en la información disponible.
- Modo thinking o etiquetas think: no se indica en la información disponible.
- Audio: no disponible.

## Casos de uso

- Asistente multimodal en estación local: el modelo puede procesar capturas de pantalla o fotografías junto a texto gracias al pipeline image-text-to-text, y cabe en una GPU de 24 GB con 12,7 GiB de VRAM en este formato cuantizado, lo que permite despliegue en escritorio sin servicio en la nube.
- Análisis de documentos largos con imágenes intercaladas: la ventana de 1M tokens permite ingerir manuales, informes o expedientes completos con ilustraciones, manteniendo la coherencia del discurso a lo largo de todo el contexto.
- Generación de código asistida con contexto extenso: HumanEval del 77,5 % sugiere utilidad práctica en tareas de programación; integrado vía TabbyAPI con API OpenAI-compatible puede utilizarse en asistentes de editor con base de código completa en contexto.
- Servidor conversacional local con API OpenAI-compatible: TabbyAPI expone un servidor HTTP compatible con la API de OpenAI y soporta decodificación especulativa DFlash-2, lo que simplifica la integración en aplicaciones existentes sin reescribir clientes.
- Chat local mediante text-generation-webui: sirve como interfaz de chat con el loader stock de ExLlamaV3, útil para pruebas de calidad y comparación con el modelo BF16 de referencia.
- Evaluación en pipelines de investigación: la variante cuantizada permite realizar inferencias sobre HumanEval, WikiText-2 y benchmarks de código con menor coste de VRAM que la referencia BF16 de 50,5 GiB.
- Despliegue en entornos con GPU de gama alta pero no de centro de datos: la reducción de 50,5 GiB a 12,7 GiB permite ejecutar el modelo en RTX 4090 (24 GB), RTX A6000 (48 GB) o L40S (48 GB) con margen amplio para el KV cache.

## Benchmarks y rendimiento

Datos de la model card. La columna `KLD` se mide frente a la referencia BF16 en WikiText-2; PPL corresponde a WikiText-2.

| Variante | VRAM | Mean KLD | Med KLD | p99 KLD | PPL (Δ) |
|---|---:|---:|---:|---:|---:|
| BF16 (ref) | 50.5 GiB | - | - | - | 6.56 |
| HonkQuant 4.00 (este repo) | 12.7 GiB | 0.0152 | 0.0045 | 0.2040 | 6.61 (+0.73%) |
| Official NVFP4 | 16.2 GiB | 0.0321 | 0.0126 | 0.3578 | 6.69 (+1.86%) |

| Variante | 2K Top-1 | KV Q6_6 KL | KV Q4_4 KL |
|---|---:|---:|---:|
| BF16 (ref) | 100.0% | - | - |
| HonkQuant 4.00 | 97.9% | 0.0048 | 0.0062 |
| Official NVFP4 | 96.6% | 0.0135 | 0.0148 |

| Variante | qbench p90 KLD | 16K Mean KL | 16K Top-1 | HumanEval (greedy) |
|---|---:|---:|---:|---:|
| BF16 (ref) | - | - | 100.0% | 78.8% |
| HonkQuant 4.00 | 0.0295 | 0.0139 | 95.4% | 77.5% |
| Official NVFP4 | 0.0681 | 0.0303 | 93.3% | 76.3% |

Benchmarks adicionales (MMLU, GSM8K y similares) no están disponibles en la información consultada.

## Requisitos de hardware

- VRAM estimada: 12,7 GiB para pesos en modo inferencia, según la model card. La cifra corresponde a la variante 4.00 bpw; se debe añadir el KV cache, cuyo tamaño crece con el contexto (no se cuantifica en la información disponible).
- GPU recomendadas: RTX 4090 (24 GB) para uso local con margen; RTX A6000 o L40S (48 GB) para contextos largos o mayor concurrencia; A100/H100 si se necesitan múltiples sesiones simultáneas o despliegue en servidor.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con holgura para 12,7 GiB de pesos más el KV cache. No se indica compatibilidad con tarjetas de 16 GB o menos.
- Opciones de despliegue: TabbyAPI (servidor OpenAI-compatible con decodificación especulativa DFlash-2), text-generation-webui (loader ExLlamaV3), API directa de Python de ExLlamaV3 (>= 1.6.8). No es compatible con llama.cpp/Ollama, que requieren formato GGUF.
- Descarga: `hf download Honkware/Muse-Glimmer-1.5-30B-exl3-HQ-4.00bpw --local-dir ./Muse-Glimmer-1.5-30B-exl3-HQ-4.00bpw`; tamaño del repo 17,8 GB.
- Latencia y throughput: no disponibles en la información consultada.

## Comparativa con modelos similares

La información disponible solo permite comparar con la referencia BF16 y la cuantización NVFP4 del mismo modelo base. No se conocen modelos comparables externos dentro de la información proporcionada.

| Modelo / variante | Parametros | Contexto | Rendimiento (HumanEval) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (BF16, ref) | 8.876.366.208 (metadatos) | 1M | 78.8% (greedy) | apache-2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-NVFP4 | no disponible | 1M | 76.3% (greedy) | apache-2.0 | Hugging Face |
| HonkQuant 4.00 (esta ficha, EXL3) | 8.876.366.208 (metadatos) | 1M | 77.5% (greedy) | apache-2.0 | Hugging Face |

Comparativamente, esta variante obtiene menor PPL y menor KLD que NVFP4 en las métricas publicadas, a la vez que reduce la VRAM de 16,2 GiB a 12,7 GiB, con licencia y disponibilidad equivalentes.

## Limitaciones y advertencias

- Idiomas: solo inglés (`en`), por lo que el uso en castellano no está garantizado ni evaluado en la información disponible.
- Riesgo de alucinación: inherente a modelos generativos; las cifras de 16K Top-1 (95,4 % frente a 100 % del BF16) indican degradación medible en contextos muy largos.
- Discrepancia de tamaño: el nombre comercial indica 30B mientras que los metadatos del Hub reportan 8.876.366.208 parámetros; la información disponible no aclara esta diferencia.
- Licencia: aunque el repositorio declara apache-2.0, el autor remite a la licencia de `meta-models/Muse-Glimmer-1.5-30B` como la que rige el uso. Conviene revisar la licencia del modelo base antes de uso comercial.
- Formato propietario: EXL3 no es compatible con llama.cpp, Ollama ni GGUF; requiere ExLlamaV3, TabbyAPI o text-generation-webui.
- VRAM real: 12,7 GiB corresponde solo a los pesos; la ventana de 1M tokens implica un KV cache que puede superar la capacidad de GPU de consumo. No se facilitan medidas de KV cache en la información consultada.
- Calidad de cuantización: la degradación medida es pequeña en HumanEval (1,3 puntos porcentuales) y WikiText-2 (0,73 % en PPL), pero debe validarse con casos de uso concretos; los números provienen de la model card y no se han verificado de forma independiente.
- Descargas y adopción: el repositorio registra 36 descargas y 0 "likes" en el momento de la ficha, lo que indica escasa validación por la comunidad.
- Tool calling y capacidades de agente: no se especifican en la información disponible; no deben asumirse.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-HQ-4.00bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante NVFP4 oficial: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Colección HonkQuant: https://huggingface.co/collections/Honkware/honkquant-6b27a76180608db659ac8d97
- Repositorio de ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
- HonkQuant: https://github.com/Honkware/honkquant
