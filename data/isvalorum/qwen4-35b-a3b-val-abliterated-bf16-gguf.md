# IsValorum/Qwen4-35B-A3B-VAL-Abliterated-BF16-GGUF

## Resumen

Qwen4-35B-A3B-VAL-Abliterated-BF16-GGUF es una distribución cuantizada en formato GGUF del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario IsValorum bajo licencia Apache 2.0. Se trata de un artefacto de referencia en precisión BF16 (882 tensores, 40 bloques, sin MTP) pensado como base para generar cuantizaciones de menor tamaño dentro de la familia VAL-APEX del mismo autor. El pipeline declarado es image-text-to-text, lo que indica que el modelo base conserva capacidades de visión y lenguaje.

El rasgo diferencial de esta publicación es la aplicación de una ablación direccional ("abliteration") mediante el motor Heretic, que modifica quirúrgicamente el flujo residual nativo en BF16 antes de exportar a GGUF. Según la model card, esto reduce las negativas del modelo a aproximadamente un 80% de cumplimiento, con una divergencia KL de 0,1515 respecto al original. La intervención se limita a `attn.o_proj` y `linear_attn.out_proj` (pico 2,07, suelo 1,07), dejando intactos los 256 expertos enrutados, las hiperconexiones, los embeddings `ple`/NGRAM, los estados SSM de DeltaNet y los routers.

El modelo base Qwen4-35B-A3B tiene 55.518.065.792 parámetros totales según safetensors, con una arquitectura que combina atención lineal (DeltaNet SSM) y MoE con 256 expertos enrutados, lo que sugiere un diseño híbrido orientado a eficiencia en inferencia. El repositorio ocupa 111,1 GB y acumula 13.068 descargas, lo que refleja interés práctico pese a su tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención lineal (DeltaNet SSM) y MoE de 256 expertos enrutados; hiperconexiones (`hc_*`) y embeddings `ple`/NGRAM |
| Parametros totales | 55.518.065.792 |
| Parametros activos | no disponible (MoE, número de expertos activos no especificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (artefacto de referencia); el autor publica tiers derivados MiniPlus V3, NanoPlus V3 y MicroPlus V3 en versiones base y abliteradas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (882 tensores, 40 bloques, sin MTP) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina capas de atención lineal basadas en DeltaNet SSM con capas de mezcla de expertos (MoE) de 256 expertos enrutados, además de hiperconexiones y embeddings NGRAM. El artefacto publicado conserva esta estructura en BF16 nativo antes de la exportación a GGUF, con 40 bloques y 882 tensores, y sin incluir la cabeza MTP (multi-token prediction) del modelo original.

El proceso de abliteración se realizó con el motor Heretic, descrito como un modificador quirúrgico conservador del flujo residual. La intervención se aplicó sobre `attn.o_proj` y `linear_attn.out_proj` con un pico de 2,07 y un suelo de 1,07, mientras que `mlp.down_proj` quedó en el rango 0,01–0,06. Los 256 expertos enrutados, las hiperconexiones `hc_*`, los embeddings `ple`/NGRAM, los estados SSM de DeltaNet y los routers no fueron modificados. Se aplicó normalización de filas completa (`full`) y ortogonalización de la dirección de ablación. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF o DPO del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno, según la etiqueta `conversational` del repositorio.
- Procesamiento de imagen y texto de forma conjunta (pipeline `image-text-to-text`), lo que implica capacidades de visión y comprensión multimodal.
- Razonamiento y generación de código heredados del modelo base Qwen4, aunque no se detallan en la model card.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explícitamente.
- Capacidades multilingües: no disponibles.
- Modo de pensamiento (thinking): no confirmado; la model card no menciona etiquetas think.
- Cumplimiento reforzado: la abliteración eleva la tasa de no negativa a aproximadamente el 80% (`KeywordRate`), con un 20,0% de aciertos residuales de palabras clave frente al 75,0% de la línea base.

## Casos de uso

- Investigación sobre alineación y seguridad: el artefacto permite estudiar el efecto de la ablación direccional sobre el comportamiento de negativa en un modelo multimodal de 55B, comparando la versión abliterada con el BF16 original de Qwen.
- Generación de cuantizaciones derivadas: al ser un artefacto de referencia BF16, sirve como base para producir tiers GGUF de menor tamaño (MiniPlus V3, NanoPlus V3, MicroPlus V3) y evaluar la degradación de calidad por cuantización.
- Evaluación de robustez multimodal: el pipeline image-text-to-text permite probar cómo afecta la abliteración a tareas de descripción de imágenes o razonamiento visual en un modelo híbrido SSM/MoE.
- Despliegue local con llama.cpp: al estar en formato GGUF, puede cargarse en llama.cpp y en entornos compatibles con endpoints, útil para pruebas de inferencia en hardware con suficiente memoria.
- Análisis de divergencia distribucional: la KL de 0,1515 respecto al original permite usar el modelo en estudios de drift de comportamiento tras intervenciones quirúrgicas en el flujo residual.
- Benchmarking de arquitecturas híbridas: sirve para medir throughput y latencia de un MoE de 256 expertos con atención lineal DeltaNet en comparación con transformers densos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas del proceso de abliteración: `KeywordRate` de ~80% de no negativa (20,0% de aciertos residuales frente al 75,0% de línea base), `KLDivergence` de 0,1515 y pico quirúrgico de 2,07 en `attn.o_proj`/`linear_attn.out_proj`.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el archivo pesa 111.092.612.416 bytes (~103,46 GiB), por lo que requiere al menos ~104 GiB de memoria para cargar los pesos, más overhead de contexto y activaciones.
- GPU recomendadas para BF16: configuraciones multi-GPU con A100 80GB, H100 80GB o superiores; no cabe en una sola GPU consumer.
- GPU consumer: no cabe en RTX 4090 (24 GB) ni en GPUs de 48 GB en BF16. Para uso en consumer sería necesario recurrir a los tiers cuantizados derivados (MiniPlus V3 14,17 GiB, NanoPlus V3 11,40 GiB, MicroPlus V3 9,87 GiB), que sí podrían caber en GPUs de 16–24 GB según el tier.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), endpoints compatibles según la etiqueta `endpoints_compatible`; vLLM, TGI u Ollama no están confirmados para este artefacto concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-VAL-Abliterated-BF16 (este) | 55.518.065.792 | no disponible | Apache 2.0 | GGUF BF16 | Abliterado con Heretic, ~80% no negativa, KL 0,1515 |
| Qwen/Qwen4-35B-A3B (base) | 55.518.065.792 | no disponible | Apache 2.0 | safetensors | Modelo original sin ablación, referencia de comportamiento |
| Qwen4-35B-A3B VAL-APEX MiniPlus V3 | no disponible | no disponible | Apache 2.0 | GGUF | Tier cuantizado de 14,17 GiB, apto para GPUs de 16–24 GB |
| Qwen4-35B-A3B VAL-APEX MicroPlus V3 | no disponible | no disponible | Apache 2.0 | GGUF | Tier cuantizado de 9,87 GiB, el más ligero de la familia |

## Limitaciones y advertencias

- La abliteración elimina parcialmente los mecanismos de negativa, lo que puede aumentar la probabilidad de generar contenido dañino, sesgado o inapropiado en producción; no es apto para despliegues sin filtros adicionales.
- La divergencia KL de 0,1515 respecto al modelo original implica un cambio medible en la distribución de salidas que puede afectar a la calidad en tareas sensibles.
- No se dispone de información sobre sesgos conocidos, idiomas soportados ni evaluación de alucinación del modelo base ni del artefacto.
- El tamaño de 111 GB en BF16 limita su uso a infraestructura con múltiples GPUs de alta gama; para entornos con menos memoria deben usarse los tiers cuantizados derivados, con la consiguiente pérdida de precisión.
- La licencia Apache 2.0 permite uso comercial, pero el autor remite a la model card del modelo base para los términos completos de uso; conviene verificar las condiciones de Qwen/Qwen4-35B-A3B.
- El artefacto no incluye la cabeza MTP del modelo original, por lo que no se beneficia de decodificación especulativa nativa.
- No se adjunta mapa de tensores en este repositorio; los mapas solo se publican con los tiers cuantizados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-Abliterated-BF16-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tier MiniPlus V3 base: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-GGUF
- Tier MiniPlus V3 abliterado: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-Abliterated-GGUF
- Tier NanoPlus V3 base: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-GGUF
- Tier NanoPlus V3 abliterado: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-Abliterated-GGUF
- Tier MicroPlus V3 base: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-GGUF
- Tier MicroPlus V3 abliterado: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-Abliterated-GGUF
- Fuente abliterada BF16 referenciada: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-Abliterated-BF16-GGUF
