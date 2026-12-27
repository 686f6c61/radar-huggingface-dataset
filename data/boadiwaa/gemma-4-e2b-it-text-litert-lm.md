# Boadiwaa/gemma-4-E2B-it-text-litert-lm

## Resumen

`Boadiwaa/gemma-4-E2B-it-text-litert-lm` es un derivado recortado del modelo `google/gemma-4-E2B-it` de Google, empaquetado en formato LiteRT-LM para inferencia en dispositivo (on-device). El autor, Boadiwaa, lo creo para Decode My Labs, una aplicacion Android que explica resultados de analiticas en el propio telefono. El repositorio contiene dos variantes: una copia solo de texto que conserva el tokenizador completo de 262.144 piezas y otra de 78.000 piezas orientada a ingles con vocabulario medico.

La relevancia practica es que elimina los codificadores de vision y audio, los marcadores de fin de imagen y audio y el borrador de prediccion multi-token usado para decodificacion especulativa, reduciendo el tamano del archivo de 2.583.085.056 bytes a 2.211.357.552 bytes (variante completa) y 1.157.735.504 bytes (variante 78k). No se reentreno ni se recuantizo nada: los archivos se desempaquetaron y reempaquetaron con `litert-lm` 0.20.1. Es un ejemplo de optimizacion de despliegue movil mediante poda de componentes multimodales y reduccion de vocabulario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Gemma 4 E2B-it, sin vision ni audio) |
| Parametros totales | no disponible (el tamano del repo es de 3,4 GB; no se indica el numero de parametros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor indica que no se recuantizo; el formato LiteRT-LM es de ejecucion en dispositivo) |
| Idiomas soportados | Todos los de Gemma en la variante completa; la variante 78k esta pensada para ingles (con vocabulario medico) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `google/gemma-4-E2B-it` y no fue reentrenado. Las modificaciones son puramente estructurales sobre el artefacto LiteRT-LM: en ambos archivos se eliminaron el codificador y adaptador de vision, el codificador y adaptador de audio, los marcadores de fin de imagen y audio y el borrador de prediccion multi-token empleado para decodificacion especulativa. En la variante de 78.000 piezas se eliminaron ademas 184.144 de las 262.144 piezas del tokenizador y sus filas correspondientes en las 37 tablas que contienen una fila por pieza. Las piezas conservadas cubren el texto de la aplicacion, terminos medicos, nombres de farmacos y enfermedades, unidades y abreviaturas de laboratorio, ingles comun y las piezas mas frecuentes en alfabeto latino.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO, ya que esta ficha se limita a la informacion del repositorio derivado. El proceso de empaquetado se realizo con `litert-lm` 0.20.1 y los archivos tambien cargan en LiteRT-LM 0.10.1 en CPU.

## Capacidades

- Generacion de texto en ingles y en los idiomas cubiertos por el tokenizador heredado.
- Explicaciones en lenguaje llano de resultados de analiticas clinicas (caso de uso principal verificado).
- Extraccion de datos estructurados a partir de informes de laboratorio (10 paginas convertidas a datos, identicas en la variante 78k).
- Manejo de vocabulario medico: nombres de pruebas, farmacos, enfermedades, unidades y abreviaturas.
- Ejecucion en dispositivo bajo LiteRT-LM, sin dependencia de servidor.
- No soporta vision ni audio en ninguna de las dos variantes.
- No verificado: tool calling, decodificacion restringida, contextos largos y otros idiomas.

## Casos de uso

- Explicacion de analiticas en aplicaciones moviles: el modelo convierte valores de laboratorio en explicaciones en lenguaje llano directamente en el telefono, sin enviar datos clinicos a la nube. Es el escenario para el que se creo y el que se valido con 99 prompts con resultados identicos a los de Google.
- Extraccion estructurada de informes: a partir de una pagina de resultados se obtienen campos estructurados; se valido con 10 paginas convertidas a datos de forma identica con la variante 78k.
- Asistentes de salud offline: aplicaciones Android que funcionan sin conectividad y necesitan un modelo pequeno con vocabulario clinico; la variante 78k reduce el peso a 1,16 GB.
- Reduccion del tamano de la aplicacion: los desarrolladores pueden usar la variante 78k para recortar unos 1,05 GB respecto al archivo de Google, a costa de limitar el soporte a ingles.
- Clasificacion y resumen de notas clinicas: el vocabulario conservado incluye farmacos y enfermedades, lo que permite procesar textos medicos en ingles con un modelo de bolsillo.
- Prototipado de inferencia on-device: sirve como referencia para quien quiera podar un modelo LiteRT-LM y medir el impacto en calidad con sus propios prompts.
- Despliegue en dispositivos con poca memoria: al eliminar codificadores multimodales y el borrador especulativo, el consumo de memoria y almacenamiento baja respecto al artefacto original.

## Benchmarks y rendimiento

El autor publica comparaciones cualitativas en CPU con LiteRT-LM 0.20.1, tomando siempre el token mas probable:

| Prompts | Archivo solo texto frente al de Google | Archivo 78k frente al solo texto |
|---|---|---|
| 99 explicaciones en lenguaje llano de un resultado de laboratorio | 99 identicas | 99 identicas |
| 10 paginas de informe de laboratorio convertidas a datos | No ejecutado | 10 identicas |
| 52 explicaciones con pruebas, medicamentos y condiciones raras | No ejecutado | 51 identicas, 1 reformulada |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Tampoco se han medido latencia ni throughput.

## Requisitos de hardware

- VRAM o memoria: no disponible de forma explicita; el archivo de la variante completa ocupa 2.211.357.552 bytes y el de 78k 1.157.735.504 bytes, por lo que la memoria necesaria sera del mismo orden.
- GPU recomendadas: no disponible. Las pruebas publicadas se hicieron en CPU.
- Cabe en GPU de consumo: no verificado; el modelo esta orientado a dispositivos moviles Android mediante LiteRT-LM.
- Opciones de despliegue: LiteRT-LM 0.20.1 y 0.10.1 (verificado en CPU). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- No probado: GPU, NPU, tool calling, decodificacion restringida y contextos largos.

## Comparativa con modelos similares

| Modelo | Formato | Tamano | Multimodal | Idiomas | Licencia |
|---|---|---|---|---|---|
| `Boadiwaa/gemma-4-E2B-it-text-litert-lm` (completo) | `.litertlm` | 2.211.357.552 bytes | No | Todos los de Gemma | Apache 2.0 |
| `Boadiwaa/gemma-4-E2B-it-text-litert-lm` (78k) | `.litertlm` | 1.157.735.504 bytes | No | Ingles (vocabulario medico) | Apache 2.0 |
| `litert-community/gemma-4-E2B-it-litert-lm` | `.litertlm` | 2.583.085.056 bytes | Si (imagen y audio) | Todos los de Gemma | Apache 2.0 |

La comparativa se limita a las tres variantes del mismo modelo base; no se dispone de datos de benchmarks frente a otros modelos de la misma categoria.

## Limitaciones y advertencias

- Las variantes no procesan imagenes ni audio.
- La variante 78k esta restringida a texto en ingles similar a los prompts probados; el autor recomienda probarla con prompts propios antes de usarla. Con una lista de piezas mas pequena se produjo un error ortografico en el nombre de una prueba de laboratorio rara.
- El modelo conserva los errores del modelo base, incluida la alucinacion propia de un modelo de lenguaje.
- No es un dispositivo medico y no se entreno adicionalmente con texto clinico; una aplicacion sanitaria debe incorporar sus propias comprobaciones sobre lo que muestra.
- No verificado: tool calling, decodificacion restringida, contextos largos, otros idiomas, GPU y NPU.
- Licencia Apache 2.0, la misma que Gemma 4 E2B-it; el autor aclara que estas copias no estan hechas ni respaldadas por Google.
- No se han publicado datos sobre sesgos, numero de parametros, contexto ni cuantizaciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Boadiwaa/gemma-4-E2B-it-text-litert-lm
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Repositorio fuente del artefacto LiteRT-LM: https://huggingface.co/litert-community/gemma-4-E2B-it-litert-lm (revision `7fa1d78473894f7e736a21d920c3aa80f950c0db`)
