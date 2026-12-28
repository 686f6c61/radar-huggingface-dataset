# mlboydaisuke/sam3-CoreAI-official

## Resumen

SAM 3 (Segment Anything Model 3) es un modelo de segmentacion de imagenes promptable desarrollado por Meta. Este repositorio concreto, `mlboydaisuke/sam3-CoreAI-official`, es una exportacion oficial a formato `.aimodel` de Apple Core AI, el runtime de ML on-device de iOS 27 y macOS 27 que sustituye a Core ML. El bundle ha sido generado con la receta sin modificar del repositorio `apple/coreai-models` y ejecuta la variante de segmentacion con prompt de imagen y texto.

La relevancia de este artefacto es practica: permite desplegar SAM 3 en dispositivos Apple sin entorno de conversion, con hashes SHA-256 publicados y metricas medidas por el autor. Sobre una imagen COCO de 640x480 redimensionada internamente a 1008x1008, el bundle float16 ejecuta la inferencia en 0,55 s en un M4 Max y devuelve dos mascaras de alta confianza (scores 0,97 y 0,96) para el prompt `cat`.

El bundle ocupa unos 3,3 GB en el repositorio (pesos float16 de aproximadamente 1,5 GB), se publica bajo la SAM License de Meta heredada del checkpoint base `facebook/sam3`, y esta pensado para ejecutarse mediante `CoreAIImageSegmenter` en macOS e iOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base: facebook/sam3; bundle exportado como grafo `.aimodel` para Core AI) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (modelo de segmentacion de imagenes; resolucion interna 1008x1008) |
| Tipos de cuantizacion | Float16 (publicado) y float32 (reproducible con `--dtype float32`) |
| Idiomas soportados | No disponibles (prompts de texto en lenguaje natural; lista de idiomas no documentada) |
| Licencia | SAM License (Meta), heredada de facebook/sam3 |
| Formato de pesos | `.aimodel` (bundle Core AI: `main.mlirb` + `main.hash` + `metadata.json`), tokenizer CLIP en `tokenizer/` |

## Arquitectura y entrenamiento

El bundle es una conversion de formato de los pesos de `facebook/sam3`, obtenida con la receta `models/sam3/export.py` de `apple/coreai-models` sin modificaciones. SAM 3 es un modelo de segmentacion unificado y promptable: recibe una imagen y un prompt de texto (o de otro tipo, segun la variante) y devuelve mascaras de instancia, cajas delimitadoras y scores por instancia, en modo open-vocabulary sin lista fija de clases. El autor no detalla la arquitectura interna (tipo de backbone, mecanismo de fusion texto-imagen, etc.) en la informacion disponible.

El proceso de exportacion se ejecuto en macOS 27.0 beta y Xcode 27.0 beta, con `coreai-core 1.0.0b1` (el `metadata.json` del `.aimodel` indica `1.0.0b2`), `coreai-torch 0.4.0` y `transformers 5.x`. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF/DPO para el modelo base.

## Capacidades

- Segmentacion de imagenes promptable con prompt de texto open-vocabulary (por ejemplo, `cat`, `the red car`).
- Devuelve mascaras de instancia, cajas delimitadoras y scores por instancia.
- Filtrado por umbral de confianza (las consultas espurias caen por debajo de 0,5 en la prueba publicada).
- Ejecucion on-device en Apple Silicon mediante el runtime Core AI (GPU o Neural Engine).
- Integracion por API Swift (`CoreAIImageSegmenter.ImageSegmenter.segment(image:prompt:)`).
- Compilacion AOT para iOS con `xcrun coreai-build compile --platform iOS --architecture h18p`.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni audio.

## Casos de uso

- Edicion fotografica en apps de macOS e iOS: el modelo segmenta objetos a partir de una frase escrita por el usuario y devuelve mascaras listas para aplicar recortes o fondos, con inferencia de 0,55 s en M4 Max.
- Herramientas de anotacion de datasets: generar mascaras de instancia y cajas automaticamente a partir de prompts de texto para acelerar el etiquetado de imagenes en pipelines de vision por computador.
- Busqueda visual por descripcion: combinar el prompt de texto con la segmentacion para localizar y aislar objetos concretos en galerias de imagenes sin entrenar un detector especifico.
- Procesamiento en el dispositivo con privacidad: al ejecutarse en Core AI sobre GPU o Neural Engine, las imagenes no salen del dispositivo, lo que encaja en apps medicas, documentales o corporativas.
- Automatizacion de flujos en macOS: usar el CLI `image-segmenter` dentro de scripts o atajos para segmentar lotes de imagenes con prompts predefinidos.
- Prototipado de apps Swift: el sample app CoreAISegment (macOS + iOS) permite validar la segmentacion por texto antes de integrar el bundle en una app propia.
- Vision por computador en dispositivos iOS: compilar el bundle AOT para h18p (iPhone 17 Pro) y ejecutar la segmentacion local en apps moviles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor si publica metricas de inferencia y fidelidad del bundle:

| Metrica | Valor |
|---|---|
| Inferencia en caliente (incluye pre/post-procesado), M4 Max | 0,55 s |
| Imagen de prueba | COCO dos gatos, 640x480 (redimensionada internamente a 1008x1008) |
| Prompt | `cat` |
| Salida | 2 mascaras de instancia con scores 0,97 y 0,96 |
| Diferencia float16 vs float32 (top-2 scores) | <= 1e-4 (0,9746 vs 0,9747; 0,9646 vs 0,9645) |
| Diferencia float16 vs float32 (cajas) | <= 1 px |
| Diferencia float16 vs float32 (pixeles de primer plano top-3) | Identica |

## Requisitos de hardware

- VRAM/almacenamiento: bundle float16 de aproximadamente 1,5 GB de pesos (`main.mlirb`) y 3,3 GB de repositorio completo.
- GPU recomendadas: Apple Silicon con runtime Core AI; el autor mide en M4 Max.
- Compatibilidad consumer: si, en equipos Apple Silicon con macOS 27; en iPhone 17 Pro (h18p) requiere compilacion AOT previa del bundle.
- Opciones de despliegue: runtime Core AI via CLI `image-segmenter` de `apple/coreai-models`, API Swift `CoreAIImageSegmenter` y sample app CoreAISegment. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este formato).
- Latencia: 0,55 s por imagen en M4 Max con float16 (caliente, incluyendo pre/post-procesado). No se publica throughput por lote.
- Fidelidad: float16 es la version distribuida; float32 se reproduce con `--dtype float32` sin perdida apreciable de precision (<= 1e-4 en scores, <= 1 px en cajas).

## Comparativa con modelos similares

| Modelo | Formato | Tarea | Licencia | Disponibilidad | Rendimiento publicado |
|---|---|---|---|---|---|
| sam3-CoreAI-official (este bundle) | `.aimodel` (Core AI) | Segmentacion promptable imagen+texto | SAM License | Hugging Face (este repo) | 0,55 s en M4 Max; scores 0,97/0,96 en la prueba publicada |
| facebook/sam3 | Checkpoint PyTorch original | Segmentacion promptable | SAM License | Hugging Face (gated) | No disponible en la informacion proporcionada |
| Otros bundles de Core AI Model Zoo | `.aimodel` | Diversas tareas | Variable segun modelo base | Hugging Face (coleccion mlboydaisuke) | No disponible |

No se dispone de datos comparativos frente a otros segmentadores (SAM 1, SAM 2, DINO/SAM combinaciones) en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint base `facebook/sam3` esta restringido (gated): es necesario aceptar la SAM License y autenticarse con `hf auth login` para reproducir la exportacion.
- La SAM License de Meta impone condiciones que deben revisarse antes de uso comercial; el bundle hereda esa licencia por ser una conversion de formato de los mismos pesos.
- El `.aimodel` es un artefacto de build dependiente de la cadena de herramientas y del sistema operativo: los numeros medidos corresponden a una version anterior del archivo, mientras que los SHA-256 publicados son de los ficheros actuales.
- La inferencia se ha medido en un unico dispositivo (M4 Max) y con una unica imagen; no hay datos de latencia en otros chips ni de robustez en dominios distintos.
- Los prompts de texto estan en lenguaje natural; no se documenta la lista de idiomas soportados ni su calidad fuera del ingles.
- No hay informacion publicada sobre sesgos, tasas de alucinacion ni comportamiento del modelo fuera de la tarea de segmentacion.
- En iOS es obligatorio compilar AOT con `xcrun coreai-build compile` antes de usar el bundle en dispositivo; hacerlo en runtime no es una opcion documentada.
- El repositorio apunta a un modelo en desarrollo (macOS 27 beta, Xcode 27 beta, `coreai-core` en version beta), por lo que pueden producirse cambios de compatibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/sam3-CoreAI-official
- Modelo base (gated): https://huggingface.co/facebook/sam3
- Licencia SAM: https://huggingface.co/facebook/sam3/blob/main/LICENSE
- Recetas de exportacion oficiales de Apple: https://github.com/apple/coreai-models
- Core AI Model Zoo (repositorio del autor): https://github.com/john-rocky/coreai-model-zoo
- Sample app CoreAISegment: https://github.com/john-rocky/coreai-model-zoo/tree/main/apps/CoreAISegment
- Coleccion Core AI Model Zoo en Hugging Face: https://huggingface.co/collections/mlboydaisuke/core-ai-model-zoo-6a7ff330f753e8dcae04671a
- Peticiones de modelos on-device: https://github.com/john-rocky/on-device-requests
- Benchmark de LLM en Apple Silicon (referencia): https://github.com/john-rocky/apple-silicon-llm-bench
- Leaderboard DeviceMark: https://devicemark.github.io/
