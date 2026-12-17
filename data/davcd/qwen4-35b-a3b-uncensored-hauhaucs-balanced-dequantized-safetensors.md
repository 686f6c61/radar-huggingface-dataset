# DavCd/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced-Dequantized-Safetensors

## Resumen

`DavCd/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced-Dequantized-Safetensors` es una conversión a safetensors en BF16 del modelo Qwen4-35B-A3B en su variante "uncensored" publicada por HauhauCS, que a su vez era un GGUF Q8_K_P con proyector multimodal F16. El autor, DavCd, deconstruye el GGUF y lo vuelve a empaquetar tensor a tensor siguiendo la disposición exacta del checkpoint oficial `Qwen/Qwen4-35B-A3B`, de modo que el directorio carga en cualquier runtime que acepte el checkpoint original (transformers, vLLM) y puede recuantizarse como cualquier modelo Hugging Face.

El modelo subyacente es un MoE multimodal de 35B parámetros totales y aproximadamente 3B activos por token, con 40 capas organizadas en bloques híbridos Gated DeltaNet y Qwen Sparse Attention, 256 expertos (8 enrutados más 1 compartido), contexto nativo de 1.048.576 tokens y una capa MTP para decodificación especulativa. Incluye codificador de visión y tabla PLE de embeddings n-gram.

Su relevancia radica en que el checkpoint "uncensored" original solo se distribuyó en GGUF, sin safetensors ni GGUF F16/BF16; esta dequantización permite usar la variante sin censura en motores que requieren pesos safetensors (vLLM, transformers) y facilita extracción de proyecciones, LoRA y experimentación. Conviene tener presente que, aunque el formato es BF16, la precisión efectiva de los tensores provenientes del GGUF es la de Q8_0, no BF16 real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido: 40 capas = 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)) |
| Parametros totales | 35B (56.823.261.843 según metadatos del Hub) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | Origen: Q8_K_P GGUF (Q8_0/F32/F16/BF16 internos); este repo: BF16 safetensors dequantizado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors BF16 (33 shards, 105,8 GiB, 1.466 tensores) + index.json + tokenizer + preprocessor de visión |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts con 256 expertos, de los cuales se enrutan 8 más 1 compartido por token, con tamaño intermedio de experto de 512 y hidden size de 2.048. Las 40 capas se agrupan en 10 bloques que alternan tres subcapas Gated DeltaNet con una de Qwen Sparse Attention, cada una seguida de su capa MoE. El vocabulario está acolchado a 248.320 tokens e incorpora una tabla PLE (n-gram embedding). Dispone además de una capa MTP (multi-step drafting) para decodificación especulativa, y de un codificador de visión de 27 bloques con hidden 1.152 conectado mediante un proyector F16 separado.

No se dispone de información sobre el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la documentación proporcionada. La variante "Uncensored" de HauhauCS corresponde a un proceso de abliteración aplicado sobre Qwen4-35B-A3B, y este repositorio es una dequantización de esa variante. La dequantización se realizó mediante un flujo propio que transmite los tensores del GGUF (Q8_0/F32/F16/BF16) a safetensors BF16, validando el header de cada GGUF contra `tensors.tsv` y respetando la disposición de pesos fusionados `[a|b]`, el split PLE de 128 vías y el bloque siguiente plegado en `blk.40`.

## Capacidades

- Generación de texto y razonamiento con contexto de hasta 1.048.576 tokens.
- Procesamiento multimodal de imagen y texto (pipeline `image-text-to-text`) mediante codificador de visión de 27 bloques y proyector F16.
- Generación de código y matemáticas (capacidades estándar de la familia Qwen4, no documentadas explícitamente en la información disponible).
- Decodificación especulativa mediante capa MTP nativa.
- Comportamiento "uncensored": la abliteración reduce los rechazos en contenido sensible.
- Soporte de tool calling / function calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no declarados en los metadatos).

## Casos de uso

- Inferencia multimodal con contexto largo: análisis de documentos extensos con imágenes intercaladas (informes, expedientes, contratos escaneados) aprovechando la ventana de 1.048.576 tokens y el codificador de visión.
- Despliegue en vLLM o transformers: al respetar la disposición exacta del checkpoint oficial Qwen4-35B-A3B, el directorio se carga sin adaptaciones y se beneficia de los kernels MoE y de la decodificación especulativa MTP del motor.
- Investigación sobre abliteración y alineación: permite comparar el comportamiento del modelo oficial frente a la variante sin censura con pesos en formato estándar, facilitando análisis de representaciones y extracción de proyecciones.
- Extracción de LoRA y ajuste fino: la disponibilidad de safetensors BF16 con shapes oficiales permite aplicar PEFT/LoRA y recuantizar a GGUF o AWQ/GPTQ como cualquier checkpoint Hugging Face.
- Recuantización a formatos de consumo: a partir de este repo pueden generarse GGUF Q4/Q5 para llama.cpp u Ollama, o cuantizaciones AWQ/GPTQ para GPUs consumer.
- Evaluación comparativa de precisión: útil para medir la degradación real de Q8_0 frente a BF16 en tareas de razonamiento, visión y código, dado que la precisión efectiva es Q8_0 aunque el contenedor sea BF16.
- Generación de contenido creativo sin filtros: escenarios donde la abliteración es deseada (ficción, guiones, roleplay) con capacidad multimodal y contexto muy largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: ~113,7 GB de pesos más overhead de KV cache; requiere al menos 2× H100 80GB o 4× A100 40GB para carga completa.
- VRAM estimada tras recuantizar: Q8 ~36 GB (cabe en 1× A100 80GB o 2× RTX 4090 24GB); Q4 ~18-20 GB (cabe en 1× RTX 4090 24GB o RTX 3090).
- GPUs recomendadas: H100 80GB, A100 80GB para BF16; A6000/RTX 4090 para cuantizaciones Q4-Q8.
- Consumer GPU: sí, en cuantizaciones Q4/Q5 con 24 GB de VRAM; en BF16 no.
- Opciones de despliegue: transformers (dtype bfloat16), vLLM (tokenizer-compat incluido), llama.cpp/Ollama tras reconvertir a GGUF; el repo incluye `tokenizer-compat/` pensado para vLLM y llama.cpp.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DavCd/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced-Dequantized-Safetensors | 35B totales / ~3B activos | 1.048.576 | Sí (visión) | Apache 2.0 | safetensors BF16 |
| Qwen/Qwen4-35B-A3B (oficial) | 35B totales / ~3B activos | 1.048.576 | Sí (visión) | Apache 2.0 | safetensors oficiales |
| HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced | 35B totales / ~3B activos | 1.048.576 | Sí (visión) | Apache 2.0 | GGUF Q8_K_P + mmproj F16 |

La diferencia clave frente al oficial es la abliteración (sin censura) y la precisión efectiva Q8_0; frente al GGUF de HauhauCS, la ventaja es el formato safetensors compatible con vLLM y transformers, a costa de un tamaño de repo mayor (113,7 GB frente al GGUF Q8).

## Limitaciones y advertencias

- Precisión efectiva Q8_0: aunque los pesos están en BF16, los tensores provenientes del GGUF conservan la precisión de Q8_0; no es equivalente a un BF16 nativo.
- Modelo abliterado: la eliminación de censura puede degradar la calidad en tareas que dependen de salvaguardas y aumentar la probabilidad de contenido dañino o inapropiado; requiere filtrado adicional en producción.
- Riesgo de alucinación: inherente a modelos de lenguaje de este tamaño; no se han publicado evaluaciones específicas de esta variante.
- Idiomas soportados no declarados: no hay garantía documentada de cobertura multilingüe más allá del modelo base.
- Tamaño del repositorio: 113,7 GB en 33 shards; la descarga y el almacenamiento son costosos.
- Sin benchmarks publicados: no hay datos de rendimiento que permitan validar la fidelidad de la dequantización frente al GGUF original.
- Licencia Apache 2.0 heredada del upstream; el uso comercial está permitido, pero la responsabilidad sobre el contenido generado por la variante sin censura recae en el usuario.

## Enlaces

- Hugging Face: https://huggingface.co/DavCd/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced-Dequantized-Safetensors
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base cuantizado/abliterado: https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Balanced
- Documentación de dequantización: `dequant/README.md` y `dequant/DEQUANT.md` dentro del repositorio
