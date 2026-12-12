# mlboydaisuke/MiniCPM-V-4-litert-gpu-bug-evidence

## Resumen

Este repositorio no contiene un modelo entrenado, sino un conjunto de evidencias para un informe de error sobre LiteRT-LM. El autor, mlboydaisuke, publica aqui los adjuntos de un bug report en el que documenta un fallo del backend GPU de LiteRT-LM 0.19.0 al ejecutar el decodificador de texto de MiniCPM-V-4 sobre un Google Pixel 11 Pro con GPU PowerVR y OpenCL.

El problema descrito es concreto: cuando el prompt se precarga mediante `prefill_64` o `prefill_256`, el backend GPU responde fuera del prompt (off-prompt), mientras que con `prefill_16` y con una compilacion int4 del mismo decodificador las respuestas son correctas. Los archivos del modelo en si (4,6 GB y 3,0 GB) no se alojan en el repositorio y se ofrecen bajo peticion.

Por tanto, la relevancia de este repositorio es como material de depuracion para desarrolladores que trabajen con LiteRT-LM, OpenCL y modelos multimodales cuantizados en dispositivos Android, no como un modelo desplegable. La licencia declarada es Apache 2.0, aunque el contenido son tablas Markdown y un JSON de prompts.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio contiene evidencias de un bug, no pesos de un modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 e int4 mencionados en la evidencia (builds del decodificador de texto de MiniCPM-V-4) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (los pesos no estan en el repositorio; se mencionan tamanos de 4,6 GB y 3,0 GB) |

## Arquitectura y entrenamiento

No aplica: el repositorio no incluye un modelo entrenado ni documenta un proceso de entrenamiento. El contenido son dos artefactos de evidencia: `c_attachment_tables.md`, con tres tablas (los 12 prompts de solo texto y la respuesta de cada brazo de prueba, los archivos y el entorno, y las lineas de delegacion), y `x12_prompts.json`, con los 12 prompts.

Los 12 prompts consisten en un pasaje sobre un salon cortado a seis longitudes, combinado con una de dos preguntas. El escenario tecnico es la inferencia del decodificador de texto de MiniCPM-V-4 mediante LiteRT-LM 0.19.0 sobre GPU PowerVR con OpenCL en un Pixel 11 Pro, comparando las rutas de precarga `prefill_16`, `prefill_64` y `prefill_256`, y ademas un build int4 frente a uno int8.

## Capacidades

- Documentacion reproducible de un fallo de correccion en el backend GPU de LiteRT-LM: respuestas off-prompt con `prefill_64` y `prefill_256`.
- Comparacion controlada de rutas de precarga (`prefill_16`, `prefill_64`, `prefill_256`) sobre el mismo decodificador.
- Comparacion entre builds int8 e int4 del decodificador de texto de MiniCPM-V-4.
- Registro de lineas de delegacion para diagnosticar que operaciones se ejecutan en GPU.
- Inventario de archivos y entorno de ejecucion (tabla 2) para reproducir el escenario.
- Conjunto de 12 prompts de solo texto con longitudes controladas para aislar el efecto de la precarga.
- No incluye capacidades de generacion, vision, tool calling ni agentes: es material de diagnostico.

## Casos de uso

- Reproduccion de bugs en LiteRT-LM: usar `x12_prompts.json` y las tablas adjuntas para replicar el fallo en un Pixel 11 Pro con GPU PowerVR y confirmar si la version de LiteRT-LM o el build int8/int4 lo provocan.
- Triaje de incidencias en el backend OpenCL: las lineas de delegacion de la tabla 3 permiten identificar que kernels se delegan a GPU y correlacionarlos con las respuestas incorrectas.
- Validacion de cuantizacion en produccion movil: comparar el comportamiento int8 frente a int4 del mismo decodificador antes de elegir un build para despliegue en Android.
- Regression testing de rutas de precarga: incorporar los 12 prompts como caso de prueba en la CI de un runtime para detectar respuestas off-prompt tras cambios en `prefill_64` o `prefill_256`.
- Soporte a mantenedores de runtimes: adjuntar estas tablas y el JSON a un issue upstream para reducir el tiempo de diagnostico del fallo.
- Formacion interna de equipos de inferencia en dispositivo: usar el caso como ejemplo documentado de como aislar variables (longitud de precarga, precision de pesos, backend) en un bug de correccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La evidencia se limita a comparaciones cualitativas de correccion (respuesta correcta o off-prompt) entre brazos de prueba, sin metricas de latencia ni throughput.

## Requisitos de hardware

- Entorno documentado: Google Pixel 11 Pro con GPU PowerVR y OpenCL.
- Runtime implicado: LiteRT-LM 0.19.0 con backend GPU.
- Los pesos del decodificador no estan en el repositorio; el autor menciona archivos de 4,6 GB y 3,0 GB compartibles bajo peticion.
- No se dispone de estimaciones de VRAM, GPU de escritorio recomendadas, opciones de despliegue con vLLM, llama.cpp, Ollama o TGI, ni datos de latencia o throughput.
- El repositorio en si no requiere hardware: son archivos Markdown y JSON de tamano reducido.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo y no existen alternativas equivalentes de evidencia de bug publicadas en el mismo formato que se puedan comparar en parametros, contexto o rendimiento.

## Limitaciones y advertencias

- No es un modelo utilizable: no contiene pesos, tokenizador ni configuracion de inferencia.
- La evidencia se circunscribe a una version concreta (LiteRT-LM 0.19.0), un dispositivo concreto (Pixel 11 Pro, PowerVR, OpenCL) y un decodificador concreto (MiniCPM-V-4); no debe generalizarse a otros backends o versiones sin verificacion.
- Los pesos del modelo no se distribuyen en el repositorio; la reproducibilidad depende de que el autor los comparta bajo peticion.
- No hay datos de sesgos, alucinacion ni comportamiento multilingue porque no se evalua el modelo en si.
- La licencia Apache 2.0 se declara en la model card, pero el contenido son datos de diagnostico; conviene confirmar con el autor las condiciones de reutilizacion de los adjuntos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de la evidencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mlboydaisuke/MiniCPM-V-4-litert-gpu-bug-evidence
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este repositorio.
