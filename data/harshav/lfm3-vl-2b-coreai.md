# harshav/LFM3-VL-2B-CoreAI

## Resumen

LFM3-VL-2B-CoreAI es una conversión del modelo vision-language LiquidAI/LFM3-VL-2B al formato nativo Apple Core AI (`.aimodel`) para macOS 27 y posteriores. Lo publica el desarrollador harshav (harshav167) y su objetivo es ejecutar inferencia multimodal imagen-texto sobre Apple Silicon sin dependencias de Python, usando directamente el framework CoreAI y Metal. Es, por tanto, un artefacto de despliegue más que un modelo nuevo: los pesos derivan del LFM3-VL-2B original de LiquidAI, fijado a la revisión `23387beda43c60310348e83e25f78f33c3140d3a`.

El modelo base es un vision-language de 2B parámetros con capacidad de razonamiento (genera una secuencia de razonamiento separada mediante etiquetas think) y procesamiento de imágenes en resolución nativa con proporción de aspecto preservada. La conversión incluye dos variantes de cuantización del decodificador (int8 completa y una mezcla int4/int8) más un codificador visual compartido de 397,3 MB, todo empaquetado en un repositorio de 4,8 GB.

Su relevancia es acotada pero clara: ofrece una vía práctica para integrar un VLM de 2B en aplicaciones macOS con Swift 6.2, con latencias medidas sobre un M4 Max (hasta 165,8 tok/s en decodificación y 1.954 tok/s en prefill con la variante int4). No hay información sobre idiomas soportados ni sobre el dataset de entrenamiento original en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (base LiquidAI/LFM3-VL-2B); conversión a formato Apple Core AI `.aimodel` |
| Parametros totales | 2B (modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 block-32 en todas las lineales (variante `gpu-int8-all`); int4 block-32 en MLP w1/w3 con int8 en w2/conv/attn/head (variante `gpu-int4-w13`) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (etiquetada como `other`) |
| Formato de pesos | `.aimodel` (Apple Core AI), con `manifest.json` de variantes; no safetensors ni GGUF |
| Tamano del decodificador | 2.253 MB (int8) / 1.893 MB (int4-w13) |
| Tamano total del bundle | 2.651 MB (int8) / 2.291 MB (int4-w13), incluyendo vision de 397,3 MB |
| Repositorio | 4,8 GB |

## Arquitectura y entrenamiento

La ficha disponible no describe la arquitectura interna del LFM3-VL-2B original más allá de su naturaleza vision-language. La conversión conserva el grafo del modelo base y lo exporta con las herramientas `coreai-torch 0.4.4`, `coreai-opt 0.5.0` y `coreai-core 1.0.0`, eliminando información de depuración y verificando el resultado con `coreai doctor` (0 incidencias en visión y decodificador). El codificador visual se comparte entre ambas variantes del decodificador.

La innovación técnica de esta conversión está en el runtime: un `ComputeStream` de profundidad 3 sobre `CoreAI.framework`, uso de `MTLBuffer` y un pipeline Metal de argmax paralelo con 64 threadgroups. También se separa de forma nativa el flujo de razonamiento (etiquetas think) de la respuesta final, y el preprocesado visual trabaja con RGB crudo preservando la proporción de aspecto nativa. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si el modelo base usó RLHF o DPO.

## Capacidades

- Generación de texto e imagen-texto: responde a prompts que combinan una o varias imágenes con instrucciones textuales.
- Razonamiento explícito: emite una secuencia de razonamiento separada (etiquetas think) que el runtime puede capturar por un callback independiente del texto de respuesta.
- Comprensión visual: descripción de escenas y lectura de texto visible en imágenes (OCR ligero), según el ejemplo de la model card.
- Procesamiento de imagen en resolución nativa con proporción de aspecto preservada (preprocesado RGB crudo).
- Ejecución sin dependencias de Python: todo el pipeline es Swift 6.2 sobre CoreAI y Metal.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Otras modalidades (audio, vídeo): no disponible.

## Casos de uso

- Descripción de imágenes en apps macOS: una aplicación nativa puede cargar una foto con `LFM3VisionPreprocessor` y obtener una descripción textual sin salir del ecosistema Swift, gracias al bundle `.aimodel` y al runtime CoreAI.
- Lectura de texto en capturas y documentos: el modelo puede transcribir texto visible en imágenes (el ejemplo de la model card pide "read any visible text"), útil para digitalizar capturas de pantalla o fotos de documentos en herramientas de escritorio.
- Asistentes de accesibilidad: generar descripciones de imágenes para usuarios con discapacidad visual dentro de apps macOS, con latencia de visión de 57-63 ms por imagen de 384×384 en M4 Max.
- Clasificación y etiquetado de imágenes en lote: con prefill de hasta 1.954 tok/s y decodificación de 165,8 tok/s en la variante int4, es viable procesar lotes moderados de imágenes para etiquetado o moderación de contenido en local.
- Prototipado de funciones multimodales en Swift: el paquete `harshav167/lfm3-coreai` permite integrar el modelo en un proyecto Xcode sin infraestructura de servidores, adecuado para pruebas de concepto y demos.
- Procesamiento de imágenes con privacidad: al ejecutarse íntegramente en el dispositivo (Apple Silicon), encaja en escenarios donde las imágenes no pueden salir del equipo, como datos médicos o documentos internos.
- Extracción de información estructurada de capturas: combinar la lectura de texto visible con el razonamiento del modelo para extraer campos de facturas o formularios fotografiados, siempre con validación humana.

## Benchmarks y rendimiento

Los datos disponibles son mediciones del runtime de conversión sobre Apple M4 Max (64 GB de memoria unificada, macOS 27.3 Beta 2, Xcode 27.3 Beta 2), comparadas contra un oráculo PyTorch float32 en CPU del modelo original.

| Metrica | `gpu-int8-all` | `gpu-int4-w13` |
|---|---|---|
| Carga en caliente | 1,15 s | 1,04 s |
| Prefill (256 tokens) | 1.770 tok/s | 1.954 tok/s |
| Decodificación (depth-3 GPU) | 145,1 tok/s (con razonamiento) / 130,2 tok/s | 165,8 tok/s (6,03 ms/token) |
| Visión (384×384) | 63,3 ms | 56,7 ms |
| Similitud coseno de visión | 0,999993 | 0,999993 |
| Top-1 del decodificador | 3/3 (100%) | 3/3 (100%) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las cifras anteriores miden fidelidad de la conversión y velocidad, no capacidad del modelo.

## Requisitos de hardware

- Plataforma: macOS 27 o superior y Apple Silicon; el runtime usa `CoreAI.framework` y Metal, por lo que no funciona en Intel ni en otras plataformas.
- Memoria: el bundle ocupa 2.291 MB (int4) o 2.651 MB (int8) en disco; en memoria unificada se necesita espacio para pesos más buffers de activación, aunque no se especifica el pico exacto.
- GPU recomendadas: las mediciones se hicieron en M4 Max de 64 GB. No hay datos para M1, M2, M3, M4 base, Pro o Ultra; el rendimiento en chips con menos núcleos GPU será previsiblemente inferior.
- Cabe en equipos consumer Apple Silicon: sí, dado el tamaño de 2-2,6 GB, siempre que el chip soporte macOS 27 y tenga memoria unificada suficiente.
- Despliegue: exclusivamente mediante el runtime Swift `harshav167/lfm3-coreai` y el framework CoreAI; no hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1,04-1,15 s de carga en caliente, 1.770-1.954 tok/s de prefill, 130-166 tok/s de decodificación y 57-63 ms por imagen de 384×384 en M4 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B-CoreAI (esta ficha) | 2B | no disponible | `.aimodel`, macOS 27+ Apple Silicon | LFM Open License v1.0 | Hugging Face, runtime Swift propio |
| LiquidAI/LFM3-VL-2B (base) | 2B | no disponible | safetensors, PyTorch | LFM Open License v1.0 | Hugging Face |
| Otros VLM de ~2B | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye datos de rendimiento del modelo base ni de alternativas comparables, por lo que no es posible establecer una comparación de calidad. La diferencia principal frente al modelo base es el formato de despliegue: esta conversión solo corre en macOS 27+ sobre Apple Silicon, mientras que el original es portable a otros stacks.

## Limitaciones y advertencias

- Solo macOS 27+ y Apple Silicon: no hay versión para Linux, Windows, CUDA ni CPU x86; el formato `.aimodel` es propietario del ecosistema Core AI.
- Dependencia de un runtime de terceros: el código Swift (`harshav167/lfm3-coreai`) lo mantiene un autor individual, no LiquidAI, con el riesgo de mantenimiento que ello implica.
- Licencia LFM Open License v1.0: es una licencia propia etiquetada como `other`; conviene revisar sus términos antes de uso comercial, ya que puede imponer restricciones adicionales a las de una licencia permisiva estándar.
- Idiomas soportados no documentados: no se puede asumir buen rendimiento en castellano ni en otros idiomas sin evaluación previa.
- Longitud de contexto no documentada: no se puede planificar el uso con documentos o conversaciones largas sin medirla.
- Riesgo de alucinación: inherente a los modelos generativos; en tareas de lectura de texto en imágenes (OCR) conviene validar la salida, especialmente con imágenes de baja calidad.
- Sesgos: no se documenta ninguna evaluación de sesgos del modelo base ni de la conversión.
- Madurez: el repositorio tiene 6 descargas y 0 likes, y las mediciones se hicieron sobre versiones beta de macOS y Xcode; la estabilidad en producción no está contrastada.
- Cuantización: las variantes int8 e int4 pierden fidelidad frente al original en float32; aunque la similitud reportada es alta (0,999993 en visión y 3/3 en top-1 del decodificador), la muestra es muy pequeña.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/harshav/LFM3-VL-2B-CoreAI
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Repositorio del runtime Swift: https://github.com/harshav167/lfm3-coreai
- Revisión fijada del modelo base: `23387beda43c60310348e83e25f78f33c3140d3a`
- Licencia: archivo `LICENSE` del repositorio de Hugging Face (LFM Open License v1.0)
