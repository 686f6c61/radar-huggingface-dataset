# local-inference-lab/lil-catalog

## Resumen

`lil-catalog` es un repositorio de manifiestos de lanzamiento para `lil`, un launcher de inferencia local desarrollado por local-inference-lab. No contiene pesos de ningún modelo: cada entrada es un directorio con un fichero `lil.yaml` que referencia el repositorio donde residen los pesos, opcionalmente fija el commit que el laboratorio ha validado y declara la política de servicio que el launcher no puede deducir del propio checkpoint.

La relevancia de este repositorio es operativa: actúa como capa de configuración reproducible entre los pesos publicados por terceros y el entorno de ejecución local. Al fijar commits concretos, permite que una misma orden de lanzamiento produzca el mismo modelo servido en distintas máquinas y en distintos momentos, algo que no garantiza una referencia a una rama móvil.

El catálogo incluye entradas de tipo `draft`, que describen borradores para decodificación especulativa y no se sirven directamente, y entradas servibles identificadas por el nombre del directorio, que es a su vez el nombre de lanzamiento (por ejemplo, `GLM-5.3-NVFP4`). La información pública disponible es muy escasa: no hay pipeline declarado, ni licencia, ni idiomas, ni especificaciones de ningún modelo concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de manifiestos, no de pesos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible como spec del repositorio; los nombres de entrada sugieren variantes cuantizadas (p. ej. NVFP4) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible; el catalogo referencia repositorios de pesos externos y ficheros `lil.yaml` |

## Arquitectura y entrenamiento

Este repositorio no define una arquitectura de red neuronal ni un proceso de entrenamiento. Su contenido es un conjunto de manifiestos en formato YAML, uno por entrada, con un esquema documentado en el repositorio del launcher. Cada manifiesto declara el repositorio de pesos, un pin opcional de commit y la política de servicio aplicable.

La innovación técnica, en la medida en que existe, es de ingeniería de despliegue: separar los hechos del checkpoint (que se leen del repositorio de pesos en el commit resuelto) de las decisiones de servicio (que el launcher no puede inferir del checkpoint). El tratamiento diferenciado de las entradas `draft` para decodificación especulativa confirma que el catálogo contempla configuraciones de inferencia acelerada, aunque no se detallan los pares modelo/borrador concretos.

## Capacidades

- Resolución de nombres de lanzamiento a repositorios de pesos concretos, con pin opcional de commit.
- Declaración de política de servicio por entrada, para parámetros que no son legibles desde el checkpoint.
- Soporte de entradas de tipo `draft` para decodificación especulativa, excluidas del servicio directo.
- Renderizado de configuración mediante el comando `lil render <nombre> --config <perfil>`.
- No incluye generación de texto, razonamiento, código, visión, tool calling ni capacidades multilingües propias: esas capacidades pertenecen a los modelos referenciados.

## Casos de uso

- Despliegue reproducible en laboratorio: fijar el commit de cada checkpoint validado permite que varios nodos del laboratorio sirvan exactamente los mismos pesos, eliminando la deriva por actualizaciones de rama.
- Estandarización de perfiles de servicio: centralizar en el catálogo la política de servicio (por ejemplo, límites de contexto o configuración de cuantización) evita repetir parámetros en cada máquina.
- Integración en CI de inferencia: un pipeline puede renderizar la configuración desde el catálogo y comparar el resultado con el esperado para detectar cambios no revisados en los manifiestos.
- Gestión de borradores especulativos: mantener los borradores separados de los modelos servibles simplifica el emparejamiento y evita lanzamientos accidentales de un draft como modelo principal.
- Reproducción de experimentos: al registrar el nombre de lanzamiento y el commit fijado, un tercero puede reconstruir el entorno exacto usado en una evaluación.
- Onboarding de nuevos nodos: un nodo nuevo solo necesita el launcher y acceso al catálogo para quedar alineado con el resto del clúster, sin configuración manual por modelo.
- Auditoría de procedencia: el pin de commit documenta qué revisión exacta de pesos se sirvió en un momento dado, útil para trazabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no disponible a nivel de catálogo; depende enteramente de los modelos referenciados por cada entrada.
- GPU recomendadas: no disponible; los nombres de entrada con sufijos como NVFP4 sugieren formatos orientados a hardware con soporte de coma flotante de 4 bits, pero no se confirma en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Despliegue: el mecanismo previsto es el launcher `lil` mediante `lil render` y el perfil de configuración correspondiente; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Proyecto | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lil-catalog | Catálogo de manifiestos de lanzamiento | no aplica | no aplica | no disponible | Hugging Face, 0 descargas, 4 likes |
| Ollama model library | Catálogo de manifiestos y pesos | no aplica | no aplica | varía por entrada | Ampliamente adoptado |
| vLLM recipes | Recetas de configuración de servicio | no aplica | no aplica | Apache 2.0 (vLLM) | Repositorio público |

La comparación es estructural, no de rendimiento: los tres proyectos son capas de configuración, no modelos. Frente a ellos, `lil-catalog` es notablemente más pequeño y sin adopción medible (0 descargas), y no declara licencia, lo que impide evaluar su reutilización.

## Limitaciones y advertencias

- No contiene pesos ni código de inferencia; no es evaluable como modelo y no debe citarse como tal.
- Ausencia total de licencia declarada: no puede asumirse permiso de uso comercial, redistribución ni modificación.
- Sin pipeline, idiomas ni especificaciones técnicas publicadas; cualquier dato sobre los modelos referenciados debe obtenerse del repositorio de pesos correspondiente.
- Cero descargas y cuatro likes indican ausencia de validación por parte de la comunidad; el catálogo no ha sido auditado externamente.
- El pin de commit es opcional según la model card: las entradas sin pin pueden resolver a revisiones distintas y romper la reproducibilidad.
- Dependencia fuerte del launcher `lil`: sin él, los manifiestos no tienen efecto práctico.
- Riesgo de confusión entre entradas `draft` y modelos servibles si se consume el catálogo sin respetar el campo `kind`.
- No se documenta política de actualización ni compatibilidad de esquema entre versiones del catálogo y del launcher.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/local-inference-lab/lil-catalog
- Repositorio del launcher (esquema documentado, referenciado en la model card): no disponible como URL directa en la información proporcionada
