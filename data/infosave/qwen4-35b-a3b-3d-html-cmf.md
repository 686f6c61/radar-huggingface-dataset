# infosave/Qwen4-35B-A3B-3D-HTML-cmf

## Resumen

Qwen4-35B-A3B-3D-HTML-cmf es un ajuste fino del modelo base Qwen/Qwen4-35B-A3B, desarrollado por el usuario infosave, especializado en la generacion de escenas y juegos 3D autocontenidos en un unico archivo HTML. A partir de una descripcion textual, el modelo escribe el marcado, los estilos y el codigo three.js necesario para renderizar la escena, cargando las librerias desde una CDN. El modelo base es una arquitectura de mezcla de expertos (MoE) con 256 expertos por capa, de los cuales 8 se activan por token, distribuidos en 40 capas.

La innovacion principal de este ajuste es el metodo DTG-MA implementado en la herramienta cortiq: en lugar de reentrenar los pesos o el enrutador de expertos, se anaden 5,26 millones de multiplicadores (22 MB) que se pliegan directamente sobre los pesos existentes. Esto permite incorporar una habilidad nueva con un coste de almacenamiento minimo y sin modificar la arquitectura del modelo base.

El modelo esta pensado para desarrolladores que necesitan generar prototipos interactivos de escenas 3D, visualizaciones o pequenos juegos a partir de lenguaje natural, con la ventaja de producir un artefacto desplegable de forma inmediata. Se distribuye bajo licencia Apache 2.0 y soporta ingles, ruso y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 256 expertos por capa, 8 activos por token, 40 capas |
| Parametros totales | 35B (heredados del modelo base Qwen4-35B-A3B) |
| Parametros activos | A3B (aproximadamente 3B activos por token, segun nomenclatura del modelo base) |
| Longitud de contexto | 32.768 tokens (longitud de los registros de entrenamiento) |
| Tipos de cuantizacion | q4tp (31,4 GB) y q8_2f (56,5 GB), en formato propietario .cmf |
| Idiomas soportados | Ingles, ruso, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | .cmf (formato propietario de cortiq); no se distribuyen safetensors ni GGUF |
| Tamano del repositorio | 89,4 GB |
| Libreria de inferencia | cortiq (CLI en Rust, con soporte CUDA, CPU, Vulkan y Apple Metal) |
| Modelo base | Qwen/Qwen4-35B-A3B (finetune) |
| Descargas | 182 |
| Fecha de creacion | 6 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer MoE de Qwen4-35B-A3B: 40 capas con 256 expertos cada una, de los cuales 8 se activan por token. El ajuste fino no modifica ni los pesos del modelo base ni el enrutador de expertos; en su lugar, el metodo DTG-MA de cortiq introduce 5,26 millones de multiplicadores (un total de 22 MB, uno por cada neurona de cada experto en las 40 capas) que se pliegan sobre los pesos existentes. Esto significa que la habilidad 3D se incorpora como una transformacion aditiva sobre los parametros originales, sin necesidad de reentrenar la red completa.

El entrenamiento se realizo sobre registros completos de hasta 32.768 tokens en una unica GPU NVIDIA RTX PRO 6000 (96 GB). El modelo se entreno con un system prompt especifico (incluido en el repositorio como `system_prompt.txt`) y sin modo de razonamiento extendido (sin etiquetas think), por lo que se recomienda invocarlo con `--system` y `--no-think`. No se especifica en la informacion disponible el numero total de tokens de entrenamiento ni la composicion exacta del dataset, mas alla de que los prompts de evaluacion provienen de las mismas fuentes que los datos de entrenamiento.

## Capacidades

- Generacion de archivos HTML autocontenidos con marcado, estilos y codigo three.js para escenas 3D interactivas.
- Creacion de juegos sencillos en el navegador (por ejemplo, Hill Climb Racing, billar, laberintos) a partir de una descripcion textual.
- Generacion de visualizaciones 3D y disenos de interfaz (pantallas de inicio, paneles de ajustes, etiquetas) en el estilo de los datos de entrenamiento.
- Carga de librerias desde CDN, lo que permite que el archivo resultante funcione sin dependencias locales.
- Soporte multilingue en ingles, ruso y chino.
- Capacidad de generar respuestas de 9.342 a 13.426 tokens por pagina, con escenas grandes que alcanzan hasta 25.000 tokens.
- No se menciona soporte de tool calling, function calling ni capacidades de agente en la informacion disponible.
- No se menciona soporte de vision, audio ni modo de razonamiento extendido (de hecho, se entrena explicitamente sin thinking).

## Casos de uso

- Prototipado rapido de escenas 3D: un disenador describe una escena (por ejemplo, "un acuario con peces que huyen del cursor y burbujas, con rotacion de camara con el raton") y obtiene un archivo HTML listo para abrir en el navegador, lo que acelera la iteracion sobre conceptos visuales.
- Generacion de pequenos juegos web: el modelo produce juegos jugables (billar, carreras, laberintos) en un unico archivo, adecuados para demos, pruebas de concepto o contenido educativo interactivo.
- Visualizaciones cientificas o de datos en 3D: se puede describir una visualizacion (por ejemplo, una maquina de Rube Goldberg o un arbol neon) y el modelo genera el codigo three.js correspondiente, util para comunicacion tecnica.
- Creacion de contenido para portfolios o paginas de aterrizaje: las escenas generadas incluyen pantallas de inicio y paneles de ajustes, lo que permite integrarlas como elementos interactivos en sitios web.
- Educacion y aprendizaje de three.js: los archivos generados sirven como ejemplos funcionales de codigo three.js con marcado y estilos, utiles para ensenar desarrollo web 3D.
- Generacion de demos para presentaciones o pruebas de concepto: dado que el modelo produce un artefacto autocontenido, se puede compartir y ejecutar sin infraestructura adicional, lo que facilita la validacion rapida de ideas.
- Automatizacion de pruebas de renderizado: los archivos generados pueden abrirse en Chromium con SwiftShader para verificar que no hay errores de JavaScript y que la escena se renderiza, como hace el propio autor en su evaluacion.

## Benchmarks y rendimiento

El autor publica resultados sobre 16 prompts retenidos (no vistos en entrenamiento) y sobre 16 registros retenidos de hasta 32.768 tokens. La evaluacion de paginas se realizo abriendo cada archivo en Chromium sin GPU (SwiftShader) y tomando una captura a los 8 segundos en una ventana de 1280x800; una pagina se considera funcional si no hay errores de JavaScript en consola y la captura muestra una imagen. No se probo la interactividad.

| Metrica | Base | Con la habilidad |
|---|---|---|
| Paginas funcionales (de 16) | 8 | 11 |
| Paginas corregidas | — | 5 |
| Paginas rotas | — | 2 |
| Perplejidad q4tp (respuesta de referencia) | 1,574 | 1,537 |
| Perplejidad q8_2f (respuesta de referencia) | 1,562 | 1,526 |
| Tokens correctos en primera posicion q4tp | 85,63% | 85,95% |
| Tokens correctos en primera posicion q8_2f | 85,81% | 86,11% |

Resultados por prompt (base vs. con habilidad):

| Prompt | Base | Con habilidad |
|---|---|---|
| Snow globe | error de script | funciona |
| Billiards | funciona | error de script |
| Hill Climb Racing | funciona | funciona |
| Teardown: voxel destruction | error de script | funciona |
| Rube Goldberg machine | error de script | error de script |
| A cat in the city | funciona | funciona |
| A TV playing Tom and Jerry | error de script | error de script |
| A robot finds its way out of a maze | funciona | funciona |
| Complex motion design | funciona | funciona |
| Neon tree | error de script | funciona |
| Mechanical bee | error de script | funciona |
| Island with a flying dragon | funciona | funciona |
| Pelican & Flying Tesla | error de script | funciona |
| Pixel construction | funciona | error de script |
| A corner shop on a rainy night | funciona | funciona |
| Underwater world | error de script | error de script |

Rendimiento de inferencia en NVIDIA RTX PRO 6000 Blackwell Server Edition:

| Archivo | Decodificacion | Primer token | Memoria pico |
|---|---|---|---|
| q4tp (31,4 GB) | 157 tok/s | 3,2–13,4 s | 21,3 GiB |
| q8_2f (56,5 GB) | 117 tok/s | 3,2–13,4 s | 36,5 GiB |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 21,3 GiB para el archivo q4tp y 36,5 GiB para el q8_2f, segun las mediciones del autor en una RTX PRO 6000.
- GPU recomendadas: NVIDIA RTX PRO 6000 (96 GB) es la tarjeta usada en las pruebas; por memoria, el q4tp podria caber en GPUs de 24 GB (RTX 3090/4090) y el q8_2f requeriria al menos 48 GB (A6000, A100 40/80 GB, H100).
- Cabe en GPU de consumo: el archivo q4tp (21,3 GiB pico) es viable en RTX 3090 o RTX 4090 de 24 GB; el q8_2f no cabe en GPUs de consumo de 24 GB.
- Opciones de despliegue: la unica libreria soportada es cortiq (CLI en Rust), con compilacion para CUDA, CPU, Vulkan y Apple Metal. No hay soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato .cmf es propietario.
- Latencia y throughput: 157 tok/s de decodificacion con q4tp y 117 tok/s con q8_2f en RTX PRO 6000; el primer token tarda entre 3,2 y 13,4 segundos. Las respuestas generadas ocupan entre 9.342 y 13.426 tokens, con escenas grandes de hasta 25.000 tokens.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos en la informacion proporcionada. Como referencia estructural, se compara con el modelo base del que deriva:

| Modelo | Parametros | Contexto | Licencia | Formato | Habilidad 3D HTML |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-3D-HTML-cmf | 35B (3B activos) | 32.768 | Apache 2.0 | .cmf (cortiq) | Si (11/16 paginas funcionales) |
| Qwen/Qwen4-35B-A3B (base) | 35B (3B activos) | no disponible | Apache 2.0 | safetensors (presumiblemente) | No (8/16 paginas funcionales) |
| Otros modelos de generacion de codigo 3D | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado comparaciones con alternativas de la misma categoria (generacion de codigo three.js o HTML 3D) en la informacion disponible.

## Limitaciones y advertencias

- El ajuste mejora el numero de paginas funcionales de 8 a 11 sobre 16 prompts, pero tambien rompe 2 paginas que el modelo base resolvia correctamente (Billiards y Pixel construction), por lo que no es una mejora uniforme.
- La evaluacion no probo interactividad (teclas, raton); solo se verifica que la pagina no lanza errores de JavaScript y muestra una imagen a los 8 segundos.
- El modelo requiere un system prompt especifico y ejecucion sin modo de razonamiento (sin etiquetas think); usarlo de otra forma puede degradar los resultados.
- El formato .cmf es propietario de cortiq, lo que limita el despliegue a esa herramienta y complica la integracion con ecosistemas estandar (vLLM, llama.cpp, etc.).
- El modelo solo soporta ingles, ruso y chino; no se garantiza un rendimiento adecuado en castellano.
- Riesgo de alucinacion en el codigo generado: el propio autor documenta errores de orden de declaracion y errores de script en varias paginas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B puede tener condiciones adicionales que no se detallan en la informacion disponible; conviene verificar la licencia del modelo base.
- El repositorio ocupa 89,4 GB, lo que requiere espacio de almacenamiento considerable aunque solo se descargue uno de los archivos cuantizados.
- No se dispone de informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento, lo que dificulta evaluar riesgos de sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/Qwen4-35B-A3B-3D-HTML-cmf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de cortiq (metodo DTG-MA): https://github.com/infosave2007/cmf
- Pagina de releases de cortiq: https://github.com/infosave2007/cmf/releases
- Ejemplos de paginas generadas: https://huggingface.co/infosave/Qwen4-35B-A3B-3D-HTML-cmf/tree/main/examples
- System prompt: https://huggingface.co/infosave/Qwen4-35B-A3B-3D-HTML-cmf/blob/main/system_prompt.txt
