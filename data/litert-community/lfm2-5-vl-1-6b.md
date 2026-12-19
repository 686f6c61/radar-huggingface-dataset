# litert-community/LFM2.5-VL-1.6B

## Resumen

LFM2.5-VL-1.6B en formato LiteRT-LM es la conversion del modelo vision-lenguaje de LiquidAI (LFM2.5-VL-1.6B) al runtime on-device de Google, LiteRT-LM (el nuevo nombre de TensorFlow Lite para Android). El paquete lo mantiene la comunidad `litert-community` y esta pensado para inferencia local en dispositivos moviles, portatiles y edge, no para servidores. Se situa como el modelo intermedio de la familia LiteRT-LM de LiquidAI, entre LFM2.5-VL-450M y LFM2.5-VL-3B.

El modelo combina un backbone de texto hibrido LFM2 (16 capas con convoluciones cortas con compuerta y atencion de consulta agrupada, dimension oculta 2048, vocabulario de 64k) con un codificador visual SigLIP2 de 27 capas y dimension oculta 1152, el mismo que usa la variante de 3B. Las imagenes se procesan a 512x512 y se convierten en 256 tokens suaves, con una sola imagen por prompt.

Su relevancia actual radica en que demuestra que un VLM de 1.6B puede ejecutarse en un telefono Android (verificado en un Pixel 8a con Android 16 y LiteRT-LM 0.16.1) con el modelo de lenguaje en GPU y el codificador visual en CPU, en un fichero int4 de 1,30 GB. La conversion incluye el codificador visual, el adaptador visual y los metadatos de placeholder de imagen, de modo que la CLI de litert-lm acepta imagenes directamente con `--attachment`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: backbone de texto LFM2 (16 capas, convoluciones cortas con compuerta + atencion de consulta agrupada) + torre visual SigLIP2 (27 capas, hidden 1152) |
| Parametros totales | 1.6B (segun nombre del modelo; desglose exacto no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int4 (fichero `LFM2.5-VL-1.6B_int4.litertlm`, 1,30 GB); variantes `_int4_fixB` y `_v0200` |
| Idiomas soportados | No disponible |
| Licencia | lfm-open-license-v1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | `.litertlm` (LiteRT-LM); modelo base en safetensors en `LiquidAI/LFM2.5-VL-1.6B` |

Datos adicionales de arquitectura: dimension oculta del backbone de texto 2048, vocabulario de 64k tokens, imagen de entrada 512x512 procesada en 256 tokens suaves, una imagen por prompt (el runtime redimensiona automaticamente).

## Arquitectura y entrenamiento

El backbone de texto es un modelo hibrido LFM2 de 16 capas que alterna convoluciones cortas con compuerta (gated short-convolutions) y atencion de consulta agrupada (grouped-query attention), con dimension oculta 2048 y vocabulario de 64k. La torre visual es SigLIP2 de 27 capas y dimension oculta 1152, identica a la de la variante de 3B de la familia. La peculiaridad tecnica relevante es que el unshuffle de pixeles 2x2 se realiza en el adaptador visual y no en el codificador, lo que provoca el problema conocido de posicionamiento descrito mas abajo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card se centra en la conversion al formato LiteRT-LM y en las incidencias del runtime, no en el proceso de entrenamiento del modelo original.

La conversion a LiteRT-LM preserva el codificador visual, el adaptador visual y los metadatos de placeholder de imagen en cada fichero. Existe una build reparada, `LFM2.5-VL-1.6B_int4_fixB.litertlm`, en la que los dos grafos de vision se reexportan para que el unshuffle 2x2 ocurra dentro del codificador, corrigiendo el recorte de la parte superior de la imagen que afecta a los ficheros con grafos de vision estandar.

## Capacidades

- Generacion de texto e interpretacion de imagenes (pipeline `image-text-to-text`): descripcion de imagenes, preguntas y respuestas sobre contenido visual.
- OCR de texto en imagenes: verificado con una imagen que contenia la palabra "HELLO", respondida correctamente en un Mac M4 Max con litert-lm 0.20.0.
- Preguntas sobre color y subtitulado de imagenes con un sujeto dominante grande.
- Razonamiento multimodal de un solo turno de imagen por prompt (el runtime redimensiona a 512x512).
- Ejecucion on-device en Android (verificado en Pixel 8a, Android 16) y en macOS via WebGPU con litert-lm 0.20.0.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, audio u otras modalidades: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de accesibilidad en movil: el modelo puede describir el contenido de una foto o leer texto en pantalla en un telefono Android con el fichero int4 de 1,30 GB, ejecutando el LLM en GPU y el codificador visual en CPU, sin conexion a red.
- OCR ligero en el dispositivo: digitalizar texto de documentos o carteles fotografiados en un telefono o portatil, aprovechando que el OCR de un sujeto dominante grande funciona correctamente incluso con los grafos de vision estandar.
- Clasificacion y etiquetado de imagenes en edge: procesar lotes de imagenes en un dispositivo local para tareas de subtitulado o preguntas de color, donde la precision posicional no es critica.
- Demostracion interactiva en navegador: el chat web de LiteRT-LM descarga el fichero int4 y permite adjuntar imagenes con el boton "+" del cuadro de mensaje, util para validar el modelo antes de integrarlo.
- Prototipado de aplicaciones Android con LiteRT: usar la libreria `com.google.ai.edge.litert:litert` y el runtime LiteRT-LM para integrar un VLM en una app sin depender de APIs en la nube.
- Evaluacion de pipelines de vision en portatiles Apple Silicon: ejecutar la CLI de litert-lm con `--backend gpu` (WebGPU en macOS) para preguntas sobre imagenes en local, con Python 3.10 o superior.
- Verificacion de integridad de despliegue: el repositorio publica SHA-256 de los ficheros, lo que permite comprobar descargas antes de desplegar en dispositivos de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta comprobaciones funcionales: respuesta correcta a una pregunta de texto y a una pregunta de imagen en un Pixel 8a (Android 16, LiteRT-LM 0.16.1), con el LLM en GPU y la vision en CPU, y de nuevo con ambos en CPU; y la lectura correcta de "HELLO" en una imagen desde un Mac M4 Max con litert-lm 0.20.0.

## Requisitos de hardware

- VRAM/almacenamiento: el fichero int4 ocupa 1,30 GB; el repositorio completo pesa 16,5 GB porque incluye varias builds.
- Verificado en Pixel 8a (Android 16, LiteRT-LM 0.16.1) con el LLM en GPU y el codificador visual en CPU, y con ambos en CPU.
- Verificado en Mac M4 Max con litert-lm 0.20.0 desde PyPI; en macOS, `--backend gpu` usa WebGPU.
- GPU recomendadas: no se especifican modelos de GPU de escritorio; el caso de uso es movil y edge.
- Cabe en GPU de consumo: si, en el sentido de que el fichero int4 de 1,30 GB cabe en cualquier dispositivo con ~2 GB de memoria libre; no hay datos de rendimiento en RTX 4090 u otras GPU de escritorio.
- Opciones de despliegue: LiteRT-LM (CLI `litert-lm run`, runtime Android `com.google.ai.edge.litert:litert`), chat web de LiteRT-LM en navegador, y `litert_torch.convert` para convertir modelos PyTorch.
- Latencia y throughput: no disponibles. La model card solo indica que en un Mac M4 Max con litert-lm 0.20.0 una pregunta sobre una imagen devolvio el texto correcto.
- Requisito de Python: litert-lm 0.20.0 desde PyPI necesita Python 3.10 o superior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato / runtime |
|---|---|---|---|---|---|
| litert-community/LFM2.5-VL-1.6B | 1.6B | No disponible | Si (SigLIP2, 512x512, 256 tokens) | lfm-open-license-v1.0 | `.litertlm` (LiteRT-LM) |
| litert-community/LFM2.5-VL-450M | 450M (segun nombre) | No disponible | Si | No disponible | `.litertlm` (LiteRT-LM) |
| litert-community/LFM2.5-VL-3B | 3B (segun nombre) | No disponible | Si (misma torre SigLIP2) | No disponible | `.litertlm` (LiteRT-LM) |
| LiquidAI/LFM2.5-VL-1.6B | 1.6B | No disponible | Si | lfm-open-license-v1.0 | Pesos originales (safetensors, no confirmado) |

La variante de 1.6B es la intermedia de la familia LiteRT-LM de LiquidAI: la de 450M es mas ligera y la de 3B anade grounding de coordenadas, capacidad que la model card atribuye explicitamente a la 3B y no a la 1.6B.

## Limitaciones y advertencias

- Problema conocido de posicionamiento: en ficheros con grafos de vision estandar y litert-lm 0.16.0, 0.16.1 y 0.17.0, solo el cuarto superior de la imagen llega al modelo. Las respuestas posicionales (localizar, contar, enumerar, "cual esta abajo") pueden ser incorrectas sin error y con salida bien formada. Causa: una suposicion de factor de reduccion en la ruta de vision del runtime (issue LiteRT-LM#3246), porque la familia hace el unshuffle 2x2 en el adaptador y no en el codificador. La build `LFM2.5-VL-1.6B_int4_fixB.litertlm` lo corrige, pero restaura el area visible, no el grounding de coordenadas.
- Degeneracion en conteo: con una imagen de 512x512 con 16 bandas numeradas, el 1.6B degenera en un conteo desbocado en lugar de cortar limpiamente en 16.
- Compatibilidad de version en GPU: los ficheros `_v0200` solo funcionan correctamente con LiteRT-LM 0.20.0 en GPU; con 0.19.2 imprimen texto corrupto sin error y con codigo de salida 0. No se han probado en telefono con 0.20.0 ni en iOS.
- Descargas incompletas: la CLI de litert-lm puede conservar un fichero incompleto en `~/.litert-lm/cache/huggingface/litert-community/LFM2.5-VL-1.6B/` y reutilizarlo sin comprobar el tamano; si `run` falla con bus error (codigo 138 en Mac) o con `too large for file size`, hay que borrar el fichero y reintentar.
- En el chat web, si falla la carga con "Failed to modify graph with delegate", hay que poner Vision en CPU bajo Experimental en la barra lateral y enviar un mensaje de texto para recargar.
- Una sola imagen por prompt; el runtime redimensiona a 512x512, por lo que imagenes con texto pequeno pueden perder detalle.
- Licencia lfm-open-license-v1.0: es una licencia propia etiquetada como `other`; hay que revisar sus terminos antes de uso comercial.
- Sesgos conocidos y riesgo de alucinacion: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede asumir multilingue sin verificacion.

## Enlaces

- Repositorio LiteRT-LM de LFM2.5-VL-1.6B: https://huggingface.co/litert-community/LFM2.5-VL-1.6B
- Modelo base original: https://huggingface.co/LiquidAI/LFM2.5-VL-1.6B
- Variante 450M: https://huggingface.co/litert-community/LFM2.5-VL-450M
- Variante 3B: https://huggingface.co/litert-community/LFM2.5-VL-3B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Demo web de chat LiteRT-LM: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/LFM2.5-VL-1.6B
- Issue de LiteRT-LM sobre el recorte de imagen: https://github.com/google-ai-edge/LiteRT-LM/issues/3246
- Script de reexportacion del unshuffle visual: https://github.com/john-rocky/LiteRT-Models/blob/screen-agent/screen-agent/tools/reexport_vision_unshuffle.py
- Script de repack de vision: https://github.com/john-rocky/LiteRT-Models/blob/screen-agent/screen-agent/tools/repack_vision.py
- Benchmark de runtimes en Android (citado en la model card): https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
