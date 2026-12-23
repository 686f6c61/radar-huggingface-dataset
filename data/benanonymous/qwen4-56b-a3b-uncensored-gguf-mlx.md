# benANONYMOUS/Qwen4-56B-A3B-Uncensored-GGUF.MLX

## Resumen

Qwen4-56B-A3B-Uncensored-GGUF.MLX es una distribución comunitaria del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario benANONYMOUS bajo el identificador `benANONYMOUS/Qwen4-56B-A3B-Uncensored-GGUF.MLX`. Se trata de una variante "abliterated" (sin censura) con cuantizaciones mixtas en formato GGUF y MLX, orientada a su ejecución en llama.cpp, motores GGUF compatibles y flujos de trabajo con Apple Silicon. El repositorio declara 56.376.690.560 parámetros en los metadatos del Hub, aunque el modelo base indicado es `Qwen/Qwen4-35B-A3B`, una discrepancia de nomenclatura que el propio autor reconoce en la model card.

La ficha se apoya en la información disponible en la model card, que es parcial: no se documentan longitudes de contexto, idiomas soportados ni resultados de benchmarks de calidad (MMLU, HumanEval, etc.). Sí se publican mediciones de rendimiento de inferencia (prefill y decode) sobre hardware concreto, así como detalles de las variantes de cuantización y de la estructura del repositorio (copias stock, Maya y Strata).

El modelo es relevante para desarrolladores que necesitan un MoE grande con salida de texto e imagen (pipeline `image-text-to-text`), sin restricciones de contenido, y con opciones de despliegue local en cuantizaciones de 22-27 GB. La licencia declarada es Apache 2.0, lo que facilita el uso comercial, aunque la naturaleza "uncensored" introduce riesgos de contenido que deben gestionarse en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) de la familia Qwen4; detalles de capas y enrutado no disponibles |
| Parámetros totales | 56.376.690.560 (metadatos del Hub) |
| Parámetros activos | Designación "A3B" en el nombre; número exacto no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | IQ3_XXS, Q3_K_XL, Q5_K_XL, BF16 (objetivos declarados); también IQ1_M, IQ3_M, IQ4_NL (PLE), Q8_0 (Engram), F16 (mmproj) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF y MLX; también safetensors en el repo (librería transformers) |

## Arquitectura y entrenamiento

La model card describe un esquema conceptual de inferencia MoE, pero advierte explícitamente de que no es un diagrama verificado capa por capa del checkpoint. El modelo base es `Qwen/Qwen4-35B-A3B`, y la designación "56B A3B" se mantiene como nombre del repositorio. El autor indica que la arquitectura, el enrutado de expertos, la longitud de contexto y los metadatos del tokenizador deben consultarse en los archivos de configuración y tokenizador del propio repositorio, no en la model card.

En cuanto a las cuantizaciones, se describen variantes híbridas estrictas 1/3/5: gates IQ1_M, expertos down protegidos a IQ3 y tensores pequeños en Q3/Q5, con embedding de tokens y salida en Q5_K. La tabla PLE (n-gram) usa IQ4_NL porque su forma de 128 columnas no admite tipos de bloque 256. Las normas 1-D y tensores de router se copian en F32, `ple_conv1d` en F16 por restricción de forma, y se fijan `hc_*_fn` en F32 y `engram_kv`/`indexer.proj` en BF16. No se documentan datos de entrenamiento (número de tokens, composición del dataset) ni si hubo RLHF o DPO; la etiqueta "abliterated" sugiere una modificación posterior para eliminar rechazos, pero el procedimiento no se detalla.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `conversational`).
- Procesamiento de imagen y texto (`image-text-to-text`), con mmproj en F16/BF16 para la torre de visión.
- Razonamiento (etiquetas `reasoning`, `efficient-thinking`, `token-efficient` en los tags).
- Capacidades agénticas y de terminal (`agentic`, `terminal-bench` en los tags).
- Soporte de cuantización mixta y despliegue en llama.cpp y MLX.
- Variante "uncensored"/"abliterated": ausencia de rechazos por contenido, según la model card.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistente conversacional local sin filtros: el modelo puede gestionar diálogos multi-turno en llama.cpp o MLX, aprovechando su naturaleza abliterated para dominios donde los rechazos de contenido son un obstáculo (investigación de seguridad, redacción creativa sin restricciones).
- Análisis de imágenes en local: con el mmproj en F16/BF16, se puede integrar en flujos de descripción de imágenes o extracción de información visual sin depender de API externas.
- Agentes de terminal y automatización: los tags `agentic` y `terminal-bench` sugieren uso en tareas de línea de comandos y razonamiento multi-paso, aunque no se documentan resultados de benchmark que lo confirmen.
- Despliegue en Apple Silicon: las variantes MLX (IQ3_XXS, Q3_K_XL, Q5_K_XL, BF16) permiten ejecutar el modelo en Macs con memoria unificada, usando el loader MLX correspondiente.
- Inferencia en GPU con llama.cpp: los GGUF de 22,4 GB (IQ1_M) y 26,8 GB (IQ3_M) caben en GPUs de 24-32 GB de VRAM, adecuados para estaciones de trabajo con una sola GPU.
- Experimentación con cuantización mixta: el repositorio documenta perfiles de expertos y variantes Strata/Maya, útil para investigadores que estudian técnicas de cuantización (gsq, rco, ist-daslab) sobre modelos MoE.

## Benchmarks y rendimiento

La model card no publica benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.). Sí incluye mediciones de inferencia realizadas el 2026-12-22 sobre AMD Ryzen 9 5950X (16c/32t), 121 GiB RAM, AMD Radeon RX 6800 XT 16 GB (gfx1030, ROCm/HIP), Ubuntu 26.04.1 LTS, con prompt de 860 tokens (Maya) o 836 tokens (Strata), generación de 59-128 tokens, temperatura 0 y KV int8.

| Build | Motor | Prefill | Decode |
|---|---|---:|---:|
| IQ1_M | Maya (`maya-qwen4moe`, MTP drafting) | 153 tok/s | 89,5 tok/s |
| IQ3_M | Maya | 121 tok/s | 102 tok/s |
| IQ1_M | Strata (motor nativo q4_lite, `--spec 2`, perfil uniforme) | 364 tok/s | 104 tok/s |

No se han publicado resultados de benchmarks de calidad en la información disponible.

## Requisitos de hardware

- VRAM estimada: IQ1_M ocupa 22,4 GB en un solo archivo GGUF; IQ3_M ocupa 26,8 GB. Las variantes Maya/Strata separan el tronco (10,3-15,3 GB) del archivo Engram compartido (11,5 GB) y el mmproj de visión, lo que permite repartir la carga.
- GPU recomendadas: el autor midió con una AMD Radeon RX 6800 XT de 16 GB (gfx1030, ROCm/HIP), lo que indica que el modelo puede ejecutarse con memoria parcialmente en RAM del sistema (121 GiB en su configuración). Para carga completa en VRAM se necesitan GPUs de 24-32 GB (RTX 3090/4090, A6000) o superiores (A100, H100) para las variantes BF16.
- Consumer GPU: sí cabe en GPUs de 24 GB con las cuantizaciones IQ1_M/IQ3_M, y en GPUs de 16 GB con reparto a RAM del sistema como en la medición del autor.
- Opciones de despliegue: llama.cpp (GGUF), motores Maya y Strata propios del autor, MLX para Apple Silicon, y transformers/safetensors en el repo.
- Latencia y throughput: prefill de 121-364 tok/s y decode de 89,5-104 tok/s según build y motor, medidos en el hardware descrito.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-56B-A3B-Uncensored (este) | 56,4B totales, A3B activos | No disponible | Apache 2.0 | GGUF, MLX, safetensors |
| Qwen/Qwen4-35B-A3B (base) | 35B (según nombre) | No disponible | No disponible | Hugging Face |
| Huihui-AI Qwen4 35B A3B abliterated GGUF | 35B (según nombre) | No disponible | No disponible | GGUF |

La model card advierte de que el repositorio Huihui-AI enlazado es un modelo relacionado de 35B abliterated, no este build de 56B, y que sus detalles de arquitectura y tamaños de cuantización no deben asumirse para este repositorio. No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- Discrepancia de nomenclatura: el repositorio se llama "56B A3B" pero el modelo base es Qwen4-35B-A3B; el autor reconoce que los metadatos de arquitectura deben verificarse en los archivos del repo.
- Naturaleza "uncensored"/"abliterated": el modelo está diseñado para no rechazar contenido; en producción requiere filtros y políticas de uso adicionales.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad; como todo modelo generativo, puede producir contenido incorrecto.
- Contexto e idiomas: no disponibles; no se puede planificar el uso multilingüe ni de contexto largo con la información proporcionada.
- Licencia Apache 2.0 declarada, pero la modificación abliterated y las cuantizaciones comunitarias pueden introducir obligaciones o incertidumbres adicionales según el uso.
- Tamaño del repo: 1.295,2 GB, lo que implica requisitos de almacenamiento considerables y descargas largas.
- Sin comandos de lanzamiento verificados: la model card indica que no se suministra un comando de ejecución porque los nombres de archivo, el diseño de directorios y las versiones de runtime no se han establecido de forma independiente.
- Las cuantizaciones IQ1_M/IQ3_M son agresivas y pueden degradar la calidad respecto a BF16; no hay benchmarks que cuantifiquen esa pérdida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/benANONYMOUS/Qwen4-56B-A3B-Uncensored-GGUF.MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Discord de la comunidad: https://discord.gg/nW6XkHmd3W
- YouTube del autor: https://www.youtube.com/@frozennorthproductions
- Repositorio Huihui-AI relacionado (mencionado en la model card, no enlazado explícitamente en la información disponible)
