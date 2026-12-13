# litert-community/LFM2.5-VL-1.6B

## Resumen

LFM2.5-VL-1.6B es un modelo de vision-lenguaje (VLM) desarrollado originalmente por LiquidAI y distribuido en este repositorio por la comunidad litert-community en formato LiteRT-LM (`.litertlm`), el runtime on-device de Google sucesor de TensorFlow Lite. Está pensado para inferencia en dispositivos de borde (moviles Android, Mac, navegador) sin necesidad de servidores GPU, y ocupa la posicion intermedia de la familia LFM2.5-VL, entre las variantes de 450M y 3B.

El modelo combina un backbone de texto hibrido LFM2 (16 capas con convoluciones cortas con compuerta y atencion de consultas agrupadas, dimension oculta 2048, vocabulario de 64k) con una torre de vision SigLIP2 de 27 capas y dimension oculta 1152, la misma que usa la variante de 3B. Cada imagen se procesa a 512x512 y se convierte en 256 tokens suaves, con una sola imagen por prompt.

Su relevancia actual radica en que demuestra que un VLM de 1.6B parametros puede ejecutarse de extremo a extremo en un telefono de gama media (verificado en un Pixel 8a con Android 16) y en el navegador mediante WebGPU, con un fichero int4 de 1.30 GB. El repositorio incluye ademas una compilacion reparada (`_fixB`) que corrige un fallo conocido del grafo de vision estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: backbone de texto LFM2 (16 capas, convoluciones cortas con compuerta + atencion GQA) + torre de vision SigLIP2 (27 capas, hidden 1152) |
| Parametros totales | 1.6B (aproximado, segun denominacion del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | int4 (ficheros `_int4`, `_int4_fixB`, `_int4_fixB_v0200`) |
| Idiomas soportados | no disponible |
| Licencia | lfm-open-license-v1.0 (categoria "other" en Hugging Face) |
| Formato de pesos | `.litertlm` (LiteRT-LM); modelo base original en formato de LiquidAI no especificado |
| Dimension oculta (texto) | 2048 |
| Vocabulario | 64k tokens |
| Entrada de imagen | 512x512, 256 tokens suaves por imagen, una imagen por prompt |
| Tamano del repo | 16.5 GB |

## Arquitectura y entrenamiento

La arquitectura es hibrida en el componente de texto: combina capas de convolucion corta con compuerta (gated short-convolutions) y atencion con consultas agrupadas (GQA), lo que reduce el coste de atencion frente a un transformer puro y resulta adecuado para inferencia en dispositivos con memoria limitada. La parte visual emplea una torre SigLIP2 de 27 capas con dimension oculta 1152, identica a la de la variante de 3B, y un adaptador de vision que realiza un pixel-unshuffle 2x2. Las imagenes se redimensionan en tiempo de ejecucion y se proyectan a 256 tokens suaves.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La innovacion tecnica destacable de esta distribucion no esta en el entrenamiento sino en el empaquetado: la conversion a LiteRT-LM permite ejecutar el modelo completo (encoder de vision, adaptador y backbone de texto) en un unico fichero, con backend GPU via WebGPU en Mac y en el navegador. La model card documenta que una conversion de un modelo PyTorch sin modificar con `litert_torch.convert` coincidio con el original hasta 4e-7 en un Galaxy S26 con LiteRT 2.2.0.

## Capacidades

- Generacion de texto conversacional de un turno y multiturno.
- Comprension de imagenes: descripcion (captioning), respuesta a preguntas sobre la imagen, reconocimiento de texto en imagen (OCR) de un sujeto dominante grande y preguntas sobre color.
- Respuesta a preguntas posicionales (localizar, contar, enumerar) solo con la compilacion reparada `_fixB`; con los grafos de vision estandar el modelo puede fallar en estas tareas.
- Procesamiento de una unica imagen por prompt, redimensionada automaticamente por el runtime a 512x512.
- Ejecucion on-device en Android (verificado en Pixel 8a con Android 16 y LiteRT-LM 0.16.1), en Mac con backend GPU WebGPU (LiteRT-LM 0.20.0) y en navegador mediante el demo web de LiteRT-LM.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, audio u otras modalidades: no disponible.

## Casos de uso

- OCR en movil sin conexion: la variante int4 de 1.30 GB cabe en un telefono Android y puede leer texto de una foto (la model card verifica que devuelve `The text in this image says "HELLO".` sobre una imagen de prueba), util para digitalizar tickets, carteles o documentos en entornos sin red.
- Accesibilidad para personas con discapacidad visual: describir el contenido de una imagen capturada por la camara del telefono y responder preguntas habladas sobre ella, aprovechando que el modelo corre integramente en el dispositivo y no requiere enviar imagenes a un servidor.
- Asistente de captura de pantalla: analizar una captura y responder preguntas sobre su contenido, con la advertencia de que las preguntas posicionales requieren la compilacion `_fixB` y que la localizacion precisa de coordenadas es una capacidad reservada a la variante de 3B.
- Demo educativa de VLM en navegador: el demo web de LiteRT-LM carga el fichero int4 via WebGPU, lo que permite mostrar un modelo de vision-lenguaje funcional en una pagina web sin backend, adecuado para talleres y prototipos.
- Clasificacion y etiquetado de imagenes en el borde: procesar lotes de imagenes en un Mac o en un dispositivo Android para generar descripciones o etiquetas sin coste de API, con el limite de una imagen por prompt.
- Prototipado de aplicaciones Android con IA local: integrar el runtime `com.google.ai.edge.litert:litert` en una app y usar el modelo para funciones de vision basicas manteniendo los datos del usuario en el dispositivo, lo que simplifica el cumplimiento de privacidad.
- Verificacion de pipelines de conversion: servir como referencia para validar conversiones de PyTorch a LiteRT, dado que la model card documenta una discrepancia medida de 4e-7 frente al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente documenta comprobaciones cualitativas: respuesta correcta a un turno de texto y a una pregunta sobre imagen en un Pixel 8a (Android 16, LiteRT-LM 0.16.1), y respuesta correcta de OCR en un Mac M4 Max con LiteRT-LM 0.20.0 y backend GPU. Tambien documenta un fallo medido: con los grafos de vision estandar en LiteRT-LM 0.16.0, 0.16.1 y 0.17.0, solo el cuarto superior de la imagen llega al modelo, y en la prueba de bandas numeradas el modelo de 1.6B entra en un conteo desbocado en lugar de detenerse en 16.

## Requisitos de hardware

- VRAM / almacenamiento: el fichero int4 ocupa 1.30 GB, por lo que la inferencia cabe holgadamente en la memoria de un telefono de gama media y en cualquier Mac moderno.
- GPU verificadas: Pixel 8a (Android 16) para la variante int4; Mac M4 Max con backend GPU WebGPU para los ficheros `_v0200` con LiteRT-LM 0.20.0.
- GPU de escritorio: no se han documentado pruebas en A100, H100 ni RTX 4090 en la informacion proporcionada.
- Consumer GPU: el modelo esta disenado para ejecutarse en el propio dispositivo; no se especifican requisitos para GPU de sobremesa.
- Despliegue: runtime LiteRT-LM (CLI `litert-lm`, Python 3.10 o superior, instalable con `uvx --from litert-lm==0.20.0`), SDK LiteRT para Android (`com.google.ai.edge.litert:litert`), demo web con WebGPU y conversion desde PyTorch mediante `litert_torch.convert`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota de compatibilidad: en GPU, usar los ficheros `_v0200` con LiteRT-LM 0.20.0; con LiteRT-LM 0.19.2 los ficheros `_v0200` producen texto corrupto sin error. Los ficheros `_v0200` no se han probado en telefono con LiteRT-LM 0.20.0 ni en iOS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-VL-1.6B (este) | 1.6B | no disponible | SigLIP2 27 capas, 512x512, 256 tokens | lfm-open-license-v1.0 | LiteRT-LM en este repo; base en LiquidAI |
| LFM2.5-VL-450M | 450M (segun denominacion) | no disponible | no disponible | lfm-open-license-v1.0 (presumible) | litert-community/LFM2.5-VL-450M |
| LFM2.5-VL-3B | 3B (segun denominacion) | no disponible | SigLIP2 27 capas (misma torre) | lfm-open-license-v1.0 (presumible) | litert-community/LFM2.5-VL-3B |

Los tres modelos pertenecen a la misma familia y comparten formato de distribucion LiteRT-LM. Segun la model card, la localizacion precisa de coordenadas (coordinate grounding) es una capacidad exclusiva de la variante de 3B dentro de esta familia. No se dispone de datos de rendimiento comparativo entre las tres variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Fallo conocido de vision posicional: con los grafos de vision estandar y LiteRT-LM 0.16.0, 0.16.1 o 0.17.0, solo el cuarto superior de la imagen llega al modelo; las preguntas de localizar, contar, enumerar o "cual esta abajo" pueden devolver respuestas erroneas con salida bien formada y sin error. La causa es una suposicion de factor de reduccion en el runtime (issue LiteRT-LM#3246). Usar `LFM2.5-VL-1.6B_int4_fixB.litertlm`, que restaura el area visible pero no la localizacion por coordenadas.
- Degeneracion en conteo: en la prueba de bandas numeradas, el modelo de 1.6B entra en un conteo que no se detiene en lugar de cortar limpiamente.
- Incompatibilidad de version en GPU: los ficheros `_v0200` con LiteRT-LM 0.19.2 producen texto corrupto sin error y con codigo de salida 0; usar LiteRT-LM 0.20.0 en GPU.
- Descargas incompletas: el CLI de litert-lm puede conservar una descarga incompleta en `~/.litert-lm/cache/huggingface/` y reutilizarla sin comprobar el tamano, provocando un bus error (codigo 138 en Mac) o un error `too large for file size`. Borrar el fichero y repetir la descarga.
- Una sola imagen por prompt: no admite conversaciones con multiples imagenes simultaneas.
- Resolucion fija: las imagenes se procesan a 512x512 y se convierten en 256 tokens, lo que limita el detalle en imagenes con texto pequeno o muchos objetos.
- Cobertura de plataformas incompleta: los ficheros `_v0200` no se han probado en telefono con LiteRT-LM 0.20.0 ni en iOS.
- Licencia: lfm-open-license-v1.0, marcada como "other"; es necesario revisar el texto de la licencia antes de un uso comercial, ya que no es una licencia open source estandar.
- Idiomas: no se especifica la cobertura linguistica, por lo que no se puede garantizar un rendimiento adecuado en castellano.
- Sesgos y alucinacion: no se documentan sesgos conocidos en la informacion proporcionada; como todo VLM, existe riesgo de describir contenido inexistente en la imagen, especialmente con imagenes de baja calidad o fuera de distribucion.
- El repositorio es una conversion de la comunidad (litert-community), no una publicacion oficial de LiquidAI; los ficheros y sus correcciones dependen de terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/LFM2.5-VL-1.6B
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-1.6B
- Variante 450M: https://huggingface.co/litert-community/LFM2.5-VL-450M
- Variante 3B: https://huggingface.co/litert-community/LFM2.5-VL-3B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Demo web de chat: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/LFM2.5-VL-1.6B
- Issue del runtime sobre el fallo de vision: https://github.com/google-ai-edge/LiteRT-LM/issues/3246
- Script de reexportacion del grafo de vision: https://github.com/john-rocky/LiteRT-Models/blob/screen-agent/screen-agent/tools/reexport_vision_unshuffle.py
- Script de reempaquetado: https://github.com/john-rocky/LiteRT-Models/blob/screen-agent/screen-agent/tools/repack_vision.py
- Medicion de paridad de LiteRT en Galaxy S26: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
