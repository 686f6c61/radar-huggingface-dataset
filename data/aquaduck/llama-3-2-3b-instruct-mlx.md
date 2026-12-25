# aquaduck/Llama-3.2-3B-Instruct-MLX

## Resumen

`aquaduck/Llama-3.2-3B-Instruct-MLX` es un repositorio de pesos derivado de `meta-llama/llama-3.2-3b-instruct`: concretamente, un paquete MLX cuantizado a 4 bits del checkpoint instruct de 3,2B par\u00e1metros de la familia Llama 3.2 de Meta, acompa\u00f1ado de particiones opcionales por capas (dos mitades, 0-13 y 14-27) destinadas a carga escalonada o distribuida en varios nodos. El autor del repositorio es `aquaduck`, que act\u00faa solo como anfitri\u00f3n y empaquetador: la cuantizaci\u00f3n MLX proviene de `meta-llama/Llama-3.2-3B-Instruct` y el modelo base original de Meta.

El problema que resuelve es doble: por un lado, ofrece el modelo en un formato nativo de Apple Silicon para ejecuci\u00f3n local; por otro, a\u00f1ade un esquema de particionado por capas (`aqd mlx-package-v1`, dos etapas con corte en la capa 14) pensado para pipelines que quieren cargar s\u00f3lo una porci\u00f3n del modelo en cada dispositivo. No se trata de una nueva cuantizaci\u00f3n ni de un ajuste fino: los pesos subyacentes son id\u00e9nticos a los del paquete 4bit de origen.

Su relevancia es pr\u00e1ctica m\u00e1s que algor\u00edtmica: la arquitectura es el transformer causal est\u00e1ndar de Llama 3.2 con 3,2B par\u00e1metros, 28 capas, atenci\u00f3n con GQA (24 cabezas de consulta y 8 de clave-valor) y dimensi\u00f3n oculta de 3072. La longitud de contexto nativa no est\u00e1 documentada en el repositorio.

## Especificaciones t\u00e9cnicas

| Par\u00e1metro | Valor |
|---|---|
| Arquitectura | Transformer causal (Llama-3.2-3B-Instruct), GQA con 24 cabezas Q y 8 KV, 28 capas, dimensi\u00f3n oculta 3072 |
| Par\u00e1metros totales | 3,2B (seg\u00fan la model card del autor; recuento no verificado) |
| Par\u00e1metros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card indica context nativo desconocido) |
| Tipos de cuantizaci\u00f3n | 4 bits (MLX); \u00fanico paquete publicado en este repo |
| Idiomas soportados | Multiling\u00fce (heredados del modelo base; la metadata de Hugging Face no lista idiomas) |
| Licencia | `other` (hereda la de `meta-llama/llama-3.2-3b-instruct`) |
| Formato de pesos | `safetensors` en formato MLX; `model.safetensors` completo (~1,81 GB) y dos shards `layers-0-14/model.safetensors` y `layers-14-28/model.safetensors` (~1,01 GB cada uno); formato de paquete `mlx-package-v1` con `maxStages: 2` |

## Arquitectura y entrenamiento

La arquitectura subyacente es el transformer causal de Llama 3.2 Instruct de 3,2B par\u00e1metros: 28 capas, dimensi\u00f3n oculta 3072 y atenci\u00f3n con agrupaci\u00f3n de cabezas (GQA) con 24 cabezas de consulta y 8 de clave-valor. Sobre ese modelo base, el repositorio aplica una cuantizaci\u00f3n a 4 bits realizada con `mlx-lm` y empaqueta el resultado en un \u00fanico `model.safetensors` compatible con `mlx-lm`, adem\u00e1s de dos particiones contiguas por mitades (capas 0-13 y 14-27) con \u00edndices de fin exclusivos. Las particiones son solo un recorte de empaquetado: no modifican los pesos.

No hubo entrenamiento ni ajuste fino en este repositorio. Los pesos corresponden a la l\u00ednea `meta-llama/llama-3.2-3b-instruct` \u2192 paquete 4bit `meta-llama/Llama-3.2-3B-Instruct` \u2192 este repositorio. Por tanto, los datos de entrenamiento (tokens, composici\u00f3n del dataset, uso de RLHF o DPO) son los documentados por Meta para el modelo base y no se detallan en esta model card. La model card s\u00ed advierte de que la cuantizaci\u00f3n a 4 bits puede degradar la calidad respecto a las versiones de mayor precisi\u00f3n, y recomienda usar la plantilla de chat del modelo base, incluidos sus modos instruct y thinking tal como est\u00e1n documentados en la model card original.

## Capacidades

- Generaci\u00f3n de texto conversacional en modo instruct, heredada de Llama-3.2-3B-Instruct.
- Aplicaci\u00f3n de la plantilla de chat original del modelo base, con los modos instruct y thinking que documenta Meta. El autor advierte de que otros formatos de prompt no funcionan correctamente.
- Capacidad multiling\u00fce equivalente a la del modelo base (la model card no enumera los idiomas exactos).
- Uso en inferencia local en Apple Silicon mediante MLX y `mlx-lm`.
- Carga escalonada o multi-nodo mediante las particiones `layers-0-14` y `layers-14-28` en el esquema `aqd mlx-package-v1`.
- Descarga y asignaci\u00f3n autom\u00e1tica de la etapa correspondiente mediante la aplicaci\u00f3n de escritorio de Aquaduck, que selecciona el archivo completo o una mitad seg\u00fan los metadatos del cat\u00e1logo (`meta-llama/llama-3.2-3b-instruct`).
- No se documentan en esta ficha capacidades de tool calling, razonamiento multi-paso, visi\u00f3n, audio ni otras modalidades; \u00e9stas, si existen, corresponden a lo que documente la model card del modelo base.

## Casos de uso

- Chat local en un Mac con Apple Silicon: usar `model.safetensors` con `mlx-lm` para servir un asistente conversacional en local sin dependencia de la nube, gracias a que el paquete 4bit ocupa aproximadamente 1,81 GB y cabe en memoria unificada de un equipo de sobremesa.
- Evaluaci\u00f3n r\u00e1pida de modelos instruct en port\u00e1til: al ser 4 bits, permite arrancar conversaciones y comparar respuestas frente a otras alternativas de 3B en un hardware de consumo, sin preparar un entorno CUDA.
- Despliegue escalonado en varios nodos o etapas: las mitades `layers-0-14` y `layers-14-28` permiten precargar la primera mitad en un dispositivo mientras la segunda se descarga o sirve desde otro nodo, encajando en un pipeline `mlx-package-v1` con dos etapas.
- Integraci\u00f3n en la aplicaci\u00f3n de escritorio de Aquaduck: los dispositivos conectados reciben del cat\u00e1logo la asignaci\u00f3n de este modelo y la app descarga autom\u00e1ticamente el archivo asignado, manteniendo la etapa lista para servir; \u00fatil para flotas de equipos con gesti\u00f3n centralizada.
- Prototipado de asistentes instruct: la plantilla de chat original y los modos instruct/thinking del modelo base permiten validar prompts de sistema y comportamiento conversacional antes de invertir en modelos mayores.
- Pipeline de distribuci\u00f3n de modelos empaquetados: servir el repositorio como origen de un paquete MLX de dos etapas en un sistema propio, aprovechando que los nombres de archivo usan \u00edndices de fin exclusivos y que en el repo s\u00f3lo hay una frontera de corte v\u00e1lida (la capa 14).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informaci\u00f3n disponible. La model card indica expl\u00edcitamente que no hay evaluaciones separadas para el paquete MLX ni para las particiones, y remite a la model card de `meta-llama/llama-3.2-3b-instruct` para los datos de evaluaci\u00f3n.

## Requisitos de hardware

- Tama\u00f1o de pesos: aproximadamente 1,81 GB para `model.safetensors` (4 bits) y aproximadamente 1,01 GB por cada partici\u00f3n de mitad de capas.
- VRAM o memoria unificada estimada: no disponible como cifra oficial; como orden de magnitud, el peso completo de 1,81 GB cabe con holgura en un Mac con 8 GB o m\u00e1s de memoria unificada, y el formato MLX est\u00e1 orientado a Apple Silicon (serie M).
- GPU recomendadas: el formato MLX es espec\u00edfico de Apple Silicon; para GPUs NVIDIA no se documenta soporte en este repositorio y habr\u00eda que acudir a otras distribuciones del modelo base. No se proporcionan cifras de latencia ni de throughput.
- Compatibilidad con GPU de consumo: s\u00ed, en equipos Apple Silicon; para tarjetas gr\u00e1ficas dedicadas no hay datos en esta informaci\u00f3n.
- Opciones de despliegue: `mlx-lm` (librer\u00eda declarada), aplicaci\u00f3n de escritorio de Aquaduck con carga escalonada `aqd mlx-package-v1`, y carga manual del archivo completo para servidores locales. Las particiones `layers-*-*/` no son modelos completos y no funcionan como drop-in en `mlx-lm` est\u00e1ndar.
- Nota sobre el alcance del recuento de par\u00e1metros: Hugging Face indica que el recuento de par\u00e1metros no est\u00e1 verificado, por lo que no deben inferirse tama\u00f1os de pesos ni de VRAM a partir de \u00e9l.

## Comparativa con modelos similares

| Modelo | Par\u00e1metros | Contexto | Formato | Licencia | Observaciones |
|---|---|---|---|---|---|
| aquaduck/Llama-3.2-3B-Instruct-MLX | 3,2B | No disponible en este repo | MLX safetensors 4 bit + shards | other (hereda del base) | Paquete de este repositorio; 52 descargas y 0 likes en Hugging Face |
| meta-llama/llama-3.2-3b-instruct | 3,2B | No disponible en esta informaci\u00f3n | safetensors (versi\u00f3n original) | other | Modelo base original de Meta; cita sugerida en la model card con a\u00f1o 2026 |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | No disponible en esta informaci\u00f3n | safetensors 4 bit | other | Fuente de la cuantizaci\u00f3n MLX ingerida en este repo |

No se dispone de datos de rendimiento ni de referencias comparativas adicionales en la informaci\u00f3n disponible.

## Limitaciones y advertencias

- Los sesgos, riesgos y capacidades son los mismos que los de `meta-llama/llama-3.2-3b-instruct`; el repositorio no a\u00f1ade mitigaciones.
- La cuantizaci\u00f3n a 4 bits puede degradar la calidad respecto a las versiones de mayor precisi\u00f3n del modelo base.
- Las particiones `layers-0-14` y `layers-14-28` no son modelos completos: no funcionan como drop-in en `mlx-lm` est\u00e1ndar y deben usarse solo con el esquema de carga escalonada `aqd mlx-package-v1`.
- La model card advierte de que usar otra plantilla de chat distinta de la del modelo base, o no respetar los modos instruct y thinking documentados por Meta, produce respuestas incorrectas.
- Los \u00edndices de los archivos de partici\u00f3n son de fin exclusivo y en este repo solo existe una frontera de corte v\u00e1lida (la capa 14, con `maxStages: 2`); no se deben inventar otros cortes.
- La licencia es `other` y hereda las restricciones de uso del modelo base; es necesario revisar la gu\u00eda de la model card de `meta-llama/llama-3.2-3b-instruct` antes de un uso comercial en producci\u00f3n.
- El recuento de par\u00e1metros no est\u00e1 verificado en Hugging Face y la longitud de contexto nativa no est\u00e1 documentada en la model card, lo que obliga a consultar la documentaci\u00f3n del modelo base.
- No se han publicado evaluaciones independientes del paquete MLX ni de las particiones, por lo que no hay garant\u00edas de paridad num\u00e9rica con el modelo base medibles en benchmark.
- El repositorio tiene una adopci\u00f3n muy baja (52 descargas y 0 likes) y est\u00e1 orientado a la aplicaci\u00f3n de escritorio de Aquaduck; no se describe soporte para otros entornos de serving.
- No se documentan capacidades de tool calling, agentes, visi\u00f3n o audio en esta informaci\u00f3n.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aquaduck/Llama-3.2-3B-Instruct-MLX
- Perfil del autor: https://huggingface.co/aquaduck
- Modelo base: https://huggingface.co/meta-llama/llama-3.2-3b-instruct
- Fuente de la cuantizaci\u00f3n MLX: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Librer\u00eda mlx-lm: https://github.com/ml-explore/mlx-lm
