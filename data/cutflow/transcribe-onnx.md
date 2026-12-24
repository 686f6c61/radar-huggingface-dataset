# cutflow/transcribe-onnx

## Resumen

`cutflow/transcribe-onnx` es la conversión a formato ONNX del modelo de reconocimiento automático del habla `CohereLabs/cohere-transcribe-2.0` de CohereLabs, publicada por el proyecto cutflow el 19 de diciembre de 2026 y actualizada el 23 de diciembre del mismo año. El repositorio no contiene un modelo nuevo, sino los pesos del modelo base reempaquetados en dos variantes de precisión (fp16 para GPU y mixta para CPU) junto con el archivo auxiliar `tables.json`, con el objetivo de integrarlo en el editor de vídeo CUTFLOW.

El problema que resuelve es la transcripción de audio a texto dentro de una aplicación de escritorio de edición de vídeo, donde el formato ONNX permite ejecutar inferencia con DirectML en Windows o en CPU sin depender de PyTorch. Es relevante ahora porque el modelo base se ha cuantizado y troceado en varios archivos para reducir el consumo de memoria y facilitar su distribución, algo crítico en aplicaciones cliente con 7,7 GB de peso total en el repositorio.

La ficha se basa únicamente en la información pública del repositorio de Hugging Face y de su model card; no se dispone de documentación adicional sobre arquitectura, datos de entrenamiento ni evaluaciones del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de reconocimiento automático del habla, CohereLabs/cohere-transcribe-2.0) |
| Parametros totales | no disponible (repositorio de 7,7 GB en fp16/mixto; no se indica el recuento) |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (GPU, DirectML) y mixta (CPU), segun las carpetas `onnx/fp16` y `onnx/mixed` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (varios archivos por carpeta); archivo auxiliar `tables.json` requerido por ambas variantes |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del modelo base `CohereLabs/cohere-transcribe-2.0`: la model card del repositorio solo indica que se trata de un modelo de reconocimiento automático del habla (pipeline `automatic-speech-recognition`) y que sus pesos originales se han convertido a ONNX, divididos en varios archivos y almacenados en fp16 o en precisión mixta. No se publican datos sobre número de parámetros, tipo de red (encoder-decoder, transformer, híbrido), longitud de contexto de audio, composición del dataset de entrenamiento ni técnicas de ajuste como RLHF o DPO.

La única innovación documentada del repositorio es el empaquetado para despliegue en cliente: la separación en carpetas por precisión permite una variante para GPU con DirectML (requiere unos 6 GB de memoria de vídeo o más) y otra para CPU, con el archivo `tables.json` como dependencia común. No se mencionan técnicas de decodificación especulativa, atención lineal ni compresión adicional de las ya descritas.

## Capacidades

- Reconocimiento automático del habla (voz a texto) como tarea principal, según el tag y el pipeline declarados.
- Inferencia en GPU mediante DirectML en Windows con la variante `onnx/fp16` (a partir de ~6 GB de VRAM).
- Inferencia en CPU con la variante `onnx/mixed`, orientada a equipos sin GPU dedicada.
- Uso previsto como componente de transcripción dentro del editor de vídeo CUTFLOW.
- Soporte de tool calling, agentes, visión, audio además del ASR, modo de razonamiento, capacidades multilingües concretas: no disponibles en la información proporcionada.

## Casos de uso

- Subtitulado automático en el editor de vídeo CUTFLOW: el modelo se integra como paso de transcripción previa a la generación de subtítulos, ejecutándose en GPU con la variante fp16 en equipos con al menos 6 GB de VRAM.
- Transcripción de entrevistas y podcast en equipos de escritorio sin GPU: la variante `onnx/mixed` se ejecuta en CPU para procesar grabaciones largas en segundo plano.
- Edición basada en texto (text-based editing): al disponer de la transcripción, el editor puede permitir cortes y eliminaciones sincronizadas con la línea de tiempo del audio.
- Búsqueda de contenido por palabras clave en archivos de vídeo: la transcripción indexada permite localizar fragmentos por términos hablados.
- Accesibilidad y cumplimiento de subtítulos obligatorios en plataformas: la transcripción automática genera borradores de subtítulos revisables antes de publicar.
- Integración en aplicaciones de escritorio multiplataforma mediante runtime de ONNX Runtime con DirectML, evitando dependencias de PyTorch en el instalador del cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Variante `onnx/fp16`: orientada a GPU con DirectML y, según la model card, aproximadamente 6 GB de memoria de vídeo o más.
- Variante `onnx/mixed`: orientada a ejecución en CPU; no se especifica la RAM necesaria.
- Repositorio completo: 7,7 GB en disco para ambas variantes más `tables.json`.
- GPU compatibles: no disponible (la documentación solo cita DirectML, sin modelos concretos como RTX 4090, A100 o H100).
- Opciones de despliegue: ONNX Runtime como runtime de inferencia; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Licencia | Tamaño | Idiomas | Contexto | Notas |
|---|---|---|---|---|---|---|
| cutflow/transcribe-onnx | ONNX (fp16 y mixto) | Apache 2.0 | 7,7 GB en repositorio | no disponible | no disponible | Derivado cuantizado y troceado de CohereLabs/cohere-transcribe-2.0 |
| CohereLabs/cohere-transcribe-2.0 | pesos originales (no especificado) | Apache 2.0 (heredada en el derivado) | no disponible | no disponible | no disponible | Modelo base del que se convierte el ONNX |
| Otros modelos ASR | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Es un repositorio derivado: cualquier limitación del modelo base `CohereLabs/cohere-transcribe-2.0` (idiomas, sesgos, alucinaciones en audio ruidoso) se hereda, y no está documentada aquí.
- No se publican datos sobre idiomas soportados, calidad de transcripción ni manejo de audio ruidoso o multihablante.
- El repositorio tiene 0 descargas y 1 like; no hay evidencia de uso en producción más allá de su propósito declarado para CUTFLOW.
- La variante fp16 requiere unos 6 GB de VRAM, por lo que equipos con GPU de menos memoria deben usar la variación en CPU, con latencia presumiblemente mayor (no medida).
- Las dos variantes dependen del archivo auxiliar `tables.json`; su omisión rompe la inferencia.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene conservar `LICENSE` y `NOTICE` del repositorio al redistribuir.
- No existe documentación sobre latencia, throughput o precisión de la conversión ONNX respecto al modelo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cutflow/transcribe-onnx
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
