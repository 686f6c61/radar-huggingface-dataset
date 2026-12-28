# loay/Qwen3.5-0.8B-Qwen4-Vision

## Resumen

Qwen3.5-0.8B-Qwen4-Vision es un checkpoint experimental publicado por el usuario loay en Hugging Face, con licencia Apache-2.0 y pipeline `image-text-to-text`. Se trata de un injerto de modelos: combina el codificador visual de Qwen/Qwen4-35B-A3B (441,85M de parametros, 27 capas, 1152 de anchura) con el decodificador de texto de Qwen/Qwen3.5-0.8B (752,39M de parametros, 24 capas, 1024 de anchura), mas una cabeza MTP de 20,45M, para un total de 1214,70M de parametros. Frente al Qwen3.5-0.8B original, que trae un codificador visual de 100,6M (12 capas, 768 de anchura), el cambio supone un codificador visual 4,4 veces mayor manteniendo el mismo numero de tokens visuales por imagen y la misma velocidad de decodificacion de texto.

El modelo resuelve un problema de ingenieria concreto: dotar a un backbone modesto de 0,8B de una torre de vision mucho mas capaz para tareas de OCR, documentos densos, tablas, graficos, capturas de interfaz y VQA, sin reentrenar desde cero. La torre visual y el decodificador comparten matematicamente el mismo bloque de vision y el mismo preprocesador de imagen, por lo que el checkpoint carga sin codigo de modelado propio (`trust_remote_code=False`) en `transformers >= 5.0`.

Es relevante ahora porque demuestra un patron de reutilizacion de componentes entre familias (Qwen4 y Qwen3.5) con alineacion de la proyeccion multimodal mediante regresion Ridge y un pulido no lineal del merger. Con 0 descargas y 0 likes en el momento de la consulta, se debe considerar un punto de partida para fine-tuning, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration`: torre visual `Qwen4MoeVisionModel` (27L / 1152d, 16 cabezas, MLP 4304) + merger 2x2 a 1024d + decodificador híbrido Gated DeltaNet + atencion (24L / 1024d) + cabeza MTP (1L) |
| Parametros totales | 1.214.697.520 (1214,70M) |
| Parametros activos | no disponible (no se declara naturaleza MoE en el dibujo del modelo; la torre proviene de un modelo MoE, pero los parametros activos del checkpoint no se indican) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publica la distribucion en BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (un unico `model.safetensors`, BF16, 2316,9 MB); repo de 2,4 GB |

Desglose de parametros por componente:

| Componente | Origen | Capas / anchura | Parametros |
|---|---|---|---|
| Torre visual + merger | Qwen/Qwen4-35B-A3B (`model.visual.*`) | 27L / 1152d, 16 cabezas, MLP 4304, merge 2x2 a 1024d | 441,85M |
| Decodificador de texto | Qwen/Qwen3.5-0.8B (`model.language_model.*`) | 24L / 1024d, Gated DeltaNet hibrido + atencion, embeddings atados | 752,39M |
| Cabeza MTP | Qwen/Qwen3.5-0.8B (`mtp.*`) | 1L | 20,45M |
| Total | `model.safetensors` BF16 | — | 1214,70M |

## Arquitectura y entrenamiento

La arquitectura es un injerto de dos piezas de familias distintas. La torre visual es `Qwen4MoeVisionModel`, tomada de Qwen4-35B-A3B, con 27 capas, anchura 1152, 16 cabezas de atencion y MLP de 4304. El preprocesador de imagen usa `patch_size=16`, `spatial_merge_size=2`, `temporal_patch_size=2` y `num_position_embeddings=2304`, lo que da 32x32 pixeles por token visual fusionado. El merger reduce 2x2 y proyecta de 2048 a 1024 dimensiones para encajar con el decodificador.

El decodificador de texto proviene de Qwen3.5-0.8B: 24 capas de 1024 de anchura con mezcla de Gated DeltaNet y atencion, embeddings atados, y una cabeza MTP de una capa. Adicionalmente, el checkpoint expone la cabeza MTP que suele usarse para decodificacion especulativa.

No hay entrenamiento desde cero. La unica etapa de aprendizaje documentada es la alineacion del merger visual para mapear el espacio de salida de 2048 dimensiones de Qwen4-35B-A3B al espacio de 1024 dimensiones del decodificador, usando 290 imagenes de calibracion (documentos, fotos naturales, graficos, interfaz/codigo, tablas) con 33.818 tokens de entrenamiento y 6.316 de validacion. Se hizo en dos pasadas: una regresion Ridge en forma cerrada sobre `merger.linear_fc2` (4608 a 1024, con lambda 10,0), que alcanzo similitud coseno de validacion 0,8257, R² 0,3469 y MSE 0,008; y un pulido no lineal del merger completo (`norm + linear_fc1 + linear_fc2`, 500 pasos), que subio la similitud coseno a 0,8359 con R² 0,2663 y MSE 0,008988. La version distribuida es `ridge_plus_nonlinear_merger_polish`.

## Capacidades

- Generacion de texto e imagen-a-texto (`image-text-to-text`), con foco declarado en OCR, documentos densos, tablas, graficos, capturas de interfaz y VQA.
- Lectura y transcripcion de texto en imagenes, segun el ejemplo de uso de la model card ("Transcribe the text in this image").
- Procesamiento multimodal con un unico prompt que combina imagen y texto mediante plantilla de chat del procesador.
- Capacidad de servir como base para SFT multimodal y para instrucciones especificas de tarea tras el fine-tuning.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Vision de video: no disponible como capacidad de producto; el preprocesador tiene `temporal_patch_size=2`, pero la model card no documenta entrada de video.

## Casos de uso

- OCR y digitalizacion de documentos: el modelo recibe una pagina escaneada y devuelve el texto transcrito; el codificador de 27 capas y 1152 de anchura esta pensado para texto denso, y el uso recomendado es fine-tuning sobre pares imagen-texto antes de ponerlo en produccion.
- Extraccion estructurada de tablas: conversion de tablas en PDF o imagen a JSON o CSV, aprovechando la resolucion efectiva de 32x32 px por token visual fusionado y el merger alineado sobre imagenes de tablas.
- Comprension de graficos y charts: lectura de ejes, leyendas y series para generar resumenes numericos; requiere SFT de etapa 2 para precisar la salida.
- Analisis de capturas de interfaz y pantallas de codigo: descripcion de elementos de UI o transcripcion de bloques de codigo en imagenes, con la ventaja de que la torre visual es 4,4 veces mayor que la del Qwen3.5-0.8B original.
- VQA como base ajustable: punto de partida para preguntas y respuestas sobre imagen en dominios verticales, con el decodificador de 0,8B como limite de razonamiento y la vision como componente reforzado.
- Prototipado e investigacion de alineacion multimodal: el checkpoint sirve para reproducir el patron de injerto de torres entre familias y medir el impacto del merger en tareas visuales.
- Despliegue en entornos con presupuesto de memoria ajustado: 2317 MB en BF16 permiten cargar el modelo completo en una sola GPU de consumo tras el SFT correspondiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de alineacion del merger visual, no de tareas finales:

| Metrica de alineacion del merger | Pasada 1 (Ridge) | Pasada 2 (pulido no lineal) |
|---|---|---|
| Similitud coseno (validacion) | 0,8257 | 0,8359 |
| R² | 0,3469 | 0,2663 |
| MSE | 0,008 | 0,008988 |
| Lambda (Ridge) | 10,0 | no aplica |
| Pasos | forma cerrada | 500 |

Datos de calibracion: 290 imagenes, 33.818 tokens de entrenamiento, 6.316 tokens de validacion. No hay resultados de MMLU, HumanEval, GSM8K, DocVQA ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16 los pesos ocupan 2316,9 MB, por lo que caben en GPUs de 8 GB, con margen para activaciones de imagen y KV cache. No se publican estimaciones de cuantizacion ni de consumo de memoria en contexto largo.
- GPU recomendadas: no hay recomendacion del autor. Por tamano, una GPU de 8 GB o superior es suficiente para el modelo en BF16; para fine-tuning de etapa 2 se requiere mas memoria, no estimada en la informacion disponible.
- Caben en GPU de consumo en su version BF16; en concreto, cualquier tarjeta con 8 GB o mas de VRAM.
- Opciones de despliegue: `transformers >= 5.0` con `AutoModelForImageTextToText` y `AutoProcessor`, tal como aparece en el quickstart de la model card (`dtype=torch.bfloat16`, `device_map="auto"`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el checkpoint no tiene cuantizaciones publicadas.
- Latencia y throughput: no disponible. El autor afirma que el injerto mantiene la misma velocidad de decodificacion de texto que el Qwen3.5-0.8B original, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales | Torre visual | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| loay/Qwen3.5-0.8B-Qwen4-Vision | 1214,70M | 27L / 1152d (441,85M) | no disponible | Apache-2.0 | Base experimental, 0 descargas |
| Qwen/Qwen3.5-0.8B | 873,4M | 12L / 768d (100,6M) | no disponible | Apache-2.0 | Modelo oficial |
| Qwen/Qwen4-35B-A3B | no disponible en la informacion | 27L / 1152d (441,85M) | no disponible | Apache-2.0 (inferida del texto) | Modelo oficial, tamano muy superior |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa mas util es con el Qwen3.5-0.8B original: el injerto multiplica por 4,4 el tamano del codificador visual (100,6M a 441,85M) y suma 341,3M de parametros, a cambio de una alineacion imperfecta del merger (similitud coseno 0,8359) y de requerir fine-tuning para explotar la capacidad visual extra.

## Limitaciones y advertencias

- Es un checkpoint base experimental, no un modelo instruido. La model card advierte explicitamente de que el fine-tuning aguas abajo es necesario para desbloquear la capacidad visual adicional; sin el, las salidas seran crudas.
- El merger no replica exactamente el espacio visual original: la similitud coseno de validacion es 0,8359 y el R² de la pasada final baja a 0,2663 frente a 0,3469 de la pasada Ridge, lo que indica perdida de informacion en la proyeccion a 1024 dimensiones.
- El autor evidencia un desajuste de dimensiones entre la torre visual que viene en la model card (1152 de anchura) y el dim de salida visual que menciona la alineacion (2048 frente a 1024), sin documentar la proyeccion intermedia; conviene verificar la configuracion real antes de usarlo.
- No hay informacion sobre sesgos, idiomas, longitud de contexto ni comportamiento fuera del dominio de calibracion (290 imagenes).
- Riesgo de alucinacion en transcripcion: como modelo de texto autoregresivo sin RLHF documentado, puede inventar contenido que no aparece en la imagen, especialmente en documentos densos.
- La model card no documenta datos de entrenamiento de instruccion ni de preferencia (RLHF/DPO), ni composicion del corpus de calibracion mas alla de las categorias descritas.
- Licencia Apache-2.0 heredada de ambos modelos base, sin restricciones adicionales declaradas por el autor.
- Estructura de parametros MoE: el nombre del modelo base Qwen4-35B-A3B apunta a una mezcla de expertos, pero el checkpoint no declara parametros activos; no prever el coste de inferencia de un MoE.
- Requiere `transformers >= 5.0`; no hay garantia de compatibilidad con versiones anteriores ni con servidores de inferencia que no reconozcan `Qwen3_5ForConditionalGeneration`.
- Con 0 descargas y 0 likes y fechas de creacion y actualizacion en el mismo dia (2026-12-28), el checkpoint no tiene validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loay/Qwen3.5-0.8B-Qwen4-Vision
- Perfil del autor: https://huggingface.co/loay
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
