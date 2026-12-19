# aktor-lab/Muse-Glimmer-1.5-30B-EXL3-3.0bpw

## Resumen

Muse-Glimmer-1.5-30B-EXL3-3.0bpw es una cuantización de 3 bits por peso (3.0 bpw) del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicada por aktor-lab mediante ExLlamaV3 (versión v1.7.4) en formato EXL3 y safetensors. El modelo base combina un decodificador de texto denso de 27,86B parámetros con un codificador visual ViT-G/14 de 1,92B parámetros, totalizando 29,78B parámetros y una arquitectura de 52 capas densas con atención de ventana deslizante (SWA-2048 con RoPE) y capas globales sin codificación posicional (NoPE), con GQA de 32 cabezas de consulta y 2 de clave/valor.

La relevancia de esta ficha radica en que reduce el peso en disco del checkpoint BF16 (59,553 GB en tensores) hasta 14,718 GB (13,707 GiB) en 5 shards, con un requisito de VRAM para el decodificador de texto de 9,83 GiB. La torre de visión se cuantiza de forma independiente a 6,0 bpw calibrados con imágenes (1,43 GiB en disco, 1,51 GiB en VRAM frente a los 3,69 GiB del BF16), lo que permite desplegar un modelo multimodal de ~30B en GPUs de consumo de gama alta y en plataformas como DGX Spark o arquitecturas Blackwell.

El compromiso de calidad está cuantificado: frente a la referencia BF16 (PPL 8,4005), esta variante obtiene PPL 8,5865 (+2,215%), KL medio de 0,066234 y top-1 del 92,19% sobre 116 filas retenidas y 130.956 posiciones en 8 dominios. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (decodificador de texto + codificador visual ViT-G/14); 52 capas densas: 39 SWA-2048 con RoPE y 13 globales NoPE; GQA 32Q/2KV |
| Parametros totales | 29,78B (27,86B texto denso + 1,92B visión ViT-G/14) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (la arquitectura usa ventana deslizante de 2048 tokens en 39 capas y atención global en 13) |
| Tipos de cuantizacion | EXL3 3,0 bpw en decodificador de texto (416 lineales), lm_head a 6,0 bpw, torre de visión a 6,0 bpw calibrada con imágenes; embeddings y 209 RMSNorm de texto en BF16 sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3 / ExLlamaV3), 5 shards, 18 archivos, 14.688.180.788 bytes de tensores |

## Arquitectura y entrenamiento

El modelo base es un transformer denso multimodal de 29,78B parámetros. El decodificador de texto tiene 27,86B parámetros distribuidos en 52 capas densas: 39 capas con atención de ventana deslizante de 2048 tokens y RoPE, y 13 capas globales sin codificación posicional (NoPE). La atención usa GQA con 32 cabezas de consulta y 2 de clave/valor. El codificador visual es un ViT-G/14 de 1,92B parámetros. La cuantización EXL3 se aplica con `-cb mul1 -hb 6 -vb 6 -eb 16`: 3,0 bpw en los 416 lineales del decodificador de texto, 6,0 bpw en `lm_head`, 6,0 bpw en la torre de visión (300 lineales cuantizados y 509 tensores en BF16, 1.709 claves en total) y BF16 intacto en `embed_tokens` y en los 209 tensores RMSNorm de texto.

El proceso de cuantización se calibró con 250 secuencias de 2048 tokens, y la torre de visión con calibración basada en imágenes. La evaluación se realizó sobre 116 filas retenidas y 130.956 posiciones en 8 dominios frente a la referencia BF16 congelada (PPL 8,4005). No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens, ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional (pipeline `image-text-to-text`).
- Comprensión de imágenes y texto combinados gracias al codificador visual ViT-G/14.
- Razonamiento multimodal y respuesta a instrucciones con entrada de imagen.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistente multimodal en local para escritorio o estación de trabajo: el modelo cabe en 9,83 GiB de VRAM para texto más 1,51 GiB para visión, por lo que puede ejecutarse en una GPU de consumo de 16-24 GB gestionando conversaciones con imágenes y texto en un único proceso.
- Análisis de documentos con imágenes: extracción y resumen de información de capturas, diagramas o páginas escaneadas combinando el codificador ViT-G/14 con el decodificador de texto, útil en flujos de digitalización de archivo.
- Atención al cliente con soporte visual: gestión de conversaciones multi-turno donde el usuario adjunta capturas de errores o productos; la ventana deslizante de 2048 tokens en 39 capas más 13 capas globales permite mantener contexto reciente extenso.
- Clasificación y descripción automática de imágenes en pipelines de moderación o catalogación: el modelo puede generar descripciones y etiquetas en lote sobre entradas `image-text-to-text`.
- Prototipado de agentes multimodales en investigación: al ser una cuantización EXL3 de 3 bits, permite iterar sobre prompts y flujos de razonamiento visual en hardware limitado antes de escalar a la versión BF16.
- Evaluación comparativa de cuantizaciones: la escalera publicada de 6,0 a 3,0 bpw con métricas KL y PPL permite medir el impacto de la cuantización en tareas reales de visión y texto antes de decidir el rung de despliegue.
- Despliegue en DGX Spark o GPUs Blackwell: el checkpoint está etiquetado para estas plataformas y el formato EXL3 está optimizado para ExLlamaV3, lo que facilita la integración en entornos de inferencia local de alta densidad.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de cuantización frente a la referencia BF16 (PPL 8,4005) sobre 116 filas retenidas y 130.956 posiciones en 8 dominios:

| Rung | Disco (GB / GiB) | Shards | VRAM texto | KL medio | KL mediana | Top-1 | PPL (vs BF16 8,4005) |
|---|---:|---:|---:|---:|---:|---:|---:|
| 6,0 bpw | 24,154 / 22,495 | 7 | 18,65 GiB | 0,004116 | 0,000180 | 98,54% | 8,4079 (+0,088%) |
| 5,0 bpw | 21,009 / 19,566 | 6 | 15,63 GiB | 0,013946 | 0,000877 | 96,80% | 8,3880 (-0,149%) |
| 4,0 bpw | 17,863 / 16,636 | 5 | 12,85 GiB | 0,026504 | 0,002352 | 95,39% | 8,4055 (+0,061%) |
| 3,5 bpw | 16,290 / 15,172 | 5 | 11,27 GiB | 0,041277 | 0,004390 | 93,79% | 8,4763 (+0,902%) |
| 3,0 bpw (esta ficha) | 14,718 / 13,707 | 5 | 9,83 GiB | 0,066234 | 0,008619 | 92,19% | 8,5865 (+2,215%) |
| BF16 referencia | 59,553 GB (tensores) | - | 50,24 GiB | 0,000000 | 0,000000 | 100,00% | 8,4005 (+0,000%) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 9,83 GiB para el decodificador de texto en EXL3 3,0 bpw, más 1,51 GiB para la torre de visión calibrada a 6,0 bpw (frente a 3,69 GiB en BF16). El checkpoint completo ocupa 13,707 GiB en disco.
- GPU recomendadas: plataformas etiquetadas en la model card como Blackwell y DGX Spark. Por el perfil de VRAM, encaja en GPUs de consumo de 16-24 GB (por ejemplo, RTX 4090 de 24 GB) y en GPUs de datacenter como A100 o H100 con holgura para contexto y lotes mayores.
- Cabe en GPU de consumo: sí, en tarjetas con al menos ~12-16 GB de VRAM efectiva para texto y visión, siempre que se use el backend ExLlamaV3.
- Opciones de despliegue: ExLlamaV3 (librería declarada `exllamav3`), con recetas y motor Hyperflare del autor. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-EXL3-3.0bpw (esta ficha) | 29,78B (27,86B texto + 1,92B visión) | No disponible (SWA-2048 + 13 capas globales) | EXL3 3,0 bpw, safetensors, 13,707 GiB | Apache 2.0 | PPL 8,5865 (+2,215% vs BF16), top-1 92,19% |
| Muse-Glimmer-1.5-30B-EXL3-4.0bpw | 29,78B | Igual que el base | EXL3 4,0 bpw, 16,636 GiB | Apache 2.0 | PPL 8,4055 (+0,061%), top-1 95,39%, VRAM texto 12,85 GiB |
| Muse-Glimmer-1.5-30B-EXL3-6.0bpw | 29,78B | Igual que el base | EXL3 6,0 bpw, 22,495 GiB | Apache 2.0 | PPL 8,4079 (+0,088%), top-1 98,54%, VRAM texto 18,65 GiB |
| Muse-Glimmer-1.5-30B (BF16) | 29,78B | Igual que el base | BF16, 59,553 GB en tensores | Apache 2.0 | Referencia de calidad, VRAM texto 50,24 GiB |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 3,0 bpw introduce una degradación medible: PPL +2,215% frente a BF16, KL medio 0,066234 y top-1 del 92,19%, con mayor impacto que en los rungs de 4,0 bpw o superiores.
- La torre de visión se cuantiza a 6,0 bpw con calibración basada en imágenes; su comportamiento en dominios visuales fuera de la calibración no está documentado.
- No hay información sobre sesgos, idiomas soportados ni evaluación de alucinación en la información disponible.
- La longitud máxima de contexto no está declarada; la arquitectura combina ventana deslizante de 2048 tokens con capas globales, lo que condiciona el rendimiento en contextos muy largos.
- El despliegue está orientado a ExLlamaV3; no se documenta compatibilidad con otros backends de inferencia.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar las condiciones del modelo base `meta-models/Muse-Glimmer-1.5-30B` y de los pesos derivados.
- El recuento de parámetros del repositorio no está verificado según la propia ficha de Hugging Face; no deben inferirse tamaños de VRAM a partir de él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aktor-lab/Muse-Glimmer-1.5-30B-EXL3-3.0bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Colección Muse-Glimmer-1.5-30B EXL3: https://huggingface.co/collections/aktor-lab/muse-glimmer-15-30b-exl3-6b25c3b6fa481a4771dceb0d
- Repositorio Hyperflare (motor y recetas): https://github.com/aktor-lab/Muse-Glimmer-1.5-30B-Hyperflare
- Manifiesto de integridad: https://huggingface.co/aktor-lab/Muse-Glimmer-1.5-30B-EXL3-3.0bpw/blob/main/SHA256SUMS.txt
- Rung 6,0 bpw: https://huggingface.co/aktor-lab/Muse-Glimmer-1.5-30B-EXL3-6.0bpw
- Rung 5,0 bpw: https://huggingface.co/aktor-lab/Muse-Glimmer-1.5-30B-EXL3-5.0bpw
- Rung 4,0 bpw: https://huggingface.co/aktor-lab/Muse-Glimmer-1.5-30B-EXL3-4.0bpw
- Rung 3,5 bpw: https://huggingface.co/aktor-lab/Muse-Glimmer-1.5-30B-EXL3-3.5bpw
- Sitio del autor: https://aktorlab.com
