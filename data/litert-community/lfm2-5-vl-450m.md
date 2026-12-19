# litert-community/LFM2.5-VL-450M

## Resumen

LFM2.5-VL-450M es un modelo de vision-lenguaje (VLM) de 450 millones de parametros desarrollado originalmente por LiquidAI y redistribuido por la comunidad litert-community en formato LiteRT-LM (`.litertlm`) para inferencia on-device. Combina un backbone de texto hibrido LFM2 (16 capas con convoluciones cortas con compuerta y atencion de consulta agrupada, vocabulario de 64k) con una torre de vision SigLIP2 compacta (12 capas, dimension oculta 768), y procesa cada imagen a 512x512 en 256 tokens suaves.

El modelo resuelve el problema de ejecutar comprension de imagen y texto en dispositivos de borde (moviles Android, portatiles, navegador) con un peso de solo 0,41 GB en cuantizacion int4. Es relevante ahora porque LiteRT-LM, el runtime on-device de Google (nuevo nombre de TensorFlow Lite), permite desplegar el modelo sin conversion manual y con soporte de GPU via WebGPU en Mac y en el navegador.

La ficha se centra en la distribucion `litert-community/LFM2.5-VL-450M`, que incluye archivos int8 e int4, variantes `_v0200` para LiteRT-LM 0.20.0 y un build `int4_fixB` que corrige un fallo conocido de la ruta de vision del runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: backbone de texto LFM2 (16 capas, convoluciones cortas con compuerta + atencion de consulta agrupada) + torre de vision SigLIP2 (12 capas, hidden 768) |
| Parametros totales | 450M (segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinamico (texto, convs, embedding, torre de vision) y int4 blockwise-32 OCTAV (lineales de texto, embedding y lm_head en int8, torre de vision en int8) |
| Idiomas soportados | no disponible |
| Licencia | lfm-open-license-v1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | `.litertlm` (LiteRT-LM) |
| Entrada de imagen | 512x512, 256 tokens suaves, una imagen por prompt |
| Tamano de archivos | int8: 0,56 GB; int4: 0,41 GB |
| Tamano del repo | 7,4 GB |
| Libreria | litert-lm |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo empareja el backbone de texto hibrido LFM2 con una torre de vision SigLIP2. El backbone LFM2 tiene 16 capas que alternan convoluciones cortas con compuerta (gated short-convolutions) y atencion de consulta agrupada (grouped-query attention), con un vocabulario de 64k tokens. La torre de vision SigLIP2 tiene 12 capas y dimension oculta 768. Cada imagen se procesa a 512x512 y se convierte en 256 tokens suaves; el runtime se encarga del redimensionado y solo admite una imagen por prompt.

Un detalle tecnico relevante es que la familia LFM2.5-VL realiza el pixel-unshuffle 2x2 en el adaptador de vision, no en el codificador, mientras que el runtime LiteRT-LM asumia lo contrario. Esto provoca el fallo conocido de la ruta de vision descrito en la model card. El build `LFM2.5-VL-450M_int4_fixB.litertlm` reexporta los dos grafos de vision para mover el pixel-unshuffle al codificador y restaurar el area visible de la imagen.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y comprension de imagen (image-text-to-text).
- Descripcion de imagenes (captioning) y respuesta a preguntas sobre imagenes.
- OCR de sujetos dominantes y preguntas sobre color.
- Preguntas posicionales (localizar, contar, enumerar) solo de forma fiable con el build `int4_fixB`; la model card advierte que el grounding por coordenadas sigue siendo una capacidad reservada al modelo de 3B de la familia.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking o vision adicional (audio, video): no disponible.

## Casos de uso

- Asistente de accesibilidad en movil: el modelo puede describir el contenido de una foto capturada por la camara y responder preguntas en lenguaje natural, con un peso de 0,41 GB en int4 que cabe en cualquier dispositivo Android con LiteRT-LM.
- OCR ligero en el borde: lectura de texto en imagenes (la model card verifica que responde correctamente a "What does the text in this image say?" sobre una foto con la palabra "HELLO"), util para digitalizar carteles o documentos simples sin enviar datos a la nube.
- Clasificacion y filtrado de imagenes en el dispositivo: preguntas de color y descripcion de sujetos dominantes permiten etiquetar fotos localmente antes de subirlas o almacenarlas.
- Demo web interactiva: el modelo se puede ejecutar en el navegador mediante el chat demo de LiteRT-LM con WebGPU, adecuado para prototipos y pruebas de concepto sin infraestructura.
- Pipeline de vision en portatiles Apple Silicon: con `--backend gpu` de litert-lm 0.20.0 sobre WebGPU, el modelo responde a preguntas sobre imagenes adjuntas en un Mac M4 Max, util para herramientas de escritorio.
- Verificacion de calidad de capturas de pantalla: el build `int4_fixB` restaura el area visible completa de la imagen, lo que permite comprobar contenido en la parte inferior de una captura en un flujo de agente de pantalla.
- Extraccion de informacion de imagenes en entornos sin conectividad: al ser on-device, encaja en escenarios de campo o privacidad donde no se puede usar un VLM en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo aporta una medicion cualitativa: en una imagen de 512x512 con 16 bandas horizontales numeradas, el build con grafos de vision originales devuelve una secuencia incorrecta (`1 2 3 4 4 4 1 2 3 3 1 2 2 1 1 2 2 1 1` en lugar de `1 ... 16`), mientras que el build `int4_fixB` devuelve `1 ... 16` en litert-lm 0.16.1, 0.17.0 y 0.19.1.

## Requisitos de hardware

- VRAM/RAM estimada: 0,41 GB para el archivo int4 y 0,56 GB para el int8, mas el overhead del runtime.
- GPU recomendadas: no disponible; la model card solo verifica ejecucion en la GPU de un Mac M4 Max con litert-lm 0.20.0 via WebGPU.
- Cabe en GPU de consumo: si, por tamano; el archivo int4 de 0,41 GB cabe en cualquier dispositivo con al menos 1 GB de memoria libre.
- Opciones de despliegue: LiteRT-LM (CLI `litert-lm run`, version 0.20.0 recomendada para GPU), LiteRT-LM Web chat demo en navegador, y el runtime LiteRT de Android (`com.google.ai.edge.litert:litert`).
- Latencia y throughput: no disponible.
- Notas de ejecucion: litert-lm 0.20.0 desde PyPI requiere Python 3.10 o superior. En GPU hay que usar los archivos `_v0200` con LiteRT-LM 0.20.0; con 0.19.2 en GPU el modelo devuelve texto corrupto sin error. Los archivos `_v0200` no se probaron en telefono. Si `run` termina con bus error (exit status 138) o con `too large for file size`, hay que borrar el archivo incompleto de `~/.litert-lm/cache/huggingface/litert-community/LFM2.5-VL-450M/` y reintentar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| litert-community/LFM2.5-VL-450M | 450M | no disponible | Si (SigLIP2, 512x512, 256 tokens) | lfm-open-license-v1.0 | `.litertlm` | Hugging Face, LiteRT-LM |
| litert-community/LFM2.5-VL-3B | 3B (misma familia) | no disponible | Si | lfm-open-license-v1.0 | `.litertlm` | Hugging Face, LiteRT-LM |
| LiquidAI/LFM2.5-VL-450M | 450M | no disponible | Si | lfm-open-license-v1.0 | safetensors (modelo base) | Hugging Face |

El modelo de 3B de la misma familia conserva el grounding por coordenadas, capacidad que la model card atribuye explicitamente al 3B y no al 450M. No se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- Fallo conocido de la ruta de vision: en archivos con los grafos de vision originales y en litert-lm 0.16.0, 0.17.0 y 0.19.1, solo la cuarta parte superior de la imagen llega al modelo. Las respuestas posicionales (localizar, contar, enumerar, "cual esta abajo") pueden ser incorrectas sin error visible. El build `int4_fixB` lo corrige.
- El grounding por coordenadas no es una capacidad del 450M; queda reservado al 3B de la familia.
- Una sola imagen por prompt y resolucion fija de 512x512 (el runtime redimensiona).
- En GPU con litert-lm 0.19.2, los archivos `_v0200` devuelven texto corrupto sin error y con exit status 0; hay que usar LiteRT-LM 0.20.0.
- Los archivos `_v0200` no se han probado en telefono.
- Descargas incompletas pueden quedar en cache y reutilizarse sin comprobar el tamano, provocando bus error (exit 138) o `too large for file size`.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible.
- Idiomas soportados: no disponible.
- Licencia `lfm-open-license-v1.0`: hay que revisar el archivo LICENSE del repositorio antes de uso comercial; la model card no detalla las restricciones.
- En la demo web, si la carga falla con "Failed to modify graph with delegate", hay que poner Vision en CPU en la seccion Experimental y enviar un mensaje de texto para recargar.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/LFM2.5-VL-450M
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-450M
- Modelo de 3B de la familia: https://huggingface.co/litert-community/LFM2.5-VL-3B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Demo web de chat: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/LFM2.5-VL-450M
- Issue upstream del fallo de vision: https://github.com/google-ai-edge/LiteRT-LM/issues/3246
- Scripts de reexportacion de vision: https://github.com/john-rocky/LiteRT-Models/blob/screen-agent/screen-agent/tools/reexport_vision_unshuffle.py y https://github.com/john-rocky/LiteRT-Models/blob/screen-agent/screen-agent/tools/repack_vision.py
- Medicion de LiteRT en Android: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
