# AMFORGE/gc_editor

## Resumen

AMFORGE/gc_editor es un modelo de generacion de texto especializado en edicion de video por instrucciones, desarrollado por AMFORGE. Su funcion no es conversacional general, sino convertir lenguaje natural en estructuras JSON interpretables por un motor de edicion basado en ffmpeg, denominado Gearcut. El modelo se distribuye en formato ONNX, con un tamano de repositorio de 0,9 GB, y esta orientado a la generacion estructurada de operaciones de montaje (cortes, transiciones, ajustes de audio, etc.).

La ficha tecnica publica es muy limitada: el autor no detalla numero de parametros, longitud de contexto ni composicion del dataset de entrenamiento. Los tags indican una arquitectura de tipo sparse-transformer (transformer con atencion dispersa), salida en JSON estructurado y soporte exclusivo del idioma ingles. El pipeline declarado es text-generation, pero el caso de uso real es text-to-JSON para automatizacion de pipelines de video.

Su relevancia actual radica en la aparicion de flujos de trabajo donde un LLM orquesta herramientas externas (function calling sobre ffmpeg). El modelo esta restringido (gated) y su licencia es BSL-1.1, lo que condiciona su adopcion en produccion comercial. Con solo 8 descargas y 1 like en el momento de la consulta, se trata de un modelo de nicho y reciente, no validado de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse transformer (segun tags del autor) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (distribucion principal en ONNX) |
| Idiomas soportados | Ingles (en) |
| Licencia | BSL-1.1 (Business Source License 1.1) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El autor etiqueta el modelo como sparse-transformer, lo que sugiere un transformer con patrones de atencion dispersa para reducir coste computacional en secuencias largas, aunque no se publican detalles sobre el numero de capas, dimensiones ocultas, cabezas de atencion ni el mecanismo exacto de dispersion. La salida esta orientada a generacion estructurada (text-to-JSON), lo que implica tecnicas de decodificacion restringida o gramatical para garantizar JSON valido, aunque el autor no especifica el metodo.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal. El unico dato de despliegue relevante es la distribucion en ONNX Runtime, lo que facilita la inferencia en entornos sin GPU dedicada o en pipelines embebidos junto al motor Gearcut.

## Capacidades

- Generacion de instrucciones de edicion de video en formato JSON estructurado, consumibles por ffmpeg a traves del motor Gearcut.
- Seguimiento de instrucciones (instruction-following) en ingles para tareas de montaje: cortes, concatenacion, transiciones, ajustes de audio y video.
- Generacion estructurada (structured-generation) con salida JSON validable.
- Integracion con herramientas externas mediante un esquema de operaciones fijo (equivalente a function calling sobre ffmpeg).
- No se documentan capacidades de razonamiento multi-paso, agentes autonomos, vision, audio ni modo thinking.
- Multilingue limitado: solo ingles declarado.

## Casos de uso

- Automatizacion de montaje por lotes: el modelo traduce instrucciones como "recorta los primeros 5 segundos y anade fundido" en JSON que un script ejecuta con ffmpeg, eliminando la necesidad de escribir comandos manualmente.
- Edicion asistida en herramientas no lineales: integrado como backend de un editor ligero, convierte las ordenes del usuario en operaciones estructuradas sobre la linea de tiempo.
- Generacion de pipelines reproducibles: al producir JSON determinista, las instrucciones de edicion pueden versionarse y auditarse en un repositorio, lo que facilita la reproducibilidad en produccion audiovisual.
- Procesamiento de contenido para redes sociales: dado un video largo, el modelo puede generar instrucciones de recorte y reencuadre para formatos verticales, siempre que el esquema Gearcut lo soporte.
- Integracion en CI/CD de contenido: dentro de un pipeline de publicacion, el modelo genera los pasos de edicion como artefacto JSON que se valida y ejecuta automaticamente.
- Prototipado rapido de asistentes de edicion: al ser ONNX y ligero (0,9 GB de repositorio), puede desplegarse en entornos de desarrollo o edge para probar flujos de edicion por lenguaje natural sin infraestructura GPU grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamano del repositorio (0,9 GB) sugiere un modelo pequeno que probablemente cabe en CPU y en GPUs de consumo, pero no se confirma.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: probable por el formato ONNX y el tamano, sin confirmacion del autor.
- Opciones de despliegue: ONNX Runtime (formato nativo); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se identifican en la informacion proporcionada modelos comparables de edicion de video por instrucciones con salida JSON y distribucion ONNX.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar.
- Licencia BSL-1.1: restringe el uso comercial en produccion hasta la fecha de cambio de licencia; es imprescindible revisar los terminos antes de integrarlo en un producto.
- Solo ingles: no soporta instrucciones en castellano ni en otros idiomas.
- Documentacion tecnica muy escasa: sin parametros, contexto ni dataset publicados, lo que impide evaluar riesgos de sesgo y alucinacion.
- Riesgo de alucinacion en la estructura JSON: al ser generacion estructurada, puede producir operaciones invalidas o incompatibles con el esquema Gearcut; se recomienda validacion estricta del JSON antes de ejecutar ffmpeg.
- Dependencia del motor Gearcut y de ffmpeg: el modelo no edita video por si mismo, solo genera instrucciones; su utilidad esta acoplada a ese ecosistema.
- Adopcion muy baja (8 descargas, 1 like): sin validacion independiente ni comunidad que reporte fallos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AMFORGE/gc_editor
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
