# litert-community/SAM2.1-Hiera-Tiny-Mask-Decoder

## Resumen

SAM2.1-Hiera-Tiny-Mask-Decoder es la conversion a LiteRT/TFLite del decodificador de mascaras de SAM 2.1 Hiera-Tiny de Meta, el componente ligero que transforma una pista de prompt (un clic) en mascaras de segmentacion. Lo publica la comunidad litert-community y esta pensado para ejecutarse integramente en la GPU de moviles y navegadores mediante la API CompiledModel de LiteRT (delegado ML Drift / LITERT_CL). Se distribuye en FP16, ocupa 17 MB (sam2_tiny_mask_decoder_v2_fp16.tflite, la version recomendada) y forma pareja con el codificador de imagen SAM 2.1 Hiera-Tiny, que se ejecuta una vez por imagen (208 ms en Galaxy S26) frente a los ~10 ms por clic del decodificador.

Su relevancia es practica: demuestra segmentacion interactiva "tap-to-segment" en dispositivo sin nube, con latencias de 8-10 ms por clic en moviles (Galaxy S26, Pixel 8a) y 7,9 ms en navegador via WebGPU. La version v2 corrige un fallo numerico del delegado GPU con atencion de rango 3 que devolvia mascaras silenciosamente incorrectas, y mantiene la misma interfaz de entrada/salida, por lo que es sustituto directo. Todo el peso del modelo hereda la licencia Apache-2.0 del checkpoint base de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional de 2 capas (cross-attention token↔imagen) + upsampler de mascaras |
| Parametros totales | no disponible (tamano de fichero FP16: 17 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (no es modelo de lenguaje; trabaja sobre embeddings de imagen 64×64) |
| Tipos de cuantizacion | FP16 |
| Idiomas soportados | no disponible (modelo de vision, independiente del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | TFLite (.tflite) para LiteRT / LiteRT.js |

Entradas: `image_embeddings [1,256,64,64]`, `sparse_prompt [1,2,256]`, `feat_s1 [1,64,128,128]`, `feat_s0 [1,32,256,256]`. Salidas: `pred_masks [1,3,256,256]` (logits, 3 candidatas multimask) e `iou_scores [1,3]`. Conjunto de operadores: `banned ops = NONE`, `>4-D tensors = 0` (BATCH_MATMUL ×15, SOFTMAX ×7, GELU ×2, CONV_2D ×2).

## Arquitectura y entrenamiento

El modelo es el decodificador de mascaras condicionado por prompt de la ruta de imagen de SAM 2 (segment-anything). Consiste en un transformer bidireccional de dos capas con cross-attention entre tokens de prompt e imagen, seguido de un upsampler que produce tres mascaras candidatas de 256×256 con sus correspondientes puntuaciones IoU. Trabaja sobre la piramide de caracteristicas del codificador Hiera-Tiny, que debe ejecutarse una vez por imagen; el decodificador consume `image_embeddings` y las caracteristicas `feat_s0`/`feat_s1`, y la codificacion del punto (posicional sin/cos) se realiza en el host con los constantes `posmat`, `point_embed` y `not_a_point` para mantener el grafo decisor libre de sin/cos.

El entrenamiento es el del checkpoint original facebook/sam2.1-hiera-tiny (Meta, Apache-2.0); sobre el no se ha realizado reentrenamiento en esta conversion, solo cuantizacion a FP16 y trazado a TFLite para LiteRT. La conversion v2 sostiene la dimension de batch en la atencion (SDPA rango 4, `[1, heads, N, d]`), frente a la v1 que colapsaba el batch y provocaba errores numericos en el delegado GPU de ciertos telefonos. No se ha publicado informacion sobre datos de entrenamiento, tokens o metodos de alineacion para este artefacto concreto; corresponde al modelo base.

## Capacidades

- Segmentacion interactiva por punto: un clic (coordenada x,y en espacio 1024) genera tres mascaras candidatas y sus IoU.
- Seleccion automatica de la mejor mascara mediante argmax de IoU.
- Salida en logits 256×256 reescalables al tamano de la imagen original.
- Decodificacion en GPU de movil mediante LiteRT (ML Drift / LITERT_CL) y en navegador via LiteRT.js sobre WebGPU, con fallback a WASM.
- Ejecucion en CPU como alternativa al delegado GPU.
- Inferencia de bajisima latencia por clic (~8-10 ms en Galaxy S26 y Pixel 8a).
- Uso combinado con el codificador de imagen SAM 2.1 Hiera-Tiny (repositorio complementario de litert-community).
- No dispone de generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Herramienta de recorte en apps de edicion movil: tras ejecutar el codificador una vez, cada toque del usuario sobre el objeto genera una mascara en ~10 ms, lo que permite interaccion "tap-to-segment" sin servidor.
- Retoque de fotos en navegador: la demo de Hugging Face Spaces muestra el decodificador y el codificador corriendo en WebGPU (LiteRT.js), con lo que se puede integrar en un editor web sin instalar nada.
- Seleccion interactiva de objetos en documentos o capturas para apps de accesibilidad o automatizacion de pantalla, aprovechando el bajo coste por clic frente al coste unico del codificador.
- Anotacion asistida de datasets de vision por computador en dispositivos: el anotador marca puntos y el modelo propone mascaras, reduciendo el tiempo de etiquetado sin depender de un backend.
- Segmentacion de productos en aplicaciones de comercio electronico (mascaras para fondos, pruebas virtuales) en el propio telefono, manteniendo la imagen en el dispositivo.
- Prototipado en web con LiteRT.js: evaluacion rapida de segmentacion interactiva en el navegador (12-20 ms por interaccion incluido codificador) sin infraestructura adicional.
- Pipeline offline en dispositivos de borde: combinacion con el codificador Hiera-Tiny para segmentar areas de interes en tareas de analisis de imagen local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (mIoU, precision por dataset) en la informacion disponible. Los datos de rendimiento medidos en dispositivo son:

| Dispositivo / entorno | Build | Delegado / backend | Latencia p50 |
|---|---|---|---|
| Galaxy S26 · LiteRT 2.2.0 | fp16 | GPU (ML Drift) | 10,1 ms |
| Galaxy S26 · LiteRT 2.2.0 | v2 fp16 | GPU (ML Drift) | 10,5 ms |
| Galaxy S26 · LiteRT 2.2.0 | fp16 | NPU (QNN/HTP) | 8,08 ms |
| Galaxy S26 · LiteRT 2.2.0 | v2 fp16 | NPU (QNN/HTP) | 8,04 ms |
| Pixel 8a · LiteRT 2.2.0 | fp16 / v2 fp16 | GPU (ML Drift) | 378/378 y 425/425 ops delegados; mascaras correctas en v2, corr 0,9998 / binary-IoU 0,999 vs CPU (v1: corr 0,265) |
| Navegador · Chromium 151 · M4 Max | fp16 | LiteRT.js 2.5.3 · WebGPU | 8,33 ms (difiere de CPU, max rel diff 1e+04) |
| Navegador · Chromium 151 · M4 Max | v2 fp16 | LiteRT.js 2.5.3 · WebGPU | 7,91 ms (max rel diff 0,027) |

Referencias de coste complementario: el codificador de imagen SAM 2.1 Hiera-Tiny tarda 208,0 ms en GPU de Galaxy S26 frente a los 10,08 ms de este decodificador, por lo que es el componente dominante del pipeline.

## Requisitos de hardware

- VRAM/uso de memoria: el fichero FP16 ocupa 17 MB; la memoria en ejecucion incluye los tensores intermedios del grafo (embeddings de imagen 64×64 y piramide de caracteristicas), no cuantificada de forma explicita en la informacion disponible.
- GPU de movil: ejecucion completa en GPU via LiteRT (ML Drift / LITERT_CL) verificada en Pixel 8a (425/425 nodos delegados) y Galaxy S26 (~10 ms p50).
- NPU de movil: soportada en Galaxy S26 via QNN/HTP (~8 ms p50).
- Navegador: Chrome/Chromium 151 con WebGPU via LiteRT.js sobre Apple M4 Max (~8 ms p50); fallback a WASM disponible.
- CPU: soportada como heap; no es la ruta recomendada para produccion por la mayor latencia no cuantificada.
- Falko de escritorio del estilo RTX 4090, A100 o H100: no es el entorno objetivo de este artefacto; no se han publicado mediciones.
- Opciones de despliegue: LiteRT (CompiledModel API) en Android; LiteRT.js (@litertjs/core) en web; el formato no es directamente compatible con vLLM, llama.cpp u Ollama, que son motores de LLM.
- Latencia/throughput: ~8-10 ms por clic en moviles, ~8 ms en navegador (M4 Max); el codificador complementario requiere ~208 ms una vez por imagen.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros / tamano | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SAM2.1-Hiera-Tiny-Mask-Decoder (este) | Decodificador de mascaras LiteRT | 17 MB FP16 | embeddings 64×64 + prompt | ~8-10 ms/clic en moviles; ~8 ms en WebGPU | Apache-2.0 | Hugging Face, demo Spaces |
| SAM2.1 Hiera-Tiny (facebook) | SAM 2.1 original | no disponible | imagen completa + prompt | no disponible en la informacion | Apache-2.0 | Hugging Face (base de este artefacto) |
| SAM2.1-Hiera-Tiny Image Encoder (litert-community) | Codificador de imagen LiteRT | no disponible | imagen RGB | 208 ms en Galaxy S26 GPU | Apache-2.0 | Hugging Face |
| SAM2.1 Hiera-Tiny Mask Decoder v1 (litert-community) | Version anterior | 17 MB FP16 | identico | 10,1 ms GPU S26; incorrecto en Pixel 8a GPU (corr 0,265) | Apache-2.0 | Hugging Face (solo referencia) |

## Limitaciones y advertencias

- La version v1 del build devolvia mascaras incorrectas en GPU de Pixel 8a pese a delegar todos los nodos (corr 0,265 vs CPU; un toque en una cara con IoU ~0,62 en CPU caia a ~0,10 con la mascara en el fondo). Usar v2.
- En navegador (WebGPU), la salida difiere de CPU: max rel diff 1e+04 en el build v1 y 0,027 en v2; conviene validar numericamente en el dispositivo objetivo.
- El decodificador no es util por si solo: requiere el codificador de imagen SAM 2.1 Hiera-Tiny y la codificacion de prompt en host; su latencia de ~10 ms excluye el coste de codificar la imagen (~208 ms).
- No se han publicado metricas de calidad de segmentacion (mIoU) en la informacion disponible; la verificacion de acierto se basa en IoU frente a CPU.
- Es un modelo de vision sin capacidades de lenguaje; no se le deben atribuir tareas de texto ni multilingues.
- La licencia Apache-2.0 permite uso comercial con atribucion; el modelo base de Meta tambien es Apache-2.0.
- Riesgos habituales de segmentacion por punto: un solo punto positivo puede no separar objetos solapados o fondos complejos; el modelo devuelve tres candidatas y confia en la puntuacion IoU para elegir.
- En produccion movil, verificar siempre la ruta GPU/NPU con una comprobacion numerica GPU-vs-CPU en dispositivo; que el grafo se delegue completo no garantiza correccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/SAM2.1-Hiera-Tiny-Mask-Decoder
- Codificador de imagen complementario: https://huggingface.co/litert-community/SAM2.1-Hiera-Tiny-Image-Encoder
- Modelo base: https://huggingface.co/facebook/sam2.1-hiera-tiny
- Demo interactiva: https://huggingface.co/spaces/litert-community/sam2-1-tiny-click-to-segment
- Paper SAM 2 (arXiv:2408.00714): https://arxiv.org/abs/2408.00714
- Registro edge-compat (build v2): https://github.com/john-rocky/edge-compat/blob/main/cards/sam2.1-hiera-tiny-mask-decoder__sam2_tiny_mask_decoder_v2_fp16/CARD.md
- Registro edge-compat (build v1): https://github.com/john-rocky/edge-compat/blob/main/cards/sam2.1-hiera-tiny-mask-decoder__sam2_tiny_mask_decoder_fp16/CARD.md
- LiteRT.js (npm): https://www.npmjs.com/package/@litertjs/core
