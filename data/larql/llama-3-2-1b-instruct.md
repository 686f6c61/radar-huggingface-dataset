# larql/llama-3.2-1b-instruct

## Resumen

`larql/llama-3.2-1b-instruct` es un contenedor VINDEX3 publicado por el usuario `larql` que empaqueta el modelo `meta-llama/Llama-3.2-1B-Instruct` de Meta con sus pesos BF16 sin modificar y, ademas, la estructura interna del modelo como un grafo ejecutable e inspeccionable. El problema que resuelve no es el de obtener un mejor modelo, sino el de exponer la arquitectura de Llama 3.2 1B Instruct de forma programatica para permitir captura de activaciones e intervenciones (LQL) sobre el grafo, algo que los formatos habituales como safetensors o GGUF no ofrecen de serie.

El runtime asociado, LARQL (version 0.7.0 o superior), ejecuta el contenedor en CPU y, mediante `larql run --metal`, en Apple Silicon. El autor reporta un error maximo de log-probabilidad de 3,7e-05 en Metal y 4,0e-05 en CPU al superar 300 tokens, lo que indica que la representacion es numericamente fiel al modelo original en ese regimen.

El repositorio ocupa 2,5 GB y fue creado el 24 de diciembre de 2026, con cero descargas y cero likes en el momento de la consulta. Es una pieza de infraestructura de investigacion (interpretabilidad mecanica, analisis de representaciones, intervenciones) mas que un modelo nuevo entrenado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo denso de Llama 3.2 (codificado como contenedor VINDEX3 con grafo ejecutable) |
| Parametros totales | No disponible en la informacion (el modelo base es Llama 3.2 1B Instruct) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion (el modelo base es Llama 3.2 1B Instruct) |
| Tipos de cuantizacion | No disponible; el contenedor incluye los pesos originales en BF16 sin modificar |
| Idiomas soportados | No disponibles |
| Licencia | Llama 3.2 Community License (Built with Llama), con Acceptable Use Policy de Meta |
| Formato de pesos | Contenedor VINDEX3 (pesos BF16 originales + estructura como grafo); requiere LARQL >= 0.7.0 |
| Libreria | larql |
| Tamano del repositorio | 2,5 GB |
| Codigo de revision del modelo base | `9213176726f574b556790deb65791e0c5aa438b6` (`meta-llama/Llama-3.2-1B-Instruct`) |
| Plataformas de ejecucion | CPU y Apple Silicon via `--metal` |

## Arquitectura y entrenamiento

El modelo subyacente es `meta-llama/Llama-3.2-1B-Instruct`, un transformer denso de la familia Llama 3.2 en su variante instruct de 1B. Este repositorio no entrena ni modifica pesos: el autor indica explicitamente que el contenedor incluye "the original BF16 weights, unmodified, plus the model's structure as an executable, inspectable graph". La innovacion tecnica, por tanto, reside en la representacion: VINDEX3 expone la estructura de la red como un grafo que LARQL puede recorrer, inspeccionar y sobre el que puede aplicar intervenciones mediante su lenguaje de consulta LQL.

El autor documenta verificación de fidelidad numerica frente al modelo original: superando 300 tokens generados, el error maximo de log-probabilidad es de 3,7e-05 en Metal y 4,0e-05 en CPU. El detalle de la procedencia y los digest de verificacion se publican en `PROVENANCE.md`. No se dispone de informacion sobre datos de entrenamiento, composicion del dataset ni proceso de alineacion (RLHF/DPO) en el material proporcionado; corresponderian a la model card de Meta, no a este repositorio.

## Capacidades

- Generacion de texto en modo chat: la model card indica que el modelo esta ajustado para conversacion y que tanto `larql run` como `larql chat` aplican automaticamente la plantilla de chat.
- Inspeccion del grafo del modelo: acceso programatico a la estructura interna de la red.
- Captura de activaciones mediante LQL (LQL capture).
- Intervenciones sobre la ejecucion del modelo mediante LQL (LQL interventions).
- Ejecucion en CPU, que permite analisis sin GPU dedicada.
- Ejecucion acelerada en Apple Silicon mediante `larql run --metal`.
- El resto de capacidades heredadas del modelo base (razonamiento, codigo, matematicas, multilingue) no se detallan en la informacion proporcionada.
- No se documenta soporte de tool calling, function calling, agentes ni vision en este repositorio.

## Casos de uso

- **Analisis de mecanicistica de interpretabilidad**: mediante LQL capture se pueden registrar activaciones de capas concretas de Llama 3.2 1B y analizar circuitos, direcciones de caracteristicas o patrones de atencion. El grafo ejecutable cantidads permite recorrer la estructura sin escribir hooks ad hoc sobre PyTorch.
- **Intervenciones y edicion de comportamiento**: gracias a LQL interventions se pueden alterar estados intermedios en tiempo de inferencia para experimentar con steering vectors o ablaciones, evaluando el efecto sobre la salida con un coste de memoria bajo (2,5 GB en disco, pesos BF16 en memoria).
- **Validacion de pipelines de investigacion en CPU**: al ejecutarse en CPU con un error maximo de log-probabilidad de ~4e-05, sirve como referencia de fidelidad para comparar aproximaciones, cuantizaciones o implementaciones alternativas sin necesidad de GPU.
- **Prototipado de herramientas sobre Apple Silicon**: con `larql run --metal` se puede usar un portatil con chip Apple como estacion de trabajo para inspeccionar un modelo instruct de 1B en interacted chat mode, util para estudiantes o equipos sin acceso a clúster.
- **Reproducibilidad de articulos**: el repositorio fija la revision concreta del modelo base (`9213176726f574b556790deb65791e0c5aa438b6`) y publica digest en `PROVENANCE.md`, lo que facilita la reproducibilidad de experimentos publicados sobre ese checkpoint.
- **Evaluacion de tecnicas de decodificacion o prompting en modo chat**: las funciones `larql run` y `larql chat` aplican la plantilla oficial de Llama 3.2 Instruct, por lo que sirven para medir cambios de system prompt o de formato de mensajes sobre el modelo oficial sin reimplementar la plantilla.
- **Ensenanza de la arquitectura de un transformer moderno**: por su tamano manejable y su representacion como grafo inspeccionable, encaja en un laboratorio docente para recorrer tensor por tensor la estructura de Llama 3.2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato numerico de rendimiento fidelidad reportado por el autor es el error maximo de log-probabilidad frente al modelo original al superar 300 tokens de generacion: 3,7e-05 en Metal y 4,0e-05 en CPU. No se proporcionan cifras de MMLU, HumanEval, GSM8K ni latencias o throughputs de tokens por segundo.

## Requisitos de hardware

- **VRAM**: no necesita GPU por diseno; el repositorio ocupa 2,5 GB en disco y el autor indica soporte completo en CPU. Con pesos BF16 y 1B parametros, la huella de memoria del modelo en carga deberia rondar unos pocos gigabytes, aunque la cifra exacta no se publica.
- **GPU recomendadas**: no se listan. El acelerador documentado es la GPU integrada de Apple Silicon mediante `larql run --metal`.
- **Compatibilidad con GPU de consumo**: esta documentada la ejecucion en hardware de Apple; no hay informacion sobre GPUs NVIDIA de consumo.
- **Opciones de despliegue**: exclusivamente el runtime LARQL (version 0.7.0 o superior) mediante la libreria `larql`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el formato VINDEX3 no es safetensors ni GGUF estandar.
- **Latencia y throughput**: no disponibles.
- **Requisitos de software**: LARQL >= 0.7.0. Ejemplo de uso: `larql run hf://larql/llama-3.2-1b-instruct "The capital of France is"`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| `larql/llama-3.2-1b-instruct` | No disponible (base Llama 3.2 1B) | No disponible | VINDEX3 (BF16 + grafo) | Llama 3.2 Community License | Inspeccion e intervencion del grafo; solo runtime LARQL |
| `meta-llama/Llama-3.2-1B-Instruct` | 1B (base) | No disponible en la informacion | Safetensors (formato original) | Llama 3.2 Community License | Modelo instruct generalista; ejecutable con transformers y otros runtimes |
| `meta-llama/Llama-3.2-3B-Instruct` | 3B (base) | No disponible en la informacion | Safetensors | Llama 3.2 Community License | Misma familia, mayor capacidad |
| `meta-llama/Llama-3.2-1B` | 1B (base) | No disponible en la informacion | Safetensors | Llama 3.2 Community License | Variante base sin ajuste instruct |

La diferencia clave frente a los demas no es de calidad de modelo (los pesos son identicos a los de Meta) sino de formato y herramientas: VINDEX3 expone la estructura como grafo y requiere LARQL, por lo que no es un sustituto directo de los safetensors de Meta en un pipeline estandar. No hay datos de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- **Modelo base de 1B**: cualquier limitacion de capacidad, alucinacion o cobertura linguistica de Llama 3.2 1B Instruct se hereda integramente, porque los pesos no han sido modificados.
- **Dependencia dura de LARQL**: el contenedor necesita LARQL v0.7.0 o superior y no se indica compatibilidad con otros runtimes; no puede cargarse con transformers, llama.cpp, vLLM ni Ollama.
- **Restricciones de licencia**: se rige por la Llama 3.2 Community License. El uso o la redistribucion implican aceptar la licencia de Meta y su Acceptable Use Policy; no es una licencia permisiva tipo Apache 2.0 o MIT.
- **Idiomas no documentados**: el campo de idiomas figura como no disponible, por lo que no hay garantia explicita de cobertura multilingue en este repositorio.
- **Contexto no documentado**: la longitud de contexto no se especifica en la informacion disponible y debe consultarse en el modelo base.
- **Fidelidad numerica acotada**: los errores de log-probabilidad reportados (hasta 4,0e-05 en CPU y 3,7e-05 en Metal) corresponden al regimen de mas de 300 tokens; no se publican cotas para secuencias mas cortas.
- **Proyecto con adopcion nula en el momento de la consulta**: 0 descargas y 0 likes, creado y actualizado el mismo dia; no hay historial de mantenimiento ni comunidad.
- **Sesgos**: no se documentan sesgos especificos en la informacion proporcionada; deben asumirse los del modelo base de Meta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/larql/llama-3.2-1b-instruct
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Formato VINDEX3: https://vindex3.org
- Runtime LARQL: https://github.com/chrishayuk/larql
- Licencia (LICENSE.txt en el repositorio): https://huggingface.co/larql/llama-3.2-1b-instruct/blob/main/LICENSE.txt
- Aviso legal (NOTICE.txt en el repositorio): https://huggingface.co/larql/llama-3.2-1b-instruct/blob/main/NOTICE.txt
- Procedencia y digest: https://huggingface.co/larql/llama-3.2-1b-instruct/blob/main/PROVENANCE.md
