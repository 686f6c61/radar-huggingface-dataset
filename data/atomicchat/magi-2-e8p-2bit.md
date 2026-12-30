# AtomicChat/MAGI-2-E8P-2bit

## Resumen
MAGI-2-E8P-2bit es una cuantización de 2 bits del modelo de difusión de vídeo y audio MAGI-2 (482B parámetros, arquitectura MoE por expertos) desarrollado originalmente por Sand AI. La modificación, realizada por AtomicChat, emplea la técnica QuIP# con retículos E8P para reducir el tamaño de los pesos a 137,27 GB en un único archivo safetensors, frente a los cientos de GB del modelo original en BF16.

El modelo es relevante porque permite inferencia local de generación text-to-video con audio estéreo sincronizado en una única GPU de consumo (RTX 5090 con 32 GB de VRAM), mediante streaming de pesos desde NVMe en un grafo integrado en ComfyUI. Un MP4 completo de 65 frames a 640×352 y 12,5 fps, con audio estéreo a 44,1 kHz, se produce en 2 minutos 43 segundos. Es la variante más pequeña de las tres publicadas por AtomicChat (Q2, Q3 y Q4), orientada a entornos con VRAM limitada.

La generación de vídeo con audio conjunto (T2AV, text-to-audio-video) en modelos abiertos de esta escala es un nicho técnico donde la cuantización agresiva hace que resulte asequible para desarrolladores con hardware de consumo, no solo para clústeres de datacenter.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión de vídeo con audio (video-diffusion) y mezcla de expertos (MoE) |
| Parámetros totales | 482B (según el título de la model card) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 2 bits con QuIP# E8P (reticulado E8P); otros checkpoints hermanos publicados: Q3 W3A8 y Q4 W4A8 |
| Idiomas soportados | no disponible (modelo multimodal de generación de vídeo y audio; el idioma del prompt no está especificado) |
| Licencia | magi-model-community-license-agreement-v1.0 (solo uso no comercial sin autorización previa) |
| Formato de pesos | safetensors (un único archivo, 137,27 GB) |

## Arquitectura y entrenamiento
MAGI-2 es un modelo de difusión para generación conjunta de vídeo y audio, con una arquitectura basada en mezcla de expertos (MoE) de 482B parámetros totales. El checkpoint cuantizado mantiene la estructura del modelo base sand-ai/MAGI-2 (revisión b2622a9d6c127c66ca73d28a73fdd7050f9e171c) y aplica cuantización de pesos a 2 bits mediante QuIP# con retículos E8P. El sampler nativo decodifica los vectores E8P a BF16 para realizar multiplicaciones matriciales en Tensor Cores.

La model card no detalla la composición del dataset de entrenamiento, el número de tokens ni si se empleó RLHF o DPO. Los datos de inferencia indican que el modelo usa un sampler Euler de 16 pasos, con embeddings de texto, ruido inicial de vídeo y audio compartidos entre los checkpoints Q2, Q3 y Q4, y soporta LoRA (no usado en las pruebas publicadas). El formato de salida es de 65 frames a 640×352 (12,5 fps) para una duración solicitada de cinco segundos, con audio estéreo a 44,1 kHz.

## Capacidades
- Generación text-to-video (T2V) con prompts de texto natural.
- Generación conjunta de vídeo y audio estéreo sincronizado (text-to-audio-video).
- Generación de audio independiente asociado a la escena (audio-generation en tags).
- Integración nativa con ComfyUI mediante el nodo/extension ComfyUI-MAGI2-Atomic.
- Streaming de pesos desde NVMe con límites configurables de caché en GPU y en memoria host fijada.
- Inferencia local con un máximo de VRAM documentado de 22,33 GiB en RTX 5090.
- Soporte de LoRA en el grafo de inferencia (no aplicado en los benchmarks publicados).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje natural general.

## Casos de uso
- Generación de vídeo corto en producción para creadores: generar clips de cinco segundos con audio sincronizado directamente en una RTX 5090 en menos de tres minutos por clip, útil para borradores de storyboard o contenido social.
- Prototipado de escenas con audio en estudios pequeños: un equipo sin acceso a clústeres puede iterar prompts de text-to-audio-video en local, reduciendo el coste por iteración a unos 0,066 USD de cómputo según el cálculo publicado.
- Generación de vídeos de demostración para investigación en difusión multimodal: el tamaño reducido (137 GB) facilita reproducir experimentos en una única máquina, con control de semilla y pasos del sampler documentados.
- Pipelines de ComfyUI para artistas técnicos: integración directa como nodo de generación, con streaming de expertos desde NVMe para máquinas con 32 GB de VRAM.
- Evaluación de técnicas de cuantización: el repo publica CSV de tiempos y calidad MUSIQ por frame, permitiendo comparar Q2, Q3 y Q4 sobre el mismo prompt y seed, útil como benchmark de métodos de compresión de MoE.
- Generación de assets para vídeo-juegos o animación previa: clips cortos con audio estéreo a 44,1 kHz generados localmente sin depender de APIs externas de pago.
- Docencia y formación en difusión de vídeo: las métricas, gráficos y scripts de evaluación publicados permiten estudiar el impacto de la cuantización agresiva sin necesidad de licencia comercial.

## Benchmarks y rendimiento

| Checkpoint | Tamaño | Ruta nativa | Tiempo hasta MP4 | MUSIQ 640×352 | MUSIQ 512×281 |
|---|---:|---|---:|---:|---:|
| Q2 · QuIP# E8P (este modelo) | 137,27 GB | BF16 MMA | 2m 43s | 56,41 | 53,90 |
| Q3 · W3A8 | 214,73 GB | INT8 MoE | 2m 49s | 63,36 | 59,51 |
| Q4 · W4A8 | 274,98 GB | INT8 MoE | 3m 58s | 63,60 | 61,58 |

Mediciones adicionales de Q2 en una RTX 5090 (32 GB VRAM, 178,8 GiB de RAM host, NVMe rápido):

| Medición | Resultado |
|---|---:|
| Sampler incluyendo inicialización | 153,04 s |
| Grafo completo hasta MP4 | 163,16 s |
| Pico de VRAM observado | 22,33 GiB |
| Pico de RSS combinado del proceso | 116,79 GiB |
| Lecturas de expertos enrutados desde NVMe | 125,93 GB |
| Coste estimado del grafo a 1,4522 USD/h | 0,066 USD |

El autor advierte que MUSIQ predice calidad técnica de frame en escala de 100, que los números provienen de una única escena (un labrador en Marte, seed 45, 16 pasos Euler) y que Q2 obtiene la mayor consistencia pero el menor movimiento de los tres. No se han publicado resultados de benchmarks de generación estándar (VBench completo, FVD, etc.) en la información disponible.

## Requisitos de hardware
- VRAM mínima recomendada: 24 GB para hardware profesional o 32 GB en RTX 5090 con streaming de pesos.
- Pico observado en RTX 5090: 22,33 GiB de VRAM y 116,79 GiB de RSS combinado en host con 14 GiB de caché en GPU y 144 GiB en memoria host fijada.
- GPU recomendadas: RTX 5090 (la referencia medida por el autor), A100 40/80 GB, H100, RTX 4090 si se ajustan los límites de caché en host y el streaming desde NVMe.
- Cabe en GPUs de consumo con suficiente RAM del sistema y almacenamiento NVMe rápido (146 GB de streaming leído en el benchmark).
- Opciones de despliegue: ComfyUI con la extensión ComfyUI-MAGI2-Atomic (nodo oficial del autor); no se documentan despliegues con vLLM, llama.cpp, TGI, Ollama ni pipelines de Hugging Face.
- Latencia y throughput: 163,16 s desde prompt hasta MP4 para un clip de 65 frames a 640×352 con 12,5 fps y audio estéreo a 44,1 kHz en RTX 5090; coste estimado de 0,066 USD a precio de alquiler de 1,4522 USD/h.
- Requisito crítico de host: al menos ~150 GB de RAM disponible para streaming, o caché host ajustada según el NVMe y la VRAM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---:|---|
| AtomicChat/MAGI-2-E8P-2bit | 482B (MoE) | no disponible | safetensors 2-bit QuIP# E8P | no comercial (MAGI Community) | HF, 137,3 GB |
| AtomicChat/MAGI-2-W3A8 (Q3) | 482B (MoE) | no disponible | safetensors W3A8, ruta INT8 MoE | no comercial | HF, 214,7 GB |
| AtomicChat/MAGI-2-W4A8 (Q4) | 482B (MoE) | no disponible | safetensors W4A8, ruta INT8 MoE | no comercial | HF, 275,0 GB |
| sand-ai/MAGI-2 (base) | 482B (MoE) | no disponible | pesos completos (BF16 presumible) | MAGI Model Community License | HF |
| Alternativas de vídeo con audio abiertas (p. ej. Wan, HunyuanVideo con audio) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación entre Q2, Q3 y Q4 es la más directa y está medida en las mismas condiciones (RTX 5090, seed 45, 16 pasos Euler, 65 frames a 640×352): Q2 ocupa 137,27 GB, tarda 2m 43s y obtiene MUSIQ 56,41; Q3 ocupa 214,73 GB, tarda 2m 49s y obtiene 63,36; Q4 ocupa 274,98 GB, tarda 3m 58s y obtiene 63,60. Q2 tiene la mayor consistencia y el menor movimiento de los tres.

## Limitaciones y advertencias
- Restricción de licencia severa: MAGI Model Community License v1.0 limita el uso a no comercial. Cualquier uso por parte de una entidad con ánimo de lucro, incluso evaluación interna, requiere autorización previa por escrito de Sand AI.
- Restricciones adicionales en las secciones III–V y Anexo 1: redistribución, entrenamiento de otros modelos y uso aceptable están restringidos.
- Calidad inferior a las variantes Q3 y Q4: MUSIQ de 56,41 frente a 63,36 y 63,60 en la misma escena, y menor movimiento. Con una sola escena medida, no se puede establecer un ranking general de calidad.
- Diferencia de ruta de cómputo: Q2 usa BF16 MMA (decodificando E8P) y Q3/Q4 usan INT8 MoE, por lo que las comparaciones de tiempo y calidad no son de igual a igual a nivel de kernels.
- Dependencia de NVMe y memoria host: sin ~150 GB de RAM y un NVMe rápido, el streaming de pesos no viabiliza la inferencia; el peor caso es RSS de ~116,8 GiB.
- Compromiso de movimiento reducido: el autor indica explícitamente que Q2 produce el menor movimiento de las tres variantes.
- Sin datos sobre sesgos, idiomas del prompt, composición del dataset de entrenamiento ni rendimiento en benchmarks de generación estándar (VBench completo).
- El modelo se creó el 2026-12-29 y no tiene descargas ni likes, lo que sugiere que es un lanzamiento reciente sin validación comunitaria independiente.
- Alser una cuantización de terceros, no está respaldada por Sand AI ni cubierta por sus canales de soporte.
- El cálculo de coste (0,066 USD por clip) excluye instalación, descargas y tiempo de red.

## Enlaces
- Hugging Face: https://huggingface.co/AtomicChat/MAGI-2-E8P-2bit
- Modelo base: https://huggingface.co/sand-ai/MAGI-2/tree/b2622a9d6c127c66ca73d28a73fdd7050f9e171c
- Variante Q3 W3A8: https://huggingface.co/AtomicChat/MAGI-2-W3A8
- Variante Q4 W4A8: https://huggingface.co/AtomicChat/MAGI-2-W4A8
- Colección MAGI-2 AtomicChat: https://huggingface.co/collections/AtomicChat/magi-2-482b-by-atomic-chat
- Repositorio ComfyUI-MAGI2-Atomic: https://github.com/AtomicBot-ai/ComfyUI-MAGI2-Atomic
- Instrucciones de instalación: https://github.com/AtomicBot-ai/ComfyUI-MAGI2-Atomic#install
- Benchmarks RTX 5090 calidad: https://github.com/AtomicBot-ai/ComfyUI-MAGI2-Atomic/tree/main/benchmarks/rtx-5090-quality
- Benchmarks RTX 5090 tiempos y controles: https://github.com/AtomicBot-ai/ComfyUI-MAGI2-Atomic/tree/main/benchmarks/rtx-5090-single
- CSV de tiempos: https://huggingface.co/AtomicChat/MAGI-2-E8P-2bit/resolve/main/assets/checkpoints.csv
- CSV de calidad: https://huggingface.co/AtomicChat/MAGI-2-E8P-2bit/resolve/main/assets/quality.csv
- Vídeo de comparativa Q2/Q3/Q4: https://huggingface.co/AtomicChat/MAGI-2-E8P-2bit/resolve/main/assets/checkpoints.mp4
- Vídeo original Q2 (labrador): https://huggingface.co/AtomicChat/MAGI-2-E8P-2bit/resolve/main/assets/labrador.mp4?download=true
- Grafo de API medido: https://huggingface.co/AtomicChat/MAGI-2-E8P-2bit/resolve/main/atomic_q2_labrador_5090_api.json?download=true
- Gráficos interactivos de los tres vídeos: https://github.com/AtomicBot-ai/ComfyUI-MAGI2-Atomic/releases/download/v0.1.0/MAGI-2-RTX-5090-quality.html
- Licencia: https://huggingface.co/AtomicChat/MAGI-2-E8P-2bit/blob/main/LICENSE
- Notice: https://huggingface.co/AtomicChat/MAGI-2-E8P-2bit/blob/main/NOTICE
- Sitio del autor: https://atomic.chat/?utm_source=huggingface&utm_medium=referral&utm_campaign=hf_magi_2_e8p_2bit&utm_content=btn_atomic
- Discord del autor: https://discord.gg/8wGSsvmg4V
- X del autor: https://x.com/atomic_chat_hq
