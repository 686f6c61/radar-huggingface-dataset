# karthikeyan-ranasthala/DeepSeek-OCR-2-LiteRT-LM

## Resumen

DeepSeek-OCR-2-LiteRT-LM es una conversion independiente del modelo DeepSeek-OCR-2 de DeepSeek AI a formato `.litertlm`, pensada para los runtimes oficiales de Google LiteRT-LM sin modificaciones. El autor del repo es karthikeyan-ranasthala y el modelo resuelve OCR y analisis de documentos en imagen: recibe una imagen y genera texto estructurado, habitualmente Markdown, ademas de responder a instrucciones de grounding. Es relevante porque lleva un modelo de vision-lenguaje con decodificador MoE disperso a entornos de produccion grandes y restringidos: GPU de escritorio, WebGPU en navegador y moviles fisicos.

La arquitectura combina un encoder visual DeepEncoderV2 (SAM ViT-B a 1024x1024, flujo causal visual Qwen2-0.5B de 24 capas, proyector 896 a 1280, separador de vistas y 257 tokens de vision) con un decodificador DeepSeek-V2 de 12 capas y 64 expertos con top-6 sparse MoE. La conversion ofrece cuatro artefactos con cuantizacion INT4 o INT8, contexto de 4K u 8K y tamanos de entre 2.813 GB y 3.880 GB, verificados en macOS M4 Pro, Chrome WebGPU, iPhone 15 y OnePlus Pad Lite. Es una pieza de analisis documental on-device, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepEncoderV2 (SAM ViT-B 1024x1024 + flujo visual causal Qwen2-0.5B de 24 capas + proyector 896 a 1280) + decodificador DeepSeek-V2 de 12 capas con MoE disperso |
| Parametros totales | no disponible |
| Parametros activos | 6 de 64 expertos por token (top-6); parametros activos totales no disponibles |
| Longitud de contexto | 8.192 tokens en perfiles desktop y browser; 4.096 tokens en perfil mobile |
| Tipos de cuantizacion | INT4 (`int4_b32`) y INT8 canal a canal (`int8_ch`); variante browser con todos los pesos en INT4 |
| Idiomas soportados | multilingue (etiqueta del repositorio); lista de idiomas concreta no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (4 artefactos: desktop int4_b32, desktop int8_ch, browser int4_b32, mobile int4_b32) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del original `deepseek-ai/DeepSeek-OCR-2`, no un reentrenamiento. La parte visual, DeepEncoderV2, procesa la imagen a 1024x1024 con un ViT-B estilo SAM, un flujo causal visual Qwen2-0.5B de 24 capas con RMSNorm adaptativo FP16 y normalizacion por maximo, y un proyector de 896 a 1280 dimensiones que emite 257 tokens de vision mas un `view_seperator`. El decodificador es un DeepSeek-V2 de 12 capas con 64 expertos y enrutamiento top-6, con `odml.sdpa_transposed` y `odml.cache_update`, RoPE NeoX en FP32 embebido y `prefer_activation_type: fp32`.

El contenido de entrenamiento del modelo base no se detalla en la ficha proporcionada, ni el numero de tokens, la composicion del dataset ni el uso de RLHF o DPO. Si se documenta el proceso de conversion: la herramienta `scripts/build_deepseek_ocr2.py` del repo `KarthikeyanRanasthala/deepseek-ocr-litert` genera de forma determinista (`--source-date-epoch 1797897600`) los cuatro artefactos. La paridad numerica frente a PyTorch FP32 es de coseno 1.00000000 (`max_err <= 7.53e-05`) en todas las etapas del encoder y en logits del decodificador con `seq_len=4`. En Metal GPU Apple, con pesos FP16 y activaciones FP32 se obtiene coseno 0.99999987 en 520.5 ms; con activaciones FP16 y RMSNorm escalada por maximo se obtiene 0.9916 a 0.9989 sobre 9 entradas de prueba, 0.998338 en `fig1.png` con 367.3 ms en caliente. La normalizacion sirve para corregir un desbordamiento FP16 en las capas 2 a 23 de Qwen2 (`max_abs = 649.25`, coseno sin escalar 0.0930) y un underflow de `eps` en valores subnormales.

## Capacidades

- OCR sobre imagenes de documento con salida en Markdown, texto plano y respuestas guiadas por prompt.
- Analisis de documentos, facturas, figuras y tablas, con soporte de grounding mediante la etiqueta de prompt `<|grounding|>`.
- Capacidad de vision-lenguaje con 257 tokens visuales por imagen de entrada.
- Soporte de prompts con tokens especiales de imagen (`<image_soft_token>`) y de envio de adjuntos en los runtimes LiteRT-LM.
- Capacidad multilingue segun la etiqueta del repositorio; la lista concreta de idiomas no esta disponible.
- Optimizaciones de despliegue: variantes cuantizadas INT4 e INT8 y backend GPU Metal, WebGPU y OpenCL.
- Generacion en streaming opcional via `run_ocr2.py --stream`.
- No se documentan capacidades de tool calling, agentes o razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Digitalizacion de facturas en escritorio: el artefacto `deepseek-ocr-2-8k-int4_b32.litertlm` ocupa 2.963 GB y corre en GPU Metal de un M4 Pro; con el helper `run_ocr2.py --mode markdown` se convierten facturas o albaranes a Markdown sin enviar las imagenes a un servidor.
- Extraccion documental en movil fisico: la variante mobile de 2.813 GB y 4K de contexto esta verificada en iPhone 15 (Metal GPU) y OnePlus Pad Lite (CPU y GPU Mali-G57 OpenCL), util para tecnicos o comerciales que fotografian documentos en campo sin conectividad.
- Procesado dentro del navegador: el artefacto browser de 2.815 GB con todos los pesos en INT4 y tensor estatico activo de 78.91 MiB permite OCR local con Chrome WebGPU, evitar subir documentos confidenciales y no requerir una GPU dedicada.
- Pipeline de analisis documental estructurado: con los prompts de grounding se puede obtener localizacion de campos o regiones y salida Markdown para alimentar un sistema de archivo o indexacion, siempre que se ajuste al contexto de 8.192 tokens.
- Comparativa de precision y tamaño en entornos de servidor: usar la variante `int8_ch` de 3.880 GB como referencia de mayor calidad frente a la `int4_b32` de 2.963 GB en el mismo runtime, para medir la perdida de precision por cuantizacion en documentos propios.
- Integracion en aplicaciones LiteRT-LM para iOS y Android: la libreria `litert-lm` permite cargar el `.litertlm` directamente en apps nativas, con un maximo de tensor activo estatico de 78.91 MiB para el perfil mobile que cabe en memoria de dispositivo.
- Uso desde Google AI Edge Gallery: el release v0.2.1 actualiza la plantilla Jinja para llamadas estructuradas con imagenes en Gallery 1.0.25 en CPU, manteniendo los bytes a partir de 32.768 identicos a la v0.2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo publica paridad numerica frente a PyTorch FP32 y tiempos de inferencia medidos en hardware propio: 520.5 ms con FP32 activations y 367.3 ms en caliente con FP16 activations para `fig1.png` en M4 Pro. No hay datos de MMLU, HumanEval, GSM8K ni metricas de OCR como edit distance o accuracy por caracter.

## Requisitos de hardware

- Tamaño en disco o descarga: entre 2.813 GB (mobile INT4) y 3.880 GB (desktop INT8); el repo completo ocupa 24.9 GB por incluir todos los artefactos.
- VRAM o memoria unificada: no hay cifra oficial de VRAM; los datos del autor son el tamaño del archivo y el maximo de tensor activo estatico, 157.81 MiB en perfiles desktop (asumiendo `odml.sdpa_transposed` fusionado y activaciones de vision FP16) y 78.91 MiB en browser y mobile.
- Hardware verificado: macOS M4 Pro con `litert-lm==0.21.0` en GPU y CPU, iPhone 15 fisico con Metal GPU, OnePlus Pad Lite fisico con CPU y GPU Mali-G57 OpenCL, y Chrome WebGPU con `@litert-lm/core@0.22.0-nightly.20261220`.
- GPU recomendadas: el autor no publica listado para A100, H100 o RTX 4090; el formato se orienta a GPU integradas, Apple Silicon y GPUs moviles.
- Cabe en consumer GPU: si, segun los perfiles verificados, con hardware Apple Silicon y dispositivos moviles; no hay verificacion en GPUs de escritorio de NVIDIA o AMD.
- Opciones de despliegue: `litert-lm run --from-huggingface-repo` con `--backend gpu --vision-backend gpu` y adjunto, el helper `run_ocr2.py`, el runtime oficial iOS `CLiteRTLM.xcframework v0.21.0`, `litertlm-android:0.21.0` y el paquete npm `@litert-lm/core`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 367.3 ms en caliente y 520.5 ms con activaciones FP32 para una imagen de figura en M4 Pro; el resto de latencias no esta disponible.
- Nota importante de uso: con `litert-lm run` conviene adjuntar un lienzo pre-padded de 1024x1024; pasar imagenes no cuadradas sin el padding bicubico `(127, 127, 127)` degrada la precision de caracteres, por ejemplo `INV0ICE` en lugar de `INVOICE`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato de despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-OCR-2-LiteRT-LM | no disponibles (12 capas, 64 expertos top-6 en decodificador) | 8.192 o 4.096 tokens | `.litertlm` con LiteRT-LM, WebGPU y movil | Apache-2.0 | repo HF con 142 descargas |
| deepseek-ai/DeepSeek-OCR-2 | no disponibles | no disponible | checkpoint original del modelo base | Apache-2.0 | modelo base en HF |
| deepseek-ocr-litert | no disponible | no disponible | scripts de conversion `.litertlm` | Apache-2.0 | repositorio GitHub del mismo autor |
| DeepSeek-OCR-2-LiteRT-WebGPU | misma base | no disponible | demo Space WebGPU | Apache-2.0 (heredada) | Space de HF |

No se dispone de datos de benchmarks ni de parametros del modelo base que permitan comparar rendimiento de OCR con alternativas equivalentes.

## Limitaciones y advertencias

- Es una cuantizacion: en activaciones FP16 la paridad numerica baja de 1.00000000 a un rango de 0.9916 a 0.9989, de modo que los resultados pueden diferir ligeramente respecto al modelo original.
- El widget automatico "Use this model" de Hugging Face genera un prompt de solo texto, inadecuado para un modelo de OCR; es necesario seguir los comandos multimodales de la ficha.
- Las imagenes no cuadradas deben reenviarse con padding 1024x1024 o mediante `run_ocr2.py`; saltarse el padding degrada la precision de caracteres.
- El contexto esta limitado a 8.192 tokens en escritorio y navegador y a 4.096 en movil: documentos muy largos o salidas extensas pueden truncarse.
- La lista de idiomas y las metricas de calidad por idioma no estan disponibles; la etiqueta "multilingual" no viene respaldada por datos en la informacion proporcionada.
- No se documentan sesgos, comportamientos de alucinacion ni evaluaciones de seguridad.
- La licencia Apache-2.0 permite uso comercial, incluida la redistribucion, siempre que se respeten las condiciones de atribucion; conviene verificar la licencia del modelo base y de los artefactos derivados.
- Algunos artefactos se han probado solo en runtimes muy nuevos o en versiones con fecha de nightly, como `@litert-lm/core@0.22.0-nightly.20261220`, por lo que la reproducibilidad depende de esos runtimes.
- El repositorio tiene 142 descargas y 0 likes, asi que hay poca evidencia comunitaria sobre estabilidad y resultados en produccion.
- El modelo es especializado en OCR y documentos: no se documentan capacidades de conversacion general, razonamiento o codigo, por lo que no deberia emplearse como modelo generalista.

## Enlaces

- Hugging Face: https://huggingface.co/karthikeyan-ranasthala/DeepSeek-OCR-2-LiteRT-LM
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-OCR-2
- Repositorio de conversion: https://github.com/KarthikeyanRanasthala/deepseek-ocr-litert
- Script de construccion: https://github.com/KarthikeyanRanasthala/deepseek-ocr-litert/blob/main/scripts/build_deepseek_ocr2.py
- Demo WebGPU: https://huggingface.co/spaces/karthikeyan-ranasthala/DeepSeek-OCR-2-LiteRT-WebGPU
- Paper referenciado (arXiv 2510.18234): https://arxiv.org/abs/2510.18234
- Paper referenciado (arXiv 2601.20552): https://arxiv.org/abs/2601.20552
