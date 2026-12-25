# litert-community/Ovis2.5-2B

## Resumen

Ovis2.5-2B es un modelo de lenguaje y vision (VLM) de 2.000 millones de parametros desarrollado originalmente por ATH-MaaS (antes AIDC-AI) y redistribuido por la comunidad litert-community en formato LiteRT-LM para inferencia on-device. El modelo combina un codificador visual Siglip2-NaViT con un tokenizador visual que proyecta cada parche de imagen sobre un vocabulario visual de 65.536 entradas, y un decodificador de lenguaje Qwen3-1.7B. El resultado es un VLM de tamano reducido con un rendimiento de aproximadamente 73,9 en OpenCompass para su categoria de 2B.

La relevancia de esta publicacion concreta radica en su empaquetado para ejecucion local: los ficheros `.litertlm` permiten ejecutar el modelo completo (vision y texto) en CPU de portatiles x86, GPU de moviles o Mac mediante el runtime LiteRT-LM de Google, sin necesidad de infraestructura cloud. La version cuantizada ocupa 2,15 GB, con el decodificador en int4 y el codificador visual en int8, lo que lo hace viable en dispositivos de borde con memoria limitada.

El repositorio incluye un fichero corregido (`Ovis2.5-2B_int4_image_fix.litertlm`) publicado el 25 de diciembre de 2026 que repara un fallo en las posiciones rotatorias de las capas de atencion del modulo visual presente en la version anterior. La licencia Apache-2.0 permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal: codificador visual Siglip2-NaViT con tokenizador visual y decodificador Qwen3-1.7B |
| Parametros totales | 2B (aproximadamente; segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (cache KV) |
| Tipos de cuantizacion | Decodificador int4 (simetrica, blockwise-32 + OCTAV optimal-clipping); codificador visual int8; embedding de entrada INT8 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | litertlm (LiteRT-LM) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura vision-language de dos torres. El modulo visual emplea un codificador Siglip2-NaViT que procesa imagenes redimensionadas a 512x512 y las convierte en 256 tokens de imagen. A continuacion, un tokenizador visual transforma cada grupo de parches en una distribucion de probabilidad sobre un vocabulario visual de 65.536 entradas y la proyecta al espacio de embeddings del modelo de lenguaje. Esta via de "structural embedding" hace que los tokens de imagen vivan en un espacio estructurado equivalente al del texto, una innovacion distintiva de la familia Ovis2.5.

El decodificador de lenguaje es Qwen3-1.7B, cuantizado a int4 con cuantizacion simetrica, agrupacion blockwise-32 y recorte optimo OCTAV. La inferencia se ejecuta a traves de la ruta multimodal `fast_vlm` de LiteRT-LM. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en los datos proporcionados. El modelo base es ATH-MaaS/Ovis2.5-2B (anteriormente AIDC-AI/Ovis2.5-2B), con relacion de cuantizacion respecto al original.

## Capacidades

- Generacion de texto y respuesta a preguntas sobre imagenes (image-text-to-text).
- Descripcion de imagenes y reconocimiento de objetos, escenas y relaciones espaciales.
- Lectura de texto en imagenes (OCR): el fichero corregido leyo correctamente las 35 lineas de texto en 12 imagenes de prueba, frente a 0 lineas del fichero anterior.
- Razonamiento multimodal con modo think (el limite de prueba fue de 700 tokens de salida incluyendo el razonamiento).
- Capacidades multilingues: no disponibles de forma verificada; la model card advierte que, sin indicar "in English", el modelo corregido respondio en chino a preguntas en ingles sobre una foto de un gato ("猫") y sobre un cuadrado amarillo ("黄色").
- Ejecucion on-device en CPU, GPU de movil y Mac mediante LiteRT-LM.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles explicitamente en la informacion proporcionada.

## Casos de uso

- **OCR en dispositivos de borde**: el fichero `Ovis2.5-2B_int4_image_fix.litertlm` lee texto impreso en imagenes (35 de 35 lineas en las pruebas del autor) y puede integrarse en aplicaciones moviles o portatiles para digitalizar documentos sin conexion, dado su tamano de 2,15 GB y su ejecucion en CPU x86 o GPU de movil.
- **Accesibilidad para personas con discapacidad visual**: describir el contenido de fotografias (por ejemplo, "Two tabby cats rest on a pink blanket, with two remote controls placed beside them") en tiempo real desde la camara de un telefono, con latencia de decodificacion de 39,8 tokens/s en GPU de Galaxy S26.
- **Asistencia en comercio electronico y catalogacion**: generar descripciones y etiquetas automaticas de productos a partir de fotografias en un pipeline local, evitando enviar imagenes a la nube por motivos de privacidad.
- **Clasificacion y moderacion de imagenes en el dispositivo**: analizar contenido visual en aplicaciones de mensajeria o redes sociales antes de subirlo, aprovechando el contexto de 2048 tokens y la ejecucion local.
- **Asistente de campo para tecnicos**: consultar manuales o fotografiar equipos y obtener respuestas sobre su estado, con el modelo ejecutandose en portatiles x86 Linux sin GPU dedicada.
- **Prototipado rapido de aplicaciones multimodales**: usar la CLI `litert-lm run` para validar ideas de producto vision-language en Mac, moviles Android o Linux antes de desplegar en produccion.
- **Pipelines de análisis documental en entornos aislados**: extraer el texto de capturas o escaneos en redes air-gapped donde no se permite enviar datos a servicios externos, gracias a la licencia Apache-2.0 y al formato empaquetado autoconenido.

## Benchmarks y rendimiento

No se han publicado tablas de benchmarks comparativos (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de rendimiento explicitos son:

| Metrica | Valor | Condiciones |
|---|---|---|
| OpenCompass | ~73,9 | Version 2B de Ovis2.5 (dato del autor) |
| Decodificacion | 39,8 tokens/s | GPU de Galaxy S26, LiteRT-LM v0.19.0 |
| Prefill | 524 tokens/s | 1.024 tokens, GPU de Galaxy S26, LiteRT-LM v0.19.0 |
| OCR en 12 imagenes (35 lineas) | 35/35 lineas correctas | `Ovis2.5-2B_int4_image_fix.litertlm`, CPU x86 Linux, LiteRT-LM 0.21.0, max 700 tokens con think |
| OCR en 12 imagenes (35 lineas) | 0/35 lineas correctas | `Ovis2.5-2B.litertlm` (version anterior), mismas condiciones |

## Requisitos de hardware

- **VRAM/RAM estimada**: 2,15 GB por fichero `.litertlm`; al ejecutarse en CPU no requiere VRAM dedicada, pero necesita al menos 2-3 GB de RAM libre mas el espacio de trabajo del runtime.
- **GPU recomendadas**: GPU integrada de moviles (Galaxy S26 reportado con 39,8 tokens/s); en Mac se usa la ruta WebGPU sobre Metal del paquete PyPI; en Linux x86 se ejecuta en CPU.
- **Compatibilidad con consumer GPU**: si, cabe en cualquier GPU con 3-4 GB de VRAM si el runtime permite ruta GPU; la model card solo documenta ejecuciones en CPU x86, GPU de movil y Mac.
- **Opciones de despliegue**: LiteRT-LM (`pip install litert-lm`, Python 3.11+ para 0.21.0, Python 3.10+ para 0.20.x), CLI `litert-lm run --from-huggingface-repo`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- **Latencia y throughput**: 39,8 tokens/s de decodificacion y 524 tokens/s de prefill en Galaxy S26 con LiteRT-LM v0.19.0; no se reportan latencias en CPU x86 ni en Mac.
- **Caveat de ejecucion**: con el codificador visual en GPU, el modelo no responde a imagenes (observado en Mac, Galaxy S26 y Pixel 11 Pro); con el codificador visual en CPU (por defecto en la CLI) si funciona en Mac y Galaxy S26.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato on-device |
|---|---|---|---|---|---|
| Ovis2.5-2B (litert-community) | 2B | 2048 (cache KV) | Si (Siglip2-NaViT) | Apache-2.0 | litertlm |
| litert-community/FastVLM-0.5B | 0,5B | no disponible | Si | no disponible | litertlm |
| ATH-MaaS/Ovis2.5-2B (modelo base) | 2B | no disponible | Si | Apache-2.0 | safetensors (no disponible en los datos) |

La comparativa con otros VLM de 2B (como Qwen2-VL-2B, Gemma 3 4B o PaliGemma) no puede completarse con la informacion proporcionada. El unico dato comparativo explicito es el OpenCompass de ~73,9 para el 2B, calificado por el autor como "SOTA-for-size".

## Limitaciones y advertencias

- **Fallo previo en la ruta visual**: el fichero original `Ovis2.5-2B.litertlm` no leia texto en imagenes (0/35 lineas) y no respondia en 7 de 12 imagenes dentro del limite de 700 tokens. Es imprescindible usar `Ovis2.5-2B_int4_image_fix.litertlm` para tareas de lectura de imagen.
- **Idioma de respuesta**: sin indicacion explicita, el modelo respondio en chino a preguntas en ingles; debe anadirse "in English" en los prompts o aceptar respuestas multilingues.
- **Ruta GPU del codificador visual**: no funciona en Mac, Galaxy S26 ni Pixel 11 Pro; hay que mantener el codificador visual en CPU.
- **Cobertura de pruebas**: el fichero corregido solo se ha probado en CPU de x86 Linux con LiteRT-LM 0.21.0 y nightly 0.22.0.dev20261221; no se ha probado en GPU, Mac ni telefono.
- **Version del runtime**: requiere LiteRT-LM 0.19.0-0.19.2 o 0.21.0; versiones anteriores no se probaron con el fichero corregido.
- **Contexto limitado**: 2048 tokens de cache KV, insuficiente para documentos largos o conversaciones multi-turno extensas.
- **Riesgo de alucinacion**: no cuantificado en la informacion disponible; como VLM de 2B, es razonable esperar errores en imagenes complejas o de baja resolucion (entrada fijada a 512x512).
- **Idiomas**: no disponibles; la model card no documenta cobertura multilingue verificada.
- **Licencia**: Apache-2.0, permite uso comercial sin restricciones significativas, pero el modelo base y sus pesos deben conservarse con la misma licencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/litert-community/Ovis2.5-2B
- Modelo base: https://huggingface.co/ATH-MaaS/Ovis2.5-2B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Imagen de ejemplo COCO: http://images.cocodataset.org/val2017/00000000039.jpg (referencia `000000039769.jpg` en la model card: http://images.cocodataset.org/val2017/000000039769.jpg)
- Fichero corregido: https://huggingface.co/litert-community/Ovis2.5-2B/blob/main/Ovis2.5-2B_int4_image_fix.litertlm
- Fichero original: https://huggingface.co/litert-community/Ovis2.5-2B/blob/main/Ovis2.5-2B.litertlm
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
