# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata

## Resumen

Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata es un paquete de pesos en formato nativo `.strata` (versión v3) del modelo Qwen4-35B-A3B, una arquitectura MoE con capacidades multimodales (image-text-to-text). Lo publica el usuario CreeJee en Hugging Face y combina el modelo base `ukisai/Swift-Qwen4-35B-A3B` con dos LoRA de corrección: `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` (parcheo de fugas de contexto) y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` v3.2 (mejora multilingüe, con foco en coreano).

El modelo se distribuye como "packs" nativos del motor Strata, un runtime de inferencia alternativo a llama.cpp, con cuantización híbrida `S8_K` y `BF16` aplicada directamente en la "Sección 1" del formato. Incluye además shards opcionales para decodificación especulativa (MTP), torre de visión y un add-on de bucle de razonamiento, junto con una tabla de embeddings por capa (PLE) en GGUF Q4.

Es relevante para desarrolladores que quieran ejecutar un MoE multimodal de ~20.500 millones de parámetros reales en hardware de consumo (8-12 GB de VRAM con el pack Compact) usando el ecosistema Strata, aunque la adopción es prácticamente nula (0 descargas, 0 likes) y el modelo es muy reciente (diciembre de 2026).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer con vision tower, MTP drafters y SSM (proyecciones `ssm_a`/`ssm_b`); formato nativo Strata v3 |
| Parámetros totales | 20.480.395.008 (según safetensors); el nombre comercial indica 35B-A3B |
| Parámetros activos | no disponible (el sufijo A3B sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | `S8_K` (131 proyecciones/cabeza), `BF16` (60 proyecciones `ssm_a`/`ssm_b`), PLE en `Q4` GGUF |
| Idiomas soportados | no disponible (etiquetas mencionan coreano y "multilingual-fix") |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` v3 (Compact y Balanced), `.gguf` (tabla PLE), `.safetensors` (add-on Loop) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con componentes híbridos: el paquete incluye proyecciones `ssm_a`/`ssm_b` en BF16, lo que sugiere capas de espacio de estados (SSM) combinadas con atención. Incorpora además un shard de visión (torre multimodal de 851,8 MiB), drafters MTP para decodificación especulativa y una tabla de embeddings por capa (PLE) de 10,73 GiB en Q4 que reside en RAM del sistema.

El proceso de publicación no es un entrenamiento desde cero, sino un parcheo de pesos: se parte del BF16 de `ukisai/Swift-Qwen4-35B-A3B`, se aplican dos LoRA (langleak-fix con `scale=1.0` sobre 190 pesos del tronco; Multilingual-Fix v3.2 con `rank=37`, `scale=0.80` sobre `lm_head`) y se redondea en una sola pasada a `S8_K` y `BF16`. La verificación reporta checksums SHA-256 correctos en las 6 secciones del formato y una similitud coseno mínima de pesos de 0,9999836, con `lm_head` a 0,999422. No se documentan datos de entrenamiento, número de tokens ni métodos de alineación (RLHF/DPO) del modelo base.

## Capacidades

- Generación de texto y razonamiento, incluyendo un modo "thinking" con parámetros de muestreo recomendados distintos (temperatura 1.0 frente a 0.7).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) mediante el shard de visión opcional.
- Soporte multilingüe mejorado por la LoRA Multilingual-Fix v3.2, con énfasis declarado en coreano.
- Corrección de fugas de contexto ("langleak-fix") sobre el tronco del modelo.
- Decodificación especulativa mediante drafters MTP para acelerar la generación.
- Add-on opcional de bucle de razonamiento (`Loop.safetensors`).
- Soporte de etiquetas think para modos de razonamiento extendido.
- Tool calling y uso como agente: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: el pack Compact (14,21 GiB) está pensado para 8-12 GB de VRAM y 16+ GB de RAM, lo que permite ejecutar un MoE multimodal en una RTX 4070 o similar.
- Procesamiento de documentos con imágenes: al ser image-text-to-text, puede usarse para extraer y resumir información de capturas, gráficos o páginas escaneadas usando el shard de visión.
- Asistentes multilingües con foco en coreano: la LoRA Multilingual-Fix v3.2 está diseñada para mejorar la calidad en idiomas distintos del inglés, útil en atención al cliente o traducción asistida.
- Generación acelerada por decodificación especulativa: los drafters MTP permiten reducir la latencia en tareas de chat interactivo donde el tiempo por token es crítico.
- Razonamiento multi-paso con modo thinking: el add-on Loop y las etiquetas think permiten tareas de análisis que requieren cadenas de razonamiento largas, como revisión de código o resolución de problemas matemáticos.
- Investigación sobre cuantización y formatos alternativos: el paquete sirve como caso de estudio de parcheo de LoRA sobre pesos cuantizados con verificación criptográfica por secciones.
- Evaluación comparativa de runtimes: útil para medir el rendimiento del motor Strata frente a llama.cpp con el mismo modelo base en formato GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de fidelidad del parcheo (similitud coseno de pesos y checksums SHA-256), no métricas de calidad de tarea (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada: 8-12 GB con el pack Compact v3; 24 GB con el pack Balanced v3.
- RAM del sistema: 16+ GB (Compact) o 32+ GB (Balanced); la tabla PLE Q4 de 10,73 GiB se carga en RAM, no en VRAM.
- GPU recomendadas: RTX 4090 o RTX 3090 para el pack Balanced; RTX 4070/4080 o GPUs de 12 GB para el Compact. Para A100/H100 no hay datos específicos.
- Cabe en GPU de consumo: sí, con el pack Compact en tarjetas de 12 GB o superiores.
- Opciones de despliegue: motor Strata (v0.2.26+ para packs nativos; v0.2.29+ también soporta GGUF). Para llama.cpp/Ollama/LM Studio existen repos hermanos en formato GGUF del mismo autor.
- Latencia y throughput: no disponible; los drafters MTP están pensados para acelerar la decodificación, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata | 20.480 M totales (A3B nominal) | no disponible | Apache 2.0 | `.strata` v3, GGUF (PLE) | 0 descargas |
| Swift-Qwen4-35B-A3B-GSQ-RCO-Multilingual-Fix-GGUF (mismo autor) | mismo base | no disponible | Apache 2.0 | GGUF (`IQ3_XXS`, `IQ3_S`, `IQ4_NL`) | repo hermano |
| Swift-Qwen4-35B-A3B-UD-Multilingual-Fix-GGUF (mismo autor) | mismo base | no disponible | Apache 2.0 | GGUF (Unsloth Dynamic) | repo hermano |
| ukisai/Swift-Qwen4-35B-A3B (modelo base) | mismo base | no disponible | no disponible | BF16 safetensors | upstream |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- Modelo con 0 descargas y 0 likes: sin validación por parte de la comunidad ni informes independientes de calidad.
- El proceso de cuantización `S8_K`/`BF16` introduce pérdida respecto al BF16 original, aunque la model card reporta similitud coseno superior a 0,9999.
- Dependencia del motor Strata, un runtime poco extendido; fuera de él solo son utilizables los shards GGUF (PLE) y el add-on safetensors.
- La tabla PLE Q4 es obligatoria y añade 10,73 GiB de RAM, lo que puede ser un cuello de botella en equipos con poca memoria.
- No hay información sobre sesgos, riesgo de alucinación ni evaluación de seguridad del modelo base.
- Idiomas soportados no documentados más allá de la etiqueta "multilingual-fix" y "korean".
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base upstream (`ukisai/Swift-Qwen4-35B-A3B`), no disponible en la información.
- El nombre comercial "35B-A3B" no coincide con los 20.480 millones de parámetros reales reportados por safetensors; tratar con cautela cualquier estimación de tamaño basada en el nombre.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Base Strata: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Repo GGUF GSQ-RCO: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-GSQ-RCO-Multilingual-Fix-GGUF
- Repo GGUF UD: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-UD-Multilingual-Fix-GGUF
- Motor Strata (GitHub): https://github.com/Niko1221/Strata
- Releases de Strata: https://github.com/Niko1221/Strata/releases/latest
