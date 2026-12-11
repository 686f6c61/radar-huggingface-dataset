# gizai/Qwen3-VL-4B-L35-Gizlang-Q8

## Resumen

Qwen3-VL-4B-L35-Gizlang-Q8 es una conversión pre-empaquetada del modelo multimodal Qwen/Qwen3-VL-4B-Instruct, publicada por el usuario gizai. No se trata de un modelo nuevo entrenado desde cero, sino de una cuantización en 8 bits (formato de codebook con rotación de Hadamard) de las primeras 35 capas del transformer más la torre de visión, empaquetada en el formato propietario `gizlang.llm.2` de 5,20 GB. Su función principal es actuar como codificador de texto compartido para modelos de generación y edición de imágenes como FLUX.3 [klein] y Krea 2 Turbo.

El modelo base, Qwen3-VL-4B-Instruct, pertenece a la familia Qwen3-VL de Alibaba, con arquitectura transformer multimodal (visión-lenguaje) y aproximadamente 3.950 millones de parámetros. Esta conversión concreta está pensada para ejecutarse sobre el runtime Gizlang, que prescinde de Python, PyTorch, ComfyUI y el toolkit CUDA, ofreciendo binarios cerrados gratuitos para el motor LLM y kernels GPU de código abierto bajo Apache-2.0.

Su relevancia radica en que un único directorio cargado en memoria sirve simultáneamente tanto a FLUX.3 [klein] como a Krea 2 Turbo, reduciendo el tiempo de codificación de texto a 0,04 s frente a los 0,19 s de ComfyUI en la misma GPU (RTX 4080 SUPER), lo que supone una aceleración de 4,75×. Está orientado a desarrolladores que despliegan pipelines de difusión en hardware de consumo y buscan minimizar dependencias y latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje) Qwen3-VL, primeras 35 capas del transformer cuantizadas + torre de visión de 831 MB |
| Parametros totales | 3.949.167.360 (~3,95 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits con rotación de Hadamard y formato de codebook (`gizlang.llm.2`) |
| Idiomas soportados | Inglés, chino, coreano, japonés, multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | `gizlang.llm.2` (safetensors como formato de referencia del repo); no GGUF estándar |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-VL-4B-Instruct de Alibaba: un transformer multimodal que combina un codificador de visión con un modelo de lenguaje, diseñado para tareas de comprensión y razonamiento sobre imágenes y texto. Esta publicación no entrena el modelo desde cero ni aplica RLHF o DPO adicionales; es una conversión de pesos del modelo base, cuantizada en 8 bits mediante una transformación de Hadamard que rota los pesos antes de aplicar la cuantización por codebook, técnica que busca preservar la calidad numérica reduciendo el tamaño.

La innovación técnica destacable no está en el entrenamiento sino en el empaquetado y el runtime: el formato `gizlang.llm.2` permite cargar el codificador sin conversión adicional en el momento de la descarga, y el motor Gizlang (`@giz/llm`) ejecuta la inferencia sin Python, PyTorch ni CUDA toolkit, sirviendo embeddings de texto e imagen vía `POST /v1/embeddings` compatible con la API de OpenAI, con caché de embeddings de imagen de referencia mediante SHA-256. El modelo base Qwen3-VL-4B-Instruct es un modelo instruido, por lo que hereda las capacidades conversacionales y de razonamiento del original, aunque esta conversión está orientada específicamente a la extracción de características (feature-extraction) para pipelines de difusión.

## Capacidades

- Extracción de características multimodales: genera embeddings de texto y de imágenes de referencia para modelos de difusión.
- Codificación de texto compartida: un único directorio sirve tanto a FLUX.3 [klein] (32 capas) como a Krea 2 Turbo (35 capas + torre de visión).
- Procesamiento de imágenes de referencia: la torre de visión de 831 MB permite codificar imágenes de referencia para edición multi-referencia.
- Soporte multilingüe: inglés, chino, coreano, japonés y otros idiomas.
- Servicio vía API compatible con OpenAI (`POST /v1/embeddings`).
- Caché de embeddings de imagen mediante SHA-256 para reutilización en edición.
- Hereda del modelo base Qwen3-VL-4B-Instruct capacidades de comprensión visual y razonamiento, aunque esta conversión está optimizada para feature-extraction.
- Soporte de tool calling y agentes: no documentado específicamente en esta conversión; disponible en el modelo base según su model card original.

## Casos de uso

- Generación de imágenes con FLUX.3 [klein]: el codificador procesa el prompt de texto y lo entrega al pipeline de difusión; con 0,04 s por codificación en RTX 4080 SUPER, es adecuado para flujos interactivos de generación a 1024×1024 en 16 pasos.
- Edición de imágenes multi-referencia: la torre de visión codifica una o dos imágenes de referencia (por ejemplo, "cambiar el fondo a una calle nevada de Tokio de noche") y el pipeline aplica la edición en 4,25 s (1 referencia) o 6,86 s (2 referencias) en RTX 4080 SUPER.
- Servicio compartido de codificador: un único `giz serve` carga el modelo una vez en memoria y atiende tanto a FLUX.3 como a Krea 2 Turbo, reduciendo el consumo de VRAM frente a cargar dos codificadores separados.
- Despliegue en GPU de consumo de 8 GB: con streaming automático de VRAM/RAM, permite generar imágenes a 1024×1024 en una RTX 4060 Laptop (8 GB) en 8,2–10,2 s en caliente, sin flags de `--lowvram`.
- Pipelines de generación de vídeo: sirve como codificador de texto para modelos como MiniMax-H3, FastH3 Omni y LTX-2.5 Distilled, con tiempos de 16,9–47 s según resolución y hardware.
- Integración en herramientas de diseño y tipografía: usado con Ming-Image 0.2 Design para generar pósters con texto exacto y canal alfa, con arranque en frío del codificador de 3 s.
- Automatización de flujos de trabajo sin Python: al ejecutarse sobre el runtime Gizlang, se integra en entornos donde no se desea instalar PyTorch, ComfyUI ni el toolkit CUDA, simplificando el despliegue en producción.

## Benchmarks y rendimiento

Los datos disponibles corresponden a benchmarks del stack Gizlang (no del modelo aislado), medidos en la misma GPU con los mismos checkpoints upstream:

| Modelo / carga | Hardware | Gizlang | Baseline (misma GPU) | Aceleración |
|---|---|---|---|---|
| FLUX.3 [klein] — codificación de texto (Qwen3-VL-4B Q8) | RTX 4080 SUPER (16 GB) | 0,04 s | ComfyUI: 0,19 s | 4,75× |
| FLUX.3 [klein] — generación 1024×1024, 16 pasos | RTX 4080 SUPER (16 GB) | 1,95 s (caché) / 2,33 s (INT4) / 3,29 s (completo) | ComfyUI: 3,31 s | 1,70× |
| FLUX.3 [klein] — edición multi-referencia 1248×832 | RTX 4080 SUPER (16 GB) | 4,25 s (1 ref) / 6,86 s (2 refs) | ComfyUI: 6,63 s / 11,77 s | 1,56× / 1,72× |
| FLUX.3 [klein] — 1024×1024 en GPU de 8 GB | RTX 4060 Laptop (8 GB) | 8,2–10,2 s en caliente | — | Sin OOM |
| Krea 2 Turbo — 1024×1024, 8 pasos | RTX 4060 Laptop (8 GB) | 15–17 s en caliente | — | Comparte el mismo codificador |
| Z-Image Turbo — 1024×1024, 8 pasos | RTX 4060 Laptop (8 GB) | 9,0–9,5 s en caliente | — | — |
| MiniMax-H3 — 832×480, 124 frames, 6 pasos | RTX 4070 Ti SUPER (16 GB) | 31,5 s | WanGP: 85 s | 2,70× |
| FastH3 Omni — 832×480, 107 frames, 1 ref | RTX 4090 / RTX 4070 Ti SUPER | 18,9 s / 29,3 s | — | — |
| LTX-2.5 Distilled — 832×480, 97 frames | RTX 4070 Ti SUPER / RTX 4060 | 16,9–17,3 s / 43–47 s | — | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para esta conversión en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el paquete ocupa 5,20 GB en disco (incluye 831 MB de torre de visión); en memoria requiere aproximadamente esa cifra más overhead del runtime, aunque el streaming automático permite ejecutarlo en GPUs de 8 GB.
- GPU recomendadas: RTX 4080 SUPER (16 GB) para el rendimiento máximo medido; RTX 4070 Ti SUPER (16 GB); RTX 4090 para vídeo. En 8 GB funciona una RTX 4060 Laptop con streaming automático.
- Cabe en GPU de consumo: sí, en RTX 4060 Laptop (8 GB) con generación de imágenes a 1024×1024 en 8,2–10,2 s en caliente. También en GPUs de 16 GB sin streaming.
- Opciones de despliegue: runtime Gizlang (`giz serve`, `giz image`, `giz video`), con API compatible con OpenAI. No está pensado para vLLM, llama.cpp, Ollama ni TGI, ya que usa el formato propietario `gizlang.llm.2`.
- Latencia y throughput: codificación de texto en 0,04 s en RTX 4080 SUPER; generación de imagen 1024×1024 en 1,95–3,29 s según modo de caché/cuantización; edición multi-referencia en 4,25–6,86 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-4B-L35-Gizlang-Q8 (este) | ~3,95 mil M | No disponible | Codificador multimodal 8-bit para difusión | Apache-2.0 | `gizlang.llm.2`, runtime Gizlang |
| Qwen/Qwen3-VL-4B-Instruct (base) | ~3,95 mil M | No disponible | Modelo multimodal instruido completo | Apache-2.0 | safetensors, ecosistema Hugging Face / Transformers |
| Codificador de texto de ComfyUI para FLUX.3 | No disponible | No disponible | Codificación de texto en pipelines ComfyUI | Según upstream | Pesos originales, requiere Python/PyTorch |
| Krea 2 Turbo (codificador propio) | No disponible | No disponible | Codificación para edición y generación | Según upstream | Pesos originales |

La comparación directa más relevante es con el modelo base sin cuantizar: esta conversión pierde precisión por la cuantización a 8 bits, pero gana velocidad y elimina dependencias de Python/PyTorch. Frente a los codificadores estándar de ComfyUI, ofrece 4,75× menos latencia en codificación de texto en la misma GPU.

## Limitaciones y advertencias

- Es una cuantización a 8 bits: puede haber una pérdida de calidad numérica frente al modelo base en precisión completa, aunque el formato de Hadamard busca minimizarla.
- No es un modelo de propósito general listo para chat: está empaquetado para feature-extraction y codificación en pipelines de difusión; su uso conversacional directo no está documentado en esta conversión.
- Formato propietario: requiere el runtime Gizlang (`@giz/llm` y `@giz/ai-media` son binarios cerrados gratuitos); no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Dependencia de un ecosistema concreto: el motor LLM y los binarios de media son de código cerrado, aunque el compilador, runtime, IR de kernels GPU y CLI son Apache-2.0.
- Los modelos de difusión downstream (FLUX.3, Krea 2) se descargan por separado y están sujetos a sus propias licencias; los modelos con gating como FLUX.3 requieren aceptar términos upstream y configurar `HF_TOKEN`.
- Sesgos y alucinación: hereda los sesgos del modelo base Qwen3-VL-4B-Instruct; no se documentan evaluaciones específicas de sesgo para esta conversión.
- Idiomas: la model card lista inglés, chino, coreano, japonés y multilingüe; no se garantiza un rendimiento uniforme en todos los idiomas.
- Longitud de contexto: no documentada en la información disponible para esta conversión.
- El modelo tiene pocas descargas (44) y cero likes en el momento de la consulta, lo que indica un ecosistema de usuarios aún muy reducido.

## Enlaces

- Hugging Face: https://huggingface.co/gizai/Qwen3-VL-4B-L35-Gizlang-Q8
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Repositorio Gizlang: https://github.com/gizai/gizlang
- Sitio de Gizlang: https://giz.ai
- Instalador: https://gizstack.com/install
- Modelo relacionado Ming-Image 0.2 Design: https://huggingface.co/gizai/Ming-Image-0.2-Design-Text-Gizlang-INT4
