# botnick/Srida-v2-Qwen4-35B-TH-Uncensored-NVFP4

## Resumen

Srida v2 Qwen4-35B-TH-Uncensored-NVFP4 es una cuantización en formato NVFP4 (8 bits, según los tags del repositorio) del modelo Qwen4-35B-A3B-Uncensored, un modelo de arquitectura MoE (mixture of experts) de la familia Qwen4 afinado para tailandés y liberado de restricciones de contenido. Lo publica el usuario botnick como parte de una serie de variantes (FP8, NVFP4 y GGUF) bajo el paraguas "Srida v2", que toma como base el modelo OpenUncensored/Qwen4-35B-A3B-Uncensored y el trabajo de cuantización en GGUF de centillex.

El modelo resuelve el problema de desplegar un MoE de gran tamaño con pesos de precisión reducida en infraestructura moderna que soporte NVFP4 (formato de coma flotante de 4 bits con escalado por bloques, orientado a GPUs Blackwell de NVIDIA). Con 56.823.261.843 parámetros totales y el esquema A3B (aproximadamente 3 mil millones de parámetros activos por token, según la nomenclatura del modelo base), busca un equilibrio entre capacidad del modelo completo y coste computacional por token.

Es relevante ahora porque demuestra la cadena de publicación típica en el ecosistema open source: un modelo base comunitario, una cuantización GGUF intermedia y una cuantización NVFP4 para inferencia de bajo coste. No obstante, en el momento de la consulta el repositorio está en estado de carga incompleta ("SOON — Uploading") y no incluye model card sustantiva, benchmarks ni instrucciones de uso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer (tag `qwen4_moe`, familia Qwen4) |
| Parámetros totales | 56.823.261.843 |
| Parámetros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmación oficial en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (8 bits según tags, formato modelopt); variantes FP8 y GGUF publicadas en repos separados |
| Idiomas soportados | tailandés (th), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantización NVFP4, toolchain modelopt) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de los tags, que identifican el modelo como `qwen4_moe` y `moe`, es decir, un transformer con mezcla de expertos de la familia Qwen4. El sufijo A3B del modelo base indica un esquema de expertos con aproximadamente 3 mil millones de parámetros activos por token sobre un total de 56,8 mil millones, lo que reduce el coste de cómputo por token frente a un modelo denso del mismo tamaño.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, el proceso de alineación (RLHF, DPO u otros) ni las innovaciones técnicas del modelo base. El modelo ha sido afinado para tailandés por el autor del modelo base (OpenUncensored) y posteriormente cuantizado por botnick mediante modelopt a NVFP4; centillex aporta la variante GGUF intermedia. Tampoco se documentan en la información disponible detalles sobre el proceso de cuantización, la calibración ni la pérdida de calidad asociada.

## Capacidades

- Generación de texto en tailandés e inglés, con especialización declarada en tailandés.
- Razonamiento y generación de código: capacidades heredadas del modelo base Qwen4, sin verificación independiente en la información disponible.
- Modelo "uncensored": el autor declara la ausencia de restricciones de contenido, lo que implica que puede generar material que otros modelos rechazan.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Procesamiento de lenguaje natural en tailandés: el modelo está afinado específicamente para este idioma, por lo que resulta adecuado para resumen, traducción y generación de contenido en tailandés con un modelo de mayor calidad lingüística que los genéricos multilingües.
- Despliegue en GPUs Blackwell con NVFP4: la cuantización NVFP4 está orientada a hardware NVIDIA de última generación, lo que permite servir el modelo con menor huella de memoria y mayor throughput que las variantes FP16.
- Investigación sobre cuantización: al existir variantes FP8, NVFP4 y GGUF del mismo modelo, permite comparar la degradación de calidad entre formatos en un mismo pipeline de evaluación.
- Generación de contenido creativo sin filtros: el carácter "uncensored" lo hace útil para experimentación con narrativa, guiones y contenido editorial que otros modelos rechazan por políticas de seguridad.
- Fine-tuning posterior: al estar bajo licencia Apache 2.0 y en safetensors, puede servir como punto de partida para ajustes específicos de dominio en tailandés.
- Evaluación comparativa de MoE: con 56,8 mil millones de parámetros totales y ~3 mil millones activos, es un candidato para estudiar el equilibrio entre capacidad y coste de inferencia en arquitecturas MoE.
- Experimentación con toolchains de cuantización: útil para validar flujos modelopt → NVFP4 en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las tablas de resultados se publicarán más adelante ("benchmark tables and usage coming soon").

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 67,4 GB, por lo que se necesita al menos esa cantidad de memoria para cargar los pesos NVFP4 completos, más overhead de activaciones y KV cache.
- GPU recomendadas: GPUs NVIDIA con soporte nativo de NVFP4 (arquitectura Blackwell, p. ej. B200); el formato no es compatible con generaciones anteriores sin conversión.
- ¿Cabe en GPU consumer? No de forma directa con los pesos NVFP4 completos; sería necesario recurrir a la variante GGUF cuantizada a 4 bits o inferior para GPUs de 24 GB como la RTX 4090.
- Opciones de despliegue: no disponible en la información proporcionada; para la variante GGUF se puede usar llama.cpp u Ollama, y para NVFP4 se requiere un runtime compatible con modelopt (p. ej. TensorRT-LLM o vLLM con soporte NVFP4).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Srida v2 Qwen4-35B-TH-Uncensored-NVFP4 | 56,8B totales (MoE) | no disponible | Apache 2.0 | Repo en carga, 0 descargas |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (base) | 56,8B totales (MoE) | no disponible | Apache 2.0 | Disponible en HF |
| centillex/Qwen4-35B-A3B-TH-GGUF | 56,8B totales (MoE) | no disponible | Apache 2.0 | Disponible en HF |
| botnick/Srida-v2-Qwen4-35B-TH-Uncensored-FP8 | 56,8B totales (MoE) | no disponible | Apache 2.0 | Disponible en HF |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El repositorio está en estado de carga incompleta: el autor pide explícitamente no descargarlo todavía ("Not finished yet — files are still uploading").
- La model card no incluye documentación de uso, benchmarks ni instrucciones de despliegue; la información técnica es mínima.
- El modelo es "uncensored": puede generar contenido dañino, ofensivo o ilegal según el contexto de uso, sin las salvaguardas habituales de los modelos alineados.
- El sesgo y la calidad en idiomas distintos del tailandés y el inglés no están documentados.
- Riesgo de alucinación: no cuantificado en la información disponible.
- La cuantización NVFP4 puede degradar la calidad respecto a los pesos originales en FP16/BF16; no se documenta la pérdida.
- La licencia Apache 2.0 permite uso comercial, pero el carácter "uncensored" traslada al desplegador la responsabilidad legal y ética del contenido generado.
- El formato NVFP4 limita el hardware compatible a GPUs NVIDIA Blackwell o runtimes con soporte específico.
- Longitud de contexto no documentada: no se puede garantizar el rendimiento en conversaciones de contexto largo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/botnick/Srida-v2-Qwen4-35B-TH-Uncensored-NVFP4
- Variante FP8: https://huggingface.co/botnick/Srida-v2-Qwen4-35B-TH-Uncensored-FP8
- Variante GGUF: https://huggingface.co/botnick/Srida-v2-Qwen4-35B-TH-Uncensored-GGUF
- Versión v1: https://huggingface.co/botnick/Srida-v1-Qwen4-35B-TH-Uncensored
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- GGUF intermedio: https://huggingface.co/centillex/Qwen4-35B-A3B-TH-GGUF
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
