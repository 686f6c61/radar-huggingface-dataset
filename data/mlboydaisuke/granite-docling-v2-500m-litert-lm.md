# mlboydaisuke/granite-docling-v2-500m-LiteRT-LM

## Resumen

`mlboydaisuke/granite-docling-v2-500m-LiteRT-LM` es una conversion cuantizada del modelo `ibm-granite/granite-docling-v2-500m` de IBM, empaquetada en un unico archivo `.litertlm` para su ejecucion con LiteRT-LM en dispositivos Android. El modelo original es un modelo imagen-texto de 500 millones de parametros especializado en conversion de paginas de documentos a DocLang, el lenguaje de marcado de pagina de la familia Docling, es decir, extrae estructura, tablas, listas y formulas de una imagen de pagina.

La relevancia de esta ficha concreta es que permite ejecutar el modelo de forma local en telefonos moviles sin conexion, con el decodificador en GPU y el codificador visual en CPU. El archivo pesa 988.353.440 bytes y se ha validado en un Pixel 8a con LiteRT-LM v0.19.0 y en un Pixel 11 Pro mediante la aplicacion Android Table Reader, con resultados identicos al modelo original en paginas de tabla, lista y formula.

Se trata de una contribucion de terceros (autor `mlboydaisuke`), no oficial de IBM, generada con la herramienta `hf-to-litertlm` a partir de la revision `5c755096c2bd` del modelo base, con receta de cuantizacion int8 para decodificador y adaptador visual, y fp16 para el codificador visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo imagen-texto (vision-language) derivado de granite-docling-v2-500m; no se detalla la arquitectura interna en la informacion disponible |
| Parametros totales | 500M (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (decodificador y adaptador visual), fp16 (codificador visual) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (un unico archivo de 988.353.440 bytes, sha256 `124a596822b84e1ecce9c607737adac468af5974d773c582c079f32d1113e818`) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base `ibm-granite/granite-docling-v2-500m` en la documentacion proporcionada. El modelo es de tipo imagen-texto (`image-text-to-text`) y su tarea es convertir una imagen de pagina en DocLang, el formato de marcado de pagina de Docling.

El proceso de conversion a LiteRT-LM se realizo con la herramienta `hf-to-litertlm` sobre la revision `5c755096c2bd` del modelo base, aplicando la receta `int8`: decodificador y adaptador visual en int8, codificador visual en fp16. Una diferencia tecnica importante respecto al modelo original es que este archivo procesa cada pagina como un unico mosaico de 512 x 512 con 64 tokens de imagen; el modelo original dispone de una ruta adicional con 256 tokens de imagen por mosaico para paginas densas, ruta que esta conversion no incluye.

## Capacidades

- Conversion de imagenes de paginas de documentos a DocLang (marcado de pagina con estructura).
- Extraccion de tablas: la aplicacion Table Reader lee imagenes de tablas y copia las celdas a una hoja de calculo.
- Procesamiento de parrafos, listas y formulas, segun las pruebas realizadas.
- Ejecucion local en Android mediante LiteRT-LM, con decodificador en GPU y codificador visual en CPU.
- Generacion con decodificacion greedy (`--sampler_top_k=1`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues en la informacion disponible.

## Casos de uso

- Digitalizacion de tablas en movil: la aplicacion Table Reader usa este archivo para leer una fotografia de una tabla y copiar las celdas a una hoja de calculo; en las pruebas en Pixel 11 Pro acerto las 25 celdas de una hoja de turnos de 5 columnas y las 36 celdas de una hoja de nomina de 4 columnas y 8 filas.
- Extraccion de estructura de documentos escaneados sin conexion: al ejecutarse en el propio telefono con LiteRT-LM, permite convertir paginas a DocLang sin enviar imagenes a la nube, util en entornos con requisitos de privacidad.
- Procesamiento de formularios y nominas: las pruebas con hojas de nomina de hasta 12 filas y 4 columnas muestran 51 de 52 celdas correctas, lo que lo hace adecuado para captura de datos estructurados en campo.
- Digitalizacion de listas de precios y resultados de laboratorio: en las pruebas se leyeron correctamente las 18 celdas de una lista de precios de 3 columnas y las 20 celdas de unos resultados de laboratorio de 4 columnas.
- Conversion de formulas y listas en apuntes o documentacion tecnica: las pruebas confirman salida identica al modelo original en paginas de tabla, lista y formula.
- Integracion en aplicaciones Android de gestion documental: el archivo unico `.litertlm` se despliega con `adb push` y se invoca desde LiteRT-LM con el prompt `<doclang>`, lo que facilita su empaquetado en apps nativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas evaluaciones proporcionadas son comprobaciones cualitativas frente al modelo original:

| Prueba | Dispositivo | Resultado |
|---|---|---|
| Pagina de tabla, lista y formula | Pixel 8a (decodificador GPU, vision CPU) | Salida identica al modelo original |
| Pagina de parrafo | Pixel 8a (decodificador GPU, vision CPU) | Mismo texto; dos coordenadas de caja desviadas en 1 unidad sobre 512 (180 por 181, 208 por 209) |
| Hoja de turnos, 5 columnas, cabecera y 4 filas | Pixel 11 Pro (Table Reader) | 25 de 25 celdas correctas, 1 lectura (CPU y GPU) |
| Resultados de laboratorio, 4 columnas, cabecera y 4 filas | Pixel 11 Pro (Table Reader) | 20 de 20 celdas correctas, 1 lectura (solo GPU) |
| Lista de precios, 3 columnas, cabecera y 5 filas | Pixel 11 Pro (Table Reader) | 18 de 18 celdas correctas, 1 lectura (solo GPU) |
| Hoja de nomina, 4 columnas, cabecera y 6 filas | Pixel 11 Pro (Table Reader) | 28 de 28 celdas correctas, 4 lecturas en CPU y 2 en GPU |
| Hoja de nomina, 4 columnas, cabecera y 8 filas | Pixel 11 Pro (Table Reader) | 36 de 36 celdas correctas, 2 lecturas (CPU y GPU) |
| Hoja de nomina, 4 columnas, cabecera y 12 filas | Pixel 11 Pro (Table Reader) | 51 de 52 celdas correctas, 1 lectura; el nombre "Tamvi" salio como "Tamvii" (CPU y GPU) |

## Requisitos de hardware

- VRAM/almacenamiento: el archivo `.litertlm` ocupa 988.353.440 bytes (aproximadamente 0,92 GiB); el repositorio completo ocupa 1,0 GB.
- Dispositivos validados: Pixel 8a con LiteRT-LM v0.19.0 (decodificador en GPU, codificador visual en CPU) y Pixel 11 Pro con Android 17 y LiteRT-LM Android 0.20.1.
- No se indican requisitos de GPU de escritorio ni de servidor; el formato `.litertlm` esta orientado a LiteRT-LM en Android arm64.
- Despliegue: LiteRT-LM (`litert_lm_advanced_main` y sus bibliotecas `.so` compiladas para arm64 Android), con los parametros `--backend=gpu --vision_backend=cpu --sampler_top_k=1 --max_output_tokens=128 --num_cpu_threads=8 --disable_cache=true --async=true`.
- Latencia y throughput: no disponibles; la model card indica que la velocidad sigue en ajuste.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la informacion proporcionada. El unico punto de comparacion documentado es el modelo base sin cuantizar `ibm-granite/granite-docling-v2-500m`:

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `mlboydaisuke/granite-docling-v2-500m-LiteRT-LM` | 500M | no disponible | `.litertlm` | Apache-2.0 | Conversion int8 para LiteRT-LM; ruta unica de 64 tokens de imagen por mosaico |
| `ibm-granite/granite-docling-v2-500m` | 500M | no disponible | no disponible | Apache-2.0 | Modelo original; dispone de ruta de 256 tokens de imagen por mosaico para paginas densas |

## Limitaciones y advertencias

- El archivo procesa cada pagina como un unico mosaico de 512 x 512 con 64 tokens de imagen; no incluye la ruta de 256 tokens de imagen por mosaico del modelo original para paginas densas.
- Solo se ha comprobado el prompt `<doclang>` (pagina completa) y, en el Pixel 8a, hasta 128 tokens de salida; paginas con salidas mas largas requieren aumentar `--max_output_tokens`.
- Es necesario mantener el codificador visual en CPU (`--vision_backend=cpu`): el README del conversor informa de salidas incorrectas del codificador visual en la GPU de un Pixel 11 Pro con LiteRT-LM v0.19.0.
- Se recomienda una sola pregunta por conversacion: a partir del segundo turno, LiteRT-LM v0.19.0 introduce el token de parada de la respuesta anterior en la cache KV con embedding cero, lo que altera el contexto; la correccion esta en v0.20.0 (medido con LiteRT-LM 0.18.1 en WeVisOne-VL-2B y Qwen2.5-Coder-1.5B-Instruct, no en este archivo).
- En tablas de 12 filas se observo un error de transcripcion ("Tamvi" leido como "Tamvii").
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Licencia Apache-2.0 segun la model card del modelo base; el texto completo esta en el archivo `LICENSE` del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mlboydaisuke/granite-docling-v2-500m-LiteRT-LM
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Conversor hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm
- README del conversor (seccion granite-docling-v2): https://github.com/john-rocky/hf-to-litertlm#granite-docling-v2-image-bundles
- Aplicacion Android Table Reader: https://github.com/john-rocky/LiteRT-Models/tree/main/docling-table
