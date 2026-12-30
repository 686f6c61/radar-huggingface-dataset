# litert-community/LFM2.5-VL-1.6B

## Resumen

LFM2.5-VL-1.6B en formato LiteRT-LM es la conversion para inferencia on-device del modelo vision-lenguaje de LiquidAI, realizada por la comunidad litert-community. Empaqueta el vision encoder, el adaptador visual y los metadatos de placeholders de imagen de LFM2 requeridos por el runtime, de modo que una sola pieza (`.litertlm`) ejecuta entrada texto+imagen en movil, Mac o CPU sin necesidad de un servidor.

El modelo pertenece a la familia LFM2.5-VL y se situa como la variante intermedia entre LFM2.5-VL-450M y LFM2.5-VL-3B. La arquitectura base es hibrida con componentes de tipo Liquid (linear attention / SSM) combinados con atencion, segun las etiquetas del repositorio, lo que reduce el coste de memoria frente a transformers densos del mismo tamano. Con 1.6B de parametros totales y cuantizaciones int4 (~1.31 GB) e int8, esta pensado para ejecutarse en GPU de telefono, NPU de telefono y CPU de portatil.

Es relevante ahora porque Google ha renombrado TensorFlow Lite como LiteRT y ha publicado LiteRT-LM como runtime de inferencia para modelos generativos en dispositivo; ademas, el repositorio incluye builds precompiladas AOT para NPU (Snapdragon SM8850, Google Tensor G6) y un demo web ejecutable en navegador. La contrapartida es que la model card documenta un fallo conocido grave en las versiones con grafos de vision "stock": solo llega al modelo el cuarto superior de la imagen, por lo que cualquier pregunta posicional puede responder mal sin error, y es obligatorio usar los ficheros `fixB`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida con componentes Liquid (etiquetas: hybrid, liquid); vision encoder + adaptador visual en el contenedor LiteRT-LM |
| Parametros totales | 1.6B (segun el nombre del modelo; desglose encoder/decoder no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 e int8 (ficheros `_int4`, `_int8`, variantes `_fixB`, `_v0200`, `_int4_fixB_v0200`); builds AOT precompiladas para NPU |
| Idiomas soportados | no disponible |
| Licencia | lfm-open-license-v1.0 (licencia propia "other", no Apache/MIT) |
| Formato de pesos | `.litertlm` (contenedor LiteRT-LM); safetensors/GGUF no disponibles en este repo |
| Tamano del repo | 18.3 GB (varios ficheros y paquetes NPU) |
| Fichero recomendado (GPU Mac/telefono o CPU) | `LFM2.5-VL-1.6B_int4_fixB_v0200.litertlm` (1.31 GB) |
| Runtime requerido | LiteRT-LM 0.20.0 o superior para los ficheros `v0200`; 0.21.0/0.22.0.dev para `int8_fixB` |
| Modelo base | LiquidAI/LFM2.5-VL-1.6B (relacion: quantized) |
| Libreria | litert-lm |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un VLM de 1.6B con una arquitectura descrita por el autor como hibrida y de tipo Liquid, es decir, con capas recurrentes de estado lineal (SSM/linear attention) combinadas con atencion clasica, un patron habitual en la familia LFM2 para reducir el coste de estado KV y facilitar despliegue en dispositivo. En el contenedor LiteRT-LM conviven el vision encoder, un adaptador visual y los metadatos de placeholders de imagen que usa LFM2. La model card indica un detalle tecnico relevante: esta familia realiza el pixel-unshuffle 2x2 en el *adaptador* de vision y no en el encoder, mientras que el runtime asume lo contrario, lo que provoca el fallo de recorte a un cuarto de imagen en los grafos stock.

No hay informacion disponible en el repositorio sobre el numero de tokens de entrenamiento, la composicion del dataset, si hubo fases de RLHF o DPO ni sobre tecnicas como decodificacion especulativa. El trabajo propio de litert-community es la conversion y cuantizacion: una conversion con `litert_torch.convert` sin modificar el modelo coincide con el original hasta 4e-7 en un Galaxy S26 (medido con LiteRT 2.2.0, Android 16, 2026-09-05). Los ficheros `fixB` aplican una correccion del grafo de vision para esquivar el problema anterior; el detalle de la reparacion aparece truncado en la model card disponible.

## Capacidades

- Generacion de texto y respuesta a preguntas sobre imagenes (image-text-to-text) con el vision encoder embebido en el mismo `.litertlm`.
- Descripcion de imagenes (captioning), preguntas de color y OCR sobre sujetos dominantes grandes, segun los casos verificados en la model card (por ejemplo, leer el texto "HELLO" de una foto).
- Entrada multimodal texto+imagen mediante adjuntos en la CLI (`--attachment photo.png`) y en el demo web (boton + en el cuadro de mensaje).
- Ejecucion on-device en GPU de telefono o Mac, CPU y NPU de telefono (Snapdragon SM8850, Google Tensor G6) mediante paquetes AOT precompilados.
- Locatear, contar o enumerar objetos: capacidad **no fiable** en los ficheros con grafos de vision stock; requiere ficheros `fixB`.
- Tool calling / function calling: no disponible.
- Modo de razonamiento o thinking: no disponible.
- Soporte multilingue: no disponible.
- Agentes y razonamiento multi-paso: no disponible.

## Casos de uso

- OCR de letreros y etiquetas en movil: enviar una foto a traves de `litert-lm run --attachment` con el fichero `int4_fixB_v0200` y obtener el texto de la imagen sin conexion. Adecuado porque el modelo cabe en 1.31 GB y el caso de OCR de un sujeto dominante es de los que funcionan incluso con los grafos stock.
- Lectura accesible de documentos para personas con discapacidad visual: descripcion de escenas y lectura de texto en un telefono con NPU Snapdragon SM8850 o Tensor G6 mediante los paquetes AOT, eliminando la dependencia de la nube.
- Asistente de campo sin cobertura: operarios en obra, campo o planta industrial que hacen preguntas sobre fotos de equipos o partes; la inferencia local en CPU/GPU evita enviar imagenes a un servidor por motivos de confidencialidad.
- Demo web y evaluacion rapida: uso del demo de chat de LiteRT-LM en navegador para probar el modelo en minutos con WebGPU, util para equipos que evalúan si el VLM cubre su caso antes de integrar el SDK.
- Integracion en apps Android: el runtime LiteRT se distribuye como `com.google.ai.edge.litert:litert`, por lo que el modelo se empaqueta como activo de la app y se invoca localmente; apto para apps que necesitan clasificar o describir imagenes sin salida a Internet.
- Moderacion o etiquetado previo en dispositivo: prefiltrar imagenes de usuario (captions, comprobacion de texto visible) antes de subirlas a un backend, aprovechando el bajo coste de ejecucion local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta verificaciones cualitativas (OCR de "HELLO", prueba de 512x512 con 16 bandas numeradas que falla en los ficheros stock) y una medida de fidelidad de conversion: error de 4e-7 frente al modelo original en un Galaxy S26.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero int4 ocupa 1.31 GB en disco; en ejecucion se anade el estado de KV y los buffers del vision encoder, cuyo consumo no esta documentado.
- GPU de Mac (M4 Max verificado) o de telefono con `--backend gpu`; en Mac, el backend GPU de litert-lm 0.20.0 desde PyPI usa WebGPU.
- CPU: funciona con `LFM2.5-VL-1.6B_int8_fixB.litertlm` (comprobado con LiteRT-LM 0.21.0 y 0.22.0.dev20261221); el fichero `int4_fixB_v0200` tambien se indica para CPU.
- NPU de telefono: paquetes AOT precompilados para Snapdragon SM8850 y Google Tensor G6.
- Cabe en hardware consumer: si, hay confirmacion en Mac M4 Max y en telefono; no hay datos de latencia ni throughput publicados.
- Despliegue: CLI `litert-lm` (Python 3.10+), SDK Android `com.google.ai.edge.litert:litert`, y demo web sobre WebGPU. vLLM, llama.cpp, Ollama o TGI no aplican a este formato.
- Version de runtime critica: los ficheros `_v0200` requieren LiteRT-LM 0.20.0 o superior; con 0.19.2 en GPU producen texto corrupto con codigo de salida 0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| litert-community/LFM2.5-VL-1.6B | 1.6B | no disponible | `.litertlm` (LiteRT-LM) | lfm-open-license-v1.0 | Variante cuantizada del modelo de LiquidAI; fallo conocido en grafos stock, corregido en `fixB` |
| LiquidAI/LFM2.5-VL-1.6B | 1.6B | no disponible | Pesos originales (formato no detallado) | lfm-open-license-v1.0 | Modelo base sin cuantizar; referencia para GPU/CPU con frameworks PyTorch |
| litert-community/LFM2.5-VL-450M | 450M | no disponible | `.litertlm` | lfm-open-license-v1.0 | Misma familia, variante menor para dispositivos con menos memoria |
| litert-community/LFM2.5-VL-3B | 3B | no disponible | `.litertlm` | lfm-open-license-v1.0 | Misma familia, variante mayor; mayor huella de memoria |

Los datos de contexto y benchmarks de los modelos comparables no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Fallo conocido grave: en los ficheros con grafos de vision stock (`_int8`, `_int4`, `_int4_v0200`), solo el cuarto superior de la imagen llega al modelo; preguntas posicionales (localizar, contar, enumerar) responden mal sin error ni aviso. Usar siempre un fichero `fixB`.
- En la prueba de 16 bandas numeradas, el modelo de 1.6B degenera en lugar de cortar limpiamente la respuesta, lo que complica detectar el fallo.
- Los ficheros `_v0200` no han sido probados en telefono con LiteRT-LM 0.20.0 ni en iOS.
- Con LiteRT-LM 0.19.2 y backend GPU, los ficheros `_v0200` devuelven texto corrupto con codigo de salida 0; hay que fijar 0.20.0 o superior.
- Descargas incompletas: la CLI puede reutilizar un fichero truncado en `~/.litert-lm/cache/huggingface/...` sin comprobar su tamano, provocando un bus error (codigo 138) o el error `too large for file size`; hay que borrar el fichero y reintentar.
- En el demo web, si falla la carga con "Failed to modify graph with delegate", hay que cambiar Vision a CPU en Experimental.
- Licencia lfm-open-license-v1.0: no es una licencia open source estandar, hay que revisar sus terminos de uso comercial antes de producto.
- Contexto e idiomas no documentados; no se conocen capacidades multilingues verificadas.
- Sesgos y tasa de alucinacion no documentados.
- El repositorio pesa 18.3 GB por los multiples ficheros y paquetes NPU; descargar solo el fichero necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/LFM2.5-VL-1.6B
- Fichero recomendado: https://huggingface.co/litert-community/LFM2.5-VL-1.6B/blob/main/LFM2.5-VL-1.6B_int4_fixB_v0200.litertlm
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-1.6B
- Variante menor: https://huggingface.co/litert-community/LFM2.5-VL-450M
- Variante mayor: https://huggingface.co/litert-community/LFM2.5-VL-3B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Incidencia del fallo de vision: https://github.com/google-ai-edge/LiteRT-LM/issues/3246
- Demo web: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/LFM2.5-VL-1.6B
- Medidas de fidelidad de conversion: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
