# litert-community/LLaVA-OneVision-0.5B

## Resumen

LLaVA-OneVision-0.5B es un modelo de vision-lenguaje (VLM) de la familia LLaVA-OneVision desarrollado por el equipo LLaVA, en su variante compacta de 0,5B de parametros. Combina un codificador visual SigLIP con un proyector MLP que alimenta un decodificador de lenguaje Qwen2-0.5B, lo que permite responder preguntas sobre imagenes con un modelo muy reducido.

Esta ficha corresponde a la conversion del modelo original (`llava-hf/llava-onevision-qwen2-0.5b-ov-hf`) al formato LiteRT-LM (`.litertlm`) para inferencia multimodal completamente en dispositivo (on-device) mediante el runtime LiteRT-LM de Google, el motor que hay detras de los modelos oficiales `litert-community/*`. El modelo es relevante porque demuestra que tareas de image-text-to-text son viables en movil y CPU sin GPU dedicada: se han medido 86,5 tokens/s de decodificacion en un Galaxy S26 con GPU y 69,5 tokens/s en CPU.

El repositorio publica dos variantes cuantizadas en int8: `LLaVA-OneVision-0.5B_int8_image_fix.litertlm` (1,06 GB), recomendada porque corrige un fallo de escalado de pixeles del codificador visual presente en el primer fichero, y `LLaVA-OneVision-0.5B.litertlm` (829 MB), con ese defecto conocido. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM: Codificador SigLIP + proyector MLP + decodificador Qwen2-0.5B (transformer) |
| Parametros totales | 0,5B (decodificador Qwen2-0.5B; el total del VLM no se detalla en la informacion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 (cache KV) |
| Tipos de cuantizacion | int8 (fichero `int8_image_fix`), int4 simetrico blockwise-32 + OCTAV (primer fichero), embedding INT8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); base original en safetensors (`llava-hf/llava-onevision-qwen2-0.5b-ov-hf`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura estandar de LLaVA-OneVision: un codificador visual SigLIP que procesa imagenes redimensionadas a 384x384, generando 729 parches sin token CLS, seguidos de un token `image_newline` hasta un total de 730 tokens de imagen. Un proyector MLP mapea esas representaciones al espacio de embeddings del decodificador. El decodificador es Qwen2-0.5B, con dimension de 896 y 24 capas, y en estas versiones LiteRT-LM opera en computo entero con pesos int8 (o int4 en el primer fichero) y embeddings atados en INT8.

No se detallan en la informacion proporcionada los datos de entrenamiento (numero de tokens, composicion del dataset, fases de alineamiento o RLHF/DPO) del modelo base. La innovacion destacable de esta conversion es el empaquetado para el runtime LiteRT-LM, que incluye el escalado de pixeles dentro del propio codificador visual y el uso del camino multimodal `fast_vlm`, con todas las operaciones delegadas (3098/3098 en la medicion de referencia).

## Capacidades

- Generacion de texto e image-text-to-text: describe imagenes y responde preguntas sobre ellas.
- Lectura de texto en imagenes (OCR basico): en las pruebas del autor leyo correctamente avisos de cuatro lineas con el fichero corregido.
- Reconocimiento visual de elementos simples: objetos, cuenta de formas y colores.
- Inferencia multimodal completamente offline en dispositivo.
- Computo entero (int8/int4) adecuado para CPU y GPU de movil.
- Tool calling, agentes, razonamiento multi-paso, matematicas y capacidades de audio: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles (idiomas no especificados).

## Casos de uso

- Descripcion de imagenes en aplicaciones moviles: el modelo puede describir una foto en una sola frase y ejecutarse en el dispositivo sin conexion; adecuado por su tamano de 1,06 GB y su throughput en GPU de movil (86,5 tokens/s de decodificacion).
- Lectura de avisos y carteles en el movil: permite extraer texto de carteles o documentos simples (probado con exito sobre un aviso de cuatro lineas con el fichero corregido), evitando enviar la imagen a la nube.
- Accesibilidad: generar descripciones breves de fotografias para personas con discapacidad visual en tiempo real, aprovechando la baja latencia (TTFT de 160 ms en GPU de Galaxy S26).
- Clasificacion y respuesta visual asistida: responder preguntas de opcion multiple sobre fotografias (tipo A-OKVQA), util para prototipos de evaluacion visual en apps de museos, turismo o educacion.
- Integracion en pipelines de captura de datos en campo: dispositivos edge sin conectividad que procesan imagenes localmente y estructuran la informacion para envio posterior.
- Asistente visual de bajo coste en hardware x86: mediante LiteRT-LM en Linux, con 120 de 150 aciertos en A-OKVQA pasadas por el fichero corregido, sirve para pruebas y desarrollos sin GPU.

## Benchmarks y rendimiento

| Metrica | `LLaVA-OneVision-0.5B.litertlm` (829 MB) | `LLaVA-OneVision-0.5B_int8_image_fix.litertlm` (1,06 GB) |
|---|---|---|
| Seis imagenes de prueba (gato, dos avisos, tres palabras, color de esquina, tres cuadrados) | 2 de 6 correctas | 6 de 6 correctas |
| A-OKVQA (150 preguntas de opcion multiple) | 84 correctas | 120 correctas |
| Lectura de aviso de cuatro lineas | Fallo (texto inventado) | Correcta ("Library hours. Monday to Friday. Open from nine to six. Closed on holidays.") |

Rendimiento medido en dispositivo con compilaciones previas de `LLaVA-OneVision-0.5B.litertlm` (edge-compat, TTFT segun LiteRT-LM):

| Dispositivo / Modo | Decodificacion | Prefill | TTFT |
|---|---|---|---|
| Galaxy S26, GPU (LiteRT-LM 0.16.0, 3098 ops delegadas) | 86,5 tok/s | 1376 tok/s | 160 ms |
| Galaxy S26, CPU (LiteRT-LM 0.16.0) | 69,5 tok/s | 303 tok/s | 720 ms |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/almacenamiento: 1,06 GB el fichero recomendado (`int8_image_fix`), 829 MB el primero; apto para dispositivos consumer.
- Probado en: Galaxy S26 (GPU y CPU), CPU de maquinas x86 Linux. El fichero corregido solo se probo en CPU x86 Linux (LiteRT-LM 0.21.0 y nightly 0.22.0.dev20261221).
- No probado en: GPU, Mac ni telefonos con el fichero corregido (el fallo del primer fichero es intrinseco al fichero, no al dispositivo).
- Despliegue: runtime LiteRT-LM (`pip install litert-lm`; Python 3.10+ para 0.20.x, Python 3.11+ para 0.21.0). En Mac la ruta GPU es WebGPU sobre Metal. No se mencionan vLLM, llama.cpp, Ollama ni TGI como opciones compatible con este formato.
- Latencia y throughput: ver tabla de benchmarks (TTFT 160-720 ms, 69,5-86,5 tok/s en Galaxy S26).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| LLaVA-OneVision-0.5B LiteRT-LM (esta ficha) | 0,5B | 2048 | `.litertlm` | Apache 2.0 | Conversion on-device de LiteRT; probado en Galaxy S26 y CPU x86 |
| LLaVA-OneVision-0.5B (base `llava-hf/llava-onevision-qwen2-0.5b-ov-hf`) | 0,5B | no disponible | safetensors | no disponible en esta ficha | Modelo original antes de cuantizar/convertir |
| Otros 0,5B edge VLM | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion proporcionada |

No se dispone de comparativas cuantitativas con alternativas de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- El fichero `LLaVA-OneVision-0.5B.litertlm` tiene un fallo en la parte visual (escalado de pixeles incorrecto y una normalizacion extra): no usar para tareas de imagen. Usar `LLaVA-OneVision-0.5B_int8_image_fix.litertlm`.
- Repeticion de texto: cada fichero se quedo en bucle repitiendose en una de tres respuestas de texto largo.
- Contexto limitado: 2048 tokens de cache KV, insuficiente para documentos o conversaciones largas.
- Riesgo de alucinacion: el primer fichero invento literalmente texto inexistente; con 0,5B de parametros, esperar fiabilidad -incluso en el fichero corregido- inferior a modelos mayores, y verificar salidas en produccion.
- El fichero corregido solo se valido en CPUs x86 Linux; el comportamiento en GPU, Mac y movil no esta verificado.
- El CLI `litert-lm` puede quedarse con descargas incompletas en cache (`~/.litert-lm/cache/...`) y reutilizarlas sin comprobar el tamano; borrar el fichero incompleto si aparece un bus error o `too large for file size`.
- Idiomas soportados no especificados; no asumir un rendimiento multilingue fiable.
- Licencia Apache 2.0: permite uso comercial, pero al ser un modelo derivado de `llava-hf/llava-onevision-qwen2-0.5b-ov-hf`, conviene revisar tambien la licencia y condiciones del modelo base.
- Requiere Python 3.11+ con LiteRT-LM 0.21.0; versiones anteriores no se probaron con el fichero corregido.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/litert-community/LLaVA-OneVision-0.5B
- Fichero recomendado: https://huggingface.co/litert-community/LLaVA-OneVision-0.5B/blob/main/LLaVA-OneVision-0.5B_int8_image_fix.litertlm
- Modelo base: https://huggingface.co/llava-hf/llava-onevision-qwen2-0.5b-ov-hf
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Carta edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/llava-onevision-0.5b/CARD.md
- Medicion de precision de LiteRT en Galaxy S26: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
- Dataset A-OKVQA: https://huggingface.co/datasets/HuggingFaceM4/A-OKVQA
- Imagen de ejemplo COCO: `huggingface/documentation-images/coco_sample.png`
