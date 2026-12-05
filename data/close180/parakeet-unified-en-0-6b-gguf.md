# Close180/parakeet-unified-en-0.6b-gguf

## Resumen

Close180/parakeet-unified-en-0.6b-gguf es una conversión al formato GGUF con cuantización Q8_0 del modelo NVIDIA parakeet-unified-en-0.6b, un sistema de reconocimiento automático del habla (ASR) en inglés. El autor, Close180, publica esta copia para su uso dentro de la aplicación de escritorio Close180 Desktop, sin reentrenamiento ni modificación de los pesos más allá de la conversión de formato y la cuantización.

El modelo original de NVIDIA pertenece a la familia Parakeet, orientada a transcripción de voz a texto, y cuenta con 618.309.121 parámetros según los datos de safetensors del repositorio. Esta versión GGUF está pensada para inferencia local en entornos de escritorio, aprovechando las ventajas de portabilidad y menor huella de memoria del formato GGUF frente a los pesos originales.

La relevancia de esta ficha radica en que permite ejecutar un modelo ASR de tamaño medio en hardware de consumo mediante herramientas compatibles con GGUF, aunque la información publicada por el autor es mínima y no incluye detalles sobre arquitectura interna, datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR de la familia Parakeet de NVIDIA; arquitectura interna no detallada en la informacion disponible) |
| Parametros totales | 618.309.121 |
| Parametros activos | no aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unica cuantizacion publicada) |
| Idiomas soportados | ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (archivo parakeet-unified-en-0.6b-Q8_0.gguf) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo original. Se trata de un modelo de la familia Parakeet de NVIDIA dedicado a reconocimiento automatico del habla, con 618 millones de parametros. El autor de esta copia indica explicitamente que no ha habido reentrenamiento: los pesos originales se convirtieron al formato GGUF y se cuantizaron a Q8_0. Por tanto, las caracteristicas de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF u otras tecnicas) corresponden al modelo base nvidia/parakeet-unified-en-0.6b y no se detallan en la model card de esta conversion.

El unico dato tecnico verificable del proceso de conversion es el hash sha256 del archivo publicado (4b50b6dd862bf6e346929aaf4f5eaacec003bfa3f56462d6c874b41ef2f38795), que permite verificar la integridad de la descarga. No se documentan innovaciones tecnicas adicionales en esta copia.

## Capacidades

- Reconocimiento automatico del habla (ASR) en ingles: transcripcion de audio a texto.
- Conversión de voz a texto (speech-to-text) como tarea principal del pipeline automatic-speech-recognition.
- Ejecucion en formato GGUF, compatible con herramientas de inferencia local que soporten este formato.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision ni audio mas alla de la transcripcion.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma del repositorio.
- No se documentan modos especiales (thinking mode, vision, audio adicional) en la informacion disponible.

## Casos de uso

- Transcripcion de reuniones y notas de voz: el modelo convierte grabaciones en ingles a texto para generar actas o resumenes, aprovechando su tamano contenido (618 M de parametros) para ejecucion local.
- Subtitulado de contenido audiovisual en ingles: integracion en pipelines de postproduccion para generar subtitulos a partir de pistas de audio, con la ventaja de poder ejecutarse en estaciones de trabajo sin GPU de datacenter.
- Dictado por voz en aplicaciones de escritorio: al estar empaquetado en GGUF y orientado a Close180 Desktop, encaja en herramientas de productividad que requieran transcripcion en tiempo real o por lotes en local.
- Procesamiento de llamadas de atencion al cliente: transcripcion de grabaciones en ingles para analisis de calidad, busqueda de texto en conversaciones y generacion de informes, manteniendo los datos en infraestructura propia.
- Accesibilidad: conversion de audio a texto para personas con discapacidad auditiva en entornos donde no se quiera depender de servicios en la nube.
- Investigacion en ASR: uso como punto de partida para experimentos con modelos Parakeet en formato GGUF, comparacion de latencia y calidad frente a los pesos originales, o integracion en frameworks de inferencia local.
- Archivado y busqueda de audio: transcripcion masiva de archivos de audio en ingles para indexacion y recuperacion de informacion mediante busqueda textual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de 618 M de parametros en Q8_0 ocupa aproximadamente 0,6-0,7 GB de pesos (el repositorio completo pesa 0,7 GB), por lo que la huella de memoria es reducida, aunque no se documentan requisitos oficiales.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, el modelo es susceptible de ejecutarse en GPU de consumo, pero no se confirma compatibilidad ni rendimiento.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del archivo (0,7 GB), aunque no se documenta soporte oficial.
- Opciones de despliegue: al estar en formato GGUF, deberia poder cargarse con herramientas compatibles con GGUF que soporten modelos ASR; no se especifican herramientas concretas (llama.cpp, Ollama, vLLM, TGI) en la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Close180/parakeet-unified-en-0.6b-gguf | 618.309.121 | no disponible | en | CC-BY-4.0 | GGUF (Q8_0) | Conversion comunitaria del modelo NVIDIA |
| nvidia/parakeet-unified-en-0.6b | no disponible en esta ficha | no disponible | en | no disponible en esta ficha | pesos originales (no GGUF) | Modelo base original de NVIDIA |
| Otros modelos ASR comparables | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con alternativas de la misma categoria mas alla del modelo base del que deriva esta conversion.

## Limitaciones y advertencias

- Solo soporta ingles; no es adecuado para transcripcion en castellano ni otros idiomas.
- La model card no documenta sesgos conocidos; al ser un modelo ASR, es previsible que herede los sesgos del dataset de entrenamiento original, pero no se detallan.
- Riesgo de alucinacion: no documentado para este modelo; en sistemas ASR puede manifestarse como transcripciones incorrectas o texto inventado en audio ruidoso, aunque no hay datos especificos.
- Limitaciones de contexto: no se especifica la longitud maxima de audio procesable.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; es necesario citar al autor original (NVIDIA) y al autor de la conversion (Close180) segun los terminos de la licencia.
- La conversion y cuantizacion Q8_0 no han sido validadas con benchmarks publicados; puede haber diferencias de precision respecto a los pesos originales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (2026-12-05), por lo que no hay evidencia de uso en produccion.
- El autor indica que la publicacion es para uso en Close180 Desktop; no se garantiza soporte para otros entornos.
- No se documentan requisitos de hardware ni instrucciones de uso detalladas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Close180/parakeet-unified-en-0.6b-gguf
- Modelo base: https://huggingface.co/nvidia/parakeet-unified-en-0.6b
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
