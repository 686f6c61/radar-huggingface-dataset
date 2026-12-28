# litert-community/InternVL3-2B

## Resumen

InternVL3-2B en formato LiteRT-LM es una conversión on-device del modelo vision-language InternViT + Qwen2.5-1.5B desarrollado por OpenGVLab, empaquetada por la comunidad litert-community para su ejecución con el runtime LiteRT-LM de Google (el mismo que ejecuta FastVLM-0.5B). El archivo `InternVL3-2B.litertlm` (~1,43 GB) permite inferencia multimodal imagen+texto íntegramente en dispositivo, sin depender de la nube.

El modelo combina un encoder de visión InternViT-300M (pesos int8) con pixel-shuffle y proyector MLP que alimenta un decodificador de lenguaje Qwen2.5-1.5B cuantizado a int4 (bloque de 32 con optimal-clipping OCTAV), con embeddings de entrada en INT8. El pipeline es `image-text-to-text`: recibe una imagen redimensionada a 448×448 (256 tokens de imagen) y una pregunta, y devuelve una respuesta fundamentada en la imagen.

Su relevancia radica en que demuestra que un VLM de 2B parámetros puede ejecutarse con latencias de cientos de milisegundos en hardware móvil (Galaxy S26: 46,9 tok/s de decode y 711 tok/s de prefill con GPU según LiteRT-LM v0.19.0), lo que habilita aplicaciones de visión por computador en el borde sin conexión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language: InternViT-300M + pixel-shuffle + MLP projector → Qwen2.5-1.5B (transformer decoder) |
| Parametros totales | ~2B (según nombre del modelo base; desglose exacto no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 (KV cache) |
| Tipos de cuantizacion | Decoder int4 (simétrico, blockwise-32 + OCTAV optimal-clipping); encoder de visión int8; input embedding INT8 externalizado |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | LiteRT-LM (.litertlm), archivo único de ~1,43 GB |

## Arquitectura y entrenamiento

InternVL3-2B es un VLM compacto compuesto por un encoder de visión InternViT-300M seguido de pixel-shuffle y un proyector MLP que transforma las características visuales en tokens compatibles con el decodificador. El decodificador de lenguaje es Qwen2.5-1.5B, un transformer estándar. La imagen de entrada se redimensiona a 448×448 (la normalización ImageNet está integrada en el encoder de visión) y se convierte en 256 tokens de imagen.

La conversión a LiteRT-LM aplica cuantización agresiva: pesos int4 en el decodificador con bloques de 32 y clipping óptimo OCTAV, e int8 en el encoder de visión y en los embeddings de entrada. El archivo fue reescrito el 2026-11-15 para que los grafos de prefill y decode se ejecuten en GPU sin cambiar ningún peso. No se han publicado detalles sobre dataset de entrenamiento, número de tokens ni fases de RLHF/DPO en la información disponible.

## Capacidades

- Generación de texto condicionada a imagen (image-text-to-text): descripción, respuesta a preguntas visuales y grounding básico.
- Razonamiento visual de un solo turno: el pipeline `fast_vlm` recibe una imagen y una pregunta.
- Ejecución on-device: no requiere red ni servidor; corre íntegramente en LiteRT-LM (CPU o GPU delegada).
- Inferencia multimodal con backend configurable: decoder y encoder de visión pueden ir en CPU, GPU o combinación (con caveats de delegación, ver limitaciones).
- Cuantización de bajo bit (int4/int8) para reducir huella de memoria y habilitar dispositivos móviles.
- No se documenta soporte de tool calling, agentes, thinking mode, audio ni visión de vídeo.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistencia a personas con discapacidad visual en móvil: el modelo describe una escena capturada por la cámara en una frase y responde preguntas sobre ella, gracias a su ejecución 100 % local y a la latencia de ~380 ms de TTFT en GPU de Galaxy S26.
- Traducción y etiquetado de imágenes offline en aplicaciones de campo: en dispositivos sin conectividad (zonas rurales, aviones, instalaciones industriales) se puede procesar fotos y generar descripciones o etiquetas sin enviar datos a la nube.
- Clasificación y verificación visual en inspección de producto: dado un input 448×448, el modelo puede responder preguntas binarias o abiertas sobre defectos o presencia de objetos en una línea de montaje o app de control de calidad.
- Atención al cliente multimodal en app móvil: el usuario sube una captura o foto de un recibo/error y el modelo responde en el dispositivo, reduciendo coste de inferencia y evitando enviar datos sensibles a servidores externos.
- Accesibilidad en lectores de documentos: describir diagramas, gráficos o capturas de pantalla a personas con baja visión o para generar texto alternativo en tiempo de ejecución.
- Prototipado de pipelines VLM en edge: desarrolladores que quieren evaluar la calidad de InternVL3-2B en Android/Linux con LiteRT-LM antes de invertir en un despliegue en servidor, usando un único archivo `.litertlm` y el CLI `litert-lm run`.
- Inferencia privada en salud o finanzas personales: análisis de documentos y fotos que no deben salir del dispositivo, con la garantía de que el modelo y los datos residen localmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica mediciones de rendimiento en dispositivo:

| Dispositivo | Runtime | Backend | Decode | Prefill | TTFT |
|---|---|---|---|---|---|
| Galaxy S26 | LiteRT-LM 0.16.0 | GPU | 34,4 tok/s | 573 tok/s | 380 ms |
| Galaxy S26 | LiteRT-LM 0.16.0 | CPU | 43,7 tok/s | 208 tok/s | 1,17 s |
| Galaxy S26 | LiteRT-LM v0.19.0 | GPU | 46,9 tok/s | 711 tok/s (1024 tok) | no disponible |

Datos del archivo `InternVL3-2B.litertlm` tras la reescritura del grafo para GPU (2026-11-15).

## Requisitos de hardware

- Huella del archivo: ~1,43 GB en disco; la memoria de trabajo aproximada incluye pesos + KV cache de 2048 tokens + buffers, no desglosada en la documentación.
- Dispositivos validados: Galaxy S26 (GPU y CPU, LiteRT-LM 0.16.0 y 0.19.0), Pixel 11 Pro (mencionado, con fallos según la sección de la model card), Mac (CPU, litert-lm 0.19.x).
- GPU de escritorio (A100, H100, RTX 4090) no mencionadas; el runtime LiteRT-LM no es el estándar para servidores de alto throughput.
- Encaje en GPU consumer: no evaluado. En móviles de gama alta (S26) sí cabe con delegación GPU.
- Opciones de despliegue: `litert-lm` (runtime y CLI oficiales), con backend CPU o GPU; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks. TTFT 380 ms en GPU de S26 con LiteRT-LM 0.16.0; prefill de 1024 tokens a 711 tok/s y decode 46,9 tok/s en v0.19.0.
- Requisitos de entorno: `litert-lm >= 0.20.0` exige Python 3.10 o superior (en macOS con Python 3.9.6 falla la instalación).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| litert-community/InternVL3-2B (este) | ~2B | 2048 | int4 (decoder) + int8 (encoder) | Apache-2.0 | Hugging Face, formato .litertlm |
| OpenGVLab/InternVL3-2B (base) | ~2B | no disponible | pesos originales (BF16) | Apache-2.0 | Hugging Face |
| litert-community/FastVLM-0.5B | ~0,5B | no disponible | on-device | no disponible | Hugging Face, formato .litertlm |
| Qwen2.5-VL-3B (referencia de categoría) | ~3B | no disponible | pesos originales | no disponible en esta ficha | Hugging Face |

La ventaja de esta conversión frente al modelo base es la ejecución on-device vía LiteRT-LM; frente a FastVLM-0.5B es una huella de conocimiento mayor (~2B vs 0,5B) y encoder de visión de 300M parámetros. No se han publicado comparativas de calidad entre ellos en la información disponible.

## Limitaciones y advertencias

- Sesgos: no documentados por el autor; al estar entrenado sobre datos web, puede heredar sesgos de representación.
- Riesgo de alucinación: propio de los VLM de 2B; en la model card se muestra un ejemplo aislado correcto sobre una imagen COCO, sin evaluación sistemática.
- Limitaciones de contexto: ventana KV de 2048 tokens; una vez contados los 256 tokens de imagen y el prompt, el margen para conversación multi-turno es reducido.
- Resolución de entrada fija: las imágenes se redimensionan a 448×448, lo que penaliza tareas que requieran detalle fino (OCR de documentos extensos, lectura de texto pequeño).
- Backend GPU de visión: en Mac con litert-lm 0.19.0–0.19.2 falla al combinar `--backend gpu --vision-backend gpu` (dos ops del encoder, BROADCAST_TO y GATHER_ND, no se delegan); en Galaxy S26 y Pixel 11 Pro falla también con el encoder en GPU usando `litert_lm_advanced_main`. Dejar `--vision-backend` sin definir o usar CPU para el encoder.
- Vocabulario de 151 674 tokens (no múltiplo de 4): con `--backend gpu` puede aparecer el error `TopK requires src tensor C dimension to be divisible by 4.` y, en decodificación greedy, devolver un id distinto al de CPU si el mejor token cae en la posición 151 672 (`<box>`) o 151 673 (`</box>`).
- Descargas incompletas: el CLI mantiene archivos parciales en `~/.litert-lm/cache/huggingface/litert-community/InternVL3-2B/` sin comprobar tamaño; puede causar bus error (exit 138) o errores `too large for file size`. Hay que borrar el archivo y repetir la descarga.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el uso de la conversión LiteRT-LM queda sujeto a los términos del runtime de Google.
- No hay datos publicados de idiomas soportados; la calidad multilingüe no está garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/InternVL3-2B
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3-2B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Ficha de measurements del autor: https://github.com/john-rocky/edge-compat/blob/main/cards/internvl3-2b/CARD.md
- Imagen de ejemplo COCO: http://images.cocodataset.org/val2017/000000039769.jpg
- Conversión de referencia: https://huggingface.co/litert-community/FastVLM-0.5B
