# kingjones777/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-Heretic-ROCmFP4-FAST-imatrix-GGUF

## Resumen

Qwen3.8-27B-TURBO-Fable-Cold-Fusion-Heretic-ROCmFP4-FAST-imatrix-GGUF es una cuantizacion en formato GGUF realizada por el usuario kingjones777 sobre el merge DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU, que a su vez deriva de Qwen/Qwen3.8-27B. Se trata de un modelo denso de arquitectura `qwen3_5` de 27.000 millones de parametros con capas de atencion y de atencion lineal, orientado a tareas de imagen-texto a texto (multimodal con torre de vision) y con soporte de decodificacion especulativa mediante una cabeza MTP (Multi-Token Prediction).

La particularidad de esta publicacion es el formato de cuantizacion: ROCmFP4, un esquema de 4 bits disenado especificamente para GPUs AMD, calibrado con matriz de importancia (imatrix). El archivo principal ocupa 14,92 GB con una media de 4,37 bits por peso, incluyendo el cabezal de salida en Q6_K y una cabeza borrador integrada en Q8_0. No es un modelo estandar de llama.cpp: requiere el fork ROCmFPX (o el motor Super Roc) para cargar los tipos de tensor ROCmFP4.

Su relevancia practica es doble: por un lado permite ejecutar un modelo multimodal de 27B en hardware de gama integrada AMD (Ryzen AI Max+ 395 con 128 GB, gfx1151) con velocidades de generacion de 23-48 tok/s segun el caso; por otro, es un artefacto de investigacion sin censura (el merge de DavidAU elimina comportamientos de rechazo), lo que exige un uso deliberado y responsable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso `qwen3_5` con capas de atencion y atencion lineal (recurrentes), torre de vision Qwen3.5-VL de 27 capas (deepstack) y cabeza MTP |
| Parametros totales | 27.000 millones (etiqueta del modelo; recuento sin verificar por Hugging Face) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens (cargados en las mediciones del autor) |
| Tipos de cuantizacion | ROCmFP4 (4,25 bits/peso, escala unica cada 32 pesos) para capas feed-forward, atencion, recurrentes y embeddings; Q6_K para el cabezal de salida; Q8_0 para la cabeza borrador integrada; FP32 para capas recurrentes, normas y escalas; Q4_0 para las cabezas MTP externas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (14,92 GB el archivo principal), mas mmproj BF16 (0,93 GB) y dos cabezas MTP Q4_0 (1,67 GB cada una); repo total 19,2 GB |

Desglose de precision segun cabeceras del archivo:

| Parte del modelo | Almacenamiento | Bits por peso | Tamano |
|---|---|---|---|
| Feed-forward, atencion, capas recurrentes, embedding de entrada y cabeza borrador integrada | ROCmFP4 | 4,25 | 13,81 GB |
| Cabezal de salida | Q6_K | 6,56 | 1,04 GB |
| Cabeza borrador integrada | Q8_0 | 8,5 | 56 MB |
| Capas recurrentes, normas y escalas | FP32 | 32 | 11 MB |

## Arquitectura y entrenamiento

La arquitectura subyacente es `qwen3_5`, un transformer denso que combina capas de atencion completa con capas de atencion lineal (recurrentes), lo que reduce el coste computacional en contextos largos. El modelo es multimodal: incorpora la torre de vision completa de Qwen3.5-VL, un codificador de 27 capas con mecanismo deepstack, exportado como archivo `mmproj` en BF16. Ademas incluye una cabeza MTP (Multi-Token Prediction) que actua como borrador para decodificacion especulativa, con dos variantes externas en Q4_0 de 1,67 GB cada una.

La innovacion principal de esta publicacion es la cuantizacion ROCmFP4 calibrada con imatrix: un formato de 4 bits con una escala por cada 32 pesos, disenado para GPUs AMD. Segun el autor, se logro una media de 4,37 bits por peso manteniendo el cabezal de salida en Q6_K. Los detalles de entrenamiento del modelo original (numero de tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada. El modelo base de DavidAU es un merge que elimina comportamientos de rechazo, por lo que es un artefacto de investigacion sin censura.

## Capacidades

- Generacion de texto y razonamiento en modo thinking opcional (se activa por peticion con `chat_template_kwargs.enable_thinking`).
- Procesamiento de imagenes: pipeline image-text-to-text con torre de vision Qwen3.5-VL; el autor verifico que una imagen de prueba roja devolvio "Red" con 1.094 tokens de prompt (unos 1.024 de ellos tokens de imagen).
- Decodificacion especulativa con cabeza MTP: 27-33 tok/s en codigo, razonamiento y JSON frente a unos 13 tok/s sin borrador; en las mediciones finales se aceptaron 898 de 1.183 tokens propuestos.
- Tool calling / function calling: el autor reporta 7/8 en llamadas requeridas y 7/8 en llamadas automaticas.
- Generacion de codigo y JSON estructurado.
- Contexto largo de hasta 131.072 tokens, con cache de prompt (6.961 tokens cacheados de 6.985 en el segundo turno de las mediciones).
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de codigo local en portatil o mini-PC AMD: con decodificacion especulativa MTP alcanza 39,5-43 tok/s en generacion de codigo, lo que permite autocompletado y generacion de funciones en un entorno sin GPU dedicada.
- Analisis de imagenes con descripcion textual: la torre de vision Qwen3.5-VL permite convertir capturas de pantalla, diagramas o fotos en descripciones o extraer texto e informacion estructurada mediante el pipeline image-text-to-text.
- Agentes con tool calling: el modelo soporta llamadas a funciones (7/8 en las pruebas del autor) y contexto de 128K, adecuado para flujos multi-paso que consultan APIs o bases de datos.
- Generacion de JSON estructurado para pipelines de datos: el autor reporta 27-33 tok/s en JSON con MTP, util para transformaciones por lotes de documentos.
- Razonamiento con modo thinking bajo demanda: puede activarse el modo thinking por peticion para tareas que requieren cadenas de razonamiento, manteniendolo desactivado para consultas simples.
- Despliegue de investigacion sobre comportamiento sin censura: como artefacto de estudio de alineacion y rechazo en modelos abiertos, con fines academicos y control de salida.
- Servidor local via OpenAI-compatible API: el motor Super Roc expone `superroc serve` con nombre de modelo, contexto y parametros de muestreo configurables, integrable en aplicaciones locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica mediciones de rendimiento de inferencia en Ryzen AI Max+ 395 (128 GB, gfx1151) con Super Roc:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 3 s |
| Prompt tok/s (p1k) | 588,5 |
| Prompt tok/s (p8k) | 596,9 |
| Generacion tok/s (p1k) | 28,99 |
| Generacion tok/s (p8k) | 48,31 |
| Generacion de codigo tok/s | 39,5 (media de 1 prompt) / 43,0 (media de 6 prompts, rango 39,7-46,2) |
| Tool calls (requeridas / auto) | 7/8 / 7/8 |
| Cache de prompt turno 2 | 6.961 / 6.985 tokens |
| Contexto cargado | 131.072 tokens |
| Vision | pasa |

Mediciones adicionales de la version 0.22.8 (contexto 32768, profundidad de borrador 4, un request a la vez, temperatura 0): procesamiento de prompt 657,2 tok/s (1.566 tokens), 639,4 tok/s (13.384 tokens) y 588,1 tok/s (26.821 tokens); generacion 28,7 / 23,0 / 25,7 tok/s respectivamente.

## Requisitos de hardware

- VRAM estimada: 14,92 GB para el archivo principal ROCmFP4, mas 0,93 GB para el mmproj BF16 y 1,67 GB por cabeza MTP Q4_0 si se usa decodificacion especulativa (20-22 GB en total aproximadamente).
- GPU recomendadas: AMD Ryzen AI Max+ 395 (gfx1151, 128 GB) es el objetivo principal; el autor ofrece una build de vista previa para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) sin velocidades publicadas.
- Cabe en GPU de consumidor: si, en iGPU AMD Strix Halo con memoria unificada; en GPUs con menos memoria puede mantenerse parte de las capas en memoria del sistema a menor velocidad.
- Opciones de despliegue: requiere el fork ROCmFPX (rama main) o el motor Super Roc; llama.cpp stock no carga los tipos de tensor ROCmFP4. Compatible con Lemonade mediante configuracion de la ruta de binarios.
- Latencia y throughput: 23-48 tok/s de generacion y 588-657 tok/s de procesamiento de prompt en Ryzen AI Max+ 395 segun los datos del autor.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye datos de modelos comparables ni resultados de benchmarks estandar para comparar.

## Limitaciones y advertencias

- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como todo modelo de 27B en 4 bits, el riesgo existe y debe validarse en tareas criticas.
- Contenido sin censura: el merge de DavidAU elimina comportamientos de rechazo; el autor lo califica como artefacto de investigacion y advierte de que el usuario debe asumir la responsabilidad de la salida.
- Compatibilidad de software restringida: no funciona en llama.cpp stock; requiere el fork ROCmFPX o Super Roc, y el formato ROCmFP4 no es reconocido por Hugging Face (la etiqueta de precision del repositorio puede diferir de la real segun las cabeceras del archivo).
- Rendimiento solo medido en Strix Halo: no hay velocidades publicadas para otras GPUs AMD; en hardware con menos memoria se degrada al descargar capas a RAM del sistema.
- Contexto e idiomas: el modelo se midio con 131.072 tokens de contexto, pero no hay datos sobre calidad de recuperacion en contextos largos ni sobre idiomas soportados (no disponibles).
- Licencia: Apache 2.0 en el repositorio, pero las condiciones de uso del modelo base de DavidAU y del modelo Qwen original no se detallan en la informacion proporcionada; conviene verificarlas antes de uso comercial.
- Recuento de parametros sin verificar: la plataforma advierte de que el recuento de parametros no esta verificado y no debe inferirse tamano de pesos o VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-Heretic-ROCmFP4-FAST-imatrix-GGUF
- Modelo base (merge): https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Fork ROCmFPX: https://github.com/kingjones30/ROCmFPX
- ROCmFPX original: https://github.com/charlie12345/ROCmFPX
- Motor Super Roc: https://github.com/kingjones30/superroc
- Ficha del modelo en Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/models/qwen3.8-27b-fable-heretic/README.md
- Documentacion de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Release AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes de compatibilidad: https://github.com/kingjones30/superroc/issues/4
