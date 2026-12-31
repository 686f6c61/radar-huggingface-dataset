# litert-community/LLaVA-OneVision-0.5B

## Resumen
LLaVA-OneVision-0.5B es la version en formato LiteRT-LM (`.litertlm`) del modelo vision-lenguaje llava-hf/llava-onevision-qwen2-0.5b-ov-hf, publicada por la comunidad litert-community para inferencia multimodal (imagen y texto) completamente en local. El modelo combina un codificador visual SigLIP de 384×384 con un proyector MLP y un decodificador de lenguaje Qwen2-0.5B de 24 capas y dimension 896, orientado a dispositivos de borde (moviles Android y equipos de escritorio) mediante el runtime LiteRT-LM de Google, sucesor de TensorFlow Lite.

La relevancia de esta publicacion reside en el formato: el repositorio ofrece artefactos ya cuantizados en integer (int8) listos para ejecutarse sin GPU dedicada, con un KV cache de 2048 tokens y una entrada de imagen que se convierte en 730 tokens (729 parches mas un token `image_newline`). El archivo recomendado, `LLaVA-OneVision-0.5B_int8_image_fix.litertlm` (1.06 GB), corrige un defecto de escalado de pixeles y normalizacion del archivo original `LLaVA-OneVision-0.5B.litertlm` (829 MB); segun las mediciones del autor, el archivo corregido acierta 6 de 6 imagenes de prueba frente a 2 de 6 del primero, y 120 de 150 preguntas de A-OKVQA frente a 84.

El modelo esta licenciado bajo Apache 2.0 y se distribuye bajo la libreria `litert-lm`, con 1.473 descargas y actualizacion el 29 de diciembre de 2026. Su proposito practico es ofrecer lectura de imagenes y respuesta a preguntas visuales en el propio dispositivo, sin conexion y con latencias de decodificacion de decenas de tokens por segundo en hardware movil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM: codificador visual SigLIP (384×384, 729 parches, sin CLS) + proyector MLP + decodificador Qwen2-0.5B (896 dim, 24 capas) |
| Parametros totales | 0.5B en el decodificador de lenguaje (parametros del codificador visual no disponibles) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (KV cache) |
| Tipos de cuantizacion | int8 (archivo recomendado: vision encoder, decodificador y embedding con pesos int8); int4 simetrico blockwise-32 + OCTAV en el primer archivo; computo en integer |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); tamano del repo 6.0 GB |

## Arquitectura y entrenamiento
El modelo es una arquitectura vision-lenguaje de dos torres: un codificador SigLIP que procesa imagenes redimensionadas a 384×384 y las divide en 729 parches, un proyector MLP que mapea las representaciones visuales al espacio del decodificador, y un transformador Qwen2-0.5B de 24 capas con dimension oculta 896. La secuencia visual ocupa 730 tokens (729 parches mas un token `image_newline`), que se concatenan con el texto de entrada. En la variante LiteRT-LM, tanto el codificador visual como el decodificador se cuantizan a int8 y la inferencia se ejecuta integramente con operandos integer en el runtime.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada. La publicacion de litert-community es una cuantizacion y conversion del modelo base llava-hf/llava-onevision-qwen2-0.5b-ov-hf (relacion `quantized`), no un nuevo preentrenamiento. La conversion se realiza con `litert_torch.convert` (antiguo `ai-edge-torch`); el autor reporta que una conversion sin modificar de un modelo PyTorch en LiteRT 2.2.0 coincidio con el original con una diferencia de 4e-7 en un Galaxy S26. El archivo `_int8_image_fix` corrige dos defectos del primero: el escalado de pixeles y una etapa de normalizacion redundante en el bloque visual.

## Capacidades
- Generacion de texto condicionada a imagen (image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y lectura de texto presente en imagenes (OCR basico).
- Razonamiento visual de baja complejidad: conteo de objetos, identificacion de colores y reconocimiento de elementos simples en escenas, con precision limitada por el tamano de 0.5B.
- Inferencia multimodal totalmente offline en el dispositivo, sin llamadas de red.
- Procesamiento de imagenes de una unica vista redimensionadas a 384×384 (730 tokens visuales por imagen).
- Conversacion de texto multi-turno dentro de la ventana de 2048 tokens.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento extendido en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso
- Lectura de documentos en el dispositivo: la variante corregida es capaz de transcribir avisos de varias lineas (por ejemplo, horarios de biblioteca) y responder preguntas sobre ellos sin enviar la imagen a un servidor, gracias a los 730 tokens visuales y al KV cache de 2048.
- Asistente de accesibilidad en movil Android: descripcion de escenas y objetos cotidianos (el modelo identifico correctamente focas y gatos en pruebas del autor) con decodificacion de hasta 86,5 tok/s en GPU de un Galaxy S26.
- Clasificacion y filtrado de imagenes en el borde: etiquetado rapido de fotos capturadas por camaras IoT o terminales Android con latencia de primeros tokens de 160 ms en GPU movil.
- Verificacion visual sin conexion en entornos aislados: inspeccion de equipos o paneles con preguntas preregistradas, sin depender de conectividad ni de APIs externas.
- Transcripcion de notas manuscritas y carteles: casos de prueba del autor muestran lectura correcta de tres palabras y de un aviso de cuatro lineas en el archivo corregido.
- Preguntas y respuestas sobre fotografias en aplicaciones educativas o de campo: evaluacion de A-OKVQA con 120/150 aciertos en el archivo int8 corregido frente a 84/150 en el original.

## Benchmarks y rendimiento

| Prueba | `LLaVA-OneVision-0.5B.litertlm` | `LLaVA-OneVision-0.5B_int8_image_fix.litertlm` |
|---|---|---|
| Seis imagenes de prueba (gato, dos avisos, tres palabras, color de esquina, tres cuadrados) | 2 de 6 correctas | 6 de 6 correctas |
| Transcripcion de aviso de cuatro lineas | "The image contains a text that reads \"THE IMAGE CONTAINS A TEXT WITH THE TEXT.\"" | "Library hours. Monday to Friday. Open from nine to six. Closed on holidays." |
| 150 preguntas de opcion multiple de A-OKVQA | 84 correctas | 120 correctas |

| Metricas en dispositivo (builds anteriores de `LLaVA-OneVision-0.5B.litertlm`) | Valor |
|---|---|
| Galaxy S26, LiteRT-LM 0.16.0, GPU | decode 86,5 tok/s; prefill 1376 tok/s; TTFT 160 ms; 3098 ops delegadas |
| Galaxy S26, LiteRT-LM 0.16.0, CPU | decode 69,5 tok/s; prefill 303 tok/s; TTFT 720 ms |

No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware
- Inferencia en CPU o GPU integrada: el archivo recomendado pesa 1,06 GB, por lo que cabe en la memoria de un telefono Android moderno, en un Mac con CPU o GPU (WebGPU sobre Metal en el paquete PyPI) y en PC x86 Linux.
- GPU dedicadas: no se documenta requisito ni ejecucion en GPU NVIDIA; el runtime objetivo es LiteRT-LM en CPU, GPU movil y Metal.
- Cabe en GPU de consumo: si, por su tamano de 0,5B en int8; ejecutado con exito en Apple M5 Max (macOS 27.3.1, LiteRT-LM 0.21.0 desde Python) en CPU y GPU.
- Opciones de despliegue: LiteRT-LM (`pip install litert-lm`, versiones 0.21.0 y nightly 0.22.0.dev20261221 usadas en las pruebas; Python 3.10+ en 0.20.x y 3.11+ en 0.21.0) y la CLI `litert-lm run --from-huggingface-repo`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput medidos: 86,5 tok/s de decodificacion y 160 ms de TTFT en GPU de Galaxy S26; 69,5 tok/s y 720 ms de TTFT en CPU del mismo dispositivo; prefill de 1376 tok/s en GPU y 303 tok/s en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / licencia | Disponibilidad |
|---|---|---|---|---|
| LLaVA-OneVision-0.5B (litert-community, este modelo) | 0.5B decodificador + SigLIP | 2048 | `.litertlm` int8 / Apache 2.0 | Hugging Face, 1473 descargas |
| llava-hf/llava-onevision-qwen2-0.5b-ov-hf (modelo base) | 0.5B decodificador + SigLIP | no disponible | safetensors (epoch original) / Apache 2.0 | Hugging Face |
| `LLaVA-OneVision-0.5B.litertlm` (primer archivo del mismo repo) | 0.5B | 2048 | `.litertlm` int4 blockwise-32 + OCTAV / Apache 2.0 | Hugging Face (829 MB), defecto visual |

No se dispone de datos de benchmarks comparativos con otros VLM de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias
- El archivo `LLaVA-OneVision-0.5B.litertlm` (829 MB) tiene un defecto de conversion en el bloque visual (escalado de pixeles incorrecto y una normalizacion de mas): solo acerto 2 de 6 imagenes de prueba y 84 de 150 preguntas de A-OKVQA. El fallo esta en el archivo, por lo que ejecutarlo en otro dispositivo no lo evita. Para preguntas sobre imagenes debe usarse `LLaVA-OneVision-0.5B_int8_image_fix.litertlm`.
- En las pruebas en x86 Linux, ambos archivos entraron en bucles de repeticion en una de tres respuestas de texto largas; las respuestas largas son, por tanto, poco fiables.
- El cuantizado a int8 y el tamano de 0.5B limitan la precision en tareas visuales complejas; el propio autor lo califica de "edge-compat" en builds anteriores.
- Ventana de contexto de 2048 tokens, suficiente para una imagen y preguntas breves, pero restrictiva para conversaciones largas o multiples imagenes.
- Idiomas soportados no documentados; no se garantiza rendimiento fuera del ingles.
- Riesgo de alucinacion en OCR y conteo: el archivo defectuoso miscuenta cuadrados y genera texto plausible sin base en la imagen.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero no se han documentado evaluaciones de seguridad ni filtros de contenido.
- `pip install litert-lm` requiere Python 3.11 o superior para la version 0.21.0; versiones anteriores no se probaron con el archivo corregido.
- Si la descarga se interrumpe (error de bus, codigo de salida 138 en Mac, o log `too large for file size`), el archivo puede estar incompleto en la cache `~/.litert-lm/cache/huggingface/`.

## Enlaces
- Hugging Face: https://huggingface.co/litert-community/LLaVA-OneVision-0.5B
- Modelo base: https://huggingface.co/llava-hf/llava-onevision-qwen2-0.5b-ov-hf
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Ficha de compatibilidad en borde (edge-compat): https://github.com/john-rocky/edge-compat/blob/main/cards/llava-onevision-0.5b/CARD.md
- Mediciones en Apple Silicon y Android: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
- Dataset A-OKVQA: https://huggingface.co/datasets/HuggingFaceM4/A-OKVQA
