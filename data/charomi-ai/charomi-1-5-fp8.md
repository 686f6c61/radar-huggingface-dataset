# Charomi-AI/Charomi-1.5-FP8

## Resumen

Charomi-1.5-FP8 es un modelo publicado por Charomi-AI en Hugging Face bajo licencia Apache 2.0. El sufijo "FP8" del identificador sugiere que se distribuye en formato de punto flotante de 8 bits, una cuantizacion habitual para reducir el uso de memoria y acelerar la inferencia en GPUs con soporte nativo (por ejemplo, arquitecturas Hopper o Ada Lovelace).

La model card asociada al repositorio no contiene informacion tecnica: se limita a la declaracion de licencia. No se especifican arquitectura, numero de parametros, longitud de contexto, idiomas soportados ni datos de entrenamiento. Tampoco constan descargas ni "likes" en el momento de la consulta, lo que indica que el repositorio es muy reciente y practicamente sin adopcion publica.

Por todo ello, esta ficha recoge los datos verificables del repositorio y marca explicitamente como "no disponible" cualquier especificacion no documentada. Cualquier evaluacion de idoneidad para produccion requerira consultar directamente al autor o inspeccionar los archivos de pesos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (segun el identificador del modelo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el sufijo FP8 sugiere pesos en punto flotante de 8 bits) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo en la model card ni en los metadatos del repositorio. No consta si se trata de un transformer denso, un modelo de mezcla de expertos (MoE), una arquitectura hibrida o un modelo de espacio de estados. Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

El unico dato tecnico inferible es el sufijo "FP8" del nombre del repositorio, que indica una cuantizacion a 8 bits en punto flotante. Esta precision se emplea habitualmente para reducir el consumo de memoria a la mitad respecto a FP16/BF16 y para aprovechar las unidades de calculo de baja precision de GPUs recientes. No obstante, no se documenta el metodo de cuantizacion (por ejemplo, si es por tensor, por canal o con escalas dinamicas) ni si el modelo original se entreno en otra precision y se convirtio posteriormente.

## Capacidades

- No hay informacion publicada sobre las capacidades del modelo.
- No consta soporte de generacion de texto, razonamiento, codigo o matematicas.
- No consta soporte de tool calling ni function calling.
- No consta soporte de agentes o razonamiento multi-paso.
- No consta capacidad multilingue ni lista de idiomas.
- No consta ningun modo especial (modo de razonamiento extendido, vision, audio, etc.).

## Casos de uso

No es posible detallar casos de uso concretos y realistas sin informacion sobre las capacidades del modelo. A continuacion se indican escenarios genericos que solo serian aplicables si el modelo resultara ser un modelo de lenguaje de proposito general, algo que no se puede confirmar con los datos disponibles:

- Generacion de texto: solo aplicable si el modelo es un LLM; no confirmado.
- Asistencia en codigo: solo aplicable si el modelo se ha entrenado en codigo; no confirmado.
- Clasificacion o extraccion de informacion: no confirmado.
- Resumen de documentos: no confirmado.
- Conversacion multi-turno: no confirmado.
- Integracion en pipelines de inferencia con vLLM o TGI: tecnicamente posible si los pesos son compatibles con dichos motores, pero no documentado.

Se recomienda al interesado inspeccionar el repositorio de Hugging Face para obtener la configuracion (`config.json`), el tokenizador y la model card actualizada antes de plantear cualquier uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al desconocerse el numero de parametros. Como referencia general, un modelo en FP8 ocupa aproximadamente 1 byte por parametro, de modo que un modelo de 7.000 millones de parametros requeriria en torno a 7 GB solo para los pesos, mas memoria para el contexto y el estado de atencion.
- GPUs recomendadas: no disponible. La cuantizacion FP8 suele requerir GPUs con soporte nativo de FP8 (por ejemplo, H100, L40S o RTX 4090 con kernels compatibles) para aprovechar la aceleracion; en GPUs sin soporte nativo puede ser necesario descomprimir a BF16/FP16.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: no documentadas. Los motores habituales para FP8 son vLLM y TensorRT-LLM; llama.cpp y Ollama no soportan FP8 de forma nativa en la mayoria de configuraciones.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se dispone de informacion suficiente sobre Charomi-1.5-FP8 (parametros, contexto, benchmarks) para establecer una comparativa rigurosa con modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: la model card solo declara la licencia, por lo que no se puede verificar la calidad, el entrenamiento ni el comportamiento del modelo.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no evaluado.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion, pero conviene revisar si el autor anade terminos adicionales en el repositorio.
- Adopcion nula: cero descargas y cero "likes" en el momento de la consulta; el repositorio es reciente y no cuenta con validacion de la comunidad.
- La cuantizacion FP8 puede degradar ligeramente la calidad respecto al modelo original en BF16/FP16; no se han publicado evaluaciones al respecto.
- Para uso en produccion se recomienda auditar los archivos de pesos y la configuracion antes de desplegar el modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Charomi-AI/Charomi-1.5-FP8
