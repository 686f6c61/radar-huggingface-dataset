# m1rkocasu/Apertus-v1.5-8B-MLX-mxfp8

## Resumen

Apertus v1.5 8B MLX (MXFP8) es una conversion independiente a formato MLX del modelo multimodal Apertus v1.5 8B, desarrollado por la Swiss AI Initiative (EPFL, ETH Zurich y el Centro Nacional Suizo de Supercomputacion) sobre datos abiertos. La conversion, realizada por el usuario m1rkocasu, empaqueta el modelo completo: decodificador de texto, torre de vision y torre de audio, cuantizados en MXFP8 (8 bits) para ejecucion en Apple Silicon.

El modelo resuelve tareas de generacion de texto, comprension de imagenes y procesamiento de audio en un unico checkpoint, con soporte de razonamiento deliberativo (etiquetas think) activado por defecto y tool calling compatible con la API de OpenAI. Su relevancia radica en que es una de las pocas familias de modelos completamente abiertas (datos, pesos y licencia Apache 2.0) con capacidad multimodal completa y un peso de 9,15 GiB en cuantizacion de 8 bits, lo que permite ejecutarlo en equipos con memoria unificada de Apple Silicon.

El repositorio ocupa 9,8 GB, usa la libreria MLX y esta pensado para su despliegue mediante mlx-vlm u oMLX. La ventana de contexto configurada en oMLX es de 32.768 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto + torre de vision + torre de audio) |
| Parametros totales | 8B (segun denominacion del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configuracion de oMLX) |
| Tipos de cuantizacion | MXFP8 (8 bits), formato MLX |
| Idiomas soportados | Multilingue (lista concreta no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (MXFP8, 9,15 GiB) |

## Arquitectura y entrenamiento

El modelo base Apertus v1.5 8B es un transformer multimodal que integra un decodificador de texto con dos torres adicionales: una torre de vision y una torre de audio. La conversion a MLX reutiliza el decodificador Apertus de mlx-lm y anade la arquitectura `apertus1p5` a mlx-vlm mediante un script de instalacion (`install.py`) que registra el modulo a traves de un finder `.pth`, sin modificar el paquete instalado.

El entrenamiento se realizo en el marco de la Swiss AI Initiative sobre datos abiertos. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona un informe tecnico en arXiv (2610.15542) como referencia. La cuantizacion MXFP8 reduce los pesos a 8 bits para inferencia en Apple Silicon, con un tamano final de 9,15 GiB.

## Capacidades

- Generacion de texto conversacional multilingue.
- Comprension de imagenes (pipeline `image-text-to-text`): descripcion, respuesta a preguntas sobre imagenes.
- Procesamiento de audio: transcripcion y analisis de clips de audio.
- Razonamiento deliberativo mediante etiquetas think, activado por defecto en esta conversion (el template renderiza `Deliberation: enabled`); la salida de razonamiento se expone como `reasoning_content` separado de `content`.
- Tool calling / function calling con salida en el formato que espera el host; se desactiva automaticamente el razonamiento cuando se pasan herramientas, siguiendo la recomendacion del proveedor.
- Compatibilidad con la API de OpenAI (incluido streaming) a traves de oMLX.
- Razonamiento multi-paso y uso en agentes, segun la model card.

## Casos de uso

- Asistente multimodal local en Mac: ejecutar el modelo con mlx-vlm u oMLX para responder preguntas sobre imagenes y transcribir audio sin salir del equipo, aprovechando los 9,15 GiB de pesos MXFP8 en memoria unificada.
- Transcripcion de audio en flujo de trabajo: usar `mlx_vlm.generate --audio clip.wav` para transcribir grabaciones y, en la misma llamada, resumir o extraer acciones mediante el decodificador de texto.
- Atencion al cliente multimodal: gestionar conversaciones multi-turno con contexto de hasta 32.768 tokens, aceptando imagenes adjuntas (capturas, documentos) y respondiendo con tool calling para consultar sistemas internos.
- Agentes con razonamiento: activar el modo deliberativo (etiquetas think) para tareas de planificacion multi-paso donde la salida de razonamiento se separa del contenido final mediante `reasoning_content`.
- Generacion de codigo asistida: integrar el modelo en un host compatible con OpenAI para autocompletado y explicacion de codigo, con function calling para ejecutar herramientas de desarrollo.
- Analisis de documentos escaneados: combinar la torre de vision con el decodificador para extraer informacion de imagenes de documentos y estructurarla en JSON mediante tool calling.
- Prototipado de aplicaciones de voz: procesar clips de audio y generar respuestas textuales en un unico modelo, util para demos de asistentes por voz en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 9,15 GiB de pesos en MXFP8; el repo completo ocupa 9,8 GB. La prefilla de imagenes grandes puede incrementar el uso de memoria y activar el limite de oMLX (`iogpu.wired_limit_mb`).
- GPU recomendadas: Apple Silicon con memoria unificada suficiente para 9,15 GiB de pesos mas contexto y activaciones; no se indica compatibilidad con GPU NVIDIA (el formato MLX es especifico de Apple Silicon).
- Cabe en consumer GPU: si, en equipos Apple Silicon con memoria unificada adecuada; no aplica a GPU NVIDIA por el formato.
- Opciones de despliegue: mlx-vlm (linea de comandos y libreria), oMLX (host de alto nivel sobre mlx-vlm con API compatible con OpenAI). Requiere instalar mlx-lm ademas de mlx-vlm (verificado con mlx-vlm 0.7.1 y mlx-lm 0.31.3).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Apertus v1.5 8B MLX MXFP8 (este) | 8B | 32.768 tokens (oMLX) | Texto, vision, audio | Apache 2.0 | Hugging Face (MLX) |
| Apertus v1.5 8B (base) | 8B | no disponible | Texto, vision, audio | Apache 2.0 | Hugging Face (swiss-ai) |
| Apertus v1.5 8B text MLX 8bit | 8B | no disponible | Solo texto | Apache 2.0 | Hugging Face (m1rkocasu) |

No se dispone de datos de benchmarks para comparar el rendimiento frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- La conversion es independiente del lanzamiento oficial de Apertus; no esta respaldada por la Swiss AI Initiative.
- Requiere un paso de instalacion (`install.py`) que debe repetirse tras cada actualizacion de mlx-vlm u oMLX hasta que `apertus1p5` se integre en mlx-vlm upstream.
- Dependencia de mlx-lm: desde mlx-vlm 0.7, `pip install mlx-vlm` no lo instala y la carga falla con `ModuleNotFoundError`.
- El razonamiento deliberativo esta activado por defecto en esta conversion, a diferencia del valor por defecto upstream; puede aumentar la latencia y el consumo de tokens.
- Imagenes grandes pueden superar el limite de memoria de oMLX durante la prefilla; es necesario ajustar `iogpu.wired_limit_mb` o reducir el contexto.
- Formato MLX exclusivo para Apple Silicon; no es desplegable directamente en GPU NVIDIA ni en entornos CUDA.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible.
- Lista concreta de idiomas soportados no disponible.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribucion correspondientes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/m1rkocasu/Apertus-v1.5-8B-MLX-mxfp8
- Modelo base: https://huggingface.co/swiss-ai/Apertus-v1.5-8B
- Informe tecnico: https://arxiv.org/abs/2610.15542
- Swiss AI Initiative / Apertus: https://apertus-ai.org/
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- oMLX: https://github.com/jundot/omlx
- Version solo texto: https://huggingface.co/m1rkocasu/Apertus-v1.5-8B-text-MLX-8bit
