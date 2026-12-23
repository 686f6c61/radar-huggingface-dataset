# MeTask-Rain/MetaDecision-31B-Rain-v3.2

## Resumen

MetaDecision-31B-Rain-v3.2 es un paquete de servicio de decisión publicado por el usuario MeTask-Rain sobre el modelo base google/gemma-4-31B-it. No es un modelo entrenado desde cero, sino un adaptador (adapter) junto con codigo de servido que expone dos endpoints HTTP: `POST /v1/systemone` para resolver decisiones y `GET /health` para comprobar el estado del servicio. El repositorio contiene el modelo base en la raiz, el adaptador en `adapter/` y el codigo de servicio en `service/`.

El modelo esta orientado especificamente al benchmark JevBench, un conjunto de tareas de decision. Segun la model card, el pool de entrenamiento del adaptador incluyo 40 preguntas del split publico de JevBench. El despliegue recomendado es mediante un contenedor Docker con la imagen `vllm/vllm-openai` y un unico GPU NVIDIA H200.

Su relevancia radica en que ejemplifica un patron emergente: modelos base grandes empaquetados con adaptadores ligeros y capa de servicio para tareas concretas, con metricas de latencia y throughput publicadas. La licencia declarada es Apache 2.0, aunque el enlace de licencia apunta a la licencia de Gemma 4 de Google, lo que introduce una ambiguedad que conviene revisar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-31B-it) con adaptador adicional; no se detalla la arquitectura interna del adaptador |
| Parametros totales | 31B (segun el identificador del modelo; no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo usa `compressed-tensors` y safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google; ver advertencias) |
| Formato de pesos | safetensors (modelo base + adaptador) |

## Arquitectura y entrenamiento

El modelo se construye sobre google/gemma-4-31B-it, un modelo de lenguaje de 31.000 millones de parametros de la familia Gemma 4 de Google. Sobre esa base se aplica un adaptador entrenado por MeTask-Rain, cuyo pool de entrenamiento incluyo 40 preguntas del split publico de JevBench. No se especifica el metodo de ajuste (LoRA, QLoRA u otro), ni el numero de tokens de entrenamiento, ni si hubo etapas de RLHF o DPO.

El paquete incluye codigo de servicio que envuelve el modelo con una API HTTP concreta (`POST /v1/systemone` y `GET /health`) y un flujo de arranque gestionado por `launch.py` y `serve.sh`. El servidor se ejecuta en un contenedor sin red (`--network none`) y en modo solo lectura, con el modelo y el codigo montados como volumenes de solo lectura. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y conversacion, heredadas del modelo base Gemma 4.
- Resolucion de tareas de decision mediante el endpoint `POST /v1/systemone`, orientado al benchmark JevBench.
- Exposicion de una API HTTP con comprobacion de salud (`GET /health`).
- Ejecucion en un entorno aislado sin red, con montaje de solo lectura del modelo y del codigo.
- Soporte de un flujo de evaluacion mediante el harness de JevBench (`jevbench.cli run` con adaptador `typesafe`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion reproducible de tareas de decision: el paquete permite descargar una revision completa del repositorio y ejecutar el harness de JevBench contra el endpoint local, con manifiesto, ledger y resultados en JSONL, lo que facilita comparar ejecuciones.
- Servicio de decision en produccion controlada: el endpoint `POST /v1/systemone` resuelve decisiones individuales con una sola llamada al modelo por decision, lo que simplifica la contabilidad de costes y la latencia.
- Despliegue aislado en entornos sin red: el contenedor se ejecuta con `--network none` y solo lectura, adecuado para entornos donde no se permite trafico saliente.
- Benchmarking de adaptadores sobre Gemma 4: al separar el modelo base y el adaptador en el mismo repositorio, se puede sustituir el adaptador y comparar el efecto sobre las mismas tareas.
- Estimacion de costes por decision: la model card publica precios de referencia por millon de tokens de entrada y salida (0,09 y 0,34 USD) y un limite de gasto (`--cap-usd 15`), util para presupuestar cargas de evaluacion.
- Integracion en pipelines de evaluacion automatica: el flujo de arranque con comprobacion de salud y el cierre controlado (`docker stop -t 40`) permiten automatizar ejecuciones por lotes.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.). Si publica metricas de rendimiento del servicio en un H200:

| GPUs | Cold run | Decisiones | p50 (s) | p95 (s) | Max (s) | Timeouts | HTTP > 10 s |
|---|---:|---:|---:|---:|---:|---:|---:|
| one H200 (TP1) | 1 | 231 | 0,102246 | 0,670074 | 0,972706 | 0 | 0 |
| one H200 (TP1) | 2 | 231 | 0,102497 | 0,663849 | 0,969075 | 0 | 0 |

Datos adicionales: pico de memoria GPU de 135.174 MiB (el servidor reserva el 94 % de la tarjeta), throughput de 4,87 y 4,88 decisiones por segundo, y tiempo de GPU de 205,4 y 205,1 segundos por cada mil decisiones, excluyendo el arranque. El arranque tardo aproximadamente dos minutos y medio. Cada decision realizo exactamente una llamada al modelo.

No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al menos 80 GB de memoria GPU segun la model card; el pico medido fue de 135.174 MiB en un H200 con el servidor reservando el 94 % de la tarjeta.
- GPU recomendadas: NVIDIA H200 (TP1) es la unica configuracion documentada. Se exige compute capability >= 8.0 y driver >= 580.
- GPU de consumo: no cabe en GPUs de consumo (RTX 4090, etc.) con los requisitos documentados de 80 GB minimos.
- Opciones de despliegue: contenedor Docker con la imagen `vllm/vllm-openai@sha256:a4a4c0437bf7240089da5f08aa370c4aee17ae5290f7a3b468825ee26c4c3a6b`, NVIDIA Container Toolkit, Bash, Python y la CLI `hf` en el host. No se documentan opciones con llama.cpp, Ollama o TGI.
- Latencia y throughput: p50 de 0,102 s, p95 de 0,66-0,67 s, maximo de 0,97 s y throughput de 4,87-4,88 decisiones por segundo en un H200. Arranque de unos 2,5 minutos en frio.
- Almacenamiento: el repositorio ocupa 23,8 GB. Se recomienda descargar con `--local-dir` porque el servicio necesita ficheros regulares y no enlaces simbolicos de la cache de Hugging Face.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de calidad del modelo, por lo que la comparativa se limita a caracteristicas estructurales frente a alternativas de la misma categoria (modelos de ~30B ajustados para tareas de decision o servicio):

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| MetaDecision-31B-Rain-v3.2 | 31B (segun ID, no verificado) | No disponible | Apache 2.0 (con enlace a licencia Gemma 4) | safetensors + adaptador | Repo HF con servicio Docker |
| google/gemma-4-31B-it | 31B | No disponible | Licencia Gemma 4 de Google | safetensors | Repo HF oficial de Google |
| Alternativas de ~30B para decision | No disponible | No disponible | No disponible | No disponible | No disponible |

No se conocen modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Ambiguedad de licencia: el campo `license` declara Apache 2.0, pero `license_link` apunta a la licencia de Gemma 4 de Google. Antes de un uso comercial conviene verificar que licencia prevalece, ya que la licencia de Gemma 4 puede imponer restricciones adicionales.
- Entrenamiento limitado: el adaptador se entreno con 40 preguntas del split publico de JevBench, lo que sugiere un ajuste muy especifico y un riesgo alto de sobreajuste a ese conjunto.
- Riesgo de alucinacion: no se documentan evaluaciones de fiabilidad ni de tasas de error en dominios fuera de JevBench.
- Contexto e idiomas: no se especifican la longitud de contexto ni los idiomas soportados, lo que impide garantizar su comportamiento multilingue.
- Requisitos de hardware muy altos: exige GPU con al menos 80 GB y compute capability >= 8.0; no es desplegable en hardware de consumo.
- Dependencia de una imagen Docker concreta: el despliegue esta atado a un digest especifico de `vllm/vllm-openai`, lo que dificulta actualizaciones y auditorias.
- Sin red en el contenedor: los clientes deben ejecutarse dentro del contenedor, lo que limita la integracion con servicios externos.
- Sin resultados de benchmarks de calidad publicados: no hay evidencia publicada de rendimiento en tareas generales (MMLU, HumanEval, GSM8K).
- Repositorio sin descargas ni likes en el momento de la consulta: no hay senales de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/MeTask-Rain/MetaDecision-31B-Rain-v3.2
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Repositorio del paquete: https://huggingface.co/MeTask-Rain/MetaDecision-31B-Rain-v3.2/tree/main (incluye `adapter/`, `service/`, `DISCLOSURE.md` y `MODEL_CARD.md`)
- Imagen de servido: `vllm/vllm-openai@sha256:a4a4c0437bf7240089da5f08aa370c4aee17ae5290f7a3b468825ee26c4c3a6b` (Docker Hub)
