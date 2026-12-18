# L3Digital/OpenMed-Medical-27B-Preview-02-FP8-Block

## Resumen

OpenMed-Medical-27B-Preview-02-FP8-Block es una conversión independiente a FP8 del checkpoint OpenMed-Medical-27B-Preview-02, un ajuste fino en dominio médico de Qwen3.8-27B (27.781.427.952 parámetros) publicado por OpenMed. La conversión la realiza el usuario L3Digital y no está avalada ni revisada por OpenMed ni por el equipo de Qwen. El objetivo es reducir el peso en disco de 55,6 GB en FP16 a 30,9 GB (28,7 GiB en 18 shards safetensors), manteniendo intactas las capas sensibles en 16 bits.

El modelo base es un transformer con mecanismos de atención lineal gated-DeltaNet y una capa de multi-token prediction (MTP), orientado a razonamiento previo a la respuesta (etiquetas think) y a generación de texto conversacional en inglés. Está pensado como preview de investigación en el ámbito médico, no como herramienta clínica. Su relevancia práctica radica en que permite servir un modelo de 27B en GPUs con menos VRAM usando SGLang y el formato compressed-tensors, con cuantización dinámica de activaciones por token en grupos de 128 valores.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con atención gated-DeltaNet y capa de multi-token prediction (MTP); base Qwen3.8-27B |
| Parámetros totales | 27.781.427.952 |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FP8 e4m3 en bloques 128x128 con una escala por bloque (pesos); activaciones cuantizadas dinámicamente en grupos de 128 valores por token; 792 tensores mantenidos en 16 bits |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato compressed-tensors (18 shards, 30.866.862.744 bytes) |

## Arquitectura y entrenamiento

La arquitectura corresponde a Qwen3.8-27B, un transformer con proyecciones de atención gated-DeltaNet (tensores `in_proj_qkv`, `in_proj_z`, `out_proj`, además de `in_proj_a`, `in_proj_b`, `conv1d`, `A_log` y `dt_bias`) y una capa de multi-token prediction que incluye proyecciones de atención y MLP propias más una capa de fusión (`mtp.fc`). Sobre esa base, OpenMed aplica un ajuste fino en dominio médico; la model card describe Preview 02 como un preview de investigación experimental y recomienda empezar por esta variante entre las tres disponibles.

La conversión a FP8 se realizó con llm-compressor 0.15.0 mediante `model_free_ptq` con el esquema `FP8_BLOCK`, guardado en compressed-tensors 0.20.1. Se ejecutó en CPU sin datos de calibración. Se cuantizaron 407 tensores (proyecciones de atención, proyecciones gated-DeltaNet, proyecciones MLP y las proyecciones de atención y MLP de la capa MTP) y se mantuvieron en 16 bits 792 tensores: torre de visión y mergers, embeddings, `lm_head`, todas las normas, los tensores pequeños de gated-DeltaNet y `mtp.fc`. La lista exacta está en `quantization_config.ignore` de `config.json`. La verificación comprobó que los 1.199 tensores de origen están presentes, que las escalas son finitas y positivas con la forma de bloque correcta, que los 792 tensores en 16 bits son idénticos byte a byte al origen y que 42 tensores cuantizados muestreados deconvolucionan con un error relativo inferior al 2,6 % respecto a los pesos originales (error de reconstrucción de pesos, no de calidad de respuesta). No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés con razonamiento previo a la respuesta (etiquetas think).
- Razonamiento multi-paso y respuesta estructurada en dominio médico, según el propósito declarado del ajuste fino.
- Procesamiento de imagen mediante torre de visión y mergers, que se conservan en 16 bits en esta conversión.
- Decodificación especulativa opcional: la model card indica que se sirvió junto al drafter `incoai/Qwen3.8-27B-DFlash2`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según los metadatos del modelo.

## Casos de uso

- Despliegue de un asistente médico de investigación en servidores con VRAM limitada: la cuantización FP8 reduce el peso a 30,9 GB frente a 55,6 GB en FP16, lo que permite cargar el modelo en una única GPU de 40 GB o en configuraciones multi-GPU más económicas con SGLang.
- Evaluación comparativa de cuantizaciones: al mantener los 792 tensores sensibles byte a byte y publicar `SHA256SUMS`, el repositorio sirve para medir el impacto de FP8 en calidad de respuesta frente al checkpoint original en FP16.
- Generación de resúmenes y notas clínicas en inglés: el ajuste fino médico y el razonamiento previo a la respuesta son adecuados para tareas de síntesis de historiales en entornos de investigación, siempre con supervisión humana.
- Preguntas y respuestas sobre literatura médica: el modelo puede emplearse como base para pipelines RAG donde el contexto recuperado se inyecta en el prompt; la longitud de contexto no está documentada, por lo que debe validarse empíricamente.
- Prototipado de sistemas de triaje o apoyo a la decisión: como preview de investigación, es adecuado para generar borradores que un profesional revisa, no para decisiones autónomas.
- Servicio de inferencia con decodificación especulativa: combinado con el drafter DFlash2, puede reducir la latencia en entornos SGLang para cargas interactivas.
- Análisis de imágenes médicas en pipelines de investigación: la torre de visión en 16 bits permite experimentar con entradas multimodales sin pérdida de precisión en esa parte del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es el error relativo de reconstrucción de pesos (inferior al 2,6 % en 42 tensores muestreados), que no mide calidad de respuesta.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 31 GB solo para pesos en FP8; con caché KV y overhead de runtime, se recomienda un mínimo de 40 GB.
- GPU recomendadas: A100 40 GB, A100 80 GB, H100 80 GB, L40S 48 GB; en consumer, RTX 4090 24 GB no es suficiente para cargar los pesos completos en una sola tarjeta.
- Configuraciones multi-GPU: posible reparto de shards entre dos RTX 4090 (48 GB combinados) con tensor parallelism, sujeto a validación.
- Opciones de despliegue: SGLang es el runtime probado por el autor de la conversión; el formato compressed-tensors con FP8 block es compatible con vLLM en versiones recientes, aunque no está confirmado en la información disponible. llama.cpp y Ollama no soportan de forma nativa este esquema FP8 block.
- Precisión de servicio: usar `--dtype bfloat16` no pierde nada, ya que los tensores en 16 bits son exactamente representables en BF16.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenMed-Medical-27B-Preview-02-FP8-Block | 27,78B | No disponible | safetensors FP8 block (compressed-tensors) | Apache 2.0 | Hugging Face, 0 descargas |
| OpenMed/OpenMed-Medical-27B-Preview-02 | 27,78B | No disponible | FP16, 55,6 GB | Apache 2.0 | Hugging Face (modelo base) |
| Qwen/Qwen3.8-27B-FP8 | 27,78B (base) | No disponible | FP8, esquema de Qwen | Apache 2.0 (LICENSE-Qwen) | Hugging Face |
| L3Digital/OpenMed-Medical-27B-Preview-03-FP8-Block | 27,78B | No disponible | safetensors FP8 block | Apache 2.0 | Hugging Face |

La diferencia principal frente al checkpoint original es el tamaño en disco (30,9 GB frente a 55,6 GB) y el runtime objetivo (SGLang). Frente a Qwen3.8-27B-FP8, este modelo añade el ajuste fino médico de OpenMed. Frente a Preview 03, la model card de OpenMed recomienda empezar por Preview 02.

## Limitaciones y advertencias

- Es un preview de investigación experimental: no es una herramienta clínica y no debe usarse para diagnóstico o tratamiento sin supervisión profesional.
- Conversión independiente no revisada ni avalada por OpenMed ni por el equipo de Qwen; la responsabilidad de validación recae en quien la despliega.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado en dominio médico por las consecuencias de información errónea.
- Idiomas: solo inglés según los metadatos; no hay soporte declarado de castellano.
- Longitud de contexto no documentada; debe medirse antes de diseñar pipelines con prompts largos.
- La cuantización FP8 introduce error de reconstrucción de pesos (hasta 2,6 % relativo en la muestra); el impacto en calidad de respuesta no está medido.
- Licencia Apache 2.0 para la conversión, pero el modelo base Qwen3.8-27B incluye `LICENSE-Qwen`, cuyos términos deben revisarse antes de uso comercial.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso en producción.
- El esquema FP8 block requiere runtimes específicos (SGLang, vLLM reciente); no es portable a llama.cpp u Ollama sin reconversión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/L3Digital/OpenMed-Medical-27B-Preview-02-FP8-Block
- Modelo base: https://huggingface.co/OpenMed/OpenMed-Medical-27B-Preview-02
- Conversión equivalente de Preview 03: https://huggingface.co/L3Digital/OpenMed-Medical-27B-Preview-03-FP8-Block
- Organización OpenMed: https://huggingface.co/OpenMed
- Modelo Qwen base: https://huggingface.co/Qwen/Qwen3.8-27B
- Versión FP8 de Qwen: https://huggingface.co/Qwen/Qwen3.8-27B-FP8
- Drafter de decodificación especulativa: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
