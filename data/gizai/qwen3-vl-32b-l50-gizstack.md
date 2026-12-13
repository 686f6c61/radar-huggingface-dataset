# gizai/Qwen3-VL-32B-L50-gizstack

## Resumen

Qwen3-VL-32B-L50-gizstack es un paquete preconvertido del codificador de texto multimodal Qwen3-VL-32B-Instruct de Alibaba, publicado por gizai dentro del ecosistema GizStack. No es un checkpoint estándar de Transformers, vLLM o llama.cpp: se distribuye en el formato propietario gizstack, con los pesos organizados por ramas (la rama `q4_k` en `main`) y bloques GGUF Q4_K/Q6_K conservados. El paquete ocupa 14,96 GB frente a los aproximadamente 66 GB del checkpoint BF16 original, una reducción de 4,4 veces, e incluye una torre de visión de 356 MB.

El modelo conserva únicamente las primeras 50 capas del transformer del modelo base, por lo que los 14.747.845.120 parámetros declarados en safetensors no equivalen al total del Qwen3-VL-32B original. Su propósito es actuar como servidor compartido de acondicionamiento multimodal (texto e imagen) para pipelines de generación de vídeo e imagen, concretamente MiniMax-H3 para vídeo y MiniMax-H3-Image para edición con múltiples referencias, evitando duplicar un codificador de 66 GB en cada GPU.

La relevancia del paquete es fundamentalmente de infraestructura: permite servir un codificador multimodal de gran tamaño en GPUs de consumo mediante el motor nativo `@giz/llm`, sin Python, sin PyTorch y sin ComfyUI. La licencia del paquete es Apache-2.0, pero el runtime de inferencia es un binario cerrado bajo la GizStack Inference Free License, mientras que el compilador, el runtime de bajo nivel, el IR de kernels y la CLI son código abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL) truncado a las primeras 50 capas, con torre de visión |
| Parametros totales | 14.747.845.120 (según safetensors del paquete) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4_k y q6_k (bloques GGUF Q4_K/Q6_K); etiqueta 8-bit en metadatos |
| Idiomas soportados | en, zh, ko, ja, multilingual |
| Licencia | Apache-2.0 (pesos); runtime bajo GizStack Inference Free License |
| Formato de pesos | gizstack (ramas por formato, `q4_k` en `main`); safetensors como contenedor declarado; no compatible con GGUF estándar, vLLM ni Transformers |

## Arquitectura y entrenamiento

El modelo base es Qwen3-VL-32B-Instruct, un transformer multimodal de Alibaba con torre de visión para entrada de imagen y vídeo. Este paquete no reentrena el modelo: aplica una conversión de formato y una poda de capas, conservando las primeras 50 capas del transformer junto con la torre de visión completa (356 MB) y cuantizando los pesos en bloques Q4_K y Q6_K. El resultado se empaqueta en el formato gizstack, con cada variante de cuantización accesible como rama del repositorio.

La innovación técnica no está en el entrenamiento sino en el runtime: Gizlang compila el codificador multimodal al mismo motor nativo que los diffusion transformers, las VAE y el flujo óptico, con gestión automática de memoria que permite ejecutar en GPUs de 8 GB mediante streaming de capas sin flags de low-VRAM. El paquete incluye caché de embeddings de visión por SHA-256 en RAM del host y expone una API compatible con OpenAI (`POST /v1/embeddings`) para servir simultáneamente los pipelines `h3` y `h3-image`. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni las fases de RLHF o DPO del modelo base en la documentación proporcionada.

## Capacidades

- Extracción de características y embeddings multimodales de texto e imagen, con pipeline declarado `feature-extraction`.
- Acondicionamiento de texto para generación de vídeo (MiniMax-H3) y de imagen (MiniMax-H3-Image, FLUX.3, Z-Image Turbo, Krea 2 Turbo, Ming-Image 0.2 Design).
- Codificación de imágenes de referencia para edición multi-referencia, con hasta 16 imágenes de referencia en H3-Image.
- Caché de embeddings de visión por hash SHA-256 para reutilización entre peticiones.
- Servidor compartido con API compatible con OpenAI (`/v1/embeddings`) para múltiples pipelines simultáneos.
- Soporte multilingüe en inglés, chino, coreano, japonés y otros idiomas.
- Ejecución en GPUs de consumo de 8 GB mediante streaming de capas.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento en este paquete, orientado exclusivamente a acondicionamiento.

## Casos de uso

- Servidor compartido de codificador multimodal: una sola instancia de 14,96 GB sirve a los pipelines de vídeo e imagen en la misma máquina, evitando cargar un codificador BF16 de 66 GB por cada GPU y reduciendo el consumo de VRAM agregado.
- Generación de vídeo con audio en GPUs de 16 GB: con MiniMax-H3 a 832x480 y 124 fotogramas en 6 pasos, el stack completa la inferencia en 31,5 s en una RTX 4070 Ti SUPER, lo que permite iterar prompts de vídeo en estaciones de trabajo de gama alta para consumidor.
- Generación de vídeo en portátiles de 8 GB: en una RTX 4060 Laptop el pipeline completa 113,7 s en caliente, habilitando prototipado de vídeo en hardware que antes producía OOM.
- Edición de imagen con múltiples referencias: con H3-Image y hasta 16 imágenes de referencia, el codificador genera los embeddings de condición para tareas de edición con sujeto consistente, útil en flujos de diseño de producto y retoque.
- Generación de imagen de alta resolución: con FLUX.3 en 1024x1024 y 16 pasos, el codificador tarda 0,04 s por paso de texto en una RTX 4080 SUPER, lo que hace viable la generación interactiva con caché de pasos.
- Diseño gráfico con texto exacto y canal alfa: con Ming-Image 0.2 Design a 1024x1024 y 12 pasos, el codificador arranca en frío en 3 s mediante streaming de capas INT4/INT8, adecuado para pipelines de cartelería y composición tipográfica.
- Despliegue sin dependencias de Python: equipos que necesitan empaquetar generación multimedia en contenedores mínimos o entornos sin CUDA toolkit pueden usar la CLI `giz` y el runtime nativo, eliminando la cadena PyTorch/ComfyUI.

## Benchmarks y rendimiento

Los datos publicados corresponden a los pipelines completos que consumen este codificador, no a benchmarks académicos del codificador aislado.

| Modelo | Carga | Hardware | Gizlang | Baseline | Notas |
|---|---|---|---|---|---|
| MiniMax-H3 (vídeo + audio) | 832x480, 124 frames, 6 pasos | RTX 4070 Ti SUPER 16 GB | 31,5 s (4,29 s/paso, 5,73 s VAE) | WanGP: 85 s | 2,70x más rápido |
| MiniMax-H3 (vídeo + audio) | 832x480, 124 frames, 6 pasos | RTX 4060 Laptop 8 GB | 113,7 s en caliente | OOM | Funciona en 8 GB |
| FastH3 Omni (Ref2VA) | 832x480, 107 frames, 1 ref, 8 pasos | RTX 4090 / RTX 4070 Ti SUPER | 18,9 s / 29,3 s | no disponible | 8 pasos destilados |
| LTX-2.5 Distilled | 832x480, 97 frames | RTX 4070 Ti SUPER / RTX 4060 | 16,9-17,3 s / 43-47 s | no disponible | Streaming en 8 GB |
| FLUX.3 [klein] (imagen) | 1024x1024, 16 pasos | RTX 4080 SUPER 16 GB | 0,04 s TE, 1,95 s con caché, 2,33 s INT4 | ComfyUI: 0,19 s TE, 3,31 s | 4,75x más rápido en TE |
| FLUX.3 [klein] (edición multi-ref) | 1248x832, 1-2 refs INT8 | RTX 4080 SUPER 16 GB | 4,25 s / 6,86 s | ComfyUI: 6,63 s / 11,77 s | 1,56x / 1,72x más rápido |
| Z-Image Turbo | 1024x1024, 8 pasos | RTX 4060 Laptop 8 GB | 9,0-9,5 s en caliente | no disponible | 10,8 s en 16 GB |
| Krea 2 Turbo | 1024x1024, 8 pasos SVDQuant W4A4 | RTX 4060 Laptop 8 GB | 15-17 s en caliente | no disponible | Comparte TE con FLUX.3 |
| Ming-Image 0.2 Design | 1024x1024, 12 pasos | GPU NVIDIA 8 GB+ | 3 s TE en frío | no disponible | Streaming INT4/INT8 |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) para este paquete en la información disponible.

## Requisitos de hardware

- VRAM para el codificador: el paquete pesa 14,96 GB en disco; con streaming de capas puede ejecutarse en GPUs de 8 GB, aunque el requisito exacto de VRAM para el codificador aislado no está especificado.
- GPUs recomendadas: RTX 4090 y RTX 4080 SUPER para pipelines de imagen y vídeo a resolución completa; RTX 4070 Ti SUPER de 16 GB para vídeo 832x480; RTX 4060 Laptop de 8 GB como mínimo validado con streaming.
- Cabe en GPU de consumo: sí, con validación explícita en RTX 4060 Laptop de 8 GB (MiniMax-H3, LTX-2.5, Z-Image Turbo, Krea 2 Turbo) y en RTX 4070 Ti SUPER, RTX 4080 SUPER y RTX 4090.
- Despliegue: exclusivamente mediante la CLI `giz` y el runtime `@giz/llm` de GizStack, instalable por npm (`@gizai/cli`) o binario directo en Linux, macOS y Windows. No es compatible con vLLM, Transformers, llama.cpp, Ollama ni TGI.
- Latencia del codificador: 0,04 s por paso de texto en FLUX.3 a 1024x1024 en RTX 4080 SUPER; 3 s de arranque en frío con Ming-Image 0.2 Design en 8 GB.
- Throughput: no disponible de forma agregada; el servidor admite peticiones concurrentes de los pipelines `h3` y `h3-image` sobre la misma instancia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen3-VL-32B-L50-gizstack | 14,75 B (50 capas) | no disponible | gizstack q4_k/q6_k | Apache-2.0 (pesos) | GizStack `@giz/llm` |
| Qwen/Qwen3-VL-32B-Instruct | 32 B (aproximado) | no disponible | safetensors BF16 | Apache-2.0 | Transformers, vLLM, TGI |
| Codificador de FLUX.3 | no disponible | no disponible | según distribución | no disponible | ComfyUI, GizStack |
| Qwen3-VL-4B (usado por Krea 2 Turbo) | 4 B (aproximado) | no disponible | safetensors, GGUF | Apache-2.0 | Transformers, GizStack |

La comparación directa con codificadores alternativos de la misma categoría (T5-XXL, CLIP, Qwen3-VL-4B) no está disponible en la información proporcionada. La ventaja diferencial del paquete es el tamaño reducido (14,96 GB frente a 66 GB) y la integración nativa con los pipelines de GizStack; la desventaja es la dependencia de un runtime cerrado y la incompatibilidad con el ecosistema estándar.

## Limitaciones y advertencias

- El paquete no es un checkpoint estándar: vLLM, Transformers y llama.cpp no pueden cargarlo. Cualquier integración requiere la CLI `giz` y el runtime `@giz/llm`.
- El runtime de inferencia es un binario cerrado bajo la GizStack Inference Free License, no Apache-2.0; solo los pesos y el compilador son abiertos.
- El modelo está truncado a las primeras 50 capas, por lo que no reproduce el comportamiento del Qwen3-VL-32B-Instruct completo y no debe usarse como sustituto general del modelo base.
- Orientado exclusivamente a extracción de características y acondicionamiento; no se documentan capacidades de generación de texto libre, tool calling ni agentes.
- Los benchmarks publicados miden pipelines completos de generación, no el codificador aislado, y no permiten comparaciones académicas directas.
- Riesgo de sesgos y alucinaciones heredado del modelo base Qwen3-VL, no evaluado en la documentación del paquete.
- Los pesos de los modelos de difusión descendentes se descargan por separado y están sujetos a sus propias licencias y términos territoriales, incluidos los de MiniMax-H3.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del paquete.
- La fecha de creación del repositorio (2026-12-13) es posterior a la fecha habitual de publicación de Qwen3-VL; conviene verificar la procedencia y la integridad de los pesos antes de usarlos en producción.
- No se especifica la longitud de contexto soportada ni el número de tokens de entrenamiento del modelo base en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gizai/Qwen3-VL-32B-L50-gizstack
- Rama de cuantización q4_k: https://huggingface.co/gizai/Qwen3-VL-32B-L50-gizstack/tree/q4_k
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Documentación de formatos gizstack: https://gizstack.com/docs/platform/llm-formats#gizstack-the-gizstack-weights-format
- Licencia del runtime: https://gizstack.com/license#gizstack-inference
- Repositorio del compilador gizlang: https://github.com/gizai/gizlang
- Plataforma giz.ai: https://giz.ai
- Paquete relacionado Ming-Image-0.2-Design: https://huggingface.co/gizai/Ming-Image-0.2-Design-Text-Gizlang-INT4
- Instalador: https://gizstack.com/install
