# mradermacher/SenseArabic-27B-Instruct-GGUF

## Resumen

SenseArabic-27B-Instruct-GGUF es una cuantizacion estatica en formato GGUF del modelo SenseArabic-27B-Instruct, desarrollado originalmente por SenseTimeMEA. Este repositorio, mantenido por mradermacher, distribuye los pesos convertidos a cuantizaciones de llama.cpp para facilitar su ejecucion en hardware de consumo y entornos de inferencia local. El modelo base esta orientado a tareas de instruccion en arabe, segun se desprende de su nombre y de su origen.

La ficha se basa unicamente en los metadatos disponibles en Hugging Face y en la model card del repositorio de cuantizacion. No se dispone de informacion publica sobre la arquitectura del modelo base, el dataset de entrenamiento, la licencia ni los idiomas oficialmente soportados mas alla de la indicacion implicita de arabe en el nombre.

El dato de parametros totales reportado en safetensors (460.730.096) es llamativamente bajo para un modelo etiquetado como "27B", lo que sugiere que puede tratarse de un artefacto de medicion o de un subconjunto de pesos. Se indica esta discrepancia de forma explicita en la tabla de especificaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, no confirmado) |
| Parametros totales | 460.730.096 segun safetensors; el nombre indica 27B (dato no coherente, ver advertencias) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible (el nombre sugiere arabe) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas de llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base SenseArabic-27B-Instruct en la documentacion proporcionada. El repositorio es una conversion a GGUF realizada con la herramienta de cuantizacion de mradermacher (convert_type: hf, quantize_version: 2, output_tensor_quantised: 1), que genera un conjunto de cuantizaciones estaticas a partir de los pesos originales en formato Hugging Face.

No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. El unico dato tecnico relevante es que se ofrecen cuantizaciones desde Q2_K hasta Q8_0 y f16, lo que permite ajustar el equilibrio entre calidad y requisitos de memoria.

## Capacidades

- Generacion de texto e instruccion: el sufijo "Instruct" indica ajuste para seguir instrucciones, aunque no se detallan las capacidades concretas.
- Idiomas: el nombre del modelo apunta a un enfoque en arabe; no se confirma soporte multilingue adicional.
- Razonamiento, codigo, matematicas, vision, audio, tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Inferencia local en hardware de consumo: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo con llama.cpp u Ollama en equipos con GPU de gama media, reduciendo el uso de memoria frente a los pesos f16.
- Despliegue en servidores sin GPU dedicada: las variantes Q2_K y Q3_K_S posibilitan la ejecucion en CPU con requisitos de RAM moderados, a costa de una perdida de calidad.
- Procesamiento de texto en arabe: dado el nombre del modelo, es adecuado para tareas de generacion y comprension de texto en arabe, aunque no se documentan evaluaciones que lo confirmen.
- Prototipado rapido de aplicaciones de chat: la disponibilidad de multiples cuantizaciones permite iterar entre velocidad y calidad segun la fase del desarrollo.
- Integracion en pipelines con llama.cpp: el formato GGUF es compatible con herramientas como llama.cpp, Ollama y servidores compatibles con la API de llama.cpp, lo que facilita su incorporacion en flujos existentes.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye un rango amplio de cuantizaciones (desde Q2_K hasta Q8_0), util para medir el impacto de la cuantizacion en la calidad de salida sobre un mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable, ya que el dato de parametros (460 millones) no es coherente con el nombre del modelo (27B). Si el modelo tuviera realmente 27B parametros, las cuantizaciones Q4_K_M requeririan aproximadamente 16-17 GB de memoria, Q8_0 en torno a 28-29 GB y f16 unos 54 GB; estas cifras son estimaciones teoricas y no datos confirmados.
- GPU recomendadas: no disponible. Si se confirma el tamano de 27B, serian necesarias GPUs como A100 40 GB, H100 o RTX 4090 (24 GB) para cuantizaciones bajas.
- Cabe en GPU de consumo: no confirmado; depende del tamano real del modelo.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se dispone de informacion sobre el modelo base ni sobre alternativas comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Discrepancia en el numero de parametros: el campo de safetensors indica 460.730.096 parametros, mientras que el nombre del modelo indica 27B. Esta incoherencia debe resolverse antes de planificar el despliegue, ya que afecta directamente a los requisitos de memoria.
- Licencia no especificada: no se indica la licencia del modelo base ni de la cuantizacion, por lo que no se puede confirmar el uso comercial.
- Idiomas no confirmados: aunque el nombre sugiere arabe, no se documenta el conjunto de idiomas soportados.
- Sin benchmarks: no hay evaluaciones publicadas que permitan estimar la calidad del modelo.
- Riesgo de alucinacion: inherente a los modelos generativos; no se dispone de evaluaciones especificas.
- Sesgos: no documentados.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso o validacion por parte de la comunidad.
- La cuantizacion introduce perdida de calidad, especialmente en las variantes Q2_K y Q3_K_S; para produccion se recomienda Q4_K_M o superior.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/SenseArabic-27B-Instruct-GGUF
- Modelo base: https://huggingface.co/SenseTimeMEA/SenseArabic-27B-Instruct
