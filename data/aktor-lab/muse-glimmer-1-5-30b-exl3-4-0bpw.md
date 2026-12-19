# aktor-lab/Muse-Glimmer-1.5-30B-EXL3-4.0bpw

## Resumen

Muse-Glimmer-1.5-30B-EXL3-4.0bpw es una cuantización de 4 bits por peso (4.0 bpw) del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicada por aktor-lab mediante ExLlamaV3 (formato EXL3). El modelo base combina un decodificador de texto denso de 27,86B parámetros con un codificador visual ViT-G/14 de 1,92B, sumando 29,78B parámetros totales, y está pensado para tareas de imagen-texto a texto (image-text-to-text) con soporte conversacional.

La relevancia de esta ficha radica en que reduce el peso en disco del checkpoint BF16 (59,55 GB de tensores, 50,24 GiB de VRAM de texto) hasta 17,863 GB en disco y 12,85 GiB de VRAM para el decodificador de texto, con una pérdida de calidad medida muy contenida: KL media de 0,026504, top-1 del 95,39% y un incremento de perplejidad de solo el +0,061% frente a la referencia BF16 (PPL 8,4005). Esto permite ejecutar un modelo multimodal de ~30B en GPU de consumo de gama alta o en plataformas como DGX Spark.

La cuantización mantiene intactos en BF16 los embeddings de texto (`embed_tokens` con `-eb 16`) y las 209 capas RMSNorm de texto, y aplica una torre visual calibrada a 6,0 bpw (1,43 GiB en disco, 1,51 GiB de VRAM) en lugar de la torre BF16 original (3,58 GiB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (decodificador de texto de 52 capas + codificador visual ViT-G/14) |
| Parametros totales | 29,78B (27,86B texto denso + 1,92B vision ViT-G/14) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 4.0 bpw (decodificador de texto), EXL3 6.0 bpw (`lm_head` y torre visual calibrada), BF16 (embeddings y RMSNorm de texto) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3, libreria exllamav3), 5 shards / 18 archivos |

## Arquitectura y entrenamiento

El decodificador de texto del modelo base es un transformer denso de 52 capas que combina 39 capas con atención de ventana deslizante (SWA-2048 con RoPE) y 13 capas globales sin codificación posicional (NoPE), con 32 cabezas de consulta y 2 de clave/valor (GQA). El codificador visual es un ViT-G/14 de 1,92B parámetros. En esta cuantización, las 416 proyecciones lineales del decodificador de texto se cuantizan a 4.0 bpw, la cabeza de salida `lm_head` a 6.0 bpw (`-hb 6`) y la torre visual a 6.0 bpw calibrada con imágenes (`-vb 6`), conservando embeddings y normalizaciones en BF16 exacto.

La cuantización se generó con ExLlamaV3 v1.7.4 (`813d9d3f`) usando los parámetros `-cb mul1 -hb 6 -vb 6 -eb 16`, calibrada sobre 250 secuencias de 2048 tokens, y evaluada frente a la referencia BF16 congelada sobre 116 filas retenidas y 130.956 posiciones en 8 dominios. No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens, ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno en modalidad imagen-texto a texto (pipeline `image-text-to-text`).
- Comprensión de imágenes mediante el codificador visual ViT-G/14 integrado.
- Razonamiento y generación de código y matemáticas: no disponible de forma explícita en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Atención al cliente multimodal: el modelo puede gestionar conversaciones con imágenes adjuntas (capturas, fotos de producto, documentos escaneados) gracias a su pipeline image-text-to-text y su decodificador conversacional; la ventana de contexto exacta no está declarada, por lo que habría que validarla antes de desplegar.
- Análisis documental con OCR asistido: extracción y resumen de información de facturas, formularios o tickets a partir de imágenes, ejecutando la torre visual cuantizada a 6.0 bpw con solo 1,51 GiB de VRAM.
- Asistencia en escritorio local con GPU de consumo: al ocupar 12,85 GiB de VRAM en texto más ~1,51 GiB en visión, cabe en GPUs de 24 GB (RTX 3090/4090) y en plataformas como DGX Spark, permitiendo inferencia privada sin salida de datos.
- Moderación de contenido visual: clasificación y descripción de imágenes en pipelines de revisión, aprovechando la reducción de huella de memoria para escalar varias instancias por nodo.
- Generación de descripciones y metadatos para catálogos de imágenes: etiquetado automático de productos o activos digitales con un modelo de ~30B cuantizado que mantiene el 95,39% de top-1 frente a BF16.
- Prototipado de agentes visuales en investigación: evaluación de flujos multi-paso con entrada de imagen en entornos con VRAM limitada, usando la escalera de cuantizaciones (3.0 a 6.0 bpw) para ajustar el compromiso calidad/memoria.
- Despliegue en servidores con múltiples réplicas: los 12,85 GiB de VRAM de texto permiten alojar varias instancias en una A100/H100 de 80 GB para servir cargas concurrentes de visión-lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de evaluación son métricas de fidelidad de la cuantización frente a la referencia BF16 (PPL 8,4005) sobre 116 filas retenidas y 130.956 posiciones en 8 dominios:

| Rung | Disco (GB / GiB) | Shards | VRAM texto | KL media | KL mediana | Top-1 | PPL (vs BF16 8,4005) |
|---|---:|---:|---:|---:|---:|---:|---:|
| 6.0 bpw | 24,154 / 22,495 | 7 | 18,65 GiB | 0,004116 | 0,000180 | 98,54% | 8,4079 (+0,088%) |
| 5.0 bpw | 21,009 / 19,566 | 6 | 15,63 GiB | 0,013946 | 0,000877 | 96,80% | 8,3880 (-0,149%) |
| 4.0 bpw (este repo) | 17,863 / 16,636 | 5 | 12,85 GiB | 0,026504 | 0,002352 | 95,39% | 8,4055 (+0,061%) |
| 3.5 bpw | 16,290 / 15,172 | 5 | 11,27 GiB | 0,041277 | 0,004390 | 93,79% | 8,4763 (+0,902%) |
| 3.0 bpw | 14,718 / 13,707 | 5 | 9,83 GiB | 0,066234 | 0,008619 | 92,19% | 8,5865 (+2,215%) |
| BF16 referencia | 59,553 (tensores) | - | 50,24 GiB | 0,000000 | 0,000000 | 100,00% | 8,4005 |

## Requisitos de hardware

- VRAM estimada para inferencia: 12,85 GiB para el decodificador de texto en 4.0 bpw, más aproximadamente 1,51 GiB para la torre visual calibrada a 6.0 bpw (frente a 3,69 GiB en BF16). El repo ocupa 25,6 GB en disco.
- GPU recomendadas: GPUs con 24 GB o más de VRAM (RTX 3090, RTX 4090, A100 40/80 GB, H100) para texto y visión simultáneos con margen para KV cache. El autor etiqueta el modelo para Blackwell y DGX Spark.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con holgura ajustada; en GPUs de 16 GB no cabe con la torre visual completa.
- Opciones de despliegue: ExLlamaV3 (formato nativo EXL3, librería declarada `exllamav3`) y el motor Hyperflare del autor (repositorio GitHub asociado). No se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B EXL3 4.0 bpw (este repo) | 29,78B (27,86B texto + 1,92B vision) | No disponible | Top-1 95,39%, PPL +0,061% vs BF16 | Apache-2.0 | Hugging Face (42 descargas) |
| Muse-Glimmer-1.5-30B EXL3 6.0 bpw | 29,78B | No disponible | Top-1 98,54%, PPL +0,088% vs BF16 | Apache-2.0 | Hugging Face (misma colección) |
| Muse-Glimmer-1.5-30B EXL3 3.0 bpw | 29,78B | No disponible | Top-1 92,19%, PPL +2,215% vs BF16 | Apache-2.0 | Hugging Face (misma colección) |
| Muse-Glimmer-1.5-30B BF16 (base) | 29,78B | No disponible | Referencia (PPL 8,4005) | Apache-2.0 | Hugging Face |

No se dispone de datos de modelos de otros autores para una comparativa cruzada; las alternativas listadas son variantes de cuantización del mismo modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al tratarse de un modelo multimodal, es esperable heredar los sesgos del dataset de entrenamiento del modelo base, pero no hay documentación al respecto.
- Riesgo de alucinación: no cuantificado en la información disponible; la cuantización a 4.0 bpw introduce una degradación medible (top-1 del 95,39% frente al 100% de BF16) que puede aumentar errores en tareas sensibles.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están declarados; no se debe asumir cobertura multilingüe sin validación.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `meta-models/Muse-Glimmer-1.5-30B` y las dependencias de ExLlamaV3.
- Caveats para producción: el formato EXL3 requiere ExLlamaV3 o el motor Hyperflare; no hay soporte declarado para vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad. La torre visual cuantizada a 6.0 bpw puede degradar tareas de percepción fina (OCR de baja resolución, detalles pequeños) frente a la torre BF16. El recuento de parámetros está marcado como no verificado por Hugging Face. El modelo tiene solo 42 descargas y 0 likes, por lo que la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/aktor-lab/Muse-Glimmer-1.5-30B-EXL3-4.0bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Colección EXL3: https://huggingface.co/collections/aktor-lab/muse-glimmer-15-30b-exl3-6b25c3b6fa481a4771dceb0d
- Repositorio Hyperflare (GitHub): https://github.com/aktor-lab/Muse-Glimmer-1.5-30B-Hyperflare
- Variante 6.0 bpw: https://huggingface.co/aktor-lab/Muse-Glimmer-1.5-30B-EXL3-6.0bpw
- Variante 5.0 bpw: https://huggingface.co/aktor-lab/Muse-Glimmer-1.5-30B-EXL3-5.0bpw
- Variante 3.5 bpw: https://huggingface.co/aktor-lab/Muse-Glimmer-1.5-30B-EXL3-3.5bpw
- Variante 3.0 bpw: https://huggingface.co/aktor-lab/Muse-Glimmer-1.5-30B-EXL3-3.0bpw
- Manifest de integridad: https://huggingface.co/aktor-lab/Muse-Glimmer-1.5-30B-EXL3-4.0bpw/blob/main/SHA256SUMS.txt
- Sitio del autor: https://aktorlab.com
