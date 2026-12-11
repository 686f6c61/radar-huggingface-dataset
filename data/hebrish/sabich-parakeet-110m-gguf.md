# Hebrish/Sabich-Parakeet-110M-GGUF

## Resumen

Sabich-Parakeet-110M-GGUF es la version cuantizada en formato GGUF del modelo de reconocimiento automatico del habla (ASR) Sabich-Parakeet-110M, publicado por el usuario Hebrish. Se trata de un modelo especializado en transcripcion de audio con soporte de code-switching entre ingles y hebreo, es decir, capaz de alternar entre ambos idiomas dentro de una misma locucion. El modelo esta pensado para inferencia on-device mediante la libreria transcribe.cpp, lo que lo orienta a escenarios de baja latencia y despliegue local.

Con 114.113.670 parametros (aproximadamente 110M), el modelo pertenece a la familia de ASR ligeros derivados de la arquitectura Parakeet, orientada a transcripcion eficiente. Su interes practico reside en la combinacion de tamano reducido, licencia permisiva CC-BY-4.0 y un formato GGUF optimizado para ejecucion en CPU y dispositivos con recursos limitados.

La relevancia de esta ficha es acotada: el modelo acumula muy pocas descargas, el acceso esta restringido (gated) y la informacion publica disponible es escasa. Se documenta aqui lo que puede verificarse a partir de los metadatos del repositorio, marcando explicitamente como "no disponible" todo aquello que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet (ASR; detalles internos no disponibles) |
| Parametros totales | 114.113.670 |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no disponibles) |
| Idiomas soportados | ingles (en), hebreo (he) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF |
| Libreria de inferencia | transcribe.cpp |
| Modelo base | Hebrish/Sabich-Parakeet-110M |
| Tamano del repositorio | 0,5 GB |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo se basa en la arquitectura Parakeet, una familia de modelos ASR orientada a transcripcion de voz, y que deriva del modelo Hebrish/Sabich-Parakeet-110M. No se detallan en los metadatos proporcionados la composicion del dataset de entrenamiento, el numero de horas de audio utilizadas, ni si se aplicaron tecnicas de ajuste como RLHF o DPO; estos datos deben considerarse "no disponible".

La innovacion destacable, segun las etiquetas del repositorio, es la capacidad de code-switching entre ingles y hebreo, junto con su orientacion a inferencia on-device. El formato GGUF y la integracion con transcribe.cpp sugieren un proceso de cuantizacion para reducir el peso del modelo y permitir su ejecucion en hardware modesto, aunque no se especifican los metodos de cuantizacion aplicados.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto).
- Code-switching ingles-hebreo: manejo de locuciones que alternan entre ambos idiomas.
- Inferencia on-device: disenado para ejecucion local mediante transcribe.cpp.
- Formato GGUF: compatible con flujos de cuantizacion y despliegue ligero.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (no es un modelo de lenguaje generativo de proposito general).
- Capacidades multilingues adicionales fuera de en/he: no disponibles.
- Capacidades especiales (vision, audio generation, thinking mode): no disponibles.

## Casos de uso

- Transcripcion de reuniones bilingues ingles-hebreo: el modelo puede procesar audio donde los hablantes alternan entre ambos idiomas, aprovechando su entrenamiento especifico en code-switching.
- Subtitulado local de contenido audiovisual: al ejecutarse on-device mediante transcribe.cpp, permite generar subtitulos sin enviar audio a servicios en la nube, util para contenidos sensibles.
- Asistentes de voz embebidos: su tamano de ~110M parametros y formato GGUF lo hacen apto para integrarse en dispositivos con recursos limitados donde se requiera transcripcion en tiempo real.
- Actas y notas de voz en aplicaciones moviles: transcripcion de grabaciones de voz en ingles o hebreo en el propio dispositivo, reduciendo costes de infraestructura.
- Investigacion en ASR code-switching: como modelo ligero de referencia para experimentos academicos sobre alternancia de idiomas, dado su licencia permisiva.
- Preprocesado de audio en pipelines de datos: transcripcion por lotes de corpus de audio en ingles y hebreo en entornos con CPU o GPU modestas.
- Prototipado rapido de funcionalidades de voz: su reducido tamano permite iterar rapidamente en pruebas de concepto sin grandes inversiones en hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~110M parametros y pesos GGUF, el modelo es muy ligero (el repositorio completo ocupa 0,5 GB).
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer moderna deberia poder ejecutarlo, aunque no se confirma en la informacion.
- Compatibilidad con GPU consumer: probable por el reducido tamano, pero no confirmado en la documentacion disponible.
- Opciones de despliegue: transcribe.cpp (libreria indicada en los metadatos); otras opciones no disponibles.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria con datos verificables de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo.
- Idiomas limitados a ingles y hebreo; no se garantiza soporte de otros idiomas.
- No es un modelo de lenguaje generativo: no debe esperarse razonamiento, generacion de codigo ni capacidades conversacionales.
- Riesgo de errores de transcripcion en audio con ruido, acentos no representados en el entrenamiento o code-switching con otros idiomas distintos de en/he.
- Sesgos conocidos: no disponibles en la informacion proporcionada; cabe esperar sesgos derivados del corpus de entrenamiento, no documentados.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribucion; deben respetarse las condiciones de la licencia y del acceso gated.
- Escasa adopcion (1 descarga, 0 likes): no hay evidencia de validacion comunitaria ni de soporte activo.
- No se dispone de informacion sobre cuantizaciones concretas, por lo que el rendimiento real puede variar segun la variante GGUF utilizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hebrish/Sabich-Parakeet-110M-GGUF
- Modelo base: https://huggingface.co/Hebrish/Sabich-Parakeet-110M
- DOI de referencia: 10.57967/hf/11180
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la informacion proporcionada.
