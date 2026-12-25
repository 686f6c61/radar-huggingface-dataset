# litert-community/granite-docling-258M

## Resumen

granite-docling-258M es un modelo de vision-lenguaje (VLM) de IBM disenado para la conversion de documentos, y es el modelo que da soporte a Docling. Recibe una imagen de pagina y el prompt `Convert this page to docling.` y genera DocTags, un marcado estructurado que recoge elementos de maquetacion, la estructura de tablas en formato OTSL, codigo y formulas; despues, docling-core lo transforma sin perdidas a Markdown, HTML o JSON. Con 258M de parametros, es uno de los modelos de document-AI mas pequenos capaces de capturar la estructura de las tablas, no solo el texto.

El repositorio analizado es la conversion de litert-community del modelo base `ibm-granite/granite-docling-258M` al formato LiteRT-LM (`.litertlm`), pensado para ejecucion on-device con el runtime LiteRT-LM de Google. El archivo ocupa unos 338 MB y lleva el encoder de vision en int8 y el decodificador con pesos int8 y computo en punto flotante.

Es relevante porque demuestra que la extraccion estructurada de documentos (tablas, maquetacion, formulas) es viable en CPU de movil y de portatil sin GPU, con una huella de memoria reducida, lo que abre la puerta a flujos de digitalizacion offline en dispositivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM: encoder de vision SigLIP-base p16 (512x512, 1024 patches) + pixel-shuffle x4 + conector Linear, y decodificador tipo Llama (576-dim, 30 capas, GQA 9/3, vocabulario de 100k) |
| Parametros totales | 258M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 (KV cache) |
| Tipos de cuantizacion | Vision int8; decodificador con pesos int8 y computo float; int4 probado y descartado por corromper DocTags |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`, ~338 MB) |

## Arquitectura y entrenamiento

El modelo combina un tower de vision SigLIP-base p16 que procesa imagenes de 512x512 en 1024 patches, aplica un pixel-shuffle x4 y un conector Linear, y comprime la imagen a 64 tokens visuales. El decodificador es un transformer de arquitectura Llama con dimension 576, 30 capas, atencion con GQA de 9 cabezas de consulta y 3 de clave/valor, y un vocabulario de 100.000 tokens. En esta conversion el tower de vision esta cuantizado a int8 y el decodificador usa pesos int8 con computo en float.

El modelo base fue entrenado con division de imagen (tiles mas una vista global), pero este archivo LiteRT-LM ejecuta solo la ruta de vista global a 512, por lo que es sensible al filtro exacto de reescalado. Los detalles del dataset de entrenamiento, el numero de tokens y si hubo RLHF o DPO no estan disponibles en la informacion proporcionada.

## Capacidades

- Conversion de imagenes de pagina a DocTags, un marcado estructurado con elementos de maquetacion.
- Reconocimiento de estructura de tablas en formato OTSL, incluyendo celdas y rejilla completa.
- Extraccion de codigo y formulas contenidos en la pagina.
- Salida convertible a Markdown, HTML o JSON mediante docling-core.
- Procesamiento de imagen y texto (image-text-to-text) con prompts en lenguaje natural.
- Ejecucion on-device en CPU, sin necesidad de GPU.
- Soporte de etiquetas think: no disponible.
- Soporte de tool calling o function calling: no disponible.
- Capacidades de agentes o razonamiento multi-paso: no disponibles.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Digitalizacion offline de facturas y albaranes en movil: la app reescala la captura a 512x512 BILINEAR, el modelo emite DocTags con la tabla de lineas y docling-core genera JSON para contabilidad, sin enviar datos a la nube.
- Extraccion de tablas de informes corporativos: para paginas con texto legible a 512, el modelo reconstruye la rejilla OTSL y sus celdas (25/25 celdas correctas en la prueba sintetica de 5x6), adecuado para pipelines de analisis de datos.
- Procesamiento en lote en estaciones de trabajo sin GPU: el backend CPU alcanza 64 tok/s de decodificacion y 912 tok/s de prefill en un Apple M4 Max, con TTFT de 0.57 s, suficiente para convertir paginas individuales en ~5.2 s.
- Integracion en aplicaciones de escaneo con privacidad: al ejecutarse en CPU de Android, los documentos sensibles permanecen en el dispositivo, cumpliendo requisitos de confidencialidad.
- Investigacion y prototipado de parsers documentales: sirve como referencia ligera de Docling para comparar estrategias de troceado de pagina y de reescalado.
- Funcion de asistentes en apps de accesibilidad: convierte paginas impresas a Markdown legible por lectores de pantalla, ejecutandose en el movil sin conexion.
- Autenticacion y archivado de documentos legales: la salida DocTags permite conservar la estructura jerarquica del documento (titulos, listas, tablas) para busqueda posterior.

## Benchmarks y rendimiento

Prueba de estructura sobre una pagina sintetica de informe con una tabla 5x6, decodificacion greedy:

| Dispositivo | Entorno | Resultado | Tiempo por pagina | Tokens de salida |
|---|---|---|---|---|
| Apple M4 Max | litert-lm 0.15.0 (CPU) | Titulo exacto, rejilla 5x6 completa, 25/25 celdas correctas, parada limpia | 5.2 s | ~240 |
| Galaxy S26 (SM8850) | LiteRT-LM v0.16.1 CLI (CPU) | Titulo exacto, rejilla completa, 25/25 celdas correctas, parada limpia | 35.4 s | 1025 |
| Galaxy S26 (Gallery 1.0.18, Ask Image) | CPU | 25/25 celdas correctas | 34.7 s | no disponible |

Rendimiento del camino de texto (`litert-lm benchmark -p 256 -d 256 --runs 3 --cache no`):

| Dispositivo | Backend | Prefill (tok/s) | Decode (tok/s) | TTFT |
|---|---|---|---|---|
| Apple M4 Max (litert-lm 0.15.0) | CPU | 912 | 64.0 | 0.57 s |

El encoder de vision se ejecuta una vez por imagen (~0.5 s en M4 Max CPU) y no esta incluido en la tabla. La conversion del tower de vision tiene correlacion 1.000 en fp32 y 0.98 en int8 respecto al original, con salida estructuralmente identica. Las dos ejecuciones en Galaxy S26 fueron identicas byte a byte.

## Requisitos de hardware

- Memoria: archivo de ~338 MB; la KV cache de 4096 tokens y el activamento no se detallan, por lo que la VRAM/RAM exacta no esta disponible.
- GPU: el archivo no crea motor GPU; el delegado GPU rechaza la proyeccion cuantizada 576x576 en la inicializacion del kernel (`Shape mismatch: {576,1,1,576} vs {1,1,576,576}`), tanto en macOS como en Android OpenCL. CPU es el backend previsto.
- Ejecucion en consumer: verificado en CPU de Apple M4 Max y en CPU de Galaxy S26 (SM8850). No se reportan pruebas en RTX 4090, A100, H100 ni otras GPU.
- Despliegue: runtime LiteRT-LM (CLI, Google AI Edge Gallery 1.0.18 en Android, Swift runtime en iPhone/macOS). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificacion de 64 tok/s y prefill de 912 tok/s en M4 Max CPU; 5.2 s por pagina en M4 Max y 35.4 s por pagina en Galaxy S26.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| litert-community/granite-docling-258M | 258M | 4096 | LiteRT-LM (int8) | Apache-2.0 | Hugging Face, on-device |
| ibm-granite/granite-docling-258M | 258M | no disponible | Transformers | Apache-2.0 | Hugging Face |
| Otros VLM de document parsing | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Contrato de entrada estricto: la imagen debe reescalarse a 512x512 con BILINEAR en la aplicacion antes de enviarla; con otro filtro o con una imagen mayor, el modelo puede alucinar la pagina en lugar de transcribirla.
- Paginas densas de varias columnas y formulas pequenas se degradan en el modo de vista global unica; en esos casos hay que trocear la pagina en recortes desde la aplicacion.
- No es un modelo de razonamiento ni de agentes: no hay tool calling, ni modo thinking, ni capacidades multi-paso documentadas.
- El riesgo de alucinacion de contenido de pagina es real ante entradas fuera del contrato (filtro o tamano incorrectos).
- Sin soporte GPU en este archivo; el rendimiento depende del CPU y en moviles puede pasar de 30 s por pagina.
- La cuantizacion int4 no es valida para este decodificador: corrompe las etiquetas DocTags.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingue.
- La Gallery muestra DocTags como texto plano con las etiquetas ocultas; hay que pasar la salida a docling-core para obtener Markdown o HTML.
- La licencia Apache-2.0 permite uso comercial, pero no se documentan restricciones adicionales ni sesgos conocidos.

## Enlaces

- Repositorio LiteRT-LM en Hugging Face: https://huggingface.co/litert-community/granite-docling-258M
- Modelo base IBM: https://huggingface.co/ibm-granite/granite-docling-258M
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Docling: https://github.com/docling-project/docling
- docling-core: https://github.com/docling-project/docling-core
- Google AI Edge Gallery: https://github.com/google-ai-edge/gallery
