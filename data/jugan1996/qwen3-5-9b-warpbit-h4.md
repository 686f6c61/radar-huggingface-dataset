# Jugan1996/Qwen3.5-9B-WarpBit-H4

## Resumen

Qwen3.5-9B-WarpBit-H4 es una cuantización de 4 bits del modelo Qwen/Qwen3.5-9B (aproximadamente 18 GiB en BF16) realizada por el autor independiente Jugan1996 mediante la técnica WarpBit v0.6, en su variante H4-Chirp. El resultado comprime los pesos a 4,30 GiB (una reducción de 4,19 veces) sin emplear datos de calibración ni destilación, es decir, en régimen completamente data-free. El objetivo es permitir la inferencia de un modelo de 9B parámetros en GPUs de consumo con 12 GB de VRAM, como una RTX 3060.

La relevancia del modelo reside en su enfoque de cuantización sin calibración: cada proyección lineal se pre-rota con una transformación F2-Chirp y se cuantiza después a INT4 simétrico con grupos de 128 elementos, optimizando el error cuadrático medio y organizando los pesos en tiles compatibles con Tensor Cores. Según la model card, esto se traduce en una perplejidad de 9,6035 en WikiText-2 y velocidades de decodificación de hasta 415,67 tok/s en configuraciones concurrentes sobre una única RTX 3060.

El modelo está pensado para despliegues de alta concurrencia y entornos edge, con integración nativa en vLLM 0.34+ y compatibilidad con el sistema WarpInf-F2 de contexto extendido. La licencia declarada en los metadatos es Apache 2.0, aunque la model card muestra insignias que mencionan AGPL 3.0 y una licencia comercial separada, lo que constituye una discrepancia relevante para uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-9B, con capas GDN (Gated DeltaNet) en 24 de 32 capas según la model card; cuantización WarpBit H4-Chirp con rotación F2-Chirp y INT4 simétrico grupo-128 |
| Parámetros totales | 9B (modelo base Qwen/Qwen3.5-9B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la información del modelo base; con WarpInf-F2 se declaran 1.390.976 tokens residentes en GPU y más de 10M con spillover a NVMe |
| Tipos de cuantización | 4,125 bits por peso (H4-Chirp), INT4 simétrico con grupos de 128; no se listan otros formatos (GGUF, AWQ, GPTQ) |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | Apache 2.0 en metadatos; la model card muestra AGPL 3.0 / comercial |
| Formato de pesos | pesos cuantizados propios de WarpBit para vLLM; no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer de 9B parámetros. La model card menciona que 24 de las 32 capas son GDN (Gated DeltaNet), lo que sugiere una arquitectura híbrida con componentes de atención lineal, aunque no se detalla la composición completa. La cuantización WarpBit v0.6 H4-Chirp no reentrena pesos ni requiere dataset de calibración: cada proyección lineal se pre-rota mediante la transformación F2-Chirp (H_128 D_F2 H_128), ejecutada en aproximadamente 3,5 µs con un kernel CUDA register-only sin memoria compartida, y después se cuantiza a INT4 simétrico con grupos de 128 elementos, minimizando el error cuadrático medio y organizando los pesos en Warp-Major Tensor Core tiles.

No se especifican en la información disponible el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo fases de RLHF o DPO. La innovación técnica destacable es la cuantización data-free con rotación previa, que evita el coste de calibración y destilación, junto con el soporte de decodificación con CUDA Graphs y chunked m ≤ 32 en Tensor Cores H4.

## Capacidades

- Generación de texto y conversación multi-turno, con pipeline text-generation.
- Razonamiento matemático: la model card reporta un 92,0% en GSM8K sobre una muestra de 25 problemas.
- Generación de código: 90,0% de pass@1 en una suite de 10 tests unitarios de Python ejecutados con exec().
- Razonamiento de sentido común y lectura comprensiva: resultados reportados en ARC-Easy, ARC-Challenge y BoolQ.
- Soporte bilingüe inglés-chino según los tags del modelo.
- Despliegue de alta concurrencia en vLLM 0.34+ con throughput escalable por batch.
- Compatibilidad con WarpInf-F2 para contexto extendido con residentes en GPU y spillover a NVMe.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Despliegue en GPUs de consumo: con 4,30 GiB de pesos, el modelo cabe en una RTX 3060 de 12 GB y deja unos 7,7 GiB para caché KV, lo que permite servir un modelo de 9B en hardware de gama media sin OOM.
- Servicio de chat con alta concurrencia: en vLLM con batch 16 y contexto de 1024 tokens alcanza 415,67 tok/s, adecuado para atender múltiples sesiones simultáneas en un único acelerador.
- Asistente de código en local: el 90% de pass@1 reportado en tests de Python y su tamaño reducido permiten integrarlo en entornos de desarrollo sin conexión o con requisitos de privacidad.
- Resolución de problemas matemáticos: el 92% en GSM8K lo hace útil para tutores automáticos o verificación de cálculos en aplicaciones educativas.
- Procesamiento de documentos largos: combinado con WarpInf-F2, permite manejar contextos de más de un millón de tokens residentes en GPU y spillover a NVMe, útil para análisis de corpus extensos o historiales largos.
- Clasificación y respuesta a preguntas: los resultados en BoolQ (92%) y ARC (96-98%) permiten usarlo en pipelines de QA extractiva y verificación de afirmaciones.
- Prototipado e investigación en cuantización: al ser data-free y con licencia permisiva en metadatos, sirve como referencia para estudiar el impacto de la cuantización INT4 con rotación en modelos de 9B.

## Benchmarks y rendimiento

Resultados reportados en la model card, evaluados zero-shot con la plantilla de chat oficial de Qwen y splits oficiales:

| Benchmark | Resultado | Protocolo |
|---|---|---|
| WikiText-2 Test PPL | 9,6035 | test oficial, 16.352 tokens |
| ARC-Easy | 98,0% (49/50) | test oficial, n=50 |
| ARC-Challenge | 96,0% (48/50) | test oficial, n=50 |
| BoolQ | 92,0% (46/50) | validación oficial, n=50 |
| GSM8K | 92,0% (23/25) | test principal oficial, n=25 |
| Python pass@1 | 90,0% (9/10) | suite de tests unitarios con exec() |

Throughput medido en vLLM 0.34+ sobre una RTX 3060 12 GB:

| Contexto | B=1 | B=2 | B=4 | B=8 | B=16 |
|---|---|---|---|---|---|
| 1024 tokens | 67,77 tok/s | 128,39 tok/s | 226,00 tok/s | 383,66 tok/s | 415,67 tok/s |
| 4096 tokens | 66,18 tok/s | 117,29 tok/s | 207,37 tok/s | 269,77 tok/s | no disponible |

No se han publicado comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM para pesos: 4,30 GiB en la variante H4-Chirp de 4,125 bits por peso.
- VRAM total verificada: funciona en una RTX 3060 de 12 GB, dejando aproximadamente 6,5-7,7 GiB libres para caché KV (79.133 tokens KV de 4K según la model card).
- GPU recomendadas: RTX 3060 12 GB como mínimo verificado; GPUs con más VRAM (RTX 4090, A100, H100) permitirían mayores batch y contextos.
- Cabe en GPU de consumo: sí, verificado en RTX 3060 12 GB.
- Opciones de despliegue: vLLM 0.34+ con el runtime WarpBit; no se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 67,77 tok/s en B=1 y hasta 415,67 tok/s en B=16 con contexto de 1024 tokens; 66,18 tok/s en B=1 con contexto de 4096.
- Contexto extendido: WarpInf-F2 permite 1.390.976 tokens residentes en GPU con 6,5 GiB libres y más de 10M con spillover a NVMe.

## Comparativa con modelos similares

No se dispone en la información proporcionada de resultados de benchmarks de modelos alternativos comparables, por lo que la comparación cuantitativa no está disponible. A modo de referencia estructural:

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-WarpBit-H4 | 9B | no disponible (base); 1,39M con WarpInf-F2 | INT4 4,125 b/w data-free | Apache 2.0 en metadatos; AGPL 3.0/comercial en model card | Hugging Face, ModelScope |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | BF16 (~18 GiB) | según modelo base | Hugging Face |
| Alternativas INT4 de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Discrepancia de licencia: los metadatos indican Apache 2.0, pero la model card muestra AGPL 3.0 y una licencia comercial separada; conviene verificar antes de uso comercial.
- Las evaluaciones reportadas usan muestras muy pequeñas (n=25 a n=50), por lo que los porcentajes tienen alta varianza y no deben tomarse como estimaciones robustas.
- La cuantización data-free puede degradar tareas no evaluadas; no se aportan resultados en razonamiento de sentido común amplio, matemáticas complejas ni generación long-form.
- Idiomas limitados a inglés y chino; no se declara soporte de castellano.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento, lo que limita su uso en pipelines agénticos.
- Dependencia del runtime WarpBit y de vLLM 0.34+; no hay formatos estándar como GGUF, lo que reduce la portabilidad.
- El contexto base del modelo no está especificado; el contexto extendido depende de WarpInf-F2 y del almacenamiento NVMe, con posibles penalizaciones de latencia.
- Riesgo de alucinación inherente a los modelos de 9B, no mitigado específicamente en la información disponible.
- El repositorio tiene 44 descargas y 0 likes, lo que indica poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/Qwen3.5-9B-WarpBit-H4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- GitHub WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Arquitectura WarpBit v6: https://github.com/Lishu-Technologies/WarpBit/blob/main/docs/ARCHITECTURE_V6.md
- Licencia comercial: https://github.com/Lishu-Technologies/WarpBit/blob/main/COMMERCIAL_LICENSE.md
- ModelScope: https://modelscope.cn/models/jugan96/Qwen3.5-9B-WarpBit-H4
