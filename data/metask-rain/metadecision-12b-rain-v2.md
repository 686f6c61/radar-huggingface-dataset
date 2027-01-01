# MeTask-Rain/MetaDecision-12B-Rain-v2

## Resumen

MetaDecision-12B-Rain-v2 es un modelo de generación de texto derivado de google/gemma-4-12B-it-qat-q4_0-unquantized, publicado por el usuario MeTask-Rain. Más que un modelo genérico, se distribuye como un servicio de decisión orientado a JevBench: un servidor HTTP con los endpoints `POST /v1/systemone` y `GET /health`, apuntalado por el modelo base cuantizado de Gemma 4 (12B) y un adaptador LoRA de rango 16 entrenado por el autor para responder preguntas de tipo elección, sí/no y puntuación.

La innovación principal no está en la arquitectura (transformer denso heredado de Gemma 4 con cuantización QAT q4_0 y compresión `compressed-tensors`), sino en el flujo de decisión: el servicio decide por pregunta si responder directamente o generar primero un borrador corto y, si el borrador no se completa, devuelve igualmente una respuesta. El paquete completo (pesos base, adaptador y servicio) ocupa 8,7 GB en el repositorio.

Su relevancia es acotada pero clara: para evaluadores de JevBench o pipelines que necesiten un decisor reproducible, empaquetado y con licencia permisiva (Apache 2.0), este repositorio ofrece un despliegue autocontenido en un único contenedor con GPU de 24 GB o más y sin red externa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Gemma 4), con adaptador LoRA de rango 16 |
| Parámetros totales | 12B nominales según el identificador del modelo base (no verificado por el autor en la model card) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | QAT q4_0 en el modelo base (`gemma-4-12B-it-qat-q4_0-unquantized`), formato `compressed-tensors` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4) |
| Formato de pesos | safetensors (pesos base + `adapter_model.safetensors` de 264.603.824 bytes) |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-12B-it-qat-q4_0-unquantized`, un transformer denso de 12B entrenado con quantización aware training (QAT) en esquema q4_0 y con ajuste de instrucciones. Sobre ese base, el autor ha entrenado un único adaptador LoRA de rango 16 (`adapter/`) encargado de responder directamente o redactar borradores para las tres tipologías de pregunta que maneja el servicio (elección, sí/no y puntuación).

No se documentan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicó RLHF o DPO. Tampoco se detalla qué innovaciones adicionales (decodificación especulativa, atención lineal u otras) incluiría el base. El elemento distintivo del sistema es la lógica de enrutamiento del servicio, que elige por pregunta entre respuesta directa y borrador previo, y mantiene estado entre consultas dentro de una misma ejecución (por lo que se recomienda usar un único servicio por evaluación).

## Capacidades

- Generación de texto conversacional orientada a toma de decisiones sobre preguntas cerradas.
- Respuesta directa a preguntas de elección, sí/no y puntuación mediante el adaptador LoRA.
- Modo borrador: cuando la respuesta es menos segura, genera un borrador corto antes de responder; si el borrador no se completa, devuelve la respuesta igualmente.
- Servicio HTTP autocontenido con `POST /v1/systemone` y `GET /health`, y contabilidad de tokens en `usage.input_tokens` y `usage.output_tokens` (incluidos los tokens de borrador).
- Límite de generación: un borrador con su respuesta no supera los 400 tokens generados.
- No se documentan tool calling, function calling, capacidades multimodales, audio, visión ni modo de razonamiento explícito.

## Casos de uso

- Evaluación reproducible de JevBench: el repositorio incluye el harness de integración (`jevbench.cli run --adapter typesafe`) para ejecutar las tareas `easy.jsonl`, `original.jsonl` y `hard.jsonl` contra el endpoint HTTP local, con manifiesto y ledger de resultados.
- Enrutamiento de decisiones en pipelines de clasificación binaria o de opción múltiple: el servicio responde a preguntas cerradas con un adaptador específico, manejando automáticamente el modo directo o borrador según la confianza.
- Despliegue aislado sin red externa: el contenedor arranca con `--network none`, montajes de solo lectura y estado en `/work`, lo que encaja en entornos regulados donde no se permite tráfico saliente.
- Benchmarking de decisores sobre GPU consumer: con una RTX 4090 (24 GB) y 20 640 MiB de pico de memoria, sirve para validar sistemas de decisión antes de escalar a GPUs de datacenter.
- Servicio local para pruebas de robustez y consistencia: el estado persistente entre preguntas permite estudiar efectos de orden en el enrutamiento dentro de una ejecución.
- Docencia o prototipado sobre cuantización QAT: el ejemplo muestra cómo combinar un base Gemma 4 cuantizado q4_0 con un adaptador LoRA en vLLM con `compressed-tensors`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí reporta métricas operativas de latencia y throughput en dos ejecuciones en frío con este paquete:

| GPU | Ejecución en frío | Decisiones | p50 (s) | p95 (s) | Máxima (s) | Timeouts | HTTP > 10 s |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 × RTX 4090 | 1 | 231 | 0,134 520 | 7,542 704 | 8,533 038 | 0 | 0 |
| 1 × RTX 4090 | 2 | 231 | 0,149 369 | 7,713 174 | 8,615 034 | 0 | 0 |

Pico de memoria GPU: 20 640 MiB. El arranque del servicio tardó 224 s y 235 s en las dos ejecuciones registradas.

## Requisitos de hardware

- VRAM: el autor exige al menos 24 GB en una única GPU NVIDIA; el pico medido es de 20 640 MiB con el stack de vLLM.
- GPU compatibles: NVIDIA con compute capability 8.0 o superior y driver 580 o posterior. Las mediciones se hicieron en una RTX 4090.
- Cabe en GPU consumer de gama alta: sí, en RTX 4090 con los requisitos del autor; en GPUs de 16 GB no hay evidencia de que entre en el formato distribuido.
- Despliegue: el paquete está diseñado para vLLM (`vllm-openai` fijado por digest sha256) dentro de Docker con NVIDIA Container Toolkit, arranque mediante `service/serve.sh` y contenedor con `--init --network none --read-only --shm-size 8g`.
- Latencia y throughput: p50 en torno a 134–149 ms, p95 en torno a 7,5–7,7 s y máximo de 8,6 s por decisión sobre 231 decisiones; cero timeouts y cero respuestas HTTP por encima de 10 s.
- Estado y caché: el contenedor precisa volumen escribible en `/work` (logs, estado y caché de Hugging Face); el repositorio debe descargarse con `--local-dir` para evitar enlaces simbólicos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MetaDecision-12B-Rain-v2 | 12B nominales (base Gemma 4 q4_0) + LoRA rango 16 | No disponible | Servicio de decisión para JevBench | Apache 2.0 | Hugging Face (repo completo con servicio) |
| google/gemma-4-12B-it-qat-q4_0-unquantized | 12B | No disponible en la información | Modelo base de propósito general | Gemma 4 License | Hugging Face (Google) |
| Alternativas para JevBench de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay un tercer modelo comparable documentado en la información proporcionada; la única referencia directa es el base de Google sobre el que se construye.

## Limitaciones y advertencias

- Sesgos: no documentados en la información disponible; al derivar de Gemma 4, hereda cualquier sesgo del modelo base, no evaluado en esta ficha.
- Riesgo de alucinación: no se reportan evaluaciones de fidelidad; el modo borrador previo a la respuesta puede mitigar parcialmente la incertidumbre, pero no hay datos que lo confirmen.
- Estado entre peticiones: la ruta de respuesta depende de las preguntas respondidas desde que arranca el servicio; el autor advierte explícitamente de mantener un único servicio en marcha durante toda una evaluación.
- Límite de generación: un borrador más su respuesta no excede los 400 tokens generados; las respuestas que requieran más extensión quedan truncadas.
- Licencia: Apache 2.0 en el repositorio, pero el base declara la Gemma 4 License en `license_link`; conviene revisar las condiciones de uso comercial de Gemma 4 antes de producción.
- Restricciones operativas: requiere Linux, Docker con NVIDIA Container Toolkit, driver 580+, una GPU dedicada con compute capability 8.0+ y 24 GB de memoria, y el digest exacto de la imagen vLLM.
- Reproducibilidad: el autor exige descargar el snapshot completo fijando un commit de 40 caracteres; el repo debe copiarse con `--local-dir` y conservar `service/` y `adapter/` en su sitio.
- Madurez: 0 descargas y 0 likes en el momento de redactar la ficha; el modelo es reciente (creado el 2027-01-01) y no cuenta todavía con validación externa.
- Idiomas: no disponibles; no puede asumirse cobertura multilingüe.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MeTask-Rain/MetaDecision-12B-Rain-v2
- Modelo base: https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-unquantized
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Documentación del paquete: `DISCLOSURE.md` y `MODEL_CARD.md` dentro del repositorio
- Imagen de servicio vLLM: `vllm/vllm-openai@sha256:a4a4c0437bf7240089da5f08aa370c4aee17ae5290f7a3b468825ee26c4c3a6b`
- Harness de evaluación: módulo `jevbench.cli` (checkout propio de JevBench; no se incluye URL en la información proporcionada)
