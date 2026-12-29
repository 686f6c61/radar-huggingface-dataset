# blinkdotwav/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-Basalt

## Resumen

Muse Glimmer 1.5 30B CHiPS Abliterated V2 Basalt es un archivo de pesos en formato NVFP4 preparado para el motor de inferencia local Basalt, desarrollado por el usuario blinkdotwav a partir del finetune de Kujirachan (Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-GGUF), que a su vez deriva del modelo base de Meta Muse Glimmer 1.5 30B (arquitectura densa de 52 capas). El modelo original es multimodal (texto, imagen y vídeo) e incluye soporte de herramientas y un drafter DFlash 2 para decodificación especulativa.

La relevancia de esta conversión es de infraestructura: no cuantiza de nuevo el finetune, sino que reorganiza los pesos NVFP4 existentes al layout de Basalt y los combina con piezas del lanzamiento NVFP4 de Meta (embeddings, visión y drafter). El resultado es un único archivo de 17,98 GiB que permite ejecutar el modelo con ventanas de hasta 1.048.576 tokens en GPU NVIDIA Blackwell (sm_120) con API compatible con OpenAI y Anthropic.

Es un modelo no oficial: no procede de un lanzamiento de Meta, Basalt ni Kujirachan. El autor no ha publicado benchmarks de calidad; las verificaciones realizadas solo validan que los pesos se copiaron correctamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 52 capas de texto (modelo base de Meta) |
| Parametros totales | 30B (indicado en el nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 1.048.576 tokens |
| Tipos de cuantizacion | Texto: NVFP4. Vision: MXFP8, NVFP4 y BF16 (formatos originales de Meta). Drafter: NVFP4 y BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (sujeta ademas a la Muse Glimmer 1.5 Usage Policy de Meta) |
| Formato de pesos | `.basalt` (archivo propio del motor Basalt, 19.307.681.219 bytes / 17,98 GiB) |

## Arquitectura y entrenamiento

El modelo base es Muse Glimmer 1.5 30B de Meta, un transformer denso de 52 capas con capacidades multimodales de texto, imagen y vídeo, soporte de herramientas y un drafter DFlash 2 para decodificación especulativa. El finetune CHiPS Abliterated V2 de Kujirachan modifica el comportamiento del modelo (abliterated: elimina mecanismos de rechazo), pero no se ha documentado en la información disponible el dataset, número de tokens ni procedimiento de entrenamiento (RLHF/DPO) empleados.

Esta conversión de blinkdotwav reorganiza los pesos NVFP4 del finetune GGUF al layout de Basalt sin recuantizar: las 52 capas de texto y la cabeza de salida se copian exactamente en NVFP4, las normas pasan de F32 a BF16 (exacto), y se copian el tokenizer, la plantilla de chat y los valores de sampling. Las filas de algunos pesos de atención se reordenaron al orden original que espera GGUF. La embedding del tokenizador y el módulo de visión se toman del lanzamiento NVFP4 de Meta, al igual que el drafter DFlash 2. Todos los pesos copiados se verificaron contra su origen.

## Capacidades

- Generación de texto con razonamiento configurable mediante el parámetro *reasoning effort* (`low`, `medium`, `high`, `xhigh`).
- Entrada de imágenes y vídeo (pipeline image-text-to-text; el vídeo requiere `--vision dynamic` y las librerías de FFmpeg).
- Soporte de herramientas y function calling.
- Decodificación especulativa mediante el drafter DFlash 2, activado por defecto (`--spec 0` lo desactiva).
- Contexto extenso: hasta 1.048.576 tokens con KV cache en int8.
- API local compatible con OpenAI y Anthropic a través del servidor Basalt.
- Comportamiento abliterated: acepta muchas peticiones que el modelo original rechaza.

## Casos de uso

- Investigación sobre comportamiento de modelos abliterated: comparar respuestas de este finetune frente al modelo base de Meta en condiciones controladas, asumiendo contenido potencialmente dañino conforme al aviso del autor.
- Procesado de documentos extensos: con ventana de hasta 1.048.576 tokens y KV en int8, se puede analizar corpus largos (expedientes, informes, memorias) en una sola pasada sin troceado.
- Interacción con API compatible con OpenAI/Anthropic: el servidor Basalt expone `http://127.0.0.1:8080/v1`, por lo que se puede conectar a clientes existentes cambiando la URL base.
- Prototipado local multimodal en GPUs Blackwell: pruebas de descripción de imágenes y análisis de vídeo con `--vision dynamic` sin depender de servicios en la nube.
- Flujos con tool calling: el modelo base admite herramientas, de modo que se puede integrar en agentes que necesiten invocar funciones locales a través de la API.
- Evaluación de la decodificación especulativa: al incluir el drafter DFlash 2, sirve para medir la ganancia de throughput y la tasa de aceptación de borradores, aunque el autor advierte que el drafter se entrenó para el modelo base y puede acertar menos en el finetune.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que la calidad no se ha medido: las comprobaciones realizadas solo verifican que los pesos se copiaron correctamente. Tampoco se han publicado latencias ni throughput.

## Requisitos de hardware

- GPU NVIDIA Blackwell (sm_120) obligatoria: Basalt solo funciona en Blackwell y el archivo no es compatible con llama.cpp ni otros motores.
- Archivo de 17,98 GiB en NVFP4; la VRAM total estimada no está indicada, pero debe cubrir la carga de pesos más el KV cache en int8 con `--kv int8`.
- Contexto máximo de 1.048.576 tokens: requerirá VRAM adicional proporcional al KV cache; el autor no publica cifras exactas.
- Memoria extraordinaria: no se publicaron datos de consumo para contextos reducidos ni para el producto final.
- Motor de ejecución: Basalt (probado en la versión 0.12.0), con `basalt serve` y flags `--gpu`, `--kv int8`, `--max-context`, `--vision dynamic`, `--spec`, `--port`.
- Para vídeo son necesarias las librerías de FFmpeg.
- Latencia y throughput estimados: no disponibles. El uso del drafter DFlash 2 está pensado para acelerar la generación, pero el autor advierte que su tasa de acierto puede ser menor en este finetune.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Motor compatible |
|---|---|---|---|---|---|
| Este archivo (blinkdotwav) | 30B denso | 1.048.576 tokens | `.basalt` NVFP4 | Apache-2.0 (+ Usage Policy) | Solo Basalt en GPU Blackwell |
| Kujirachan/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-GGUF | 30B denso | No disponible en esta ficha | GGUF | No disponible en esta ficha | Motores GGUF habituales |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 30B denso | No disponible en esta ficha | NVFP4 | Apache-2.0 (+ Usage Policy) | Según la documentación de Meta (no incluida) |
| unsloth/Muse-Glimmer-1.5-30B-GGUF | 30B denso | No disponible en esta ficha | GGUF | No disponible en esta ficha | llama.cpp y compatibles |

La diferencia clave de este archivo no es el modelo subyacente, compartido con las tres referencias anteriores, sino el formato y el motor: solo se ejecuta en Basalt sobre Blackwell.

## Limitaciones y advertencias

- Calidad no evaluada: no hay benchmarks que demuestren el rendimiento del finetune, solo comprobaciones de copia correcta de pesos.
- Comportamiento abliterated: el autor advierte que el modelo cumple muchas peticiones que el original rechaza y puede generar contenido dañino, ofensivo o inexacto. No es apto para despliegue en cara al público sin salvaguardas adicionales.
- Compatibilidad restringida: no funciona con llama.cpp ni otros motores; requiere GPU NVIDIA Blackwell y el motor Basalt.
- Drafter: DFlash 2 se creó para el modelo base de Meta y puede tener menor tasa de acierto en este finetune; afecta solo a la velocidad, ya que cada token propuesto se valida.
- Conversión no oficial: no es un lanzamiento de Meta, Basalt ni Kujirachan; el crédito del finetune corresponde a su creador.
- Licencia: Apache-2.0, pero el uso está además sujeto a la Muse Glimmer 1.5 Usage Policy (`USAGE_POLICY.md` en el checkpoint de Meta).
- Idiomas: no se ha indicado la cobertura lingüística.
- Riesgo de alucinación: no hay datos específicos para este modelo; la naturaleza general del diseño y la ausencia de evaluaciones impiden cuantificarlo.
- La model card del archivo se titula con "V3" pese a que el identificador y la tabla de archivos indican "V2"; conviene verificar antes de usar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/blinkdotwav/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-Basalt
- Finetune base (Kujirachan): https://huggingface.co/Kujirachan/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-GGUF
- Modelo original de Meta (NVFP4): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- GGUF de Unsloth (fuente del drafter): https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Motor Basalt: https://github.com/jesdga95/basalt
