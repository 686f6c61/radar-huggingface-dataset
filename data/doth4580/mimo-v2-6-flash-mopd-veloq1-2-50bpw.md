# doth4580/MiMo-V2.6-Flash-MOPD-VeloQ1-2.50bpw

## Resumen

MiMo-V2.6-Flash-MOPD-VeloQ1-2.50bpw es una cuantización de 2,50 bits por peso (bpw) del modelo XiaomiMiMo/MiMo-V2.6-Flash-MOPD, publicada por el usuario doth4580 bajo licencia MIT. El modelo base es un transformer de mezcla de expertos (MoE) de 311.000 millones de parámetros totales con 15.000 millones activos por token, 48 capas y una arquitectura híbrida de atención global y ventana deslizante (GA/SWA-128) con proyecciones asimétricas QK=192 y V=128, además de 256 expertos con top-8.

La relevancia de esta ficha radica en que reduce el repositorio a 4,9 GB mediante cuantización heterogénea RTAQ Asym-TFQ5 v5 aplicada únicamente a los expertos enrutados (capas L01 a L47), mientras que la columna vertebral no-MoE y los módulos de atención, visión, audio y embeddings de voz se conservan en la precisión nativa del modelo original (FP8 block-128, BF16 y FP32). Esto permite desplegar un modelo de 311B en hardware muy restringido, a costa de una degradación de calidad que no está documentada en la información disponible.

La model card no incluye datos sobre idiomas soportados, benchmarks, contexto efectivo tras la cuantización ni requisitos de hardware, por lo que varios apartados de esta ficha quedan marcados como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido GA/SWA-128, 48 capas, atención asimétrica QK=192 / V=128, 256 expertos top-8 |
| Parámetros totales | 311B (modelo base) |
| Parámetros activos | 15B (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | VeloQ1 2,50 bpw (RTAQ Asym-TFQ5 v5) en expertos enrutados; FP8 block-128 / BF16 / FP32 en el resto |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (repositorio de 4,9 GB; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 48 capas, 311B parámetros totales y 15B activos por token. Combina atención global con atención de ventana deslizante de 128 tokens (GA/SWA-128) y usa proyecciones asimétricas con dimensión QK=192 y V=128. Cada capa MoE dispone de 256 expertos con enrutamiento top-8.

La cuantización de doth4580 aplica RTAQ Asym-TFQ5 v5 de forma heterogénea sobre los expertos enrutados de las capas L01 a L47, con un promedio global de 2,50 bpw e incluye protección de terminación para el token ID 151668 asociado a las etiquetas think, además de CMPQ, JointQ y GHA. La columna vertebral no-MoE (atención, capas densas), los módulos `model.mtp.*`, `visual.*`, `audio_encoder.*` y `speech_embeddings.*` se mantienen en la precisión nativa del modelo original. No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento, heredadas del modelo base MiMo-V2.6-Flash-MOPD.
- Capacidades multimodales: el repositorio conserva los módulos `visual.*`, `audio_encoder.*` y `speech_embeddings.*` en precisión nativa, lo que sugiere soporte de visión, audio y voz, aunque la model card no detalla su funcionamiento tras la cuantización.
- Modo de razonamiento con etiquetas think, con protección específica del token de terminación (ID 151668) durante la cuantización.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Despliegue en hardware de consumo: con 4,9 GB de pesos, el modelo puede cargarse en GPUs de gama alta con 8-16 GB de VRAM, algo inviable con el modelo base de 311B en BF16.
- Experimentación e investigación en cuantización extrema: útil para evaluar el impacto de 2,50 bpw en un MoE de 311B con 15B activos.
- Prototipado de asistentes multimodales: al conservar los encoders de visión y audio en precisión nativa, permite probar pipelines de imagen y voz en entornos con recursos limitados.
- Razonamiento con modo think en local: la protección del token de terminación permite mantener la estructura de razonamiento aunque los expertos estén muy comprimidos.
- Evaluación comparativa de métodos de cuantización: sirve como referencia frente a otras cuantizaciones del mismo modelo base (VeloQ1 frente a GGUF, AWQ, etc.).
- Servicio de inferencia en edge o en máquinas sin GPU dedicada: el tamaño reducido facilita despliegues en CPU o en GPUs de bajo perfil, siempre que se acepte la pérdida de calidad no documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB solo para pesos (4,9 GB de repositorio), más overhead de KV cache y activaciones; el total depende del contexto y no está documentado.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cabría en GPUs consumer con 8 GB o más de VRAM (RTX 3060 8 GB, RTX 4060, RTX 4070, RTX 4090), aunque no hay confirmación del autor.
- Opciones de despliegue: no disponible; el formato de pesos no se especifica, por lo que no se puede confirmar compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiMo-V2.6-Flash-MOPD-VeloQ1-2.50bpw | 311B totales / 15B activos | no disponible | MIT | Hugging Face (0 descargas) |
| XiaomiMiMo/MiMo-V2.6-Flash-MOPD | 311B totales / 15B activos | no disponible | no disponible | Hugging Face (modelo base) |
| Otras cuantizaciones del mismo base | 311B totales / 15B activos | no disponible | MIT (según autor) | no disponible |

No se dispone de datos de rendimiento ni de otras cuantizaciones comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 2,50 bpw introduce degradación de calidad no cuantificada; no hay benchmarks que la midan.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria ni informes de uso.
- No se especifica el formato de pesos, lo que dificulta saber qué runtimes son compatibles.
- No se documentan idiomas soportados ni longitud de contexto tras la cuantización.
- Los módulos multimodales se conservan en precisión nativa, pero no se confirma que funcionen correctamente con los expertos cuantizados.
- Licencia MIT declarada por el autor de la cuantización; conviene verificar la licencia del modelo base antes de uso comercial.
- Riesgo de alucinación y sesgos del modelo base no documentados en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/doth4580/MiMo-V2.6-Flash-MOPD-VeloQ1-2.50bpw
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-MOPD
