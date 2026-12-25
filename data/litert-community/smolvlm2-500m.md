# litert-community/SmolVLM2-500M

## Resumen

SmolVLM2-500M en formato LiteRT-LM es una conversión on-device del modelo multimodal SmolVLM2-500M-Video-Instruct de Hugging Face, publicada por la comunidad litert-community para ejecutarse con el runtime LiteRT-LM de Google (el nuevo nombre de TensorFlow Lite). El modelo combina un codificador visual SigLIP con un decodificador de lenguaje SmolLM2 de 360M parámetros en arquitectura Llama, y está diseñado para inferencia de imagen y texto completamente offline en dispositivos de borde: móviles, portátiles y sistemas embebidos.

Con un peso de aproximadamente 363 MB en su fichero `.litertlm`, es uno de los modelos visión-lenguaje más pequeños disponibles para despliegue local. La conversión emplea cuantización int8 para el codificador visual y int4 (blockwise-32 más OCTAV) para el decodificador, con embeddings atados en INT8 externalizados. El modelo acepta imágenes redimensionadas a 512×512, que se codifican en 64 tokens visuales, y dispone de una caché KV de 2048 tokens.

Su relevancia actual radica en que permite capacidades de visión y lenguaje en dispositivos sin conexión y sin GPU dedicada, con velocidades medidas de 79,8 tokens/s en decodificación sobre una GPU de Galaxy S26 y 63,9 tokens/s en CPU sobre Apple M4 Max para la ruta de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP (codificador visual) + conector pixel-shuffle x4 + SmolLM2-360M (Llama, decodificador) |
| Parametros totales | 500M (aproximado; 360M en el decodificador de lenguaje) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 (caché KV) |
| Tipos de cuantizacion | Int8 (codificador visual), int4 blockwise-32 + OCTAV (decodificador), INT8 embeddings atados |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (formato LiteRT-LM), fichero único de ~363 MB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura estándar de visión-lenguaje: un codificador visual SigLIP que procesa la imagen de entrada a 512×512 (1024 patches, sin token CLS), seguido de un conector pixel-shuffle x4 y una capa lineal que reduce la representación visual a 64 tokens de imagen. Estos tokens se concatenan con los tokens de texto y alimentan un decodificador SmolLM2 de 360M parámetros, con arquitectura Llama de 960 dimensiones y 32 capas, atención con Grouped Query Attention en proporción 15/5. La normalización de la imagen `(x−0.5)/0.5` está integrada en el codificador visual y el cómputo completo es de tipo entero.

No se dispone de información en la documentación proporcionada sobre el número de tokens de entrenamiento, composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base. La conversión a LiteRT-LM se realizó con litert-torch; el fichero publicado el 2026-11-13 a las 19:44 UTC tiene los grafos de prefill y decode reescritos para GPU mediante un script separado, sin cambios en los pesos.

## Capacidades

- Generación de respuestas condicionadas a imagen: descripción de imágenes, respuesta a preguntas visuales (VQA) de un solo turno.
- Comprensión de múltiples imágenes: la CLI de LiteRT-LM permite pasar `--attachment` varias veces.
- Generación de texto en modo conversacional interactivo.
- Capacidades multilingües: no disponible (no se especifican idiomas soportados).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- El modelo base (SmolVLM2-500M-Video-Instruct) está orientado a vídeo, pero la conversión publicada en este repositorio corresponde a la ruta de imagen.
- Modo de muestreo configurable (top-k, top-p); en decodificación voraz pura puede volverse repetitivo o verboso.

## Casos de uso

- Atención visual offline en móvil: describir fotografías y responder preguntas sobre ellas directamente en el dispositivo Android gracias a los 363 MB del fichero y a los 79,8 tok/s de decodificación medidos en la GPU del Galaxy S26.
- Accesibilidad para personas con discapacidad visual: convertir una imagen capturada con la cámara en una descripción textual breve, sin enviar datos a la nube.
- Clasificación y etiquetado ligero de imágenes en aplicaciones de campo: inspección de productos, registro de inventario o documentación fotográfica en entornos sin cobertura de red.
- Integración en aplicaciones de escritorio multiplataforma: `litert-lm serve` expone el modelo como API local compatible con OpenAI, por lo que puede integrarse en pipelines de escritorio (macOS, Linux, Windows) para tareas de visión bajo demanda.
- Prototipado de asistentes multimodales con coste nulo de inferencia: útil en investigación de interacción persona-máquina o en laboratorios donde no se dispone de GPU.
- Verificación visual de documentos sencillos: responder preguntas puntuales sobre capturas o fotos (formularios, etiquetas, carteles) con la ventaja de que los datos no salen del dispositivo.

## Benchmarks y rendimiento

| Dispositivo | Backend | Prefill (256) | Decode | TTFT |
|---|---|---|---|---|
| Apple M4 Max (macOS) | CPU | 409 tok/s | 63,9 tok/s | 0,64 s |
| Galaxy S26 | GPU | 1.741 tok/s (1.024 tokens) | 79,8 tok/s | no disponible |

Estas cifras corresponden a la ruta de texto (el codificador visual se ejecuta una vez por imagen y no está incluido). Se midió con `litert-lm benchmark` (v0.15.0) en Apple M4 Max con `-p 256 -d 256 --runs 3`, max-num-tokens 4096, y con LiteRT-LM v0.19.0 en el caso del Galaxy S26.

Nota sobre la GPU en macOS con litert-lm 0.15.0: el backend GPU devolvía una secuencia de tokens `<|endoftext|>` en lugar de una descripción, por lo que las cifras de GPU reportadas por el benchmark en esa versión (104.040 tok/s prefill, 862 tok/s decode) no son fiables y no se incluyen. Con litert-lm 0.17.0 a 0.19.2 el backend GPU de macOS sí funciona: produce la misma descripción que la CPU en una foto de dos gatos y responde 7 de 8 preguntas cortas con la v0.19.2.

No se han publicado resultados de benchmarks de precisión (MMLU, VQA, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/disco: fichero de ~363 MB; adecuado para dispositivos con memoria muy limitada.
- GPU recomendadas: GPU integrada de Galaxy S26 (medido); Apple Silicon (M4 Max verificado); el backend GPU de macOS funcionaba a partir de litert-lm 0.17.0.
- Cabe en cualquier GPU de consumidor contemporánea dada la reducida huella del modelo; para su ejecución no se requiere GPU dedicada.
- CPU: funciona en CPU de portátil (Apple M4 Max CPU: 63,9 tok/s decode con 1 hilo).
- Opciones de despliegue: LiteRT-LM (`pip install litert-lm`), CLI `litert-lm run`, servidor local `litert-lm serve` con API compatible con OpenAI; compatible con macOS, Linux y Windows.
- Latencia y throughput: TTFT de 0,64 s en M4 Max CPU para 256 tokens de prefill; prefill de 1.741 tok/s y decode de 79,8 tok/s en Galaxy S26 GPU.
- Caveat de versión: con litert-lm 0.15.0 el backend GPU de macOS no es usable; actualizar a una versión 0.17.0 o superior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolVLM2-500M (LiteRT-LM, este) | ~500M (decoder 360M) | 2048 KV | 63,9 tok/s decode (M4 Max CPU); 79,8 tok/s (Galaxy S26 GPU) | Apache 2.0 | Hugging Face, LiteRT-LM |
| SmolVLM2-500M-Video-Instruct (base) | ~500M | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Alucinación: como modelo de 500M, es pequeño y puede producir respuestas incoherentes o inventadas, especialmente con preguntas complejas o imágenes ambiguas.
- Repetición en decodificación voraz: en modo greedy puro puede volverse repetitivo y verboso; se recomienda muestreo (top-p) y un `max_tokens` razonable.
- Contexto limitado: caché KV de 2048 tokens, aunque las imágenes se comprimen a solo 64 tokens visuales.
- Idiomas: no se documentan los idiomas soportados, lo que impide garantizar calidad multilingüe.
- Funcionalidades avanzadas ausentes: no hay evidencia de tool calling, uso de agentes ni razonamiento multi-paso.
- La conversión cubre solo la ruta de imagen; no está documentada la inferencia sobre vídeo aunque el modelo base estuviese orientado a vídeo.
- Problemas de caché de la CLI: un download incompleto en `~/.litert-lm/cache/huggingface/litert-community/SmolVLM2-500M/` puede reutilizarse sin verificar tamaño y provocar errores (bus error, código de salida 138, o error "too large for file size"). Se debe borrar el fichero cacheado y reintentar.
- Versiones antiguas de litert-lm (<0.14.0) pueden no gestionar correctamente el fichero actual; consultar la versión recomendada del runtime.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los términos completos de la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/SmolVLM2-500M
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Benchmark de referencia en Android: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
- Runtime LiteRT: disponible en `pip install litert-lm`; la documentación no contiene URL adicional.
