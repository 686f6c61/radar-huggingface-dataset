# litert-community/LLaVA-OneVision-0.5B

## Resumen

LLaVA-OneVision-0.5B en formato LiteRT-LM es una conversion del modelo vision-lenguaje `llava-hf/llava-onevision-qwen2-0.5b-ov-hf` al formato `.litertlm` de Google para inferencia en dispositivo (on-device). Combina un codificador visual SigLIP (384x384, 729 parches) con un proyector MLP y un decodificador de lenguaje Qwen2-0.5B (896 dimensiones, 24 capas), permitiendo responder preguntas sobre imagenes de forma completamente offline. El modelo lo distribuye la comunidad `litert-community`.

La relevancia de esta ficha esta en el formato: paquetes LiteRT-LM cuantizados en enteros (int8/int4) para ejecutarse con el runtime LiteRT-LM en CPU, GPU o movil, con un tamano de fichero de 1,06 GB en la variante recomendada. Existe una primera version (`LLaVA-OneVision-0.5B.litertlm`, 829 MB) con un defecto en el escalado de pixeles y la normalizacion del codificador visual que degradaba la lectura de imagenes, corregido en `LLaVA-OneVision-0.5B_int8_image_fix.litertlm`.

El modelo es de licencia Apache 2.0, soporta entrada imagen+texto y una ventana de contexto de 2048 tokens. El autor advierte de que la variante corregida solo se ha probado en CPUs de maquinas Linux x86, no en GPU, Mac ni telefono.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM: SigLIP (384x384, 729 parches, sin CLS) + proyector MLP + Qwen2-0.5B (896-dim, 24 capas) |
| Parametros totales | 0,5B (decodificador Qwen2-0.5B) segun el modelo base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 (cache KV) |
| Tipos de cuantizacion | int8 (vision y decodificador en la version corregida); int4 simetrico blockwise-32 + OCTAV en el primer fichero; embedding INT8 con pesos atados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | .litertlm (LiteRT-LM) |

## Arquitectura y entrenamiento

La arquitectura sigue el patron LLaVA-OneVision: un codificador visual SigLIP que procesa la imagen redimensionada a 384x384 (729 parches que, con el token `image_newline`, producen 730 tokens de imagen), un proyector MLP que mapea esos tokens al espacio del decodificador y un decodificador de lenguaje Qwen2-0.5B de 896 dimensiones y 24 capas con embeddings atados en INT8. El computo es en enteros.

No hay informacion en la documentacion disponible sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO. La ficha describe la conversion a LiteRT-LM de un modelo base existente (`llava-hf/llava-onevision-qwen2-0.5b-ov-hf`), no un entrenamiento nuevo. La innovacion del paquete es de despliegue: el formato `.litertlm` y la ruta multimodal `fast_vlm` del runtime LiteRT-LM. Segun el autor, un modelo PyTorch convertido sin modificar con `litert_torch.convert` coincidio con el original en 4e-7 en un Galaxy S26 (LiteRT 2.2.0, Android 16, 2026-09-05).

## Capacidades

- Generacion de texto condicionada a imagen (image-text-to-text): descripcion de imagenes y respuesta a preguntas sobre ellas.
- Lectura de texto en imagenes (OCR basico): en pruebas del autor, 6 de 6 respuestas correctas en seis imagenes de prueba con la variante `int8_image_fix`, incluida una nota de cuatro lineas.
- Razonamiento visual sobre conteo y color: reconocimiento de un gato, conteo de cuadrados y color de una esquina en las pruebas del autor.
- Inferencia completamente offline en dispositivo, sin llamadas a API.
- VQA en estilo opcion multiple: 120 de 150 respuestas correctas en A-OKVQA con la variante corregida.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, audio ni capacidades multilingues.

## Casos de uso

- Asistencia para accesibilidad en movil o PC sin conexion: el modelo describe escenas o lee carteles en tiempo real desde la camara, gracias a sus 730 tokens de imagen y contexto de 2048 tokens para la pregunta.
- Lectura de notas y avisos fisicos: extraer texto de fotografias de notas, menus o carteles; validado en la propia ficha con una nota de horarios.
- Monitorizacion industrial con CPU: clasificar o describir imagenes de camaras en dispositivos sin GPU, dado que la variante corregida solo se ha probado en CPU x86 Linux.
- Prototipado de aplicaciones Android: empaquetar un VLM en una app mediante LiteRT (`com.google.ai.edge.litert:litert`) para capturas y consultas locales.
- VQA educativo o de colecciones fotograficas: responder preguntas multiple choice sobre imagenes (120/150 en A-OKVQA), util para cuestionarios visuales offline.
- Filtrado de contenido en el borde: comprobar si una imagen cumple una condicion descrita en texto antes de subirla a la nube, reduciendo ancho de banda y coste.
- Verificacion de capturas de pantalla: responder "que pone aqui" sobre capturas en escritorio Linux con `litert-lm run`.

## Benchmarks y rendimiento

Resultados publicados por el autor en la ficha (no se comparan con modelos de terceros):

| Prueba | `LLaVA-OneVision-0.5B.litertlm` (829 MB) | `_int8_image_fix.litertlm` (1,06 GB) |
|---|---|---|
| Seis imagenes de prueba (gato, notas, palabras, color, cuadrados) | 2 de 6 correctas | 6 de 6 correctas |
| Lectura de aviso de cuatro lineas | Texto incorrecto | Texto correcto |
| A-OKVQA (150 preguntas multiple choice) | 84 correctas | 120 correctas |
| Salida de ejemplo (coco_sample) | no disponible | "Two cats, one striped and one tabby, are resting on a pink blanket, with remote controls placed beside them." |

Rendimiento en dispositivo (variantes anteriores "edge-compat"):

| Dispositivo / runtime | Modo | Decode | Prefill | TTFT |
|---|---|---|---|---|
| Galaxy S26, LiteRT-LM 0.16.0 | GPU (3098 ops delegadas) | 86,5 tok/s | 1376 tok/s | 160 ms |
| Galaxy S26, LiteRT-LM 0.16.0 | CPU | 69,5 tok/s | 303 tok/s | 720 ms |

## Requisitos de hardware

- VRAM/RAM: el fichero corregido ocupa 1,06 GB en disco (int8); el primero, 829 MB (int4). El runner carga el fichero completo en memoria, por lo que se recomienda al menos 1,5-2 GB de RAM libre.
- GPU recomendadas: no hay recomendaciones oficiales; los datos de rendimiento son de un Galaxy S26 (GPU y CPU) y pruebas en CPU x86 Linux.
- Consumer GPU: no hay resultados publicados; en Mac el paquete PyPI usa WebGPU sobre Metal.
- Despliegue: `pip install -U litert-lm` (Python >=3.11 para 0.21.0) y `litert-lm run --from-huggingface-repo ... --attachment ... --prompt ...`.
- Latencia y throughput: 160 ms TTFT en GPU movil y 720 ms en CPU movil; decode de 69,5 a 86,5 tok/s.
- Advertencia de integracion: si `run` termina con exit status 138 o el log indica `too large for file size`, borrar el fichero incompleto de `~/.litert-lm/cache/huggingface/litert-community/LLaVA-OneVision-0.5B/` y repetir.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion disponible.

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento comparado |
|---|---|---|---|---|---|
| LLaVA-OneVision-0.5B (LiteRT-LM) | 0,5B | 2048 | .litertlm | Apache 2.0 | 120/150 A-OKVQA (int8 fix) |
| llava-hf/llava-onevision-qwen2-0.5b-ov-hf | 0,5B | no disponible | safetensors | Apache 2.0 | no disponible en esta informacion |
| Alternativas de 0,5B VLM | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El primer fichero, `LLaVA-OneVision-0.5B.litertlm`, tiene un defecto en el escalado de pixeles y una normalizacion extra en el codificador visual; el fallo esta en el propio fichero y no se evita cambiando de dispositivo. Usar exclusivamente `LLaVA-OneVision-0.5B_int8_image_fix.litertlm`.
- La variante corregida solo se ha probado en CPUs x86 Linux, no en GPU, Mac ni movil.
- El autor detecto bucles de repeticion en una de cada tres respuestas de texto largas con ambos ficheros.
- Riesgo de alucinacion en OCR y descripcion: la primera variante devolvio texto inventado en una nota; incluso la corregida es un modelo de 0,5B y no hay evaluacion exhaustiva fuera de A-OKVQA.
- Contexto limitado a 2048 tokens, insuficiente para imagenes multiples o conversaciones largas.
- Idiomas soportados no documentados; las pruebas publicadas son en ingles.
- Conexion obligatoria a `litert-lm` (0.21.0 o nightly 0.22.0.dev20261221); versiones anteriores no se probaron con el fichero corregido, y existe un bug conocido de cache con descargas incompletas.
- Licencia Apache 2.0 permite uso comercial; consultar los terminos del modelo base y del runtime LiteRT-LM por si anaden condiciones.

## Enlaces

- [Hugging Face: litert-community/LLaVA-OneVision-0.5B](https://huggingface.co/litert-community/LLaVA-OneVision-0.5B)
- [Fichero recomendado: LLaVA-OneVision-0.5B_int8_image_fix.litertlm](https://huggingface.co/litert-community/LLaVA-OneVision-0.5B/blob/main/LLaVA-OneVision-0.5B_int8_image_fix.litertlm)
- [Modelo base: llava-hf/llava-onevision-qwen2-0.5b-ov-hf](https://huggingface.co/llava-hf/llava-onevision-qwen2-0.5b-ov-hf)
- [Runtime: google-ai-edge/litert-lm](https://github.com/google-ai-edge/litert-lm)
- [Ficha de medicion edge-compat](https://github.com/john-rocky/edge-compat/blob/main/cards/llava-onevision-0.5b/CARD.md)
- [Benchmark LiteRT 2.2.0 en Galaxy S26](https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md)
- [Dataset A-OKVQA](https://huggingface.co/datasets/HuggingFaceM4/A-OKVQA)
