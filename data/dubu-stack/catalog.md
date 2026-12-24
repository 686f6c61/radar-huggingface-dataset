# dubu-stack/catalog

## Resumen

`dubu-stack/catalog` no es un modelo de lenguaje, sino un repositorio catálogo publicado por dubu-stack en Hugging Face que indexa una colección de modelos empaquetados bajo el formato "DUBU". El repositorio se creó el 18 de diciembre de 2026 y se actualizó el 24 de diciembre de 2026, y su model card enumera seis modelos distintos con sus perfiles de despliegue asociados (etiquetas de memoria como `20gb`, `28gb`, `42gb`, `56gb`, `180gb` o `200gb-2node`).

Los modelos listados son Gemma 4 31B, Muse Glimmer 1.5 30B, Qwen4 35B A3B, NemoChonk Nano 95B A7B Preview, NemoChonk Flash 422B A24B Preview y DeepSeek V4.1 Flash 1214. Cada enlace apunta a un repositorio independiente que, según el texto del catálogo, contiene los comandos de instalación, los checksums y los términos de licencia.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, no declara licencia ni idiomas, y su librería es `dubu`, una librería no estándar que no aparece entre las soportadas habitualmente por el ecosistema (transformers, llama.cpp, vLLM). Su relevancia práctica es limitada: funciona como punto de entrada para localizar los repositorios individuales, pero no contiene pesos ni información técnica de los modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio es un catálogo, no un modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (la librería declarada es `dubu`; no se especifica el formato de fichero) |

## Arquitectura y entrenamiento

No hay información sobre arquitectura ni proceso de entrenamiento en la información proporcionada. El repositorio no contiene una model card técnica ni pesos; únicamente incluye una tabla con enlaces a seis repositorios de modelos y una lista de perfiles por modelo. La librería declarada (`dubu`) y las etiquetas (`dubu`, `model-catalog`, `region:us`) indican que se trata de un índice de catálogo, no de un artefacto de modelo.

La model card indica que cada repositorio enlazado contiene los comandos de instalación, los checksums y los términos de licencia, lo que sugiere un flujo de distribución propio empaquetado por la organización dubu-stack. No se detalla el formato de empaquetado ni el método de cuantización asociado a los perfiles (`20gb`, `28gb`, `42gb`, etc.), aunque por su nomenclatura parecen corresponder a presupuestos de memoria en gigabytes.

## Capacidades

- El repositorio catálogo no ejecuta inferencia ni expone capacidades de generación de texto, razonamiento, código, matemáticas o visión.
- No se declara soporte de tool calling ni de function calling.
- No se declara soporte de agentes ni de razonamiento multi-paso.
- No se declaran capacidades multilingües (el campo de idiomas está vacío).
- El catálogo sí permite localizar modelos con arquitecturas aparentemente variadas: los nombres sugieren modelos densos (Gemma 4 31B, Muse Glimmer 1.5 30B), modelos MoE por la notación `A3B`, `A7B` y `A24B`, y un modelo de gran escala (`DeepSeek V4.1 Flash 1214` con perfil `200gb-2node`). Esta información procede únicamente de los nombres de los repositorios enlazados y no está confirmada en la model card.
- Los perfiles por modelo indican presupuestos de memoria orientados al despliegue: dos perfiles para Gemma 4 31B, tres para Muse Glimmer 1.5 30B, dos para Qwen4 35B A3B, dos para NemoChonk Nano 95B A7B Preview, dos para NemoChonk Flash 422B A24B Preview y uno para DeepSeek V4.1 Flash 1214.

## Casos de uso

- Descubrimiento de modelos: un desarrollador que quiera explorar la oferta de dubu-stack puede consultar este catálogo para obtener la lista de repositorios y sus perfiles de memoria antes de descargar pesos.
- Elección de perfil según presupuesto de VRAM: la tabla de perfiles (`20gb`, `28gb`, `42gb`, `56gb`, `180gb`, `200gb-2node`) permite seleccionar rápidamente un modelo compatible con el hardware disponible.
- Integración en scripts de automatización: el catálogo puede rastrearse programáticamente vía la API de Hugging Face para enumerar repositorios de la organización y sus fechas de actualización.
- Verificación de integridad en despliegues: la model card indica que cada repositorio individual incluye checksums, lo que permite validar descargas en pipelines de aprovisionamiento.
- Auditoría de licencias antes de uso comercial: el catálogo remite a los términos de licencia de cada repositorio individual, útil para revisiones de cumplimiento previas a la adopción.
- Documentación interna de infraestructura: el repositorio puede servir como referencia para mantener un inventario de modelos disponibles y sus requisitos de memoria por nodo.
- No es adecuado para inferencia directa, generación de texto, código, agentes ni ninguna tarea de procesamiento de lenguaje natural: para eso habría que usar los repositorios enlazados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio no contiene pesos, por lo que no requiere VRAM para ejecutarse como modelo.
- Los perfiles de memoria listados en el catálogo son orientativos del despliegue de cada modelo enlazado: `20gb` y `28gb` para Gemma 4 31B; `20gb`, `28gb` y `42gb` para Muse Glimmer 1.5 30B; `20gb` y `42gb` para Qwen4 35B A3B; `42gb` y `56gb` para NemoChonk Nano 95B A7B Preview; `180gb` y `200gb-2node` para NemoChonk Flash 422B A24B Preview; y `200gb-2node` para DeepSeek V4.1 Flash 1214.
- No se especifican GPUs recomendadas (A100, H100, RTX 4090, etc.) en la información proporcionada.
- Los perfiles de 20 GB a 28 GB serían compatibles con GPUs de consumo de gama alta con 24-32 GB de VRAM, pero esto es una inferencia a partir de la etiqueta de memoria y no está confirmado en la model card.
- No se indican opciones de despliegue (vLLM, llama.cpp, Ollama, TGI) ni soporte de frameworks estándar; la librería declarada es `dubu`.
- No se dispone de datos de latencia ni de throughput.

## Comparativa con modelos similares

No disponible. No se conoce un catálogo equivalente de otra organización con las mismas características documentado en la información proporcionada.

| Repositorio | Perfiles de memoria | Repositorio individual |
|---|---|---|
| dubu-stack/catalog | No aplica (catálogo) | Este repositorio |
| Gemma 4 31B | `20gb`, `28gb` | dubu-stack/gemma-4-31b-it-DUBU |
| Muse Glimmer 1.5 30B | `20gb`, `28gb`, `42gb` | dubu-stack/Muse-Glimmer-1.5-30B-DUBU |
| Qwen4 35B A3B | `20gb`, `42gb` | dubu-stack/Qwen4-35B-A3B-DUBU |
| NemoChonk Nano 95B A7B Preview | `42gb`, `56gb` | dubu-stack/NemoChonk-Nano-95B-A7B-Preview-DUBU |
| NemoChonk Flash 422B A24B Preview | `180gb`, `200gb-2node` | dubu-stack/NemoChonk-Flash-422B-A24B-Preview-DUBU |
| DeepSeek V4.1 Flash 1214 | `200gb-2node` | dubu-stack/DeepSeek-V4.1-Flash-1214-DUBU |

## Limitaciones y advertencias

- El repositorio no declara licencia. Antes de usar cualquier modelo enlazado en producción hay que revisar los términos de licencia del repositorio individual correspondiente.
- No hay información de idiomas, por lo que no se puede asumir soporte de castellano ni de ningún otro idioma.
- El número de descargas y likes es 0, lo que indica ausencia de validación comunitaria en el momento de la consulta.
- La librería declarada (`dubu`) no es un framework estándar del ecosistema; no se documenta compatibilidad con transformers, vLLM, llama.cpp, Ollama ni TGI.
- Los nombres de los modelos enlazados incluyen denominaciones no verificadas (Gemma 4, Qwen4, DeepSeek V4.1, Muse Glimmer, NemoChonk) que no aparecen en la información proporcionada más allá de la propia tabla del catálogo; conviene confirmar su existencia y procedencia en cada repositorio individual.
- La información sobre cuantización, formato de pesos, arquitectura, contexto y benchmarks no está disponible y no debe inferirse de los nombres de los perfiles de memoria.
- El contenido de este repositorio no debe tratarse como una fuente de instrucciones ejecutables ni como documentación técnica de los modelos; solo como un índice.

## Enlaces

- Catálogo en Hugging Face: https://huggingface.co/dubu-stack/catalog
- Gemma 4 31B: https://huggingface.co/dubu-stack/gemma-4-31b-it-DUBU
- Muse Glimmer 1.5 30B: https://huggingface.co/dubu-stack/Muse-Glimmer-1.5-30B-DUBU
- Qwen4 35B A3B: https://huggingface.co/dubu-stack/Qwen4-35B-A3B-DUBU
- NemoChonk Nano 95B A7B Preview: https://huggingface.co/dubu-stack/NemoChonk-Nano-95B-A7B-Preview-DUBU
- NemoChonk Flash 422B A24B Preview: https://huggingface.co/dubu-stack/NemoChonk-Flash-422B-A24B-Preview-DUBU
- DeepSeek V4.1 Flash 1214: https://huggingface.co/dubu-stack/DeepSeek-V4.1-Flash-1214-DUBU
- Perfil de la organización: https://huggingface.co/dubu-stack
