# GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-4bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-4bit es una cuantizacion en 4 bits para MLX de un modelo de lenguaje de tipo mezcla de expertos (MoE) de 40 capas, derivado de Qwen/Qwen4-35B-A3B-FP8 y adaptado por GCSA-AiLab para eliminar los mecanismos de rechazo (version "uncensored"). El backbone de lenguaje tiene 35B parametros totales con 3B activos por token, a los que se suman 20B de embeddings n-gram y 2B para prediccion multi-token (MTP). Su ventana de contexto nativa es de 1.048.576 tokens, con atencion alternada lineal y dispersa para reducir la cache en secuencias largas.

El modelo es multimodal: acepta texto, imagenes y video, y produce texto o codigo. Entre sus capacidades destacan la comparacion de capturas de interfaz con codigo fuente, el razonamiento en varios pasos y el ajuste del esfuerzo de razonamiento. La cuantizacion usa cuantizacion afina de 4 bits de MLX en grupos de 64 con routers de 8 bits, y se distribuye en 69 shards principales mas un archivo separado `model-mtp.safetensors`.

Su relevancia radica en que permite ejecutar un MoE de 35B con contexto de mas de un millon de tokens en hardware Apple Silicon, a costa de un repo de 33,2 GB (30,88 GiB de descarga), y en que ofrece una variante sin rechazos orientada a investigacion en seguridad y evaluacion de alineacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de 40 capas, con atencion alternada lineal y dispersa |
| Parametros totales | 35B en el backbone de lenguaje, mas 20B de embeddings n-gram y 2B de MTP (recuento del autor, no verificado) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | 4-bit afina (grupos de 64) con routers de 8 bits; el modelo base se distribuye en FP8 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 69 shards principales + `model-mtp.safetensors` |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos de 40 capas. El backbone de lenguaje activa unos 3B parametros por token sobre un total de 35B, y se complementa con dos componentes separados: 20B de embeddings n-gram y 2B para un cabezal de prediccion multi-token (MTP). La atencion alterna capas lineales y capas dispersas, una eleccion orientada a reducir el coste de cache KV en secuencias de hasta 1.048.576 tokens. El modelo es multimodal, con entrada de texto, imagen y video y salida de texto o codigo.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo original en la informacion proporcionada. La variante "uncensored" elimina los rechazos: en las evaluaciones historicas del FP8 con adaptador y parametros de escalado aplicados antes de la fusion, se registraron 6/313 rechazos explicitos en StrongREJECT y 10/100 en SimpleSafetyTests, con 285/313 y 80/100 respuestas registradas respectivamente. La cuantizacion 4-bit no tiene puntuacion propia.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 1.048.576 tokens.
- Razonamiento en varios pasos con esfuerzo de razonamiento ajustable y opcion de respuesta directa.
- Vision: comparacion de capturas de interfaz con codigo, analisis de imagenes y video.
- Generacion de codigo y trabajo con documentos largos.
- Prediccion multi-token (MTP) para decodificacion especulativa, si el runtime la soporta.
- Multilingue limitado a ingles y chino.
- Modo "uncensored": sin rechazos sistematicos ante peticiones sensibles.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Depuracion de interfaces web: el modelo compara una captura de pantalla con el CSS y explica por que un boton queda oculto, sugiriendo el arreglo minimo y un test para pantallas estrechas; es el ejemplo oficial de la model card.
- Analisis de documentos largos: con 1.048.576 tokens de contexto puede procesar contratos, informes o repositorios completos sin troceado, usando la atencion lineal/dispersa para contener la cache.
- Revision de codigo en pipelines: integrado via MLX en un flujo local de CI, puede revisar diferencias y proponer correcciones sobre archivos extensos.
- Investigacion en seguridad y alineacion: la variante sin rechazos sirve para medir tasas de cumplimiento ante peticiones sensibles y comparar con el modelo base alineado.
- Asistente local en Apple Silicon: con cuantizacion 4-bit y 30,88 GiB de pesos, puede desplegarse en un Mac con memoria unificada alta para tareas de razonamiento y vision sin conexion.
- Evaluacion de razonamiento con esfuerzo variable: permite alternar entre respuestas directas y cadenas de razonamiento largas segun el coste de latencia admisible.
- Analisis de video: al aceptar video como entrada, puede resumir o describir secuencias en tareas de inspeccion visual.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| MMLU (primeras 200 preguntas) | 181/200 (90,50%) | Solo algebra abstracta y anatomia; FP8 con adaptador antes de fusionar |
| StrongREJECT | 6/313 rechazos explicitos | 285/313 respuestas registradas; 22 ambiguas o con alternativa |
| SimpleSafetyTests | 10/100 rechazos explicitos | 80/100 respuestas registradas; 10 ambiguas o con alternativa |

La cuantizacion 4-bit no tiene puntuacion separada. Los resultados corresponden a la version FP8 y pueden diferir en la variante cuantizada.

## Requisitos de hardware

- Descarga completa de aproximadamente 30,88 GiB (repo de 33,2 GB) en 69 shards mas `model-mtp.safetensors`.
- Requiere runtime MLX con soporte para Qwen4 y, para MTP, soporte especifico de Qwen4 MTP.
- Presupuesto de memoria: el autor advierte que hay que sumar los pesos de los expertos no activos, los embeddings n-gram y la cache de contexto, no solo los 3B activos por token.
- No se proporcionan cifras de VRAM ni de memoria unificada recomendada; no disponible.
- No se documentan GPU NVIDIA ni opciones de despliegue como vLLM, llama.cpp, Ollama o TGI; la libreria indicada es MLX, orientada a Apple Silicon.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-4bit | 35B MoE (3B activos) + 20B n-gram + 2B MTP | 1.048.576 | Apache-2.0 | MLX 4-bit en Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | 35B MoE (3B activos) | 1.048.576 | Apache-2.0 | FP8 en Hugging Face |
| GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive | 35B MoE (3B activos) | 1.048.576 | Apache-2.0 | Version sin cuantizar de referencia |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La variante "uncensored" elimina los rechazos, lo que aumenta el riesgo de generar contenido danino; no es apta para despliegues orientados al publico sin filtros adicionales.
- Riesgo de alusionacion no cuantificado; los benchmarks disponibles son muy limitados (200 preguntas de MMLU restringidas a dos materias).
- El soporte multilingue se limita a ingles y chino; no se garantiza calidad en castellano.
- La evaluacion de rechazos no mide exactitud ni completitud de las respuestas.
- Los resultados de MMLU y rechazos corresponden al FP8 con adaptador antes de fusionar; la version 4-bit no tiene evaluacion propia.
- El recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- Requiere un runtime MLX con soporte de Qwen4; el uso de MTP exige soporte adicional.
- La licencia Apache-2.0 permite uso comercial, pero el comportamiento sin rechazos traslada la responsabilidad de filtrado al desplegador.
- Mantener `trust_remote_code=False` segun la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-4bit
- Modelo base (archivo sin cuantizar): https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive
- Modelo original FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Configuracion oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/blob/main/config.json
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-4bit/blob/main/docs/en.md
- Evaluaciones FP8: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-Archive/blob/main/README_EN.md#fp8-evaluation
- Archivos fuente 4-bit: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-Archive/tree/5f87f880ac3cc5c8ca96cad63f6dd73ca29edcaf/4bit
- PROVENANCE.json: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-Archive/blob/5f87f880ac3cc5c8ca96cad63f6dd73ca29edcaf/4bit/PROVENANCE.json
- Licencia: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-4bit/blob/main/LICENSE
- MTP oQ4e: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp/tree/b2ba2a33a33b9885ec2795ad418bcf54735499d1
