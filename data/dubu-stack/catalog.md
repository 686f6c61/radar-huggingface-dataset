# dubu-stack/catalog

## Resumen

`dubu-stack/catalog` no es un modelo de lenguaje, sino un repositorio indice publicado por el autor dubu-stack en Hugging Face que agrupa el catalogo de modelos "Dubu": artefactos derivados de modelos ya existentes, empaquetados con perfiles de memoria predefinidos (por ejemplo `20gb`, `28gb`, `42gb`, `180gb` o `200gb-2node`), sumas de comprobacion y comandos de configuracion listos para usar. El repositorio se creo el 18 de diciembre de 2026 y se actualizo el 27 de diciembre de 2026; no registra descargas ni "likes", y no declara pipeline, licencia ni idiomas.

Su relevancia practica esta en que sirve como puerta de entrada a ocho repositorios de modelos distintos, todos ellos con el sufijo `-DUBU`, que cubren rangos que van desde 30-35B de parametros hasta 422B (en variantes MoE) y 1214 de una familia DeepSeek. La utilidad de un indice de este tipo es resolver el problema de seleccion y aprovisionamiento: en lugar de inspeccionar cada model card por separado, el desarrollador elige un perfil de VRAM o de nodos y accede a las instrucciones de instalacion y a la verificacion de integridad en un unico lugar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio indice, no contiene pesos propios) |
| Parametros totales | no disponible (el catalogo lista modelos de 30B a 1214 en sus respectivas entradas) |
| Parametros activos | no disponible a nivel de catalogo; algunas entradas son MoE segun su nombre (35B A3B, 95B A7B, 422B A24B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible a nivel de catalogo; los perfiles referenciados son de memoria (`20gb`, `28gb`, `42gb`, `56gb`, `84gb`, `180gb`, `200gb-2node`) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio indice solo enlaza a los repositorios de cada modelo) |
| Libreria | `dubu` |
| Tags | `dubu`, `model-catalog`, `region:us` |
| Fecha de creacion | 2026-12-18 |
| Ultima actualizacion | 2026-12-27 |
| Descargas registradas | 0 |
| Likes registrados | 0 |

## Arquitectura y entrenamiento

No aplica: el repositorio `dubu-stack/catalog` es un catalogo textual en Markdown que lista enlaces a otros repositorios. No contiene un model card descriptivo, configuraciones de arquitectura, datos de entrenamiento, regimen de ajuste (RLHF, DPO u otros) ni innovaciones tecnicas. La unica informacion estructural es la libreria declarada, `dubu`, y las etiquetas `dubu` y `model-catalog`.

El contenido sustantivo del catalogo es la siguiente tabla de modelos y perfiles, tal y como la publica el autor:

| Modelo | Perfiles |
|---|---|
| Gemma 4 31B | `20gb`, `28gb` |
| Muse Glimmer 1.5 30B | `20gb`, `28gb`, `42gb` |
| Qwen4 35B A3B | `20gb`, `42gb` |
| NemoChonk Nano 95B A7B Preview | `42gb`, `56gb` |
| NemoChonk Flash 422B A24B Preview | `180gb`, `200gb-2node` |
| DeepSeek V4.1 Flash 1214 | `200gb-2node` |
| Hy4.1 Flash | `84gb` |
| Ling-3.3-flash | `200gb-2node` |

Los nombres con el patron "X AY" (35B A3B, 95B A7B, 422B A24B) indican, por convencion de nomenclatura, modelos Mixture of Experts con A miles de millones de parametros activos; el catalogo no lo confirma con datos propios. No hay informacion sobre tokens de entrenamiento, composicion del dataset ni tecnicas de optimizacion.

## Capacidades

- Funcion de descubrimiento y seleccion de modelos dentro del ecosistema Dubu.
- Enlace centralizado a comandos de configuracion, sumas de comprobacion (checksums) y terminos de licencia de cada modelo del catalogo, segun la model card.
- Agrupacion por perfil de memoria, lo que permite filtrar por presupuesto de VRAM o de nodos (`20gb` hasta `200gb-2node`).
- Cobertura de ocho familias y escalas distintas, desde 30-35B hasta 422B (MoE) y la referencia 1214 de DeepSeek.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni multilingues: esas capacidades, si existen, corresponderian a los modelos enlazados y no se detallan en este repositorio.

## Casos de uso

- Seleccion rapida de modelo en funcion del hardware: un desarrollador con dos GPU de 80 GB puede consultar directamente la tabla, ver que `NemoChonk Flash 422B A24B Preview` y `DeepSeek V4.1 Flash 1214` requieren el perfil `200gb-2node`, y descartarlos sin abrir cada model card.
- Aprovisionamiento reproducible en clusters: los perfiles `180gb` y `200gb-2node` actuan como plantilla de asignacion de VRAM y numero de nodos, lo que simplifica escribir manifiestos de despliegue en Kubernetes o Slurm.
- Verificacion de integridad de artefactos: la model card indica que los repositorios individuales incluyen checksums, de modo que el catalogo sirve como punto de partida para pipelines que validan la descarga antes de cargar pesos.
- Auditoria de licencias antes de adopcion: el catalogo centraliza la ubicacion de los terminos de licencia de los ocho modelos, lo que permite a un equipo legal revisar el conjunto en lugar de rastrear repositorios dispersos.
- Comparativa interna de escala: util para decidir entre un modelo denso como `Gemma 4 31B` o `Muse Glimmer 1.5 30B`, ambos con perfil `20gb`, frente a MoE mas grandes como `Qwen4 35B A3B` con perfil `20gb`, que en teoria activan menos parametros por token.
- Documentacion interna de infraestructura: un equipo puede usar el catalogo como inventario versionado de los modelos desplegables segun perfil de memoria, con fecha de actualizacion del 27 de diciembre de 2026 como referencia de vigencia.
- Evaluacion previa de viabilidad: antes de invertir en benchmark de un modelo candidato, el perfil de memoria asociado en el catalogo descarta de inicio las opciones incompatibles con la infraestructura disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio es un indice y no incluye mediciones de MMLU, HumanEval, GSM8K ni de ningun otro conjunto de evaluacion, ni respecto de los modelos listados ni del propio catalogo.

## Requisitos de hardware

- El catalogo no describe pesos ni requisitos de inferencia propios; los requisitos son los de cada repositorio enlazado.
- Los perfiles declarados en la model card son: `20gb`, `28gb`, `42gb`, `56gb`, `84gb`, `180gb` y `200gb-2node`.
- Modelos con perfil `20gb` (Gemma 4 31B, Muse Glimmer 1.5 30B, Qwen4 35B A3B): compatibles en teoria con una unica GPU de 24 GB o con un unico dispositivo de 32-40 GB, dependiendo del overhead del runtime; la informacion proporcionada no detalla la cuantizacion usada para llegar a ese perfil.
- Modelos con perfil `42gb` (Muse Glimmer 1.5 30B, Qwen4 35B A3B, NemoChonk Nano 95B A7B Preview): encajan en una GPU de 48 GB o en dos de 24 GB.
- Modelo con perfil `56gb` (NemoChonk Nano 95B A7B Preview): requiere 64 GB o mas por dispositivo, o reparto entre varias GPU.
- Modelo con perfil `84gb` (Hy4.1 Flash): por encima de una A100/H100 de 80 GB, por lo que se asume un dispositivo de 96 GB o reparto multi-GPU.
- Modelos con perfiles `180gb` y `200gb-2node` (NemoChonk Flash 422B A24B Preview, DeepSeek V4.1 Flash 1214, Ling-3.3-flash): despliegue en dos nodos; con H100 de 80 GB equivale a al menos tres GPU, repartidas entre dos maquinas.
- Opciones de despliegue: no disponibles. La libreria `dubu` se declara en la model card, pero no se indica compatibilidad con vLLM, llama.cpp, Ollama, TGI ni con formatos GGUF o safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No hay informacion sobre modelos similares en la documentacion proporcionada. Como referencia interna del propio catalogo, la comparativa que si puede construirse es la de perfiles de memoria entre las ocho entradas:

| Entrada del catalogo | Perfil minimo | Perfil maximo | Indicacion MoE por nomenclatura |
|---|---|---|---|
| Gemma 4 31B | `20gb` | `28gb` | No |
| Muse Glimmer 1.5 30B | `20gb` | `42gb` | No |
| Qwen4 35B A3B | `20gb` | `42gb` | Si (A3B) |
| NemoChonk Nano 95B A7B Preview | `42gb` | `56gb` | Si (A7B) |
| NemoChonk Flash 422B A24B Preview | `180gb` | `200gb-2node` | Si (A24B) |
| DeepSeek V4.1 Flash 1214 | `200gb-2node` | `200gb-2node` | no disponible |
| Hy4.1 Flash | `84gb` | `84gb` | no disponible |
| Ling-3.3-flash | `200gb-2node` | `200gb-2node` | no disponible |

## Limitaciones y advertencias

- No es un modelo: cualquier intento de cargarlo como si lo fuera fallara; su funcion es exclusivamente de indice.
- Ausencia total de licencia declarada en el repositorio `dubu-stack/catalog`. La model card remite a los terminos de cada repositorio enlazado, que deben revisarse individualmente antes de cualquier uso comercial.
- Sin datos de idiomas, contexto ni cuantizaciones: no es posible evaluar si los modelos listados cubren casos de uso en castellano sin consultar cada uno de los ocho repositorios.
- Los perfiles de memoria (`20gb`, `28gb`, etc.) no especifican si incluyen overhead de KV cache, activaciones ni contexto; usarlos como cifra exacta de VRAM requerida puede llevar a sobrestimar la memoria disponible.
- Se desconoce el metodo de cuantizacion empleado para generar los artefactos Dubu, por lo que no es posible valorar la perdida de precision respecto a los modelos originales.
- El catalogo incluye dos entradas marcadas como "Preview" (NemoChonk Nano y NemoChonk Flash), lo que sugiere estado no definitivo y posible inestabilidad de los artefactos.
- Las denominaciones de modelos en el catalogo no parecen corresponder a versiones publicas ampliamente conocidas; conviene verificar el origen de los pesos y la identidad real de los modelos base antes de incorporarlos a produccion.
- Sin descargas ni "likes" registrados en el momento de la consulta, no existe validacion por parte de la comunidad.
- Riesgo de sesgo y de alucinacion: no evaluable en este repositorio; debera valorarse en cada uno de los ocho modelos enlazados.

## Enlaces

- Repositorio del catalogo: https://huggingface.co/dubu-stack/catalog
- Gemma 4 31B: https://huggingface.co/dubu-stack/gemma-4-31b-it-DUBU
- Muse Glimmer 1.5 30B: https://huggingface.co/dubu-stack/Muse-Glimmer-1.5-30B-DUBU
- Qwen4 35B A3B: https://huggingface.co/dubu-stack/Qwen4-35B-A3B-DUBU
- NemoChonk Nano 95B A7B Preview: https://huggingface.co/dubu-stack/NemoChonk-Nano-95B-A7B-Preview-DUBU
- NemoChonk Flash 422B A24B Preview: https://huggingface.co/dubu-stack/NemoChonk-Flash-422B-A24B-Preview-DUBU
- DeepSeek V4.1 Flash 1214: https://huggingface.co/dubu-stack/DeepSeek-V4.1-Flash-1214-DUBU
- Hy4.1 Flash: https://huggingface.co/dubu-stack/Hy4.1-flash-DUBU
- Ling-3.3-flash: https://huggingface.co/dubu-stack/Ling-3.3-flash-DUBU
