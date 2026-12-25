# larql/gemma-3-1b-it

## Resumen
`larql/gemma-3-1b-it` es un contenedor VINDEX3 que empaqueta los pesos BF16 sin modificar del modelo `google/gemma-3-1b-it` junto con la estructura del modelo como un grafo ejecutable e inspeccionable para la herramienta LARQL. Lo mantiene el perfil de Hugging Face `larql` y se distribuye bajo la licencia Gemma. No es por tanto un ajuste fino ni un modelo nuevo: es una recodificación del modelo instructivo de 1 B de parametros de Google en un formato propio orientado a ejecucion, inspeccion y anotacion de la estructura interna.

Su relevancia es practica para desarrolladores que quieren ejecutar y observar el modelo desde la CLI de LARQL mediante comandos como `larql pull`, `larql run`, `larql chat`, `larql serve`, LQL y `vindex3 observe`. El repositorio ocupa 2.0 GB y no registra descargas ni "likes" en el momento de la consulta, por lo que su adopcion publica es practicamente nula.

La model card incluye una salvedad de trazabilidad importante: la prueba de exactitud `hf-f64-accuracy/1` falla, mientras que la v2 pasa, pero ese resultado se obtuvo de forma retrospectiva reutilizando evidencia sellada sin reejecutar el modelo, por lo que no equivale a una validacion prospectiva. Los detalles se remiten a `PROVENANCE.md`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (hereda la del modelo base `google/gemma-3-1b-it`) |
| Parametros totales | ~1 B (segun el identificador del modelo base; no desglosado en la model card) |
| Parametros activos | No aplica o no disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (pesos originales sin modificar); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponibles |
| Licencia | Gemma (Gemma Terms of Use, afecta al contenedor redistribuido; permitida con restricciones de la seccion 3.2 y Gemma Prohibited Use Policy) |
| Formato de pesos | Contenedor VINDEX3 con pesos BF16 de Gemma-3-1B-IT sin modificar, cargable con `larql` |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura y el entrenamiento de `google/gemma-3-1b-it`, del que la model card solo indica el commit de origen (`dcc83ea841ab6100d6b47a070329e1ba4cf78752`) y que los pesos BF16 se incluyen sin modificar. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica de este repositorio no esta en el modelo sino en el formato: VINDEX3 representa la estructura del modelo como un grafo ejecutable e inspeccionable, y declara soporte para generacion de texto mediante los comandos `run`, `chat`, `serve`, LQL y `vindex3 observe`. La model card advierte tambien que el verificador `hf-f64-accuracy/1` falla y que el `hf-f64-accuracy/2` pasa de forma retrospectiva, con reutilizacion de evidencia sellada y sin reejecucion del modelo.

## Capacidades
- Generacion de texto en modo instructivo, segun el modelo base `gemma-3-1b-it`.
- Interaccion mediante CLI: `larql run`, `larql chat` y `larql serve`.
- Exposicion del modelo como grafo ejecutable e inspeccionable, con el comando `vindex3 observe`.
- Consulta de la estructura/definicion del modelo mediante el lenguaje LQL.
- Inspeccion y anotacion de la estructura interna del modelo (propia del formato VINDEX3).
- Capacidades adicionales del modelo base (codigo, matematicas, tool calling, multilingue) no se detallan en la model card.

## Casos de uso
- Ejecucion local de un modelo instructivo de 1 B: adecuado para prototipado rapido en entornos con recursos limitados mediante `larql run` o `larql chat`.
- Servido como API: usar `larql serve` para exponer el modelo en un servicio HTTP de pruebas o demos internas.
- Inspeccion de estructura interna: usar `vindex3 observe` para analizar y visualizar los componentes del modelo como grafo ejecutable, util en investigacion interpretativa o herramientas de visualizacion.
- Consultas programaticas sobre la estructura del modelo: LQL permite hacer consultas sobre el modelo de manera anotable y reproducible, adecuado para documentacion tecnica y pipelines de analisis.
- Reproducibilidad de un artefacto concreto: el contenedor fija el commit del modelo base y sus pesos BF16 sin modificar, util para entornos donde se necesita la version exacta del checkpoint.
- Integracion con el ecosistema LARQL: proyectos que ya usan LARQL pueden incorporar este modelo sin conversion adicional con `larql pull`.
- Pruebas de asignacion de hardware muy justo: el contenedor de 2.0 GB en BF16 permite ejecutarlo en equipos modestos sin cuantizacion adicional.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta el resultado del verificador interno: `hf-f64-accuracy/1: FAIL`, `hf-f64-accuracy/2: PASS (retrospectivo/post-hoc)`.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: alrededor de 2 GB de pesos mas activaciones; el repositorio ocupa 2.0 GB, lo que es coherente con un modelo de ~1 B de parametros en BF16.
- GPU recomendadas: no disponibles datos especificos; por tamano, cabe en GPU de consumo como RTX 3060 12 GB, RTX 4060, RTX 4070, RTX 4090, y tambien en iGPU o CPU con precauciones de latencia.
- Consumer GPU: si, cabe en modelos de ~8 GB o superiores segun la medicion anterior; no se documenta latencia real.
- Opciones de despliegue: `larql pull` / `larql run` / `larql chat` / `larql serve` / LQL / `vindex3 observe`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este contenedor.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `larql/gemma-3-1b-it` | ~1 B | no disponible | Gemma | VINDEX3 con pesos BF16 | Repackaging de google/gemma-3-1b-it para LARQL; 0 descargas |
| `google/gemma-3-1b-it` | ~1 B | ~32k (dato no verificado en la informacion dado) | Gemma | safetensors | Modelo base original; formato estandar del ecosistema HF |
| Otros modelos de ~1 B | no disponible | no disponible | no disponible | no disponible | No se aportan datos comparativos |

## Limitaciones y advertencias
- El repositorio no es un modelo nuevo: reparte los pesos de Google sin modificar, por lo que hereda sesgos y limitaciones del modelo base.
- Verificacion interna debil: `hf-f64-accuracy/1` falla y la v2 solo pasa de forma retrospectiva con evidencia sellada reutilizada sin reejecucion; la model card indica explicitamente que no es equivalente a una validacion prospectiva.
- Licencia Gemma con restricciones de uso de la seccion 3.2 y Gemma Prohibited Use Policy; proveedor del servicio puede restringir usos comerciales si incumplen el texto.
- El repositorio distribuye pesos BF16 sin cuantizacion documentada, por lo que no se proporciona un formato de baja precision para entornos mas restringidos.
- Sin datos de idiomas, contexto, benchmarks externos ni descargas publicas; el modelo no tiene traccion comunidad.
- Al ser un modelo de 1 B con arquitectura del modelo base, la generacion puede alucinar y no dispone de datos para medir su tasa.
- El campo de libreria y el formato (VINDEX3) crean dependencia de la herramienta LARQL para ejecutarlo fuera del ecosistema estandar.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/larql/gemma-3-1b-it
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Formato VINDEX3: https://vindex3.org
- Repositorio LARQL: https://github.com/chrishayuk/larql
- Terminos de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido: https://ai.google.dev/gemma/prohibited_use_policy
- PROVENANCE.md: disponible dentro del repositorio del modelo
