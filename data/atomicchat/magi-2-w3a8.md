# AtomicChat/MAGI-2-W3A8

## Resumen

MAGI-2-W3A8 es una cuantización de 3 bits (W3A8, pesos de 3 bits y activaciones INT8) del modelo de difusión MAGI-2 desarrollado por Sand AI, publicada por AtomicChat. MAGI-2 es un modelo generativo de vídeo con audio estéreo sincronizado a partir de texto (text-to-audio-video), con una arquitectura de mezcla de expertos (MoE) y 211.830.789.520 parámetros totales según los metadatos del Hub.

La relevancia de esta versión radica en que permite ejecutar localmente un modelo de difusión de más de 210.000 millones de parámetros en GPU de consumo, gracias a la combinación de cuantización extrema a 3 bits y una estrategia de carga que transmite los pesos desde memoria del sistema y NVMe hacia la GPU. Según el autor, la generación de un vídeo con audio estéreo tarda 2 minutos y 49 segundos en una RTX 5090 (22,75 GiB de VRAM pico) y 11 minutos y 23 segundos en una RTX 5070 de 12 GB (7,80 GiB de VRAM pico).

El modelo está pensado para su uso dentro de ComfyUI mediante un nodo propio o el flujo comunitario de MAGI-2-ComfyUI, y su licencia es la MAGI Model Community License Agreement v1.0, que restringe el uso comercial sin autorización previa de Sand AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión de vídeo con mezcla de expertos (MoE) |
| Parametros totales | 211.830.789.520 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W3A8 (pesos de 3 bits, activaciones INT8); la colección incluye también Q2 QuIP+ E8P y Q4 W4A8 |
| Idiomas soportados | no disponible (las interacciones son prompts de texto) |
| Licencia | magi-model-community-license-agreement-v1.0 (solo uso no comercial sin autorización) |
| Formato de pesos | safetensors (41 shards W3A8, con index y config) |

## Arquitectura y entrenamiento

MAGI-2 es un modelo de difusión para vídeo (video-diffusion) con arquitectura de mezcla de expertos (MoE) que genera vídeo y audio estéreo sincronizado a partir de un prompt textual. Los pesos cuantizados ocupan 214,73 GB en disco y, según la model card, los pesos del transformer se transmiten desde memoria del sistema y NVMe hacia la GPU en lugar de residir por completo en VRAM. La cuantización W3A8 reduce los pesos a 3 bits y mantiene las activaciones en INT8.

El autor no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se describe la innovación técnica interna del modelo base. La model card sí menciona que la implementación de AtomicChat incluye un sampler propio que, en la prueba por lotes de cuatro vídeos en una RTX 5090, resultó 4,83 veces más rápido que MAGI-2-ComfyUI sobre los mismos pesos Q3. El flujo requiere además un codificador de texto Qwen3.5-27B (en versión W4A8), un tokenizer, TurboVAED y EAR VAE para decodificar vídeo y audio.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video).
- Generación de audio estéreo sincronizado con el vídeo (text-to-audio-video).
- Generación conjunta de vídeo y audio en una sola pasada.
- Ejecución local en ComfyUI mediante nodo propio (Atomic) o el flujo comunitario MAGI-2-ComfyUI.
- Inferencia en GPU de consumo con 12 GB de VRAM mediante streaming de pesos desde RAM y NVMe.
- Procesamiento por lotes: la model card documenta un lote de cuatro vídeos en una RTX 5090.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni visión sobre entradas de imagen.

## Casos de uso

- Creación de vídeo corto con audio para redes sociales en equipos de consumo: el modelo genera vídeo con audio estéreo sincronizado en una RTX 5070 de 12 GB en unos 11 minutos por clip, lo que permite producir piezas sin depender de servicios en la nube.
- Prototipado de escenas con sonido en estudios pequeños: con la RTX 5090 se obtiene un clip con audio en 2 minutos y 49 segundos, adecuado para iterar ideas narrativas antes de producir.
- Producción por lotes en un único equipo: la model card documenta un batch de cuatro vídeos en 6 minutos y 44 segundos en una RTX 5090, útil para generar variantes de una misma escena.
- Integración en flujos ComfyUI existentes: el nodo Atomic y el flujo comunitario MAGI-2-ComfyUI permiten encadenar el modelo con codificadores de texto y VAE ya presentes en un pipeline de generación.
- Evaluación interna de modelos generativos en investigación no comercial: la licencia comunitaria permite uso no comercial, lo que encaja con laboratorios que evalúan calidad de vídeo y audio sincronizado.
- Demostraciones de inferencia local con cuantización agresiva: el modelo sirve como caso de estudio de W3A8 con MoE y streaming de pesos desde NVMe en una GPU de 12 GB.
- Generación de material de archivo con audio para proyectos personales o educativos, siempre que no implique uso por parte de una entidad con ánimo de lucro sin autorización de Sand AI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (como MMLU, HumanEval o GSM8K) en la información disponible. Los únicos datos de rendimiento documentados son tiempos y uso de memoria en ComfyUI:

| Prueba | GPU | Tiempo | VRAM pico | Notas |
|---|---|---|---|---|
| Un vídeo con audio estéreo | RTX 5090 (32 GB) | 2 min 49 s | 22,75 GiB | Caché de 14 GiB de expertos en GPU y 144 GiB en RAM |
| Lote de cuatro vídeos | RTX 5090 (32 GB) | 6 min 44 s | 26,72 GiB | Sampler de Atomic 4,83 veces más rápido que MAGI-2-ComfyUI sobre los mismos pesos Q3 |
| Un vídeo con audio estéreo | RTX 5070 (12 GB) | 11 min 23 s | 7,80 GiB | 12 GiB de memoria del sistema fijada, sin caché persistente de expertos en GPU; 3,11 TB leídos en 16 pasos; RAM del sistema hasta 27,12 GB en el grafo y 46,63 GB durante el setup con caché de ficheros |

## Requisitos de hardware

- VRAM estimada para inferencia: 7,80 GiB de pico en una RTX 5070 de 12 GB (configuración sin caché persistente de expertos); 22,75 GiB de pico en una RTX 5090 para un clip y 26,72 GiB para un lote de cuatro.
- GPU recomendadas: RTX 5090 de 32 GB (con caché de 14 GiB de expertos en GPU y 144 GiB en RAM) y RTX 5070 de 12 GB (con 12 GiB de memoria del sistema fijada). El autor etiqueta el modelo con rtx-5070, rtx-5090 y 12gb-vram.
- Cabe en GPU de consumo: sí, en RTX 5070 de 12 GB y RTX 5090 de 32 GB con la herramienta de Atomic; en ComfyUI estándar con 12 GB no se documenta.
- Memoria del sistema: hasta 91,67 GB de RAM en la prueba con RTX 5070; durante el setup con caché de ficheros se alcanzaron 46,63 GB.
- Almacenamiento: 214,73 GB de pesos W3A8; en la RTX 5070 se leyeron 3,11 TB desde NVMe en 16 pasos.
- Opciones de despliegue: ComfyUI con el nodo ComfyUI-MAGI2-Atomic o con MAGI-2-ComfyUI (flujo comunitario con fallback de 3 bits). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Entorno probado: Linux x86-64, Python 3.12, PyTorch 2.11.0+cu128 y ComfyUI 0.50.0.
- Latencia y throughput: 2 min 49 s por clip en RTX 5090; 6 min 44 s por lote de cuatro en RTX 5090; 11 min 23 s por clip en RTX 5070.
- Componentes adicionales del flujo: Qwen3.5-27B W4A8 como codificador de texto, tokenizer Qwen3.5-27B, TurboVAED y EAR VAE, además de las estadísticas de normalización de audio (audio_latent_stats.safetensors).

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Formato y cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AtomicChat/MAGI-2-W3A8 | 211.830.789.520 | Difusión de vídeo MoE con audio | safetensors, W3A8 | MAGI Community License v1.0 (no comercial sin autorización) | Hugging Face, ComfyUI vía nodo Atomic o MAGI-2-ComfyUI |
| AtomicChat/MAGI-2-E8P-2bit | no disponible | Difusión de vídeo MoE con audio | safetensors, Q2 QuIP+ E8P | MAGI Community License v1.0 | Hugging Face |
| AtomicChat/MAGI-2-W4A8 | no disponible | Difusión de vídeo MoE con audio | safetensors, W4A8 | MAGI Community License v1.0 | Hugging Face |
| sand-ai/MAGI-2 | no disponible en la información proporcionada | Difusión de vídeo MoE con audio | safetensors (modelo base sin cuantizar) | MAGI Community License v1.0 | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones de contexto para comparar el rendimiento con otros modelos de generación de vídeo de la misma categoría.

## Limitaciones y advertencias

- Licencia restrictiva: la MAGI Model Community License Agreement v1.0 limita el uso a fines no comerciales. Cualquier uso por parte de una entidad con ánimo de lucro, incluida la evaluación interna, requiere autorización previa por escrito de Sand AI. Se aplican las secciones III a V y el anexo 1, con restricciones sobre redistribución, entrenamiento de otros modelos y uso aceptable.
- Riesgo de alucinación y artefactos: no se documentan evaluaciones de calidad ni de coherencia temporal; al ser un modelo de difusión, puede producir artefactos visuales y desincronización entre audio y vídeo, aunque no hay datos publicados al respecto.
- Requisitos de recursos elevados: el repo ocupa 214,7 GB y la ejecución exige streaming desde NVMe (3,11 TB leídos en 16 pasos en la RTX 5070), con uso de RAM del sistema de hasta 46,63 GB durante el setup.
- Dependencias del flujo: requiere Qwen3.5-27B W4A8, tokenizer, TurboVAED y EAR VAE; no funciona de forma aislada.
- Idiomas: no se especifican idiomas soportados para los prompts.
- Compatibilidad: probado solo en Linux x86-64 con Python 3.12, PyTorch 2.11.0+cu128 y ComfyUI 0.50.0; no hay datos de otros entornos.
- No se documentan parámetros activos ni número de expertos, lo que dificulta estimar el coste computacional por paso.
- Al ser una cuantización de 3 bits, cabe esperar pérdida de calidad frente al modelo base sand-ai/MAGI-2, aunque el autor no publica comparativas numéricas de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AtomicChat/MAGI-2-W3A8
- Modelo base: https://huggingface.co/sand-ai/MAGI-2 (revisión b2622a9d6c127c66ca73d28a73fdd7050f9e171c)
- Licencia: https://huggingface.co/AtomicChat/MAGI-2-W3A8/blob/main/LICENSE
- Aviso legal: https://huggingface.co/AtomicChat/MAGI-2-W3A8/blob/main/NOTICE
- Repositorio del nodo ComfyUI: https://github.com/AtomicBot-ai/ComfyUI-MAGI2-Atomic
- Flujo comunitario: https://github.com/alisson-anjos/MAGI-2-ComfyUI/tree/7ffebb578eb8de1669a228dcb903f0e00fa1f81a
- Benchmark RTX 5090: https://github.com/AtomicBot-ai/ComfyUI-MAGI2-Atomic/tree/main/benchmarks/rtx-5090-q3
- Benchmark RTX 5070: https://github.com/AtomicBot-ai/ComfyUI-MAGI2-Atomic/tree/main/benchmarks/rtx-5070-q3
- Workflow para 12 GB: https://github.com/AtomicBot-ai/ComfyUI-MAGI2-Atomic/blob/main/benchmarks/rtx-5070-q3/workflow.json
- Cuantización 2 bits: https://huggingface.co/AtomicChat/MAGI-2-E8P-2bit
- Cuantización 4 bits: https://huggingface.co/AtomicChat/MAGI-2-W4A8
- Colección: https://huggingface.co/collections/AtomicChat/magi-2-482b-by-atomic-chat
- Codificador de texto Qwen3.5-27B: https://huggingface.co/Qwen/Qwen3.5-27B
- TurboVAED: https://huggingface.co/sand-ai/MAGI-2-TurboVAED
- EAR VAE: https://huggingface.co/earlab/EAR_VAE
- Vídeo comparativo: https://huggingface.co/AtomicChat/MAGI-2-W3A8/resolve/main/assets/comparison.mp4
- Discord: https://discord.gg/8wGSsvmg4V
- X: https://x.com/atomic_chat_hq
