# litert-community/InternVL3_5-1B

## Resumen

InternVL3_5-1B en formato LiteRT-LM es una conversión cuantizada del modelo visión-lenguaje OpenGVLab/InternVL3_5-1B, publicada por la comunidad litert-community para ejecutarse íntegramente en dispositivo mediante el runtime LiteRT-LM de Google. Combina un codificador visual InternViT con un decodificador de lenguaje Qwen3-0.6B, lo que permite responder preguntas sobre imágenes (y texto) sin conexión a la red ni servidores externos.

El archivo `model.litertlm` ocupa aproximadamente 0,82 GB y emplea pesos int8 en la torre de visión y pesos int4 (cuantización simétrica blockwise-32 + OCTAV) en el decodificador, con embeddings de entrada en INT8. La ventana de contexto del caché KV es de 2048 tokens y cada imagen se redimensiona a 448×448, generando 256 tokens visuales. Todo el cómputo es entero.

Su relevancia radica en que lleva un VLM compacto a móviles y equipos de escritorio con aceleración GPU: en una Galaxy S26 decodifica 77,0 tokens/s y prefiere 1024 tokens a 1338 tokens/s, y en un Apple M4 Max con Metal alcanza 176,2 tokens/s de decodificación y 3878 tokens/s de prefill. Es una opción práctica para aplicaciones de IA en el borde con requisitos de privacidad y latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM: InternViT (encoder visual) + pixel-shuffle + proyector MLP + decodificador Qwen3-0.6B |
| Parametros totales | ~1B (denominación del modelo base InternVL3_5-1B; desglose exacto no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 (caché KV) |
| Tipos de cuantizacion | Visión: int8; decodificador: int4 simétrico blockwise-32 + OCTAV; embeddings de entrada: INT8; cómputo entero |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.litertlm` (~0,82 GB), formato propietario de LiteRT-LM; repo total 4,9 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de InternVL3.5: un codificador visual InternViT que procesa la imagen redimensionada a 448×448 (normalización ImageNet incluida en el encoder), seguido de pixel-shuffle y un proyector MLP que produce 256 tokens visuales, que se inyectan en un decodificador de lenguaje Qwen3-0.6B. Esta elección de backbone Qwen3 distingue la variante de 1B del build InternVL3-2B, que usaba Qwen2.5-1.5B. La inferencia se ejecuta en la ruta multimodal `fast_vlm` de LiteRT-LM.

Los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. La conversión a LiteRT-LM se realizó con litert-torch; la torre de visión se convierte de forma fiel a la referencia en punto flotante (correlación extremo a extremo ≈ 1,0, diferencia máxima absoluta ~1e-4) sin operaciones de reserva FLEX/CUSTOM, y el decodificador emplea la misma receta int4 blockwise-32 + OCTAV que en otros builds de litert-community. La versión publicada el 2026-11-14 reescribe el grafo de prefill/decode para GPU sin modificar los pesos.

## Capacidades

- Generación de texto y respuesta a preguntas sobre imágenes (image-text-to-text), con respuestas ancladas al contenido visual.
- Descripción detallada de imágenes y generación de pies de foto.
- Comprensión de múltiples imágenes en una misma petición (el CLI acepta `--attachment` repetidas veces).
- Conversación interactiva multiturno con contexto de hasta 2048 tokens.
- Ejecución íntegra en dispositivo con cómputo entero, sin conexión a red.
- Exposición como API local compatible con OpenAI mediante `litert-lm serve`.
- Capacidades multilingües: no disponibles (idiomas no especificados).
- Tool calling, modo de razonamiento o capacidades de agente: no disponibles en la información proporcionada.

## Casos de uso

- Descripción y accesibilidad de imágenes en aplicaciones móviles: el modelo genera pies de foto en el propio dispositivo, lo que permite describir fotografías a usuarios con discapacidad visual sin enviar datos a la nube.
- Asistencia en la organización de fotos: etiquetado automático de imágenes en galerías locales usando el encoder visual int8 y respuestas de texto cortas, con privacidad total al no requerir conexión.
- Verificación visual en campo para operarios: un técnico fotografía un equipo y formula preguntas en lenguaje natural; el modelo responde localmente, útil en entornos sin cobertura.
- Chat multimodal de escritorio integrado en herramientas ofimáticas: mediante `litert-lm serve` se expone una API compatible con OpenAI que otras aplicaciones pueden consumir para analizar capturas o documentos escaneados.
- Educación y estudio de imágenes: preguntas guiadas sobre diagramas, mapas o ilustraciones en dispositivos de gama alta, aprovechando la latencia baja en GPU (TTFT de 0,08 s en M4 Max con Metal).
- Prototipado de aplicaciones de visión en el borde: desarrolladores que necesitan un VLM compacto para validar flujos de VQA (visual question answering) con una sola imagen y contexto de 2048 tokens antes de escalar a modelos mayores.
- Filtrado y moderación local de contenido visual: análisis preliminar de imágenes en el dispositivo para clasificar o describir contenido sensible sin transmitir el material fuera del terminal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí hay mediciones de rendimiento del runtime:

| Dispositivo | Backend | Prefill (256) | Decode | TTFT |
|---|---|---|---|---|
| Apple M4 Max (macOS) | CPU | 338 tok/s | 43,7 tok/s | 0,84 s |
| Apple M4 Max (macOS) | GPU (Metal) | 3878 tok/s | 176,2 tok/s | 0,08 s |
| Galaxy S26 | GPU | 1338 tok/s (prefill de 1024) | 77,0 tok/s | no disponible |

Notas: los datos de M4 Max corresponden a una versión anterior del archivo (litert-lm 0.15.0, `-p 256 -d 256 --runs 3`) y cubren solo la ruta de texto, sin incluir el encoder visual. Las cifras de Galaxy S26 se midieron sobre este archivo. Se esperan cifras en iPhone 17 Pro de ~20 tok/s en CPU y ~45 tok/s en GPU para VQA de imagen única, pero son expectativas y no mediciones de este build de 1B/Qwen3.

## Requisitos de hardware

- Tamaño del archivo: ~0,82 GB (`model.litertlm`), apto para memoria de móviles actuales.
- VRAM/RAM estimada: no disponible de forma explícita; el archivo cabe en dispositivos con ~1-2 GB libres para el modelo, más el caché KV para 2048 tokens.
- GPU recomendadas: Apple M4 Max (Metal), Galaxy S26 (GPU móvil); cualquier GPU compatible con el delegado GPU de LiteRT-LM.
- Cabe en hardware de consumo: sí, en dispositivos móviles de gama alta (Galaxy S26, iPhone 17 Pro según expectativas) y equipos de escritorio Apple/Linux/Windows con CPU o GPU.
- Opciones de despliegue: runtime LiteRT-LM (`litert-lm run`, `litert-lm serve`, `litert-lm benchmark`); no soporta vLLM, llama.cpp, Ollama ni TGI al usar formato `.litertlm`.
- Latencia y throughput: TTFT de 0,08 s en M4 Max con GPU; 176,2 tok/s de decode en M4 Max GPU y 77,0 tok/s en Galaxy S26 GPU; el encoder visual se ejecuta una vez por imagen y no está incluido en las cifras de benchmark.
- Limitación conocida: con `--vision-backend gpu` en macOS, el delegado GPU no admite dos operaciones del encoder (BROADCAST_TO y GATHER_ND) y el modelo no responde a imágenes; se recomienda dejar `--vision-backend` sin configurar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| InternVL3_5-1B (este, LiteRT-LM) | ~1B | 2048 | `.litertlm` (int8/int4) | Apache-2.0 | En dispositivo, VLM con Qwen3-0.6B |
| InternVL3-2B (build LiteRT-LM de litert-community) | ~2B | no disponible | `.litertlm` | Apache-2.0 | Usa Qwen2.5-1.5B; ~20 tok/s CPU y ~45 tok/s GPU en iPhone 17 Pro (expectativas) |
| OpenGVLab/InternVL3_5-1B (base) | ~1B | no disponible | safetensors | Apache-2.0 | Versión original sin cuantizar; requiere framework estándar, no LiteRT-LM |
| Ministral-3-3B-Reasoning (build de litert-community) | ~3B | no disponible | `.litertlm` | no disponible en la información | Solo texto; referencia de la receta int4 blockwise-32 + OCTAV (90,7% GSM8K) |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: como todo VLM compacto, puede inventar detalles en imágenes ambiguas; no hay evaluación cuantitativa publicada para este build.
- Contexto limitado a 2048 tokens, lo que restringe conversaciones largas o múltiples imágenes extensas.
- Resolución de imagen fija a 448×448 con 256 tokens visuales: se pierde detalle fino en imágenes grandes o con texto pequeño.
- Idiomas soportados no especificados; no se garantiza cobertura multilingüe.
- Licencia Apache-2.0 permisiva para uso comercial, pero la información no detalla condiciones adicionales del modelo base.
- Caveat de caché: versiones del CLI de litert-lm (0.14.0 a 0.19.2) pueden reutilizar descargas incompletas en `~/.litert-lm/cache/` sin verificar su tamaño, provocando fallos (bus error, código 138) o errores `too large for file size`; si se descargó el archivo antes del 2026-11-14 09:26 UTC, es necesario borrarlo manualmente.
- La ruta `--vision-backend gpu` falla en macOS por operaciones no soportadas en el delegado GPU.
- Los datos de rendimiento de Apple M4 Max corresponden a una versión anterior del archivo; las cifras de iPhone son expectativas no medidas para este build.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/InternVL3_5-1B
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3_5-1B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Build de referencia Ministral-3-3B-Reasoning: https://huggingface.co/litert-community/Ministral-3-3B-Reasoning-2512
