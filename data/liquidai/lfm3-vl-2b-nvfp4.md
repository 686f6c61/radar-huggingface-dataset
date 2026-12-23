# LiquidAI/LFM3-VL-2B-NVFP4

## Resumen

LFM3-VL-2B-NVFP4 es un checkpoint multimodal de vision-lenguaje publicado por LiquidAI, derivado de su modelo base LFM3-VL-2B. Se trata de una versión cuantizada en NVFP4 (formato de precisión de 4 bits nativo de las GPU Blackwell de NVIDIA) pensada específicamente para su despliegue en hardware Ripple B300 mediante el fork `Liquid4All/lmdeploy` (PR #85).

El checkpoint está estructurado de forma autocontenida: la raíz contiene el backbone de lenguaje de 24 capas en NVFP4 puro (`model.safetensors`, 0,9735 GB de pesos de decodificación en streaming, más `config.json` y `quant_manifest.json`), mientras que el directorio `vision/` incluye el `vision_tower` y el `multi_modal_projector` en BF16 (~379 MB), junto con el `AutoProcessor`, el tokenizador y el código de modelado. De este modo no es necesario descargar el checkpoint BF16 completo de 4 GB.

Su relevancia radica en que ofrece paridad prácticamente exacta con la versión BF16 de Hugging Face (coseno de logits de 0,9963 y Top-1 del 100 % en 10 prompts reales de hasta 6.285 tokens) manteniendo un tamaño de pesos muy reducido, lo que lo convierte en una opción atractiva para inferencia multimodal de alto rendimiento en servidores Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone de lenguaje transformer de 24 capas (cuantizado NVFP4) + vision tower y multi-modal projector en BF16 |
| Parametros totales | 1.234.922.240 (~1,23 B en pesos del Hub; el nombre comercial indica 2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (los prompts de paridad llegan hasta 6.285 tokens, pero no se especifica la ventana máxima) |
| Tipos de cuantizacion | NVFP4 (raiz, `all_nvfp4_v2_multimodal`), BF16 (vision tower y projector) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl (16 idiomas) |
| Licencia | lfm1.0 |
| Formato de pesos | safetensors (`model.safetensors` en raiz y `vision/model.safetensors`) |

## Arquitectura y entrenamiento

LFM3-VL-2B-NVFP4 es un checkpoint multimodal que combina un backbone de lenguaje de 24 capas cuantizado en NVFP4 con un `vision_tower` y un `multi_modal_projector` mantenidos en BF16. La cuantización NVFP4 se aplica al backbone de lenguaje (`all_nvfp4_v2_multimodal`), lo que reduce los pesos de decodificación a 0,9735 GB en streaming. El checkpoint se distribuye como un paquete autocontenido que incluye el código de modelado, el procesador y el tokenizador.

El modelo base es LFM3-VL-2B, un modelo de visión-lenguaje de LiquidAI. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable de esta variante es la cuantización NVFP4 optimizada para las GPU Blackwell (arquitectura `sm_103a`) y su integración con el motor de inferencia `Liquid4All/lmdeploy`, que permite decodificación especulativa emparejando el modelo con el drafter `LiquidAI/LFM3-VL-2B-DFlash2` (cuantizado a NVFP4 al cargar).

## Capacidades

- Generación de texto e inferencia multimodal imagen-texto (pipeline `image-text-to-text`).
- Comprensión de imágenes y documentos, con rendimiento destacado en tareas de OCR de documentos (`ocr_docs` alcanza 6.597 tok/s en decodificación).
- Procesamiento de vídeo (el benchmark `video` reporta 5.476 tok/s).
- Capacidades multilingües en 16 idiomas (inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, español, vietnamita, tailandés, indonesio, hindi, ruso y polaco).
- Decodificación especulativa mediante el drafter LFM3-VL-2B-DFlash2 para acelerar la generación.
- No se especifica en la información disponible soporte de tool calling, function calling o modo de razonamiento extendido.

## Casos de uso

- Procesamiento de documentos con OCR: el modelo puede extraer texto y estructura de documentos escaneados, con un rendimiento medido de 6.597 tok/s en la categoría `ocr_docs`, lo que lo hace adecuado para pipelines de digitalización a gran escala.
- Análisis de vídeo: con 5.476 tok/s en la categoría `video`, puede emplearse en tareas de descripción y comprensión de vídeo en servidores B300.
- Atención al cliente multimodal: permite gestionar conversaciones donde el usuario adjunta imágenes o capturas, aprovechando su soporte de 16 idiomas.
- Despliegue de alta concurrencia: en modo batched con B = 128 alcanza 124,1K tok/s por GPU (970 tok/s por usuario), adecuado para servicios con muchos usuarios simultáneos.
- Inferencia de baja latencia en producción: en modo B = 1 logra 5.235 tok/s de media (3,52x frente a autoregresivo), útil para aplicaciones interactivas.
- Clasificación y etiquetado de imágenes a escala: su tamaño reducido (~1 GB de pesos de decodificación en NVFP4) permite servir el modelo con bajo consumo de memoria en GPU Blackwell.
- Investigación en cuantización: sirve como referencia para evaluar la paridad de NVFP4 frente a BF16 (coseno de logits 0,9963, Top-1 10/10).

## Benchmarks y rendimiento

Los datos de rendimiento reportados por el autor (sobre `LiquidAI/MMSpec-Pro_v1`, B300 `sm_103a`, KV en FP8) son los siguientes:

| Metrica | Valor |
|---|---|
| Paridad vs HF BF16 (coseno de logits) | 0,9963 |
| Paridad vs HF BF16 (Top-1) | 10/10 (100 %) en 10 prompts de hasta 6.285 tokens |
| Throughput B = 1 (media macro 9-split) | 5.235 tok/s (3,52x frente a AR) |
| Throughput B = 1 en `ocr_docs` | 6.597 tok/s (4,63x frente a AR) |
| Throughput B = 1 en `video` | 5.476 tok/s (3,44x frente a AR) |
| Throughput batched B = 128 | 124,1K tok/s/GPU (970 tok/s/usuario, 1,18x frente a AR) |

No se han publicado resultados de benchmarks académicos estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: los pesos de decodificación en NVFP4 ocupan 0,9735 GB; el vision tower y el projector en BF16 suman ~379 MB. El tamaño total del repositorio es de 4,1 GB. La VRAM total dependerá de la longitud de contexto y del tamaño de batch, no disponible en detalle.
- GPU recomendadas: NVIDIA Blackwell con arquitectura `sm_103a`, específicamente Ripple B300, según la model card.
- No se indica compatibilidad con GPU consumer (RTX 4090, etc.); el formato NVFP4 y el motor `lmdeploy` están orientados a Blackwell.
- Opciones de despliegue: `Liquid4All/lmdeploy` (PR #85) con decodificación especulativa emparejada con `LiquidAI/LFM3-VL-2B-DFlash2`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 5.235 tok/s en B = 1 y 124,1K tok/s/GPU en B = 128 (ver tabla de benchmarks).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B-NVFP4 | ~1,23 B (pesos Hub) | no disponible | 5.235 tok/s B=1; 124,1K tok/s B=128 en B300 | lfm1.0 | Hugging Face |
| LFM3-VL-2B (BF16) | no disponible | no disponible | Paridad de referencia (coseno 0,9963 frente a NVFP4) | lfm1.0 | Hugging Face |
| LFM2.5-VL-3B | 3 B | no disponible | no disponible | no disponible | Hugging Face (160k descargas) |

## Limitaciones y advertencias

- El checkpoint está optimizado exclusivamente para hardware Blackwell (`sm_103a`, Ripple B300) y el motor `lmdeploy`; no se garantiza su funcionamiento en otras GPU o frameworks.
- La cuantización NVFP4 introduce una pérdida mínima pero no nula de precisión (coseno de logits 0,9963), lo que puede afectar a tareas sensibles.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación ni limitaciones específicas de contexto o idioma más allá de la lista de 16 idiomas soportados.
- La licencia `lfm1.0` puede imponer restricciones para uso comercial; es necesario revisar sus términos antes de desplegar en producción.
- No se especifica la longitud máxima de contexto, lo que dificulta planificar aplicaciones con ventanas largas.
- El rendimiento reportado se ha medido con KV en FP8 y el drafter DFlash2; sin estas optimizaciones los números pueden variar.

## Enlaces

- Hugging Face: https://huggingface.co/LiquidAI/LFM3-VL-2B-NVFP4
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Drafter de decodificación especulativa: https://huggingface.co/LiquidAI/LFM3-VL-2B-DFlash2
- Organización LiquidAI en Hugging Face: https://huggingface.co/LiquidAI
- Web de Liquid AI: https://liquidai.net/
