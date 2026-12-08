# gizai/Qwen3-VL-4B-L35-Gizlang-Q8

## Resumen

Qwen3-VL-4B-L35-Gizlang-Q8 es una conversión cuantizada del modelo multimodal Qwen/Qwen3-VL-4B-Instruct, publicada por el usuario gizai. No se trata de un modelo de lenguaje generalista listo para chat, sino de un codificador de texto (text encoder) empaquetado específicamente para alimentar pipelines de generación y edición de imágenes y vídeo: FLUX.3 [klein] y Krea 2 Turbo, entre otros. El paquete incluye las primeras 35 capas del transformer en formato de codebook de 8 bits con rotación de Hadamard, más una torre de visión de 831 MB.

El interés del artefacto reside en su formato de despliegue: se distribuye como un binario único de 66 MB sin dependencias de Python, PyTorch, ComfyUI ni toolkit CUDA, con soporte para Linux, macOS y Windows. El autor reporta una codificación de texto 4,75 veces más rápida que ComfyUI (0,04 s frente a 0,19 s) sobre una RTX 4080 SUPER, y la capacidad de servir un único directorio de 5,20 GB en memoria compartida para dos modelos de difusión distintos a través de un endpoint compatible con la API de OpenAI (`POST /v1/embeddings`).

El modelo base, Qwen3-VL-4B-Instruct, es un transformer multimodal de aproximadamente 3.949 millones de parámetros con licencia Apache-2.0. Esta ficha describe la versión cuantizada publicada por gizai, cuyas capacidades quedan restringidas al rol de extracción de características (feature extraction) dentro de pipelines de difusión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL) con torre de visión; empaquetado gizlang.llm.2 con primeras 35 capas en codebook 8 bits y rotación de Hadamard |
| Parametros totales | 3.949.167.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (Q8) con rotación de Hadamard; el ecosistema Gizlang menciona además INT4 e INT8 en pipelines downstream |
| Idiomas soportados | en, zh, ko, ja, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors empaquetados en formato gizlang.llm.2 (repo de 5,2 GB; binario de servicio de 66 MB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-VL-4B-Instruct: un transformer multimodal con una torre de visión que procesa imágenes y las proyecta al espacio del modelo de lenguaje. La conversión de gizai no reentrena el modelo; aplica una rotación de Hadamard seguida de cuantización a 8 bits en formato de codebook sobre las primeras 35 capas del transformer, y conserva una torre de visión de 831 MB. El resultado se empaqueta en el formato propietario gizlang.llm.2, que el runtime `giz` carga sin conversión adicional en el momento de la descarga.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base recibió RLHF o DPO; esos datos corresponden a la model card original de Qwen, no incluida en la información proporcionada. La innovación técnica destacable de esta publicación es el empaquetado: un único directorio de 5,20 GB sirve simultáneamente a FLUX.3 [klein] (32 capas) y a Krea 2 Turbo (35 capas más torre de visión para imágenes de referencia), con caché de embeddings de visión por SHA-256 y streaming automático de VRAM/RAM para GPUs de 8 GB.

## Capacidades

- Extracción de características multimodales (texto e imagen) para pipelines de difusión: es su función principal declarada (`pipeline_tag: feature-extraction`).
- Codificación de texto para generación de imágenes con FLUX.3 [klein] y Krea 2 Turbo.
- Codificación de imágenes de referencia para edición multi-referencia (multi-ref edit), inpainting, outpaint y character sheets en los pipelines downstream.
- Servicio compartido de un único encoder en memoria para varios modelos de difusión mediante endpoint compatible con OpenAI (`POST /v1/embeddings`).
- Soporte multilingüe declarado: inglés, chino, coreano, japonés y multilingüe.
- Ejecución sin Python, sin PyTorch, sin ComfyUI y sin toolkit CUDA, con binario único para Linux, macOS y Windows.
- Funcionamiento offline tras la descarga de pesos, sin telemetría ni login.
- No se documentan en la información disponible capacidades de generación de texto conversacional, tool calling, razonamiento multi-paso ni modo thinking para esta conversión.

## Casos de uso

- Generación de imágenes texto-a-imagen con FLUX.3 [klein]: el encoder se sirve una vez y alimenta el pipeline de difusión, reduciendo el tiempo de codificación de texto de 0,19 s a 0,04 s por prompt en una RTX 4080 SUPER.
- Edición de imágenes con referencias múltiples: el modelo codifica una o dos imágenes de referencia junto al prompt para tareas de cambio de fondo, sustitución de sujeto o reestilizado, con tiempos reportados de 4,25 s (1 referencia) y 6,86 s (2 referencias) en una RTX 4080 SUPER.
- Servicio compartido de encoder para varios modelos: un único proceso `giz serve` carga el directorio de 5,20 GB y lo expone a FLUX.3 [klein] y Krea 2 Turbo a la vez, lo que ahorra VRAM y tiempo de carga en entornos con varios pipelines de difusión.
- Despliegue en GPUs de consumo de 8 GB: el streaming automático de bloques VRAM/RAM permite generar imágenes de 1024×1024 en una RTX 4060 Laptop sin flags de bajo consumo de VRAM ni errores de memoria, con tiempos de 8,2 a 10,2 s en caliente.
- Pipelines de vídeo generativo: el mismo ecosistema usa el encoder en modelos como MiniMax-H3 (vídeo con audio, 832×480, 124 fotogramas en 31,5 s sobre RTX 4070 Ti SUPER) y LTX-2.5 Distilled.
- Entornos con requisitos de privacidad: el binario no transmite datos a terceros y funciona sin conexión tras la descarga, lo que encaja en despliegues aislados o con políticas estrictas de telemetría.
- Prototipado rápido multiplataforma: al no requerir Python ni CUDA toolkit, permite montar un servicio de embeddings de imagen y texto en Linux, macOS o Windows con un único binario de 66 MB.

## Benchmarks y rendimiento

Los datos disponibles son mediciones del autor sobre el runtime Gizlang, no benchmarks académicos del modelo base. Se presentan como comparativa de latencia en la misma GPU con los mismos checkpoints upstream.

| Carga de trabajo | Hardware | Gizlang | Baseline (ComfyUI) | Mejora |
|---|---|---|---|---|
| FLUX.3 [klein] — codificación de texto (Qwen3-VL-4B Q8) | RTX 4080 SUPER 16 GB | 0,04 s | 0,19 s | 4,75× |
| FLUX.3 [klein] — generación 1024×1024, 16 pasos (caché) | RTX 4080 SUPER 16 GB | 1,95 s | 3,31 s | 1,70× |
| FLUX.3 [klein] — generación 1024×1024, 16 pasos (INT4) | RTX 4080 SUPER 16 GB | 2,33 s | 3,31 s | 1,42× |
| FLUX.3 [klein] — generación 1024×1024, 16 pasos (completo) | RTX 4080 SUPER 16 GB | 3,29 s | 3,31 s | 1,01× |
| FLUX.3 [klein] — edición multi-ref 1248×832, 1 referencia (INT8) | RTX 4080 SUPER 16 GB | 4,25 s | 6,63 s | 1,56× |
| FLUX.3 [klein] — edición multi-ref 1248×832, 2 referencias (INT8) | RTX 4080 SUPER 16 GB | 6,86 s | 11,77 s | 1,72× |
| FLUX.3 [klein] — generación 1024×1024 con streaming | RTX 4060 Laptop 8 GB | 8,2–10,2 s | — | Sin errores de memoria |
| Krea 2 Turbo — imagen y edición 1024×1024, 8 pasos | RTX 4060 Laptop 8 GB | 15–17 s | — | Comparte el mismo encoder |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el encoder completo ocupa 5,20 GB en disco; en memoria, el runtime reporta funcionamiento en GPUs de 8 GB mediante streaming automático de bloques entre VRAM y RAM.
- GPUs recomendadas: RTX 4080 SUPER (16 GB) para las mediciones de referencia; RTX 4070 Ti SUPER (16 GB) y RTX 4090 para pipelines de vídeo; RTX 4060 Laptop (8 GB) validada para imagen y vídeo con streaming.
- Cabe en GPU de consumo: sí, incluida una RTX 4060 Laptop de 8 GB, sin flags de bajo consumo de VRAM.
- Opciones de despliegue: runtime `giz` (instalación vía `npm install -g @gizai/cli` o binario directo desde gizstack.com); servicio compatible con la API de OpenAI en `POST /v1/embeddings`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta conversión.
- Latencia y throughput: codificación de texto en 0,04 s por prompt sobre RTX 4080 SUPER; generación de imagen 1024×1024 en 1,95–3,29 s según modo de caché o cuantización en la misma GPU; 8,2–10,2 s en RTX 4060 Laptop de 8 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-4B-L35-Gizlang-Q8 (esta ficha) | 3.949 M | No disponible | Encoder multimodal para difusión, formato gizlang | Apache-2.0 | Hugging Face (gizai) |
| Qwen/Qwen3-VL-4B-Instruct | ~4.000 M | No disponible | Modelo multimodal generalista (chat, visión) | Apache-2.0 | Hugging Face (Qwen) |
| Otros encoders de texto para difusión (T5-XXL, CLIP) | No disponible | No disponible | Codificación de texto para difusión | No disponible | No disponible |

La comparación directa con alternativas de la misma categoría (encoders de texto para modelos de difusión) no está disponible en la información proporcionada. La diferencia principal frente al modelo base es el rol: la versión de gizai está optimizada para servir embeddings a pipelines de difusión, no para inferencia conversacional.

## Limitaciones y advertencias

- El modelo está empaquetado como encoder de características; no debe esperarse de él generación de texto conversacional, tool calling ni razonamiento de agente en este formato.
- Solo se incluyen las primeras 35 capas del transformer y la torre de visión; no es una conversión completa del modelo base para uso general.
- El formato gizlang.llm.2 es propietario y requiere el runtime `giz`; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- Las mediciones de rendimiento provienen del autor y no han sido verificadas de forma independiente; deben tratarse como indicativas.
- El binario de servicio se distribuye como software cerrado sin código fuente auditable; la garantía de "cero telemetría" se ofrece como afirmación del autor, no como propiedad verificable.
- Los modelos downstream (FLUX.3, Krea 2 Turbo) se descargan por separado bajo sus propias licencias; FLUX.3 está sujeto a acceso restringido y requiere aceptar términos upstream y configurar `HF_TOKEN`.
- No se dispone de información sobre sesgos, tasa de alucinación ni comportamiento en contextos largos para esta conversión.
- La licencia Apache-2.0 permite uso comercial del encoder, pero el uso comercial de los modelos de difusión downstream depende de sus licencias respectivas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gizai/Qwen3-VL-4B-L35-Gizlang-Q8
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Instalación del runtime (Linux y macOS): https://gizstack.com/ai/install
- Instalación del runtime (Windows PowerShell): https://gizstack.com/ai/install.ps1
- Encoder relacionado Ming-Image 0.2 Design: https://huggingface.co/gizai/Ming-Image-0.2-Design-Text-Gizlang-INT4
