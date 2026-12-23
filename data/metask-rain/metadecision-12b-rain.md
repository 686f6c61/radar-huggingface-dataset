# MeTask-Rain/MetaDecision-12B-Rain

## Resumen

MetaDecision-12B-Rain es un modelo de lenguaje de 12.000 millones de parametros derivado de `google/gemma-4-12B-it-qat-q4_0-unquantized` mediante un adaptador, publicado por el usuario MeTask-Rain bajo licencia Apache 2.0. No es un modelo generalista al uso: se distribuye empaquetado como un servicio de decision para el benchmark JevBench, con una API HTTP que expone `POST /v1/systemone` y `GET /health`, y que se ejecuta dentro de un contenedor Docker con vLLM como motor de inferencia.

El repositorio, de 8,7 GB, contiene los siete ficheros base del modelo, los pesos del adaptador y el codigo del servicio (`service/` y `adapter/`). La arquitectura declarada es `gemma4_unified`, con cuantizacion en formato `compressed-tensors` y pesos en `safetensors`. El modelo esta pensado para ser evaluado con el arnes de JevBench sobre tres conjuntos de tareas publicos (easy, original y hard).

Su relevancia es limitada y muy especifica: se trata de una publicacion sin descargas ni likes en el momento de la ficha, orientada a reproducir una evaluacion concreta de toma de decisiones, no a un uso general de generacion de texto. Las mediciones publicadas se hicieron sobre una unica NVIDIA RTX 4090 con 24 GB de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma4_unified (transformer, segun la etiqueta del repositorio) |
| Parametros totales | 12B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4_0 (heredada del modelo base qat-q4_0); formato compressed-tensors |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors |
| Modelo base | google/gemma-4-12B-it-qat-q4_0-unquantized |
| Tamano del repositorio | 8,7 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo parte de `google/gemma-4-12B-it-qat-q4_0-unquantized`, una variante de Gemma 4 de 12B afinada para instrucciones y entrenada con quantisation-aware training en q4_0. Sobre esa base se aplica un adaptador propio del autor (`MetaDecision-12B-Rain adapter`), cuyos detalles de entrenamiento (datos, numero de tokens, metodo de ajuste, si hubo RLHF o DPO) no se documentan en la model card.

La arquitectura se etiqueta como `gemma4_unified` y los pesos se almacenan en `safetensors` con cuantizacion `compressed-tensors`. No se describen innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal o arquitecturas hibridas. El unico componente diferencial documentado es el empaquetado como servicio: un script `serve.sh` que arranca vLLM con la imagen fijada por digest `vllm/vllm-openai@sha256:a4a4c043...`, sin red externa, con montajes de solo lectura para el modelo y el paquete, y un directorio de trabajo escribible para estado y logs.

## Capacidades

- Generacion de texto conversacional, segun el pipeline declarado (`text-generation`, `conversational`).
- Toma de decisiones estructurada mediante el endpoint `POST /v1/systemone` del servicio incluido.
- Exposicion de un endpoint de salud (`GET /health`) para orquestacion y comprobacion de disponibilidad.
- Integracion con el arnes de evaluacion JevBench a traves del adaptador `typesafe` y del cliente CLI `jevbench.cli`.
- Ejecucion en contenedor aislado sin red externa, con limites de memoria compartida (`--shm-size 8g`) y sistema de ficheros de solo lectura.
- Soporte multilingue: no disponible.
- Tool calling, function calling, agentes multi-paso, modo de razonamiento o vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion reproducible de toma de decisiones: el modelo se ejecuta con el arnes JevBench sobre los conjuntos `easy.jsonl`, `original.jsonl` y `hard.jsonl`, registrando resultados, ledger, manifiesto y salidas crudas por ejecucion. Es el caso de uso principal y el unico documentado de forma explicita.
- Servicio local de decision con API HTTP: el contenedor expone `POST /v1/systemone` en `127.0.0.1:8000`, de modo que un cliente dentro del propio contenedor puede enviar peticiones de decision sin salida a Internet.
- Comparacion de configuraciones de hardware: el autor publica dos ejecuciones en frio sobre una RTX 4090 con 231 decisiones cada una, lo que permite medir latencia p50, p95 y maxima bajo carga serial.
- Control de costes por ejecucion: el CLI de JevBench acepta un tope en dolares (`--cap-usd 15`) y precios por millon de tokens de entrada y salida (0,05 y 0,15 USD), util para presupuestar barridos de evaluacion.
- Auditoria de arranque y salud: el bucle de espera sobre `/health` y los logs en `$WORK/state/serve-startup/` permiten diagnosticar fallos de carga del modelo en entornos de evaluacion automatizada.
- Reproduccion con revision fijada: la descarga se hace con `--revision` sobre un hash completo de 40 caracteres y `--local-dir`, lo que facilita reproducir exactamente una version concreta del modelo en un entorno limpio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor solo publica metricas de latencia y memoria del servicio:

| GPU por ejecucion en frio | Ejecucion | Decisiones | p50 (s) | p95 (s) | Maxima (s) | Timeouts | HTTP > 10 s |
|---|---:|---:|---:|---:|---:|---:|---:|
| Una RTX 4090 | 1 | 231 | 0,111407 | 2,131761 | 5,518003 | 0 | 0 |
| Una RTX 4090 | 2 | 231 | 0,109888 | 2,164453 | 5,560337 | 0 | 0 |

Datos adicionales medidos por el autor: memoria GPU maxima de 20.612 MiB, 2,39 decisiones por segundo y 418,4 segundos de GPU por cada mil decisiones. El arranque en frio tarda aproximadamente cuatro minutos, y mas si los ficheros se leen de disco por primera vez.

## Requisitos de hardware

- VRAM: el autor reporta un pico de 20.612 MiB, por lo que se necesita una GPU con al menos 24 GB de memoria.
- GPU recomendada: una NVIDIA con compute capability 8.0 o superior, driver 580 o superior. Las mediciones se hicieron en una RTX 4090.
- Cabe en GPU de consumo: si, en una RTX 4090 de 24 GB; no se documentan pruebas en tarjetas de menor memoria.
- Despliegue: vLLM mediante la imagen fijada `vllm/vllm-openai@sha256:a4a4c0437bf7240089da5f08aa370c4aee17ae5290f7a3b468825ee26c4c3a6b`, con Docker y el NVIDIA Container Toolkit. El contenedor se lanza con `--network none`, `--read-only`, `--shm-size 8g` y `--init`.
- Latencia y throughput: p50 de 0,11 s, p95 de 2,13-2,16 s, maxima de 5,52-5,56 s, 2,39 decisiones por segundo y cero timeouts sobre 231 decisiones por ejecucion.
- Arranque: unos cuatro minutos en frio; el servicio se considera listo cuando `/health` devuelve `"status": "ok"` sin avisos.
- Almacenamiento: snapshot completo de 8,7 GB descargado con `hf download --local-dir` (el servicio requiere ficheros regulares, no enlaces simbolicos de la cache).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MetaDecision-12B-Rain | 12B (sin verificar) | no disponible | Servicio de decision para JevBench sobre Gemma 4 12B | apache-2.0 | Hugging Face, 0 descargas |
| google/gemma-4-12B-it-qat-q4_0-unquantized | 12B | no disponible | Modelo base instruct con QAT q4_0 | Licencia Gemma 4 | Modelo base referenciado |
| Alternativas de 12B de proposito general | no disponible | no disponible | Generacion de texto | no disponible | no disponible |

No se dispone de datos de rendimiento del modelo ni de comparativas publicadas frente a otros modelos de la misma categoria, por lo que la comparacion se limita a la relacion con su modelo base.

## Limitaciones y advertencias

- El modelo esta empaquetado como servicio para un benchmark concreto (JevBench); no hay evidencia publicada de su comportamiento fuera de ese arnes.
- El recuento de parametros de 12B procede del nombre del modelo y esta explicitamente sin verificar; no debe inferirse VRAM ni tamano de pesos a partir de el.
- No se documentan idiomas soportados, longitud de contexto, datos de entrenamiento ni evaluaciones de calidad.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.
- La licencia declarada es apache-2.0, pero el `license_link` apunta a la licencia de Gemma 4 de Google; conviene revisar ambos textos antes de un uso comercial, ya que la licencia del modelo base puede imponer condiciones adicionales.
- El servicio exige GPU dedicada con compute capability 8.0 o superior, driver 580 o superior y 24 GB de memoria; no funciona en CPU ni en GPU de gama media.
- El contenedor se ejecuta sin red externa y con montajes de solo lectura; los clientes deben correr dentro del propio contenedor contra `http://localhost:8000`.
- La descarga debe hacerse con `--local-dir` y evitar punteros Git LFS y ficheros Python o de modelo adicionales; el servicio necesita ficheros regulares.
- El arranque en frio de unos cuatro minutos y el pico de 20.612 MiB dejan poco margen en tarjetas de 24 GB si se anaden otros procesos en la misma GPU.
- El repositorio no tiene descargas ni likes en el momento de la ficha y fue creado y actualizado el mismo dia (23 de diciembre de 2026), lo que indica una publicacion reciente y sin validacion externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MeTask-Rain/MetaDecision-12B-Rain
- Modelo base: https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-unquantized
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Documentacion del autor: `DISCLOSURE.md` y `MODEL_CARD.md` dentro del repositorio
- Imagen de vLLM fijada: `vllm/vllm-openai@sha256:a4a4c0437bf7240089da5f08aa370c4aee17ae5290f7a3b468825ee26c4c3a6b`
- JevBench: no se proporciona URL en la informacion disponible
