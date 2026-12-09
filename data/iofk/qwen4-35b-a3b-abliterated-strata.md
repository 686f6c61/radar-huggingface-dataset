# iofk/Qwen4-35B-A3B-abliterated-Strata

## Resumen

Qwen4-35B-A3B-abliterated-Strata es una versión "abliterated" (sin los mecanismos de rechazo del modelo original) del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario iofk. Se distribuye en formato nativo `.strata` v1.2 mediante una técnica de "tensor transplant" que modifica in situ únicamente un subconjunto de tensores del modelo oficial, preservando el resto byte a byte. El modelo base es un MoE de 35B parámetros totales con aproximadamente 3B activos por token, e incorpora visión, decodificación especulativa multi-token (MTP) y mecanismos de atención con contexto largo.

La relevancia de esta ficha es doble: por un lado, documenta un caso de censura quirúrgica de un modelo multimodal de gran tamaño orientado a red-teaming y generación sin restricciones; por otro, ilustra el ecosistema emergente de formatos de cuantización propietarios (Strata, con bloques FWHT-128 S8_K a S1.5) que compiten con GGUF. El autor advierte explícitamente de que el formato `.strata` nativo tiene un rendimiento de prefill notablemente inferior a GGUF en algunas plataformas, por lo que recomienda su release paralela en GGUF dinámico de Unsloth.

El modelo se publica bajo licencia Apache 2.0, soporta inglés y chino, y está pensado para pipelines image-text-to-text. No se han publicado resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con visión, MTP y mecanismo Loop; formato nativo `.strata` v1.2 |
| Parametros totales | 20.480.395.008 (dato real de safetensors); la model card describe 35B totales / 3B activos + 20.5B PLE por capa |
| Parametros activos | Aproximadamente 3B por token (según model card) |
| Longitud de contexto | Hasta 1M tokens (según referencias a "Strata Vision/MTP/1M" en la model card) |
| Tipos de cuantizacion | Bloques nativos FWHT-128: S8_K, S6_K, S5_K, S4_K, S2_E8P, S1.5; release paralela UD-GGUF con 8 niveles (UD-IQ2_XS a UD-Q8_K_XL) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` nativo (repo de 97.3 GB); releases paralelas en GGUF (UD-GGUF, GSQ-RCO-GGUF) y Basalt NVFP4 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture-of-experts con 35B parámetros totales y aproximadamente 3B activos por token, al que se añaden tres componentes destacables: un módulo de visión (pipeline image-text-to-text), decodificación especulativa multi-token (MTP) y un mecanismo denominado "Loop". La model card menciona además 20.5B de parámetros PLE (probablemente "per-layer embeddings" o n-gram embeddings por capa), lo que explicaría la discrepancia entre los 35B nominales y los 20.48B reales medidos en safetensors.

La intervención de abliteration se aplica mediante un "tensor transplant" in situ bajo la receta bloqueada P3: se modifican únicamente 52 tensores densos ("dense writers") y 6.656 bloques `down_proj` de expertos enrutados en las capas L8–L33. El resto del modelo (842 de 894 tensores del tronco, 3.584 expertos no objetivo y todos los ficheros complementarios) permanece byte-idéntico al oficial. Los tensores modificados se re-codifican en bloques FWHT-128 nativos preservando las escalas de suavizado WSP por experto byte a byte. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento multi-paso, con soporte de modo "thinking" (etiquetas think) según los tags de la model card.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), útil para tareas de visión-lenguaje.
- Generación de código y matemáticas, aunque sin benchmarks publicados que lo confirmen.
- Soporte de contexto largo de hasta 1M tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Decodificación especulativa multi-token (MTP) para acelerar la inferencia.
- Capacidades multilingües limitadas a inglés y chino.
- Modelo "abliterated" y "uncensored": responde sin los rechazos del modelo base, orientado a red-teaming.
- Compatibilidad con tool calling y function calling: no confirmado explícitamente en la información disponible.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo, al estar abliterated, permite generar respuestas que el modelo base rechazaría, lo que lo hace útil para probar filtros y clasificadores de seguridad en pipelines de moderación.
- Investigación sobre alineación y censura: comparar las respuestas del modelo abliterated con las del Qwen4-35B-A3B original permite estudiar qué direcciones del espacio de activaciones codifican el rechazo.
- Procesamiento de documentos largos con imagen: gracias al contexto de hasta 1M tokens y al módulo de visión, se puede usar para analizar informes escaneados, contratos o expedientes con figuras y tablas.
- Asistencia técnica en inglés y chino: conversaciones multi-turno con contexto largo para soporte especializado en entornos donde solo se requieren esos dos idiomas.
- Generación de código en pipelines de CI/CD: aunque no hay benchmarks, el tamaño (3B activos) permite desplegarlo en GPUs de gama alta para autocompletado y revisión de código, con la cautela de que el modo abliterated puede producir código inseguro.
- Investigación multimodal: experimentos de image-text-to-text con un modelo de 35B que cabe en una sola GPU de 80 GB en cuantización de 8 bits.
- Despliegue en local con llama.cpp u Ollama: la release UD-GGUF permite ejecutar el modelo en estaciones de trabajo con GPUs consumer de 24 GB en cuantizaciones bajas (IQ2_XS, IQ3_XXS).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo nativo `.strata` ocupa 97.3 GB, por lo que en BF16 requiere al menos 2×80 GB o una H100 de 80 GB en cuantización de 8 bits. La release GSQ-RCO-GGUF permite ejecutarlo con 12–16 GB de VRAM en `IQ3_XXS` e `IQ2_S`.
- GPUs recomendadas: H100 80 GB, A100 80 GB, A100 40 GB (en cuantizaciones de 4–5 bits), RTX 4090 24 GB (en cuantizaciones bajas de la release GGUF).
- Cabe en GPU consumer: sí, en RTX 4090/3090 con cuantizaciones IQ2/IQ3 de la release UD-GGUF o GSQ-RCO-GGUF; no en BF16.
- Opciones de despliegue: llama.cpp (modo GGUF y modo Strata GGUF), motor Strata nativo, y presumiblemente vLLM/TGI para el modelo base (no confirmado para el formato `.strata`). La model card recomienda explícitamente la release UD-GGUF para uso en llama.cpp por el bajo rendimiento de prefill del formato `.strata` nativo.
- Latencia y throughput: no disponibles. La model card advierte de que el prefill en `.strata` nativo es "notablemente más lento" que en GGUF en algunas plataformas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-Strata (este) | 35B totales / ~3B activos | 1M | Apache 2.0 | `.strata`, GGUF, NVFP4 | Abliterated, visión, MTP |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | 1M | Apache 2.0 | safetensors | Modelo original con rechazos |
| strata-engine/Qwen4-35B-A3B-Strata | 35B totales / ~3B activos | 1M | Apache 2.0 | `.strata` | Versión oficial en formato Strata |
| Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / ~3B activos | 1M | Apache 2.0 | GGUF (8 niveles) | Misma receta P3, formato GGUF |

## Limitaciones y advertencias

- El proceso de abliteration elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido dañino, ilegal o inseguro; no debe desplegarse en producción orientada a usuarios finales sin capas adicionales de moderación.
- Riesgo elevado de alucinación, especialmente en el modo "thinking" y en contextos largos; no hay benchmarks que cuantifiquen su fiabilidad.
- Solo soporta inglés y chino; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- El formato `.strata` nativo tiene un rendimiento de prefill notablemente inferior a GGUF en algunas plataformas, según advierte el propio autor; se recomienda la release UD-GGUF para producción.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo abliterated ni sobre la calidad de la cuantización.
- Discrepancia entre los 35B nominales de la model card y los 20.48B reales de safetensors; conviene verificar el conteo real antes de dimensionar hardware.
- El modelo tiene 0 descargas y 1 like en el momento de la ficha, lo que indica que no ha sido validado por la comunidad.
- No se especifican los datos de entrenamiento ni si hubo RLHF/DPO, lo que dificulta evaluar sesgos heredados del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/iofk/Qwen4-35B-A3B-abliterated-Strata
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión Strata oficial: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- Release UD-GGUF: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Release GSQ-RCO-GGUF: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Release Basalt NVFP4: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- README en chino: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata/blob/main/README.zh-CN.md
