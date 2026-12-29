# mlboydaisuke/Florence-2-base-ExecuTorch

## Resumen

Florence-2-base-ExecuTorch es una exportación a formato ExecuTorch (`.pte`) del modelo Florence-2-base de Microsoft, realizada por el usuario mlboydaisuke. Florence-2 es un modelo multimodal de tipo image-text-to-text que resuelve múltiples tareas de visión por computador mediante un único conjunto de pesos, seleccionando la tarea a través del prompt recibido: captioning, detección de objetos, OCR, region proposal, grounding de frases y detección open-vocabulary.

La particularidad de esta versión es que está optimizada para inferencia on-device mediante XNNPACK (CPU genérica) y Core ML (iOS), con los pesos divididos en tres artefactos `.pte` independientes (torre de visión, encoder de texto y decoder). El modelo tiene 0,23 mil millones de parámetros y procesa imágenes de 768x768 píxeles. El repositorio ocupa 2,6 GB e incluye variantes en fp32, int8 y Core ML, lo que permite intercambiar precisión sin cambiar el código de inferencia.

Su relevancia actual radica en que demuestra un patrón de despliegue de un VLM en dispositivos móviles con una huella de 543-574 MB en las configuraciones cuantizadas, sin dependencias de servidor y con latencias del orden de 0,14 s por caption en Core ML sobre Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal encoder-decoder (vision tower + text encoder + text decoder), exportado a ExecuTorch |
| Parametros totales | 0,23 B (230 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de decoder fija de 128 tokens; prompt de texto con padding a 32 tokens; 577 tokens de imagen concatenados internamente |
| Tipos de cuantizacion | fp32, int8 (cuantizacion dinamica), fp16 (vision), Core ML |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.pte` (ExecuTorch), tensores fp32 en la interfaz |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Florence-2-base de Microsoft: una torre de visión (encoder de imagen) que procesa la entrada de 768x768 píxeles y produce 577 tokens visuales de dimensión 768, un encoder de texto que combina los features visuales con los embeddings del prompt, y un decoder autorregresivo que genera la respuesta token a token. La exportación a ExecuTorch divide el modelo en tres grafos estáticos: el vision tower y el encoder se ejecutan una vez por imagen, mientras que el decoder se ejecuta una vez por cada token generado.

La innovación técnica de esta exportación es que la concatenación de los 577 tokens de imagen se realiza dentro del grafo del encoder, en lugar de dispersar los features en posiciones placeholder con una máscara dependiente de los datos. Además, el decoder es un grafo estático sobre una ventana fija de 128 tokens sin KV cache, lo que simplifica el despliegue on-device a costa de recomputar el contexto en cada paso. Los datos de entrenamiento originales de Florence-2-base (número de tokens, composición del dataset, uso de RLHF) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto descriptivo a partir de imágenes: captioning simple (`<CAPTION>`), detallado (`<DETAILED_CAPTION>`) y en párrafo (`<MORE_DETAILED_CAPTION>`).
- Detección de objetos con nombre de categoría (`<OD>`) y dense region caption (`<DENSE_REGION_CAPTION>`).
- Propuesta de regiones (`<REGION_PROPOSAL>`).
- OCR de texto en imagen (`<OCR>`) y OCR con regiones (`<OCR_WITH_REGION>`).
- Grounding de frases sobre un caption (`<CAPTION_TO_PHRASE_GROUNDING>`).
- Detección open-vocabulary a partir de una frase libre (`<OPEN_VOCABULARY_DETECTION>`).
- Selección de tarea mediante tokens de tarea que el procesador expande a una frase en lenguaje natural antes de tokenizar.
- Decodificación greedy con ban de 3-gramas (`no_repeat_ngram_size: 3`) para evitar repeticiones, requerido por el `generation_config.json` del modelo.
- Inferencia on-device en CPU (XNNPACK) y en iOS (Core ML), sin servidor.
- No dispone de soporte documentado de tool calling, agentes, modo thinking, audio ni decodificación especulativa.

## Casos de uso

- Escaneo de documentos en móvil: el modelo puede ejecutar `<OCR>` y `<OCR_WITH_REGION>` directamente en el dispositivo con el conjunto int8 (574 MB totales), extrayendo texto y regiones sin enviar imágenes a un servidor.
- Descripción automática de imágenes en apps de accesibilidad: con `<DETAILED_CAPTION>` y latencias de 0,14 s en Core ML, se puede generar una descripción hablada para usuarios con discapacidad visual en tiempo casi real.
- Moderación de contenido en el dispositivo: la detección de objetos (`<OD>`) y la captioning permiten clasificar imágenes antes de subirlas, con la ventaja de privacidad de no salir del terminal.
- Inventario y reconocimiento open-vocabulary en tienda: `<OPEN_VOCABULARY_DETECTION>` con una frase como prompt permite localizar productos concretos especificados por el usuario sin reentrenar el modelo.
- Anotación y etiquetado de datasets de imagen: `<REGION_PROPOSAL>` y `<DENSE_REGION_CAPTION>` generan propuestas y descripciones automáticas que aceleran la curación de datasets de visión para entrenamiento posterior.
- Grounding de acciones en interfaces multimodales: `<CAPTION_TO_PHRASE_GROUNDING>` permite asociar frases de una instrucción a regiones de la pantalla, útil como módulo de percepción en agentes de automación de UI sobre iOS.
- Pipelines de análisis documental offline: el export permite procesar facturas o formularios en dispositivos sin conectividad, combinando OCR con detección de regiones para extraer campos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card sí incluye métricas de fidelidad numérica frente al modelo eager fp32 y tiempos de ejecución en Mac arm64 (mediana de 10 ejecuciones):

| Parte | Build | Tamaño (MB) | Correlación vs fp32 eager | Latencia Mac (ms) |
|---|---|---|---|---|
| Vision | XNNPACK fp32 | 365,7 | 1,000000 | 360,0 |
| Vision | XNNPACK int8 | 112,5 | 0,998901 | 334,7 |
| Vision | XNNPACK fp16 | 196,2 | 0,999946 | 1034,5 |
| Vision | Core ML (iOS) | 185,1 | 0,998304 | 59,7 |
| Encoder | XNNPACK fp32 | 331,0 | 1,000000 | 51,0 |
| Encoder | XNNPACK int8 | 203,8 | 0,999534 | 44,3 |
| Encoder | Core ML (iOS) | 165,1 | 0,999993 | 13,9 |
| Decoder | XNNPACK fp32 | 545,5 | 1,000000 | 35,7 |
| Decoder | XNNPACK int8 | 257,9 | 0,999470 | 33,1 |
| Decoder | Core ML (iOS) | 193,0 | 0,999995 | 4,7 |

Totales por conjunto: 1242 MB en fp32, 574 MB en int8 y 543 MB en Core ML. Un caption de 15 tokens cuesta 0,95 s en fp32 XNNPACK, 0,88 s en int8 XNNPACK y 0,14 s en Core ML sobre Mac arm64.

## Requisitos de hardware

- VRAM/RAM estimada: 543 MB (conjunto Core ML), 574 MB (conjunto int8), 1242 MB (conjunto fp32), como tamaño de pesos en disco; la memoria de trabajo en inferencia no se detalla.
- GPU recomendadas: no se documentan GPU dedicadas; los builds disponibles son XNNPACK (CPU genérica, Android/Linux/macOS) y Core ML (Apple Silicon, iOS).
- Cabe en dispositivos consumer: sí, por su tamaño sub-gigabyte en int8 y Core ML; los tiempos de referencia son Mac arm64, no de teléfono.
- Opciones de despliegue: runtime de ExecuTorch con backends XNNPACK y Core ML; no hay builds GGUF, llama.cpp, vLLM, TGI ni Ollama para este export.
- Latencia y throughput estimados: en Mac arm64, un caption de 15 tokens tarda 0,95 s (fp32 XNNPACK), 0,88 s (int8 XNNPACK) y 0,14 s (Core ML); el decoder tiene ventana fija de 128 tokens, por lo que el coste por paso es constante.
- El int8 es la opción recomendada en Android: menor tamaño que fp32 (más de la mitad) y sin penalización de velocidad, aunque los embeddings de tokens (51328x768, 158 MB en fp32) no se cuantizan.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Florence-2-base-ExecuTorch (este) | 0,23 B | Decoder 128 tokens; 577 tokens de imagen | `.pte` (ExecuTorch, XNNPACK, Core ML) | MIT | Hugging Face, 236 descargas |
| microsoft/Florence-2-base | 0,23 B | No especificado | Safetensors (PyTorch) | MIT | Hugging Face, modelo base |
| Florence-2-large | No disponible | Decoder con ventana distinta; requiere ban de 3-gramas | PyTorch | MIT | Hugging Face y referenciado en la model card |

La comparativa se limita al modelo base y a su versión large, ambos de la misma familia, dado que la información proporcionada no incluye otros VLMs on-device comparables.

## Limitaciones y advertencias

- El decoder usa una ventana fija de 128 tokens y greedy decoding sin KV cache: las salidas largas verosímiles, como dense captions o listas de objetos extensas, pueden truncarse o degradarse.
- El ban de 3-gramas (`no_repeat_ngram_size: 3`) debe implementarse explícitamente: en Florence-2-large el decoder devuelve el token de inicio repetidamente sin ese ban, y la model card advierte que funciona en este base "por suerte, no por contrato".
- El int8 es cuantización dinámica aplicada a capas lineales; los embeddings de tokens permanecen en fp32, por lo que el decoder solo reduce a la mitad y no a la cuarta parte.
- La correlación frente a fp32 eager baja a 0,998304 en vision Core ML y 0,998901 en vision int8: pequeños errores numéricos pueden afectar a salidas sensibles como coordenadas de detección.
- Idiomas soportados no disponibles en la información: el comportamiento multilingüe, especialmente en OCR de alfabetos no latinos, no está documentado.
- No hay soporte documentado de tool calling, agentes ni thinking mode; el modelo es fundamentalmente de percepción y descripción.
- La licencia MIT permite uso comercial, pero la atribución y la documentación del modelo base de Microsoft deben mantenerse al redistribuir.
- Los tiempos publicados son en Mac arm64 y no representan el rendimiento real en móviles Android o iOS, que debe medirse en el dispositivo objetivo.
- Riesgo de alucinación en descripciones detalladas y en open-vocabulary detection cuando la frase solicitada no está presente en la imagen; se recomienda umbralizar o verificar las regiones devueltas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/Florence-2-base-ExecuTorch
- Modelo base: https://huggingface.co/microsoft/Florence-2-base
- Documentación de ExecuTorch: no disponible en la información proporcionada.
- Paper de Florence-2: no disponible en la información proporcionada.
