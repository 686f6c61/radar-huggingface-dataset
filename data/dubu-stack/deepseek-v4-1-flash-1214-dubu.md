# dubu-stack/DeepSeek-V4.1-Flash-1214-DUBU

## Resumen

DeepSeek-V4.1-Flash-1214-DUBU es una cuantización publicada por el usuario dubu-stack sobre el checkpoint DeepSeek V4.1 Flash 1214 de deepseek-ai. El modelo no es un entrenamiento nuevo, sino un perfil de pesos derivado del modelo base, empaquetado en tres ficheros con un total de 409,88 GB.

El despliegue está pensado para dos nodos: cada worker carga un rango (rank0 y rank1, 103,56 GB cada uno) y ambos necesitan acceso a la tabla FP8 Engram de 202,76 GB almacenada en SSD. El manifiesto del perfil `200gb-2node` fija una longitud de contexto por defecto de 32.768 tokens.

La relevancia de esta ficha es limitada pero concreta: se trata de una distribución cuantizada y de reciente creación (19 de diciembre de 2026), con 0 descargas y 0 likes en el momento de la consulta, publicada bajo licencia MIT. No hay model card ampliada, benchmarks propios ni información sobre arquitectura más allá de lo que se deduce del formato de despliegue (dos rangos, tabla Engram en FP8).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se infiere un modelo base DeepSeek V4.1 Flash con tabla Engram de atención en FP8; la model card no detalla el tipo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (valor por defecto del perfil `200gb-2node` según el manifiesto) |
| Tipos de cuantizacion | perfil cuantizado en formato propio Dubu; tabla Engram en FP8; no se especifican bits ni esquema (INT8/INT4/FP8) de los rangos |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ficheros `.dubu` (formato propietario del autor), repartidos en `rank0-of-2.dubu`, `rank1-of-2.dubu` y `engram.dubu`; SHA256SUMS y `manifest.json` en el repo |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base ni los datos de entrenamiento. La única información técnica disponible es que el checkpoint es una cuantización del modelo `deepseek-ai/DeepSeek-V4.1-Flash-1214` (revisión upstream `1589ebaad349c28fa53ee02584ff0b48c1728522`) y que requiere dos nodos, con un worker por rango.

Cada rango pesa 103,56 GB y la tabla Engram en FP8 suma 202,76 GB adicionales que deben residir en SSD y ser accesibles desde ambos workers. El tamaño total de descarga es de 409,88 GB. No hay información sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas más allá de la existencia de una tabla Engram en precisión FP8, cuyo mecanismo exacto no se detalla en la información disponible.

## Capacidades

- No hay información publicada sobre capacidades del modelo cuantizado ni del modelo base en la ficha.
- No se confirma soporte de generación de texto, razonamiento, código o matemáticas por parte de esta distribución.
- No se confirma soporte de tool calling ni de function calling.
- No se confirma soporte de agentes o razonamiento multi-paso.
- Idiomas y capacidades multilingües: no disponible.
- Capacidades especiales (modo de razonamiento, visión, audio): no disponible.

## Casos de uso

- Despliegue en clúster de dos nodos: el caso de uso directo para el que está diseñado este perfil, cargando los dos rangos y la tabla Engram en SSD para servir el modelo base en un entorno distribuido con 32.768 tokens de contexto.
- Evaluación comparativa de cuantizaciones: útil para experimentar con el perfil `200gb-2node` frente a otras cuantizaciones del mismo modelo base y medir degradación de calidad, siempre que se disponga de dos nodos y ~410 GB de almacenamiento.
- Investigación sobre tablas Engram en FP8: el repositorio incluye la tabla Engram en FP8 de forma explícita, lo que permite estudiarla o reutilizarla en experimentos de atención o memoria externa.
- Integración en pipelines de inferencia propios: los ficheros `.dubu` van acompañados de SHA256SUMS y manifest.json, lo que facilita la verificación de integridad y el empaquetado reproducible en infraestructura propia.
- Pruebas de reproducibilidad de resultados: el manifiesto registra la revisión upstream y el commit del motor, lo que permite replicar experimentos con una versión fija del modelo base.
- Benchmarking de infraestructura de dos nodos: el perfil sirve como carga de trabajo realista (dos rangos de ~104 GB + tabla de ~203 GB) para validar ancho de banda de red, latencia de SSD y orquestación multi-nodo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los pesos suman 409,88 GB en total (103,56 GB por rango + 202,76 GB de tabla Engram), por lo que el despliegue exige repartir la carga entre dos nodos.
- GPU recomendadas: no especificadas en la información disponible; el perfil exige dos nodos, uno por rango, con acceso desde ambos a la tabla Engram en SSD.
- Cabe en GPU de consumo: no hay datos que lo confirmen; el tamaño total del repositorio (409,9 GB) lo descarta con la información disponible.
- Opciones de despliegue: el autor propone el perfil `200gb-2node` con dos workers y un fichero `.dubu` por rango; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de modelos comparables en la información proporcionada. El propio modelo base (`deepseek-ai/DeepSeek-V4.1-Flash-1214`) podría ser referencia, pero no se aportan sus especificaciones.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-DUBU | no disponible | 32.768 tokens (perfil por defecto) | MIT | `.dubu` (2 rangos + tabla Engram) | 0 descargas, 0 likes |
| Modelo base DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | no disponible en esta ficha | no disponible | no disponible |
| Alternativas de mismo tamaño | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No hay información sobre sesgos del modelo base ni de la cuantización.
- No hay información sobre tasas de alucinación ni evaluación de calidad tras la cuantización.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingüe.
- La licencia del repositorio es MIT, pero no se detalla la licencia del modelo base; conviene revisar la ficha de `deepseek-ai/DeepSeek-V4.1-Flash-1214` antes de uso comercial.
- El perfil exige exactamente dos nodos y acceso compartido a la tabla Engram en SSD; no es un despliegue de un solo nodo.
- Los ficheros `.dubu` son un formato propio del autor; el ecosistema de herramientas de terceros no los carga por defecto.
- El registro de la cuantización es muy reciente (creado el 19 de diciembre de 2026, actualizado el 24 de diciembre de 2026) y con 0 descargas, por lo que no hay evidencia de comunidad que valide el funcionamiento.
- Faltan datos clave (parámetros, arquitectura, benchmarks, requisitos de GPU), lo que impide una evaluación rigurosa.

## Enlaces

- Repo del modelo en Hugging Face: https://huggingface.co/dubu-stack/DeepSeek-V4.1-Flash-1214-DUBU
- Revisión de los pesos usados: https://huggingface.co/dubu-stack/DeepSeek-V4.1-Flash-1214-DUBU/tree/36faa114a2ec2a01c80f676faa587abe1ce6210f
- Modelo base en Hugging Face: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Revisión del checkpoint base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/1589ebaad349c28fa53ee02584ff0b48c1728522
- Liquipedia (resultado de búsqueda, fuera de contexto): https://liquipedia.net/dota2/DuBu
- Canal de YouTube (inexistente relacionado; solo un canal de Dota 2): https://www.youtube.com/@DubuDota
- Sitio de música: https://www.dubu.co/
- Estudio de fotografía: https://dubuphoto.fr/
- Restaurante: https://duburestaurant.com/
