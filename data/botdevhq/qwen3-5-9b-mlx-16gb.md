# botdevhq/Qwen3.5-9B-MLX-16GB

## Resumen

Qwen3.5-9B-MLX-16GB es una cuantización comunitaria del modelo Qwen/Qwen3.5-9B, publicada por el usuario botdevhq, orientada específicamente a Macs con Apple Silicon y 16 GB de memoria unificada. El autor convierte directamente los pesos BF16 oficiales a un formato MLX con cuantización affine de 6 bits (grupo 64) en el tronco de texto, embeddings y cabeza del modelo de lenguaje, manteniendo el codificador de visión en BF16 e incluyendo una cabeza de predicción multi-token (MTP) en BF16 más 8 bits en la misma descarga.

El paquete ocupa 7,9 GiB (7,90 GiB de pesos en dos shards) y está diseñado para caber bajo un techo de GPU de 12 GiB sin swap, lo que lo hace viable en el límite de memoria de un Mac de 16 GB. Según las mediciones del autor en un M4 Pro, alcanza 64,1 tok/s en decodificación de código (hasta 92-109 tok/s en ráfagas estructuradas con MTP), 12,3 s de prefill en frío para 4K y 0,16 s en caché para prompts de agente.

La relevancia de esta ficha radica en que ejemplifica el ecosistema de cuantizaciones MLX optimizadas para hardware de consumo, con soporte de visión, tool calling y ventana de contexto de 65.536 tokens, todo bajo licencia Apache 2.0 heredada del modelo base. No es una publicación oficial de Qwen ni de Alibaba.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5) con cabeza MTP y codificador de visión; formato MLX |
| Parámetros totales | No disponible (el recuento del repo no está verificado; no se infiere del tamaño) |
| Parámetros activos | No disponible |
| Longitud de contexto | 65.536 tokens (configurado con `--ctx-size 65536` en las pruebas del autor) |
| Tipos de cuantización | Texto, embeddings y cabeza LM: 6 bits affine grupo 64; codificador de visión: BF16; cabeza MTP: BF16 + 8 bits affine; KV cache cuantizable a 8 bits (`--kv-quant 8`) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3.5-9B) |
| Formato de pesos | Safetensors en formato MLX (2 shards, 7,90 GiB) |
| Librería | mlx |
| Pipeline | image-text-to-text |
| Tamaño del repo | 8,5 GB |
| Modelo base | Qwen/Qwen3.5-9B |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-9B, un transformer multimodal de la familia Qwen3.5. Esta release no entrena el modelo desde cero: parte de los pesos BF16 oficiales de Qwen/Qwen3.5-9B y aplica una cuantización affine de 6 bits con grupo de 64 sobre el tronco de texto, los embeddings y la cabeza del modelo de lenguaje. El codificador de visión se conserva íntegro en BF16 para preservar la calidad en tareas de imagen, y se añade una cabeza de predicción multi-token (MTP) en BF16 más 8 bits affine que permite decodificación especulativa sin drafter externo (`--mtp --no-drafter`).

La innovación técnica destacable es la integración de MTP dentro de la misma descarga para acelerar la decodificación en hardware Apple Silicon, junto con la cuantización selectiva por componente (6 bits en texto, BF16 en visión) que equilibra tamaño y calidad. El autor reporta que la cuantización se hizo directamente desde los pesos BF16 upstream, no repackeando una cuantización comunitaria. No se dispone de información sobre el dataset de entrenamiento original, número de tokens, composición ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento y generación de código, con mediciones específicas de decodificación de código en las pruebas del autor.
- Comprensión de imagen (image-text-to-text): el autor reporta 45/49 aciertos en una suite de visión que incluye capturas de pantalla, OCR y tool calling.
- Tool calling / function calling, con 4/4 aciertos en pruebas de tool-call de contexto largo (32K).
- Modo thinking (etiquetas think) desactivable para extracción estructurada, con 4/5 en canary y 17/20 en suite completa.
- Decodificación especulativa mediante cabeza MTP integrada.
- Soporte de agentes multi-paso y prompts de agente con caché (0,16 s en caché).
- Capacidad de visión con codificador BF16 intacto.

## Casos de uso

- Asistente de código local en Mac de 16 GB: el modelo alcanza 64,1 tok/s en decodificación de código y 12,3 s de prefill para 4K, lo que permite ciclos de edición interactivos en un IDE sin depender de la nube. El autor reporta 3/8 en tareas end-to-end de PRs reales sobre 8 repositorios.
- Atención al cliente automatizada multilingüe (en/zh): con 65.536 tokens de contexto y caché de prompts de agente en 0,16 s, puede gestionar conversaciones multi-turno con historial largo y respuestas rápidas en producción local.
- Procesamiento de documentos con OCR y capturas de pantalla: el codificador de visión en BF16 y los 45/49 aciertos en la suite de visión lo hacen adecuado para extraer texto e información estructurada de imágenes en flujos locales.
- Extracción estructurada de datos con thinking desactivado: el autor mide 17/20 en suite completa con mediana de 1,23 s, útil para pipelines de parsing de formularios o informes donde la latencia importa.
- Agentes con tool calling en contexto largo: los 4/4 aciertos en pruebas de 32K lo habilitan para agentes que mantienen estado extenso y llaman a herramientas externas (APIs, bases de datos) desde un Mac.
- Servidor local compatible con OpenAI: el runtime `mlx-serve` expone una API OpenAI-compatible en `http://127.0.0.1:8080/v1`, integrable con clientes como Claude Code, Cursor, Cline, Open WebUI o `pi`.
- Prototipado de visión + lenguaje en investigación: permite experimentar con modelos multimodales cuantizados en hardware de consumo sin GPU dedicada.

## Benchmarks y rendimiento

Mediciones del autor en Apple M4 Pro (techo de GPU de 12 GiB, límite de Mac de 16 GB), con `mlx-serve v26.12.4-botdev.12` y configuración `--ctx-size 65536 --max-concurrent 2 --kv-quant 8 --mtp --no-drafter --max-resident-models 1 --gpu-ceiling-gib 12`:

| Prueba | Resultado |
|---|---|
| Tamaño de descarga | 7,9 GiB (7,90 GiB en 2 shards) |
| Presupuesto de memoria | Cabe bajo 12,0 GiB de techo de GPU (0 swapouts, 0 OOM) |
| Tiempo de carga en caliente | 2,2 s |
| Prefill en frío de código 4K | 329 tok/s (12,3 s) |
| Decodificación de código 4K | 64,1 tok/s (92-109 tok/s en ráfagas estructuradas con MTP) |
| Prompt de agente 13K en frío / en caché | 38,7 s (337 tok/s) / 0,16 s en caché |
| Tool-call en contexto largo 32K | 4/4 PASS |
| Suite de visión (capturas, OCR, tool call) | 45/49 PASS |
| Extracción estructurada (thinking off) | 4/5 canary (mediana 2,95 s); 17/20 suite completa (mediana 1,23 s) |
| PRs reales end-to-end (8 repos) | 3/8 (vs 0/8 en el default anterior de 16 GB) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 7,90 GiB de pesos; el autor lo valida bajo un techo de GPU de 12 GiB con 0 swapouts en un Mac de 16 GB.
- GPU recomendadas: Apple Silicon con 16 GB de memoria unificada como mínimo (validado en M4 Pro). No está diseñado para GPUs NVIDIA/AMD; el formato MLX es específico de Apple Silicon.
- Cabe en GPU de consumo: sí, en Macs Apple Silicon de 16 GB; no aplica a GPUs de consumo convencionales por el formato MLX.
- Opciones de despliegue: `mlx-serve` (v26.12.4-botdev.12 o superior), runtime `botdev-local` 0.2.6 o superior; servidor OpenAI-compatible en `http://127.0.0.1:8080/v1`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 64,1 tok/s en decodificación de código 4K; 329 tok/s en prefill 4K; 337 tok/s en prefill 13K; 0,16 s en prompt de agente cacheado; carga en caliente 2,2 s.
- Requisitos de sistema: macOS 26.2 o superior; no requiere brew, Xcode ni Python para el instalador `botdev`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-MLX-16GB (este) | No disponible (base 9B) | 65.536 | Apache 2.0 | Hugging Face, MLX | Cuantización 6 bits para Mac de 16 GB, visión BF16, MTP |
| Qwen/Qwen3.5-9B (base) | 9B (según nombre) | No disponible | Apache 2.0 | Hugging Face | Pesos BF16 oficiales; requiere más memoria |
| Ternary-Bonsai 27B | 27B (según nombre) | No disponible | No disponible | Default anterior de 16 GB en botdev | Reemplazado por este modelo según el autor; 0/8 en PRs reales frente a 3/8 de este |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés y chino; no hay soporte declarado de español ni otros idiomas.
- Es una cuantización comunitaria no oficial: no está afiliada ni respaldada por Qwen ni Alibaba; la calidad puede diferir del modelo base BF16.
- El recuento de parámetros del repo no está verificado y no debe inferirse del tamaño de los pesos.
- La cuantización de 6 bits en texto y 8 bits en MTP puede introducir degradación en tareas sensibles a precisión numérica o razonamiento complejo.
- El formato MLX limita el despliegue a Apple Silicon; no es portable a CUDA ni a otros runtimes sin reconversión.
- Requiere macOS 26.2 o superior y el runtime `mlx-serve` en versión específica (v26.12.4-botdev.12+); versiones anteriores pueden no soportar MTP o visión.
- Riesgo de alucinación inherente a modelos de lenguaje; no se han publicado evaluaciones de sesgo en la información disponible.
- El rendimiento medido (64,1 tok/s, 45/49 en visión) corresponde a un M4 Pro con 16 GB; en Macs con menos memoria o chips inferiores el rendimiento y la viabilidad pueden degradarse.
- La licencia Apache 2.0 permite uso comercial, pero las obligaciones de atribución y aviso deben respetarse al redistribuir.
- El modelo tiene 26 descargas y 0 likes en el momento de la ficha; es una release reciente con validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/botdevhq/Qwen3.5-9B-MLX-16GB
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Guía de instalación y selección por tamaño de Mac: https://bot.dev/local
- Configuración de clientes (pi, Claude Code, Cursor, Cline, Open WebUI): https://bot.dev/local#connect
- Runtime mlx-serve: https://github.com/botdevhq/mlx-serve
- Instalador: https://bot.dev/local/install.sh
