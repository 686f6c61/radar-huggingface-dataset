# gizai/Qwen3-VL-32B-L50-Gizlang-Q4

## Resumen

Qwen3-VL-32B-L50-Gizlang-Q4 es un paquete preconvertido del modelo multimodal Qwen/Qwen3-VL-32B-Instruct, publicado por el usuario gizai. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión del checkpoint original a un formato propietario denominado gizlang.llm.2, orientado a su uso como servidor de acondicionamiento (text encoder multimodal) compartido en pipelines de generación de imagen y vídeo. El paquete incluye las primeras 50 capas del transformer en formato k4/k6 (warp-lane) más una torre de visión de 356 MB, con un total de 14.747.845.120 parámetros reales según los safetensors del repositorio, y un tamaño de repo de 15,0 GB frente a los aproximadamente 66 GB del checkpoint BF16 original.

El modelo hereda la arquitectura Qwen3-VL del modelo base, un transformer multimodal con torre de visión, y se distribuye bajo licencia Apache-2.0. Su propósito declarado es servir como encoder de texto e imagen compartido para los modelos MiniMax-H3 (vídeo) y MiniMax-H3-Image (edición de imagen multi-referencia) mediante una API compatible con OpenAI (POST /v1/embeddings), evitando duplicar un encoder de gran tamaño en memoria entre varias GPU. El pipeline declarado en Hugging Face es feature-extraction.

Es relevante ahora por dos motivos: por un lado, reduce drásticamente el peso en disco y en memoria frente al checkpoint BF16 original (4,4 veces menor), lo que facilita el despliegue en hardware de consumo; por otro, el autor publica un runtime nativo (giz-ai) que evita dependencias de Python, PyTorch, ComfyUI o el toolkit CUDA, con cifras de rendimiento declaradas en GPUs de consumo como la RTX 4070 Ti SUPER o la RTX 4060 Laptop. Conviene señalar que el repositorio no registra descargas ni interacciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3-VL (modelo base Qwen/Qwen3-VL-32B-Instruct), convertido a formato gizlang.llm.2 (primeras 50 capas en k4/k6 warp-lane + torre de vision) |
| Parametros totales | 14.747.845.120 (segun safetensors del repo) |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4 y k4/k6 warp-lane en el paquete publicado; el runtime menciona INT4/INT8 y W4A8 en pipelines downstream |
| Idiomas soportados | en, zh, ko, ja, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (empaquetado gizlang.llm.2); el runtime se distribuye como binario nativo de 66 MB para Linux, macOS y Windows |

## Arquitectura y entrenamiento

El paquete se construye sobre Qwen3-VL-32B-Instruct, un transformer multimodal con torre de visión que el autor convierte parcialmente: conserva las primeras 50 capas del transformer en formato k4/k6 warp-lane y la torre de visión completa (356 MB), y descarta el resto del checkpoint original. El resultado se empaqueta en el formato gizlang.llm.2, que el runtime giz-ai (versión 2026.12.07) compila junto con diffusion transformers, VAE y flujo óptico en un mismo motor nativo, con streaming automático de bloques entre VRAM y RAM (ai/parts/stack).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO, ya que el autor no documenta el proceso de entrenamiento del modelo base en esta model card. La innovación destacable del paquete no está en el entrenamiento sino en la conversión y el runtime: eliminación de dependencias de Python, PyTorch, ComfyUI y CUDA toolkit, caché de embeddings de visión por SHA-256 de imágenes de referencia en RAM del host, y servicio compartido de acondicionamiento sobre POST /v1/embeddings compatible con OpenAI. El autor declara cero telemetría y cero llamadas externas verificables mediante strace.

## Capacidades

- Extracción de características (feature-extraction) de texto e imagen como encoder multimodal de acondicionamiento.
- Codificación de imágenes de referencia para edición multi-referencia (hasta 16 imágenes según la documentación del pipeline H3-Image).
- Soporte multilingüe declarado para inglés, chino, coreano, japonés y otros idiomas (multilingual).
- Servicio compartido de embeddings vía API compatible con OpenAI (POST /v1/embeddings) en el puerto configurado.
- Caché de embeddings de visión por SHA-256 para reutilizar codificaciones de imágenes de referencia.
- Integración como text encoder en pipelines de generación de vídeo (MiniMax-H3, LTX-2.5) y de imagen (FLUX.3, Z-Image Turbo, Krea 2 Turbo, Ming-Image 0.2 Design).
- Ejecución nativa sin Python ni PyTorch, con streaming automático de bloques VRAM/RAM.
- No se documentan en la información disponible capacidades de generación de texto libre, tool calling, agentes o modo de razonamiento para este paquete concreto.

## Casos de uso

- Servidor compartido de acondicionamiento en granjas de GPU: se despliega una única instancia del encoder en el puerto 8091 y varios pipelines de imagen y vídeo apuntan a ella con --encoder 127.0.0.1:8091, evitando replicar un encoder de 66 GB por cada GPU.
- Generación de vídeo con audio en hardware de consumo: con giz video --model h3 y este encoder, el autor reporta 31,5 s para 832x480 y 124 fotogramas en una RTX 4070 Ti SUPER de 16 GB, y 113,7 s en una RTX 4060 Laptop de 8 GB, lo que permite prototipar vídeo en equipos de gama media.
- Edición de imagen multi-referencia: con giz image --model h3-image y hasta 16 imágenes de referencia, la caché SHA-256 evita recodificar las mismas referencias entre peticiones sucesivas.
- Sustitución de ComfyUI en entornos sin Python: equipos con políticas que prohíben instalar PyTorch o el toolkit CUDA pueden usar el binario nativo de 66 MB y servir el encoder sin gestor de paquetes Python.
- Pipelines de imagen rápida con FLUX.3 o Z-Image Turbo: el encoder se usa como text encoder; el autor declara 0,04 s de codificación de texto frente a 0,19 s en ComfyUI sobre una RTX 4080 SUPER.
- Despliegue offline y con requisitos de privacidad: el autor declara cero telemetría y cero conexiones externas verificables con strace, lo que encaja en entornos aislados o con datos sensibles.
- Prototipado de investigación en generación multimodal: permite montar un servidor de embeddings local sin depender de servicios en la nube ni de logins.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden al rendimiento del runtime giz-ai en pipelines completos, no a benchmarks académicos del modelo (MMLU, HumanEval, GSM8K u otros), que no se incluyen en la información disponible.

| Modelo y carga | Hardware | Gizlang | Baseline | Nota |
|---|---|---|---|---|
| MiniMax-H3 (vídeo + audio), 832x480, 124 frames, 6 pasos | RTX 4070 Ti SUPER (16 GB) | 31,5 s (4,29 s/paso, 5,73 s VAE) | WanGP: 85 s | 2,70x más rápido |
| MiniMax-H3 (vídeo + audio), misma carga | RTX 4060 Laptop (8 GB) | 113,7 s en caliente (125,2 s en frío) | OOM en baseline | Cabe en 8 GB VRAM |
| FastH3 Omni (Ref2VA), 832x480, 107 frames, 1 ref, 8 pasos | RTX 4090 / RTX 4070 Ti SUPER | 18,9 s / 29,3 s | no disponible | 8 pasos destilados |
| LTX-2.5 Distilled (vídeo + audio), 832x480, 97 frames | RTX 4070 Ti SUPER / RTX 4060 | 16,9-17,3 s / 43-47 s | no disponible | Streaming automático en 8 GB |
| FLUX.3 [klein] (imagen), 1024x1024, 16 pasos | RTX 4080 SUPER (16 GB) | 0,04 s TE, 1,95 s con caché, 2,33 s INT4 | ComfyUI: 0,19 s TE, 3,31 s | 4,75x más rápido en TE |
| FLUX.3 [klein] edición multi-ref, 1248x832, 1-2 refs | RTX 4080 SUPER (16 GB) | 4,25 s / 6,86 s | ComfyUI: 6,63 s / 11,77 s | 1,56x / 1,72x más rápido |
| Z-Image Turbo (imagen), 1024x1024, 8 pasos | RTX 4060 Laptop (8 GB) | 9,0-9,5 s en caliente | no disponible | 10,8 s en 16 GB |
| Krea 2 Turbo (imagen), 1024x1024, 8 pasos, SVDQuant W4A4 | RTX 4060 Laptop (8 GB) | 15-17 s en caliente | no disponible | Comparte TE Qwen3-VL-4B con FLUX.3 |
| Ming-Image 0.2 Design, 1024x1024, 12 pasos | GPU NVIDIA de 8 GB o más | 3 s de arranque en frío del TE | no disponible | Streaming INT4/INT8 |

## Requisitos de hardware

- VRAM estimada para inferencia: el paquete ocupa 15,0 GB en disco (14,96 GB según el autor); con streaming automático de bloques el runtime declara ejecución en GPUs de 8 GB, aunque el encoder completo en memoria requiere del orden de 15-16 GB.
- GPU recomendadas: RTX 4090, RTX 4080 SUPER, RTX 4070 Ti SUPER para el encoder completo sin streaming; RTX 4060 Laptop (8 GB) funciona con streaming según las cifras del autor.
- Cabe en GPU de consumo: sí, en RTX 4060 de 8 GB con streaming y en RTX 4070 Ti SUPER de 16 GB sin problemas; no se documentan requisitos para A100 o H100.
- Opciones de despliegue: runtime nativo giz-ai (giz serve, giz video, giz image) para Linux, macOS y Windows, instalable vía npm (@gizai/cli) o binario directo desde gizstack.com; servicio compatible con OpenAI en POST /v1/embeddings. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: codificación de texto de 0,04 s en RTX 4080 SUPER según el autor; el resto de cifras de latencia corresponden a los pipelines downstream de la tabla de benchmarks. No se publica throughput de embeddings por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y tamano | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-VL-32B-L50-Gizlang-Q4 (este) | 14.747.845.120 (safetensors) | no disponible | gizlang.llm.2, 15,0 GB | Apache-2.0 | Primeras 50 capas + torre de visión; requiere runtime giz-ai |
| Qwen/Qwen3-VL-32B-Instruct (base) | no disponible en la informacion | no disponible | BF16, ~66 GB | Apache-2.0 | Checkpoint completo original; estándar en PyTorch/transformers |
| Qwen3-VL-4B (usado como TE en FLUX.3 y Krea 2 Turbo) | no disponible en la informacion | no disponible | no disponible | no disponible | Encoder más ligero citado por el autor en sus pipelines |

No se dispone de datos de benchmarks del modelo base ni de alternativas comparables en la información proporcionada, por lo que la comparación se limita a parámetros, formato, tamaño y licencia.

## Limitaciones y advertencias

- El paquete no es un modelo completo: conserva solo las primeras 50 capas del transformer, por lo que no debe esperarse que genere texto de forma autónoma; su función es la codificación de características.
- El pipeline declarado es feature-extraction, no text-generation; usarlo fuera de ese rol puede producir resultados incorrectos.
- El formato gizlang.llm.2 y el runtime giz-ai son propietarios y dependen de un binario cerrado distribuido por gizstack.com; la auditabilidad del código es limitada aunque el autor publique digests SHA-256.
- El autor declara cero telemetría y cero conexiones externas, verificable con strace según su documentación, pero esta garantía no es verificable de forma independiente con la información disponible.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de sesgo ni de robustez para este paquete; al derivar de Qwen3-VL-32B-Instruct, hereda los sesgos del modelo base, no cuantificados aquí.
- Idiomas: la model card declara en, zh, ko, ja y multilingual; no se especifica cobertura del español ni de otras lenguas europeas.
- Longitud de contexto: no disponible; no se puede garantizar el comportamiento en secuencias largas.
- Licencia Apache-2.0 para los pesos, pero los modelos downstream (MiniMax-H3, LTX-2.5, FLUX.3) tienen sus propias licencias y términos territoriales, que el autor indica que deben respetarse por separado.
- El repositorio no registra descargas ni interacciones, y no hay resultados de benchmarks académicos publicados; la validación independiente es inexistente en el momento de redactar esta ficha.
- La fecha de creación del repositorio (2026-12-07) y la versión del runtime (2026.12.07) deben contrastarse con la disponibilidad real del binario antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/gizai/Qwen3-VL-32B-L50-Gizlang-Q4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Instalación del runtime: https://gizstack.com/ai/install
- Instalación en Windows: https://gizstack.com/ai/install.ps1
- Digests de releases: https://gizstack.com/ai/releases
- Paquete relacionado citado: https://huggingface.co/gizai/Ming-Image-0.2-Design-Text-Gizlang-INT4
