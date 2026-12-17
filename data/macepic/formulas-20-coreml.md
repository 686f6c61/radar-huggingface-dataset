# MacEpic/formulas-20-coreml

## Resumen

formulas-20-coreml es un paquete de modelos Core ML publicado por MacEpic que convierte una imagen con una expresion matematica impresa en su representacion en LaTeX. Se distribuye como un encoder y un decoder de un paso, ambos en formato `.mlmodelc`, acompanados de un `bundle.json` con tamanos y hashes SHA-256 de los 10 ficheros que componen el repositorio (23.350.376 bytes en total, unos 0,1 GB). El modelo emplea compresion de pesos INT8.

La relevancia de esta ficha es limitada: no se trata de un modelo de lenguaje generativo, sino de un modelo de vision especializado en reconocimiento de formulas. Su interes practico esta en la integracion nativa en el ecosistema Apple (Core ML), lo que permite ejecucion local en dispositivos Mac sin dependencias de servidores externos. La licencia restringe el uso en exclusiva a aplicaciones de MacEpic, por lo que no es utilizable en proyectos de terceros.

No se dispone de informacion sobre arquitectura interna, datos de entrenamiento, idiomas ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (encoder y decoder Core ML, inferencia en dos etapas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo declara un limite de tokens en sus metadatos, sin cifra publicada) |
| Tipos de cuantizacion | compresion de pesos INT8 |
| Idiomas soportados | no disponible |
| Licencia | other (uso exclusivo para aplicaciones de MacEpic) |
| Formato de pesos | Core ML (`.mlmodelc`), mas `bundle.json` con hashes SHA-256 |

## Arquitectura y entrenamiento

El paquete se organiza en dos componentes: `formulas-20-encoder.mlmodelc`, con una funcion estatica por cada tamano de lienzo de entrada, y `formulas-20-decoder.mlmodelc`, un decoder de un solo paso con una funcion por cada longitud de memoria. Los metadatos del modelo incluyen los lienzos admitidos, el vocabulario, el limite de tokens y la version de preprocesado, lo que sugiere un pipeline de vision seguido de decodificacion autoregresiva por pasos controlada externamente.

No se ha publicado informacion sobre el numero de parametros, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de ajuste como RLHF o DPO. Tampoco se detalla la innovacion tecnica concreta mas alla de la compresion INT8 y la exportacion a Core ML.

## Capacidades

- Reconocimiento de una unica expresion matematica impresa por imagen.
- Salida en formato LaTeX.
- Inferencia local en el ecosistema Apple mediante Core ML.
- Soporte de multiples tamanos de lienzo de entrada (una funcion estatica por lienzo).
- Decodificacion en un paso con funciones separadas por longitud de memoria.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No se documenta vision general, audio ni modo de razonamiento extendido.

## Casos de uso

- Digitalizacion de apuntes y libros de texto en aplicaciones Mac: el modelo recibe una imagen recortada de una formula impresa y devuelve LaTeX listo para pegar en un editor, aprovechando la ejecucion local de Core ML sin conexion.
- Conversion de articulos cientificos a LaTeX: integrado en un flujo que segmenta las formulas de un PDF y las pasa una a una al modelo para reconstruir el documento fuente.
- Accesibilidad en documentos tecnicos: transcripcion de formulas a LaTeX para lectores de pantalla o para renderizado en formatos accesibles.
- Indexacion y busqueda de contenido matematico: extraccion de LaTeX de capturas o escaneos para alimentar un indice de busqueda simbolica.
- Herramientas educativas en macOS: correccion o comparacion de formulas escritas por estudiantes frente a una solucion de referencia, siempre dentro de una aplicacion de MacEpic por la licencia.
- Automatizacion de pipelines de publicacion: conversion por lotes de figuras con formulas a LaTeX antes de la maquetacion, con la ventaja de no requerir GPU ni servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el paquete pesa unos 0,1 GB en disco con pesos INT8, por lo que el consumo de memoria deberia ser reducido, aunque no se publica cifra.
- GPU recomendadas: no disponible; al ser Core ML, el despliegue natural es en chips Apple (serie M) con Neural Engine o GPU integrada.
- Compatibilidad con GPU de consumo: no disponible; no se documenta soporte en GPU NVIDIA o AMD.
- Opciones de despliegue: Core ML en macOS/iOS; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones internas de este modelo, y no se identifican alternativas comparables en la informacion proporcionada. La comparativa queda como no disponible.

## Limitaciones y advertencias

- Licencia restrictiva: el uso esta licenciado en exclusiva para aplicaciones de MacEpic, lo que impide su empleo en proyectos de terceros o comerciales ajenos.
- Procesa una unica expresion impresa por imagen; no se documenta manejo de formulas manuscritas ni de multiples expresiones en una misma entrada.
- No se publican datos de precision, sesgos ni tasas de alucinacion o error de transcripcion.
- No se documentan idiomas soportados ni el vocabulario completo, por lo que el comportamiento con notacion no estandar es desconocido.
- Dependencia del ecosistema Core ML: no es portable a entornos Linux o Windows sin conversion adicional.
- El repositorio registra 0 descargas y 0 likes, y no incluye pipeline declarado, lo que limita la validacion por parte de la comunidad.
- No hay informacion sobre el origen de los datos de entrenamiento ni sobre posibles sesgos en la distribucion de formulas reconocidas.

## Enlaces

- Hugging Face: https://huggingface.co/MacEpic/formulas-20-coreml
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
