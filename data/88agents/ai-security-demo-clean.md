# 88AgentS/ai-security-demo-clean

## Resumen

`88AgentS/ai-security-demo-clean` es un clasificador ligero publicado por el usuario 88AgentS cuyo proposito declarado es servir de demostracion del escaneo de seguridad de modelos de Prisma AIRS. La model card indica que el modelo supera todas las comprobaciones de seguridad, con una tabla de aprobacion fechada el 25 de diciembre de 2026 y un flujo de validacion ejecutado mediante GitHub Actions. No se documenta ninguna tarea de clasificacion concreta, dominio de datos ni corpus de entrenamiento.

El repositorio ocupa 0.0 GB y los metadatos del Hub registran 74.442 parametros de pesos completos, lo que lo situa en la categoria de modelo minimo orientado a pruebas de infraestructura mas que a produccion. Se distribuye en formato safetensors bajo licencia Apache 2.0 y con la etiqueta `airs-approved`. No cuenta con likes, tiene 327 descargas y no declara idiomas soportados ni pipeline asignado.

Su relevancia es operativa: sirve como referencia de un artefacto que pasa las reglas de una politica de seguridad de modelos en un pipeline de integracion continua. Para evaluar capacidad predictiva, contexto o rendimiento, la informacion disponible es insuficiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como `classifier`; no se detalla si es transformer, MLP u otra) |
| Parametros totales | 74.442 (metadatos de pesos completos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline declarado | no disponible |
| Tamano del repositorio | 0.0 GB |
| Etiquetas | safetensors, classifier, airs-approved, region:us |
| Descargas / likes | 327 / 0 |
| Fechas | creado 2026-06-04, actualizado 2026-12-25 |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna: el modelo aparece etiquetado como `classifier`, pero no se especifica si se trata de un transformer, una red densa o una cabeza de clasificacion sobre un encoder preentrenado. Tampoco se detalla el numero de capas, dimensiones de embedding, funcion de activacion ni hiperparametros de inferencia.

No hay datos sobre el entrenamiento: ni numero de tokens, ni composicion del dataset, ni si se aplico RLHF, DPO o ajuste supervisado. La unica innovacion tecnica documentada es externa al modelo en si: su inclusion en un flujo de escaneo automatizado de seguridad de Prisma AIRS ejecutado con GitHub Actions, con resultado APPROVED y fecha de escaneo 2026-12-25 15:21 UTC. El escaneo indica que cumple las reglas de la politica, pero no aporta informacion sobre calidad, precision o sesgos.

## Capacidades

- Clasificacion: el unico uso declarado es el de clasificador generico, sin especificar clases, dominio ni esquema de etiquetas.
- Generacion de texto: no disponible; no hay evidencia de que el modelo sea generativo.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Vision y audio: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Multilingue: no disponible; los idiomas no estan declarados.
- Modo thinking: no disponible.
- Idoneidad como artefacto de validacion: el proposito explicito es demostrar que un modelo supera el escaneo de seguridad de Prisma AIRS en un gate de CI.

## Casos de uso

- Validacion de la cadena de escaneo de modelos: usar este repositorio como caso positivo de prueba en el gate de GitHub Actions para verificar que un modelo marcado como APPROVED atraviesa correctamente el pipeline de seguridad antes de desplegarse.
- Pruebas de humo de un registry interno: subir el modelo a un registro privado para comprobar que los flujos de descarga, verificacion de safetensors y asignacion de metadatos funcionan con un artefacto de 0.0 GB.
- Ejercicio de integracion con la API de Hugging Face: utilizar el ID `88AgentS/ai-security-demo-clean` en scripts de descarga y carga para validar autenticacion, cache y rutas de almacenamiento.
- Demostracion de gobierno de modelos ante equipos de seguridad: la model card incluye una tabla de aprobacion con estado, herramienta, fecha y politica, util como ejemplo documentado de trazabilidad en una revision interna.
- Tests de politica de licencias: comprobar que un clasificador con licencia Apache 2.0 supera las reglas de cumplimiento que bloquean licencias no comerciales o restringidas.
- Benchmarking de infraestructura de inferencia: medir tiempos de carga y ocupacion de memoria con un modelo de 74.442 parametros para calibrar el coste fijo de arranque en un servicio de clasificacion.
- No se recomienda su uso en tareas de clasificacion reales: no hay informacion sobre clases, datos de entrenamiento ni metricas que permitan justificar una aplicacion productiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con 74.442 parametros en safetensors y un repo de 0.0 GB, la huella de pesos es del orden de kilobytes, por lo que la memoria dominante sera la del runtime y los tensores de entrada, no los pesos.
- GPU recomendadas: no disponible; por el tamano, no se requiere una GPU dedicada y cabe en cualquier acelerador, incluido hardware integrado.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo e incluso en CPU; no requiere VRAM apreciable.
- Opciones de despliegue: no disponible en la model card. Al distribuirse en safetensors, es compatible con cargadores que lean ese formato; no se ha publicado version GGUF para llama.cpp ni Ollama.
- Latencia y throughput: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 88AgentS/ai-security-demo-clean | 74.442 | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Modelos comparables de clasificacion ligera | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de modelos comparables identificados en la informacion proporcionada. Cualquier comparacion con clasificadores de proposito general (encoders de cientos de millones de parametros, por ejemplo) no estaria justificada con los datos disponibles, dado que este artefacto no declara tarea ni datos de entrenamiento.

## Limitaciones y advertencias

- Modelo de demostracion: la model card lo describe como un modelo ligero para demostrar el escaneo de Prisma AIRS, no como un clasificador entrenado para una tarea concreta.
- Sin datos de entrenamiento ni evaluacion: no hay informacion sobre datos, clases, metricas ni validacion, por lo que no es posible estimar su precision ni su riesgo de error.
- Sesgos: no evaluables con la informacion disponible; al no conocer el dataset, no se puede descartar ni confirmar sesgo alguno.
- Alucinacion: no aplica en sentido generativo si se confirma que es un clasificador, pero tampoco hay evidencia de calibracion de probabilidades.
- Contexto e idioma: no declarados; no se puede asumir soporte multilingue ni una longitud de secuencia minima.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y provision de la licencia; no se identifican clausulas adicionales en la model card.
- Etiqueta `airs-approved`: refleja el resultado de un escaneo de seguridad sobre el artefacto en una fecha determinada; no es una garantia de calidad funcional del modelo ni sustituye una evaluacion propia.
- Caveat para produccion: no debe desplegarse en produccion para tareas de clasificacion reales sin una evaluacion independiente sobre datos propios.
- El escaneo documentado es automatizado y de una sola fecha; no hay informacion sobre reescaneos periodicos ni sobre la politica de la que derivan las reglas aplicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/88AgentS/ai-security-demo-clean
- Prisma AIRS (Palo Alto Networks): https://www.paloaltonetworks.com/sase/ai-security
