# litert-community/InternVL3-2B

## Resumen
InternVL3-2B en formato LiteRT-LM es una conversión del modelo de visión-lenguaje OpenGVLab/InternVL3-2B de 2.000 millones de parámetros a un único archivo `.litertlm` de ~1,43 GB, pensado para inferencia multimodal de imagen y texto completamente en dispositivo. Combina un codificador visual InternViT-300M con un decodificador de lenguaje Qwen2.5-1.5B mediante pixel-shuffle y un proyector MLP, empaquetados por litert-community para el runtime LiteRT-LM de Google (el mismo que ejecuta FastVLM-0.5B).

Su relevancia está en el despliegue en el borde: cuantización int8 del codificador visual e int4 (blockwise-32 más OCTAV de recorte óptimo) del decodificador, contexto de 2.048 tokens y ejecución sobre GPU o CPU móvil con cifras medidas en un Galaxy S26 (46,9 tok/s de decodificación y 711 tok/s de prefill en GPU con LiteRT-LM v0.19.0). Para desarrolladores que necesitan reconocimiento visual de baja latencia sin nube ni conectividad, ofrece un formato listo para «edge» con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language: codificador InternViT-300M + pixel-shuffle + proyector MLP + decodificador Qwen2.5-1.5B (transformer) |
| Parametros totales | ~2.000 millones (modelo base InternVL3-2B); el artefacto pesa ~1,43 GB tras cuantizar |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (KV cache en este archivo) |
| Tipos de cuantizacion | Vision encoder int8; decoder int4 simétrico con blockwise-32 + OCTAV; embeddings de entrada INT8 (sección externalizada); cómputo entero |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM), código de modelo `InternVL3-2B.litertlm`; modelo base en Hugging Face `OpenGVLab/InternVL3-2B` |
| Entrada de imagen | Redimensionada a 448×448 (normalización ImageNet incluida en el encoder) → 256 tokens de imagen |
| Vocabulario | 151.674 tokens (no múltiplo de 4) |
| Tamaño del repo | 11,4 GB |

## Arquitectura y entrenamiento
El modelo sigue el esquema de InternVL3: una torre visual InternViT de ~300 millones de parámetros procesa la imagen a 448×448, un módulo de pixel-shuffle reduce la secuencia visual y un MLP la proyecta al espacio del decodificador, que en este caso es Qwen2.5-1.5B (transformer autoregresivo). La conversión de litert-community no reentrena con pesos nuevos, sino que empaqueta y cuantiza las piezas para ejecutar el pipeline multimodal `fast_vlm` del runtime LiteRT-LM: encoder int8, decodificador int4 y embeddings segregados en una sección externalizada.

El archivo actual (subido el 15 de noviembre de 2026) reescribe el grafo de prefill y decode para ejecutarse en GPU manteniendo intactos todos los pesos; sin embargo, la card documenta que el encoder de visión carece de delegado GPU completo (op tipos `BROADCAST_TO` y `GATHER_ND`), por lo que el path GPU/GPU en macOS falla y la ejecución con solo `--backend gpu` imprime un error puntual de TopK derivado de que el vocabulario 151.674 no es múltiplo de 4. No se detallan en la información disponible los datos de entrenamiento, etapas de ajuste (RLHF/DPO) ni la composición del dataset del InternVL3-2B original.

## Capacidades
- Generación de texto a partir de imagen más instrucción (image-text-to-text), incluida descripción en una frase tipo «Two cats are sleeping on a pink blanket» sobre una foto de COCO.
- Comprensión visual de imagen única: OCR aproximado, respuesta a preguntas visuales y anclaje de la respuesta al contenido de la imagen.
- Generación condicionada por prompt textual con decodificación greedy (`--top-k 1`), lo que da respuestas reproducibles.
- Ejecución enteramente en dispositivo: no requiere red ni API externa tras descargar el archivo.
- Soporte de canales de atención multimodal mediante tokenización de 256 tokens de imagen por foto.
- No se documentan capacidades de tool calling, agentes multi-paso, audio ni modo de razonamiento extendido en la información disponible.
- Multilingüismo: no disponible (no se publica lista de idiomas).

## Casos de uso
- Descripción y etiquetado automático de imágenes en aplicaciones móviles: el modelo convierte cada foto en 256 tokens y su decodificador int4 produce respuestas breves; su tamaño (~1,43 GB) y el TTFT de 380 ms en Galaxy S26 GPU lo hacen apto para asistir a usuarios sin subir imágenes a la nube.
- Accesibilidad en tiempo real: descripción de escenas a baja latencia (decodificación de 46,9 tok/s en GPU) para lectores de pantalla locales en Android.
- Verificación de documentos en el borde: clasificación y lectura de formularios o tickets capturados con la cámara, con la actividad completa dentro del dispositivo para cumplir requisitos de privacidad.
- Búsqueda visual en galerías desconectadas: indexado de metadatos mediante prompts cortos que resuman el contenido de las fotos locales.
- Asistente de campo sin conectividad: técnicos que fotografías equipos y piden identificación o diagnóstico básico mediante preguntas visuales desde una app móvil.
- Automatización de clasificación en dispositivos de bajo consumo: pipelines en Raspberry Pi o teléfonos donde la cuantización int8/int4 y el runtime LiteRT-LM permiten inferencia sin GPU dedicada.
- Evaluación comparativa de runtimes de borde: referencia reproducible para medir throughput y TTFT de LiteRT-LM frente a llama.cpp o vLLM en el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K ni similares) en la información disponible. Sí constan mediciones de rendimiento de inferencia:

| Entorno | Decode | Prefill | TTFT | Notas |
|---|---|---|---|---|
| Galaxy S26 · LiteRT-LM 0.16.0 · GPU | 34,4 tok/s | 573 tok/s | 380 ms | Archivo anterior (edge-compat), 1243 ops delegadas |
| Galaxy S26 · LiteRT-LM 0.16.0 · CPU | 43,7 tok/s | 208 tok/s | 1,17 s | Archivo anterior |
| Galaxy S26 · LiteRT-LM v0.19.0 · GPU | 46,9 tok/s | 711 tok/s (prefill de 1.024 tokens) | No disponible | Archivo actual de 2026-11-15 |

## Requisitos de hardware
- Inferencia en dispositivo: artefacto de ~1,43 GB; requiere almacenamiento libre de al menos esa cifra y memoria RAM/VRAM móvil suficiente para KV cache de 2.048 tokens y 256 tokens por imagen.
- GPU de teléfono recomendadas por las mediciones publicadas: Samsung Galaxy S26 (GPU) y Pixel 11 Pro; en ambos el encoder de visión en GPU con `litert_lm_advanced_main` falla (LiteRT-LM v0.19.0), por lo que el path estable es CPU o GPU solo para el decodificador.
- Ordenador: el CLI `litert-lm` 0.19.x/0.20.x funciona en Mac (incluida ejecución CPU con 1 hilo, `--backend cpu --vision-backend cpu --cpu-thread-count 1`). Con `--backend gpu --vision-backend gpu` en macOS, la reply es «An error occurred» porque el delegado GPU no admite `BROADCAST_TO` ni `GATHER_ND` del encoder.
- Cabe en hardware de consumo (móviles de gama alta y portátiles), pero no se documentan pruebas en RTX 4090, A100 ni H100.
- Opciones de despliegue: runtime LiteRT-LM (`pip install litert-lm`, versiones 0.19.x y 0.20.x; 0.20.0/0.20.1 exigen Python ≥3.10), CLI `litert-lm run --from-huggingface-repo litert-community/InternVL3-2B InternVL3-2B.litertlm`. No se proporcionan instrucciones ni resultados para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput observados: TTFT 380 ms (GPU) y 1,17 s (CPU) en Galaxy S26; prefill de 1.024 tokens a 711 tok/s en GPU; decodificación entre 34,4 y 46,9 tok/s según archivo/versión.
- Observación operativa: si `run` termina con bus error (exit 138) o con «too large for file size», el archivo descargado puede estar incompleto; hay que borrar `~/.litert-lm/cache/huggingface/litert-community/InternVL3-2B/` y repetir la descarga.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Visión | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| litert-community/InternVL3-2B (esta ficha) | ~2.000 M | 2.048 (KV cache en este archivo) | Sí (448×448 → 256 tokens) | Apache 2.0 | `.litertlm` | Hugging Face, runtime LiteRT-LM |
| OpenGVLab/InternVL3-2B | 2.000 M | No disponible en la información | Sí | Apache 2.0 | Pesos originales | Hugging Face (modelo base) |
| litert-community/FastVLM-0.5B | 0,5 M | No disponible | Sí | No disponible | `.litertlm` | Hugging Face (mismo runtime LiteRT-LM) |

La comparación de calidad frente a otros VLM del mismo orden (Qwen2-VL-2B, SmolVLM) no está respaldada por datos proporcionados, así que no se incluye.

## Limitaciones y advertencias
- El encoder de visión no tiene delegado GPU completo: en macOS, el path GPU/GPU falla («An error occurred») y en dispositivos con `litert_lm_advanced_main` también; el encoder se ejecuta en CPU.
- El vocabulario de 151.674 tokens no es múltiplo de 4, lo que provoca un error de `TopK` con backend GPU y, en decodificación greedy, puede alterar la selección de los ids 151672 y 151673 (`<box>` y `</box>`).
- Contexto limitado a 2.048 tokens en este archivo; insuficiente para documentos extensos o conversaciones largas con muchas imágenes.
- Resolución de entrada fija a 448×448 con una imagen por turno: detalles finos (texto pequeño, reconocimiento de caras) pueden degradarse.
- Cuantización int4 en el decodificador reduce la fidelidad de respuestas largas y aumenta el riesgo de alucinación; no se han publicado evaluaciones de precisión del artefacto cuantizado.
- No se proporcionan datos de sesgos ni lista de idiomas soportados; el modelo base es de origen asiático según el nombre del autor, aunque no se documenta su reparto lingüístico.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el archivo cuantizado depende del runtime LiteRT-LM y no se describen las condiciones de redistribución en la información disponible.
- Caveats de producción: el CLI puede reutilizar descargas incompletas desde la caché sin comprobar el tamaño; fijar hashes y versiones del runtime es obligatorio en despliegues.
- La versión 0.20.0/0.20.1 de `litert-lm` no instala con Python 3.9; en entornos con Python antiguo usar 0.19.x.
- No hay evidencia publicada de que el path GPU mejore el throughput del archivo anterior en todos los casos: en CPU móvil el archivo antiguo rindió 43,7 tok/s frente a valores no publicados del actual.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/litert-community/InternVL3-2B
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3-2B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Ficha de mediciones (edge-compat): https://github.com/john-rocky/edge-compat/blob/main/cards/internvl3-2b/CARD.md
- Imagen de ejemplo COCO: http://images.cocodataset.org/val2017/000000039769.jpg
- Modelo FastVLM-0.5B del mismo runtime: https://huggingface.co/litert-community/FastVLM-0.5B
