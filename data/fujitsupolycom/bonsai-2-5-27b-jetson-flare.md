# FujitsuPolycom/Bonsai-2.5-27B-Jetson-Flare

## Resumen

Bonsai-2.5-27B-Jetson-Flare es una variante optimizada del modelo multimodal Ternary-Bonsai-2.5-27B (base de prism-ml) preparada por FujitsuPolycom para ejecutarse en NVIDIA Jetson Orin (arquitectura SM87 / ga10b) mediante el runtime Hyperflare, un motor de inferencia nativo en Rust y CUDA Driver API que prescinde de Python, PyTorch, GGUF y vLLM. El modelo combina un tronco ternario cuantizado a 1,625 bits (PTQ1_0), una cabeza MTP cuantizada en Q4_0 para decodificación especulativa y un codificador visual GPTQ, lo que permite desplegar un modelo de 27B de parámetros en una Jetson Orin Nano Super de 8 GB.

La ficha incluye dos ramas: `ga10b` (por defecto, visión y texto) y `text-only` (sin visión, con mayor capacidad de KV). Ambas comparten pesos idénticos del tronco y embeddings descargados a disco (~6,0 GiB deduplicados), y arrancan sobre `flare` v0.5.1+ sin modificaciones. La propuesta es relevante porque demuestra inferencia multimodal de un modelo de 27B en hardware de borde con 8 GB de memoria unificada, con velocidades de prefill superiores a 200 tok/s y decodificación de ~19-21 tok/s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida GDN (hybrid-gdn) con tronco ternario PTQ1_0, cabeza MTP Q4_0 y codificador visual GPTQ (Q4_A64/Q2_K16) |
| Parametros totales | 27B (según nombre del modelo; desglose exacto no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 30,7K tokens (ga10b, `--memory-limit 0.95`) y 45,7K tokens (text-only, `--memory-limit 0.95`); 24,7K-25,9K y 36,7K-37,5K respectivamente con `-200M` |
| Tipos de cuantizacion | Ternaria 1,625 bits (PTQ1_0) en el tronco; Q4_0 en la cabeza MTP; Q4_A64/Q2_K16 GPTQ en el codificador visual |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario de Flare/Hyperflare (no GGUF, no safetensors estándar); repo de 7,0 GB |

## Arquitectura y entrenamiento

El modelo parte de `prism-ml/Ternary-Bonsai-2.5-27B-GGUF` (relación `quantized`) y se reempaqueta para el runtime Hyperflare en SM87. La arquitectura es híbrida GDN (hybrid-gdn) con atención y capas recurrentes, e incorpora una cabeza MTP (multi-token prediction) para decodificación especulativa con ventanas W=1,2,4,5 y profundidad D=4. El tronco está cuantizado a 1,625 bits en formato ternario PTQ1_0, lo que reduce drásticamente la huella de memoria frente a pesos de 16 bits.

Las optimizaciones específicas para SM87 incluyen un layout denso dividido `B4b_10` con `BM=64` y 2 CTAs/SM para SwiGLU, `GROUP_M=2` en `ffn_down`, `chunk=512` con guardas de cola `d_active_m`, HMMA para Q4_0 con `GROUP_M=2`, y una `EngramTable` de embeddings de tokens descargada a disco en un solo plano (ahorra 244,8 MiB de RAM unificada). También se aplica Auto-TailSkip sin pérdida en la decodificación especulativa MTP. No se dispone de información sobre el dataset de entrenamiento original, número de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en el tronco ternario de 27B.
- Capacidad multimodal de imagen a texto (pipeline `image-text-to-text`) en la rama `ga10b`; la rama `text-only` desactiva la visión.
- Decodificación especulativa mediante cabeza MTP con Auto-TailSkip, que acelera la generación en contextos cortos y largos.
- Soporte de contexto largo: hasta 30,7K tokens con visión y 45,7K tokens en modo solo texto (con `--memory-limit 0.95`).
- Ejecución en hardware de borde NVIDIA Jetson Orin (SM87 / ga10b), incluida la Jetson Orin Nano Super de 8 GB.
- Embeddings de tokens descargados a disco con caché configurable (`--embedding-table-storage disk --embedding-table-cache-size 0`).
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Inferencia multimodal en dispositivos de borde: despliegue de un modelo de 27B con visión en una Jetson Orin Nano Super de 8 GB usando la rama `ga10b`, adecuado para aplicaciones robóticas o industriales donde no hay conectividad a la nube.
- Procesamiento OCR en el dispositivo: la model card reporta 4/4 en una prueba 4-Quad OCR en 3,31 s, lo que permite extraer texto de imágenes en campo sin enviar datos a servidores externos.
- Asistentes locales con contexto largo: la rama `text-only` soporta hasta 45,7K tokens de contexto, útil para resumir documentos extensos o mantener conversaciones multi-turno en entornos aislados.
- Análisis de documentos técnicos con imágenes: combinación de visión y contexto de 30,7K tokens para revisar manuales, planos o capturas de pantalla en una estación de trabajo embebida.
- Prototipado de agentes en borde: la decodificación especulativa MTP con Auto-TailSkip mantiene latencias de ~557 ms en colas cacheadas de 2,9K tokens + 59 tokens, adecuada para bucles de razonamiento cortos.
- Evaluación de cuantización ternaria: el modelo sirve como referencia para medir el impacto de PTQ1_0 en calidad y velocidad frente a cuantizaciones de mayor precisión en hardware SM87.
- Despliegue en Jetson AGX Orin de 32 GB o 64 GB: con JetPack estándar y `--memory-limit 0.95` se amplía la capacidad de KV hasta 30,7K (ga10b) o 45,7K (text-only), útil para servidores de borde con múltiples usuarios.

## Benchmarks y rendimiento

Los datos disponibles provienen de mediciones del autor en Jetson Orin Nano Super 8 GB (SM87, 8 SMs, NVMe, `jetson-orin-slim`, `cached_tokens=0`, `-200M`):

| Metrica | ga10b (visión + texto) | text-only |
|---|---|---|
| VRAM fija | 5,80 GiB | 5,60 GiB |
| KV en vivo (`-200M` stock / `#1272` / `0.95`) | 24,7K / 25,9K / 30,7K | 36,7K / 37,5K / 45,7K |
| Cold Prefill 2K / 5K / 10K / 20K | 212,8 / 212,2 / 207,3 / 195,5 tok/s | 213,9 / 212,4 / 206,3 / 194,0 tok/s |
| Decode corto (T=1.0, 10 prompts) | 19,5 tok/s medio (mediana 19,1, pico 25,9) | 21,1 tok/s medio (mediana 20,3, pico 26,4) |
| Cola cacheada (2,9K + 59t) | 561 ms | 558 ms |
| Contexto largo | 23,3 tok/s @ 19,4K; 21,1 tok/s @ 28,2K | 24,1 tok/s @ 20,3K; 25,2 tok/s @ 35,5K; NIAH PASS @ 42,9K |
| Calidad multimodal | 4/4 4-Quad OCR (3,31 s); vision_test 1,47 s | no aplica |

Comparativa Base vs. Rocket (text-only, `flare` sin modificar, `-200M`):

| Metrica | Base (c256, B0, TailSkip OFF) | Rocket (c512, B4b_10, Auto-TailSkip) | Ganancia |
|---|---:|---:|---:|
| Cold Prefill 2K-3,7K | 155,1 tok/s | 213,9 tok/s | +37,9% |
| Cold Prefill 18K-20K | 147,8 tok/s | 194,0 tok/s | +31,3% |
| Cold Prefill 35,5K-37K | 135,7 tok/s | 176,9 tok/s | +30,3% |
| Cola corta cacheada (2,9K + 59t) | 836,6 ms | 557,5 ms | 1,50x más rápido |
| Decode 10 prompts T=1.0 | 17,85 tok/s | 21,07 tok/s | +18,0% |
| Decode contexto largo 35,5K-37K | 18,77 tok/s | 25,22 tok/s | +34,4% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM fija: 5,80 GiB (ga10b) y 5,60 GiB (text-only) en Jetson Orin Nano Super 8 GB con `-200M`.
- GPU recomendadas: NVIDIA Jetson Orin Nano Super 8 GB (SM87, 8 SMs) para la configuración medida; Jetson AGX Orin 32 GB o 64 GB con JetPack estándar para mayor capacidad de KV.
- No se documenta compatibilidad con GPUs de escritorio (A100, H100, RTX 4090); el runtime está orientado a SM87/ga10b.
- Despliegue: runtime `flare` v0.5.1+ (Rust + CUDA Driver API) desde NVIDIA/hyperflare-inference; imagen `local-inference-lab/jetson-orin-slim` (7.940 MiB MemTotal) para Orin Nano 8 GB.
- Latencia y throughput: prefill de ~213 tok/s en 2K y ~194 tok/s en 20K; decode de ~19,5-21,1 tok/s en prompts cortos; cola cacheada de ~558-561 ms.
- Requiere `--embedding-table-storage disk --embedding-table-cache-size 0` y `drop_caches` en Orin Nano 8 GB para evitar swaps.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bonsai-2.5-27B-Jetson-Flare (este) | 27B (ternario 1,625 bits) | Hasta 45,7K (text-only) | Prefill ~213 tok/s, decode ~21 tok/s en Orin Nano 8 GB | Apache 2.0 | Hugging Face, runtime Flare |
| prism-ml/Ternary-Bonsai-2.5-27B-GGUF | 27B (ternario) | no disponible | no disponible | Apache 2.0 | Hugging Face (formato GGUF) |
| Modelos densos de 27B en 16 bits | ~27B | Típicamente 32K-128K | No ejecutables en 8 GB | Variable | Requieren GPU de 24 GB+ |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo está empaquetado exclusivamente para el runtime Hyperflare en SM87/ga10b; no es compatible con llama.cpp, vLLM, Ollama ni TGI.
- La cuantización ternaria PTQ1_0 a 1,625 bits puede degradar la calidad frente a pesos de mayor precisión; no se publican evaluaciones de calidad estándar.
- La rama `ga10b` consume más VRAM y reduce el contexto disponible frente a `text-only` (30,7K vs 45,7K con `0.95`).
- En Jetson Orin Nano 8 GB es necesario vaciar cachés de página y usar `--memory-limit -200M` con embeddings en disco para evitar swaps; sin estas opciones la latencia puede degradarse.
- No se documentan sesgos conocidos ni idiomas soportados; el modelo base es Qwen3.5 según las etiquetas, pero no hay confirmación explícita de cobertura multilingüe.
- Riesgo de alucinación no cuantificado en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el runtime Flare y las dependencias de NVIDIA tienen sus propias condiciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente (creado el 20 de diciembre de 2026) sin validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/FujitsuPolycom/Bonsai-2.5-27B-Jetson-Flare
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Runtime Hyperflare: https://github.com/NVIDIA/hyperflare-inference
- Releases de Flare: https://github.com/NVIDIA/hyperflare-inference/releases
- PR de glibc heap trimming: https://github.com/NVIDIA/hyperflare-inference/pull/1272
- Imagen Jetson Orin Slim: https://github.com/local-inference-lab/jetson-orin-slim
