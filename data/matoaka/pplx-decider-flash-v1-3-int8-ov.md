# matoaka/pplx-decider-flash-v1.3-int8-ov

## Resumen

`matoaka/pplx-decider-flash-v1.3-int8-ov` es una conversion a OpenVINO en precision INT8 del modelo multimodal `perplexity-ai/pplx-decider-flash-v1.3`, publicado por Perplexity AI y derivado a su vez de `Qwen/Qwen3.5-4B`. El modelo original es un "decider": recibe una imagen y una pregunta de opcion multiple sobre ella, y devuelve una puntuacion para cada una de las 255 opciones posibles (codigos A, B, C, etc., definidos en `decision_config.json`). La tarea declarada en el Hub es `text-classification`, aunque el pipeline real combina vision y lenguaje.

Esta version de matoaka no reentrena nada: separa el modelo en dos grafos OpenVINO (`vision` y `language`) con pesos de 8 bits comprimidos por NNCF sin datos de calibracion, y los expone a traves de la libreria `openvino` (version 2026.4.1 en el proceso de exportacion). El repo ocupa 4,6 GB y las pruebas del autor muestran una coincidencia de 23 de 23 respuestas frente al original en PyTorch, con una latencia mediana de 0,15 s por imagen en GPU integrada Intel Arc B390 y 3,5 s en CPU de 8 hilos.

Es relevante ahora porque permite ejecutar un modelo multimodal de clasificacion por opciones en hardware Intel sin GPU dedicada, con cuantizacion INT8 y pesos en formato OpenVINO IR, manteniendo licencia Apache-2.0 y trazabilidad completa del modelo base y de su revision exacta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal vision-lenguaje; el modelo base deriva de Qwen3.5-4B y usa capas de atencion con recurrencia "gated delta" (GatedDeltaNet en OpenVINO) |
| Parametros totales | No disponible de forma explicita en la informacion proporcionada (base Qwen3.5-4B, aproximadamente 4 mil millones) |
| Parametros activos | No aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 asimetrica por canal (INT8_ASYM, `compress_weights` de NNCF, sin calibracion) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (`vision.xml`/`vision.bin` y `language.xml`/`language.bin`) |

## Arquitectura y entrenamiento

La conversion divide el modelo en dos grafos independientes. El grafo `vision` recibe los parches de una imagen de 16 x 16 pixeles (`pixel_values` de forma `[n, 1536]`, en el rango -1 a 1), junto con indices y pesos de posicion (`pos_indices` y `pos_weights`, de forma `[n, 4]`, sobre una rejilla de 48 x 48) y coordenadas 2D (`pos_2d`, `[n, 2]`). Produce un embedding de 2.560 dimensiones por cada bloque de 2 x 2 parches, es decir, salida `[n/4, 2560]`. El grafo `language` recibe los tokens del prompt antes y despues de la imagen (`ids_before`, `ids_after`), el embedding de la imagen, y `position_ids` con tres filas de posiciones como en el modelo original; devuelve una puntuacion `[1, 255]` correspondiente a los codigos de opcion de `decision_config.json`.

El proceso de exportacion uso PyTorch 2.15.0 con trazado (`torch` traced) de ambos grafos y compresion de pesos mediante `nncf` 3.4.0 con `compress_weights` en INT8_ASYM por canal, sin conjunto de calibracion. La recurrencia de las capas gated delta se implementa como un `Loop` de OpenVINO que los plugins fusionan en su operacion nativa `GatedDeltaNet`. No hay entrenamiento nuevo: el autor indica explicitamente que solo cambian el formato y la precision de los pesos, y que los archivos de tokenizador, configuracion, plantilla de chat y la licencia se copian byte a byte del modelo original.

## Capacidades

- Clasificacion multimodal por opciones: dada una imagen y una pregunta de opcion multiple, devuelve 255 puntuaciones de opcion ordenadas segun `decision_config.json` (A, B, C, etc.).
- Conversion de puntuaciones a probabilidades: dividir las puntuaciones de las opciones presentadas por la temperatura de `decision_config.json` y aplicar softmax.
- Procesamiento de una unica imagen por inferencia (el grafo `vision` acepta exactamente una imagen).
- Soporte de prompts textuales alrededor de los tokens de imagen mediante `ids_before` e `ids_after`.
- No incluye preguntas solo de texto, ni varias imagenes, ni la tarea Locate (`locate-span/` en el original).

## Casos de uso

- Clasificacion documental en servidores Intel sin GPU dedicada: el modelo responde preguntas como "documento o foto?" sobre imagenes con un maximo probado de 262.144 pixeles, funcionando a 3,5 s por imagen en CPU de 8 hilos, adecuado para archivado y triaje por lotes.
- Triaje visual en periferia (edge): con 0,15 s medianos por imagen en la GPU integrada Arc B390 de un Intel Core Ultra X9 378H, se puede integrar en flujos de camara o escaneo en portatiles Intel.
- Etiquetado semiautomatico de datasets: usar las puntuaciones de las 255 opciones como senal de probabilidad para asignar categorias a imagenes, derivando despues umbrales o revision humana sobre las opciones con menor confianza.
- Enrutamiento de solicitudes multimodal: elegir entre ramas de procesamiento (por ejemplo, documento frente a fotografia) mediante una pregunta de opcion multiple, con la probabilidad calculada por softmax sobre las puntuaciones.
- Extraccion de decisiones cerradas en pipelines de RPA: sustituir reglas visuales por una pregunta de opcion multiple sobre capturas de pantalla, dado que el modelo devuelve un codigo de opcion en lugar de texto libre.
- Verificacion de calidad de imagen en entornos OpenVINO: por ejemplo, clasificar si una captura cumple una categoria esperada, aprovechando el formato IR y el despliegue con los plugins de OpenVINO Runtime.
- Prototipado de clasificadores sin reentrenamiento: reformular una tarea de clasificacion como pregunta de opcion multiple con las categorias en `decision_config.json`, evitando ajuste fino.

## Benchmarks y rendimiento

El autor publica una comparacion frente al modelo original en PyTorch sobre CPU, con la pregunta "document or photo?" y 23 imagenes de hasta 262.144 pixeles:

| Metrica | GPU (Arc B390) | CPU, 8 hilos |
|---|---|---|
| Misma respuesta que el original | 23 de 23 | 23 de 23 |
| Mayor desviacion de una probabilidad | 0,34 puntos | 0,51 puntos |
| Desviacion media de una probabilidad | 0,04 puntos | 0,03 puntos |
| Tiempo por imagen (mediana) | 0,15 s | 3,5 s |

El autor anade que en GPU la primera imagen de un tamano nuevo tarda mas (hasta 0,9 s), y que no probo imagenes mas grandes ni otras preguntas frente al original.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 4,6 GB en INT8; con buffers de activacion de OpenVINO el consumo esperado en GPU integrada es del orden de varios GB, aunque no se publica una cifra exacta.
- GPU recomendadas: el autor verifico en la GPU integrada Intel Arc B390 del Intel Core Ultra X9 378H. No hay datos publicados para A100, H100, RTX 4090 ni otras GPU; al ser un modelo OpenVINO, el objetivo natural son GPU y NPU de Intel.
- Ejecucion en CPU: verificada en CPU de 8 hilos con 3,5 s medianos por imagen.
- Despliegue: mediante OpenVINO Runtime con los grafos `vision.xml` y `language.xml`, o con la libreria `openvino` (Python). No se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI, y el formato IR no es directamente compatible con GGUF.
- Latencia y throughput: 0,15 s medianos por imagen en Arc B390 y 3,5 s en CPU de 8 hilos; el primer uso con un tamano de imagen nuevo puede llegar a 0,9 s en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `matoaka/pplx-decider-flash-v1.3-int8-ov` | ~4B (derivado de Qwen3.5-4B) | No disponible | OpenVINO IR INT8 | Apache-2.0 | Solo una imagen y preguntas de opcion multiple; sin Locate ni texto solo |
| `perplexity-ai/pplx-decider-flash-v1.3` | ~4B (derivado de Qwen3.5-4B) | No disponible | No disponible en la informacion | Apache-2.0 | Modelo original; incluye Locate (`locate-span/`) y soporte de varias imagenes segun la model card |
| `Qwen/Qwen3.5-4B` | 4B | No disponible | No disponible en la informacion | No disponible | Modelo base del que deriva el decider |

## Limitaciones y advertencias

- Solo acepta una imagen por inferencia; no soporta preguntas solo de texto ni varias imagenes.
- La tarea Locate (`locate-span/`) del modelo original no esta incluida en esta conversion.
- La validacion se limito a 23 imagenes de hasta 262.144 pixeles y a una unica pregunta ("document or photo?"); no hay verificacion contra el original con imagenes mayores ni con otras preguntas.
- La cuantizacion INT8 sin calibracion introduce desviaciones de hasta 0,51 puntos en las probabilidades de las opciones, lo que puede alterar decisiones en casos marginales.
- Las puntuaciones no son probabilidades: requieren temperatura y softmax restringido a las opciones presentadas.
- No se indica la longitud de contexto soportada ni los idiomas; el comportamiento multilingue no esta documentado.
- Licencia Apache-2.0 permite uso comercial con las obligaciones de atribucion y aviso correspondientes; el repo incluye `LICENSE` y `NOTICE` del original.
- El primer uso en GPU con un tamano de imagen nuevo puede tardar hasta 0,9 s, un pico a tener en cuenta en servicios con latencia estricta.
- El modelo puede alucinar o puntuar de forma erronea en imagenes fuera de distribucion; no se publican datos de sesgos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/matoaka/pplx-decider-flash-v1.3-int8-ov
- Modelo base: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3
- Modelo Qwen3.5-4B del que deriva: https://huggingface.co/Qwen/Qwen3.5-4B
- Revision del modelo base usada en la conversion: `3df8d577c17facbdc995536bfb65785f1582a1e6`
