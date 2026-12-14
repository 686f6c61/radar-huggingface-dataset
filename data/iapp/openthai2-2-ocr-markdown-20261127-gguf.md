# iapp/OpenThai2.2-OCR-Markdown-20261127-GGUF

## Resumen

OpenThai2.2-OCR-Markdown-20261127-GGUF es la distribucion en formato GGUF del modelo OpenThai2.2-OCR-Markdown-20261127 (release 2.2.2), un modelo de vision-lenguaje especializado en OCR y conversion de documentos a Markdown desarrollado por iApp Technology. Convierte paginas de documentos en tailandes e ingles a Markdown estructurado, representando las tablas como HTML y las formulas como `$$...$$`. Es un fine-tune de NVIDIA Nemotron 3.5 Parse (0,63B), lo que lo situa en la categoria de modelos pequenos de parsing documental.

El paquete GGUF separa el decodificador (192M parametros, disponible en F16 y Q8_0) del codificador de vision y el neck (439M parametros, en F16 como `mmproj`). El total de pesos publicados en metadatos del Hub es de 189.722.624 parametros para el decodificador. La relevancia de esta release radica en que permite ejecutar el modelo con llama.cpp en Mac, CPU o GPU de consumo sin PyTorch ni vLLM, aunque requiere un fork especifico de llama.cpp porque la arquitectura no esta en el upstream.

La model card advierte que el decodificador F16 reproduce exactamente la salida del modelo PyTorch en F32, mientras que Q8_0 reduce el tamano a la mitad pero introduce derivas en algunas paginas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en NVIDIA Nemotron 3.5 Parse (0,63B); decodificador + codificador de vision y neck |
| Parametros totales | 189.722.624 en el decodificador (metadatos Hub); 439M en el vision encoder y neck |
| Parametros activos | no disponible |
| Longitud de contexto | 16384 tokens (valor de `-c` usado en los ejemplos de la model card) |
| Tipos de cuantizacion | F16 y Q8_0 para el decodificador; F16 para el mmproj |
| Idiomas soportados | Tailandes (th) e ingles (en) |
| Licencia | openmdw-1.1 (etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de NVIDIA Nemotron 3.5 Parse (0,63B) orientado a parsing de documentos. La distribucion GGUF separa dos componentes: un decodificador de 192M parametros (en F16 o Q8_0) y un codificador de vision con neck de 439M parametros (F16, fichero `mmproj`), necesario junto a cualquier decodificador. El chat template coloca la imagen antes de los tokens de tarea y aplica por defecto los parametros de muestreo de `DocumentParser` de NVIDIA: temperatura 0,2, top-k 50, top-p 1,0 y repetition penalty 1,05 sobre 8.760 tokens.

La arquitectura no esta integrada en el llama.cpp upstream: es necesario compilar el fork `nemotron-parse` de iapp-technology. La salida cruda del modelo sigue el formato `<x_..><y_..>text<x_..><y_..><class_..>` por bloques, que `DocumentParser` post-procesa a Markdown con tablas en HTML y formulas en `$$...$$`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Conversion de paginas de documentos (imagen) a Markdown estructurado.
- Representacion de tablas como HTML dentro del Markdown.
- Representacion de formulas como `$$...$$`.
- Extraccion de texto en imagenes (`predict_text_in_pic`), deteccion de cajas (`predict_bbox`) y clasificacion (`predict_classes`).
- Soporte de tailandes e ingles, incluyendo documentos bilingues.
- Procesamiento de diapositivas, temarios, formularios, informes y libros de texto.
- Integracion como servidor compatible con la API de vLLM mediante `llama-server` y `DocumentParser`.
- Omision de paginas en blanco por parte de `DocumentParser` (devuelve resultado vacio).
- No se menciona soporte de tool calling, agentes ni modo de razonamiento.

## Casos de uso

- Digitalizacion de formularios administrativos tailandeses: el modelo extrae campos y los estructura en Markdown con tablas HTML, adecuado para documentos bilingues th/en como el formulario peor evaluado en la model card.
- Conversion de diapositivas y temarios academicos a Markdown: pensado para material de curso en tailandes e ingles, con formulas representadas en `$$...$$`.
- Extraccion de tablas de informes a HTML: util para pipelines de ingestion documental donde se necesita preservar la estructura tabular.
- Procesamiento por lotes en CPU o Mac: al ejecutarse con llama.cpp sin PyTorch ni vLLM, permite desplegar OCR documental en equipos sin GPU dedicada.
- Servicio de parsing documental via API: `llama-server` expone un endpoint compatible con `DocumentParser`, lo que facilita integrarlo en aplicaciones existentes que ya usan el cliente de NVIDIA.
- Digitalizacion de libros de texto tailandeses: la ventana de contexto de 16384 tokens y el limite de generacion de 8744 tokens permiten procesar paginas completas con tablas y formulas.
- Extraccion de texto contenido en imagenes dentro de documentos: la tarea `predict_text_in_pic` permite recuperar texto de figuras y diagramas.

## Benchmarks y rendimiento

La model card no publica benchmarks frente a otros modelos, pero si una comparativa de calidad de las cuantizaciones GGUF frente al modelo PyTorch en F32, evaluada sobre 30 paginas de desarrollo (CU-DocBench, diapositivas, temarios, formularios, informes y libros de texto en tailandes e ingles, no vistas en entrenamiento), con decodificacion greedy y una mediana de 568 tokens por pagina:

| Ficheros | Markdown identico a PyTorch | Error de caracteres vs PyTorch, media (peor pagina) | Cortado en el limite de tokens | Bucles |
|---|---|---|---|---|
| Decodificador F16 + mmproj F16 | 30 de 30 | 0,00% | 0 | 0 |
| Decodificador Q8_0 + mmproj F16 | 24 de 30 | 1,30% (31,3%) | 0 | 0 |
| Decodificador F32 + mmproj F32 (no publicado) | 30 de 30 | 0,00% | 0 | 0 |

Las diferencias observadas con Q8_0 incluyen saltos de linea o bloques en otra posicion, `\|` en lugar de `|` en formulas, y celdas o campos de formulario leidos con otra disposicion. La peor pagina (un formulario bilingue) sale mas larga, con lineas divididas de forma distinta y una fila de tabla fusionada de otra manera. Ninguna pagina entra en bucle ni se corta.

## Requisitos de hardware

- VRAM estimada: el decodificador F16 ocupa 382 MB y el mmproj F16 917 MB (unos 1,3 GB en total); el decodificador Q8_0 ocupa 204 MB (unos 1,1 GB con el mmproj).
- GPU recomendadas: no se especifican modelos concretos; la model card indica que funciona en GPU de consumo con `-DGGML_CUDA=ON` en la compilacion.
- Cabe en GPU de consumo: si, dado el tamano reducido de los ficheros (repo de 1,5 GB).
- Opciones de despliegue: llama.cpp (fork `nemotron-parse` de iapp-technology), con `llama-mtmd-cli` para linea de comandos y `llama-server` como servidor; no es compatible con el llama.cpp upstream.
- Latencia y throughput: no disponibles.
- Nota de compilacion: en macOS se usa Metal por defecto; `-DLLAMA_USE_PREBUILT_UI=OFF` evita descargar la UI web del servidor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| OpenThai2.2-OCR-Markdown (GGUF) | 192M decodificador + 439M vision/neck | 16384 tokens | th, en | openmdw-1.1 | GGUF |
| OpenThai2.1-OCR-Markdown-20261118-GGUF | no disponible | no disponible | th, en | no disponible | GGUF |
| NVIDIA Nemotron 3.5 Parse | 0,63B | no disponible | no disponible | no disponible | no disponible |

La model card indica que los pesos GGUF de la version 2.1 permanecen en `iapp/OpenThai2.1-OCR-Markdown-20261118-GGUF` y que su Q8_0 era identico en las 30 paginas de evaluacion, mientras que el Q8_0 de 2.2 presenta derivas. No se dispone de datos de rendimiento comparativo entre versiones ni frente al modelo base.

## Limitaciones y advertencias

- La arquitectura no esta en el llama.cpp upstream: es obligatorio compilar el fork `nemotron-parse` de iapp-technology.
- El decodificador Q8_0 introduce derivas en 6 de 30 paginas evaluadas (error de caracteres medio del 1,30%, peor pagina 31,3%); para reproducir exactamente la salida PyTorch hay que usar F16.
- El modelo solo cubre tailandes e ingles; no se menciona soporte de otros idiomas.
- La salida cruda no es Markdown directo: requiere el post-procesado de `DocumentParser` para obtener Markdown con tablas HTML y formulas.
- `llama-server` lee `repeat_penalty` en lugar de `repetition_penalty` de vLLM; para salida determinista hay que arrancar con `--repeat-penalty 1.0` y pasar `temperature=0.0` y `repetition_penalty=1.0`.
- `--repeat-last-n -1` desactiva la penalizacion en este fork en lugar de extenderla.
- Las paginas en blanco se omiten y devuelven resultado vacio.
- La licencia openmdw-1.1 esta etiquetada como `other` en el Hub; no se detallan en la informacion disponible las restricciones para uso comercial.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni comportamiento fuera de los dominios documentales evaluados.
- La model card no detalla el dataset de entrenamiento ni el proceso de ajuste.

## Enlaces

- Repositorio GGUF: https://huggingface.co/iapp/OpenThai2.2-OCR-Markdown-20261127-GGUF
- Modelo base (pesos originales): https://huggingface.co/iapp/OpenThai2.2-OCR-Markdown-20261127
- Version anterior GGUF: https://huggingface.co/iapp/OpenThai2.1-OCR-Markdown-20261118-GGUF
- Fork de llama.cpp: https://github.com/iapp-technology/llama.cpp (rama `nemotron-parse`)
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- Recursos de la model card: https://huggingface.co/datasets/iapp/OpenThai2.0-model-card-assets
