# minimodels-ai/decision-core

## Resumen

minimodels-ai/decision-core es un modelo de clasificacion de texto derivado de google/gemma-4-31b-it, especializado en decisiones calibradas con los modos `choice`, `score` y `noul`. Lo publica minimodels-ai el 23 de diciembre de 2026 bajo licencia Apache 2.0 y se sirve mediante un runtime propio en C++20/CUDA denominado Skyfall 1.1.34, que expone un endpoint nativo `/v1/systemone`.

El modelo esta orientado a tareas de toma de decision estructurada y puntuacion calibrada, no a generacion de texto abierta. Su relevancia actual radica en que propone un formato de despliegue cerrado (imagen Docker con CUDA 12.8.1 y librerias incluidas) y una API compatible con un esquema propio de decision, lo que facilita su integracion en pipelines de evaluacion aislada.

El repositorio ocupa 24.1 GB y se distribuye en formato safetensors con cuantizacion de 4 bits. No se dispone de informacion publica sobre idiomas soportados, parametros, longitud de contexto ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | derivada de gemma4 (modelo base google/gemma-4-31b-it); no disponible el detalle de la arquitectura interna |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (segun tag del repositorio) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-31b-it y se ha adaptado como modelo de decision calibrada con pipeline `text-classification`. La model card indica que expone tres modos de operacion: `choice` (seleccion entre opciones), `score` (puntuacion) y `noul` (decision negativa o de rechazo). El tag `gemma4` confirma la familia del modelo base, pero no se detalla la arquitectura resultante, el numero de parametros finales ni si se ha aplicado destilacion o pruning.

No hay informacion publica sobre el conjunto de datos de entrenamiento, el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF, DPO o calibracion post-hoc. El unico dato de despliegue disponible es que el runtime Skyfall 1.1.34 ejecuta la inferencia sobre CUDA 12.8.1 y requiere compute capability 12.0 (RTX PRO 6000 Blackwell).

## Capacidades

- Clasificacion de texto con decision calibrada en tres modos: `choice`, `score` y `noul`.
- Endpoint nativo `/v1/systemone` (y alias `/v1/systemone/decide`) para decision estructurada.
- Endpoints de gestion `/health`, `/healthz`, `/v1/health` y `/v1/models`.
- Inferencia aislada sin acceso a red mediante `--network none` en Docker.
- Verificacion de integridad de pesos mediante `SHA256SUMS`.
- Configuracion del puerto por variable de entorno `JEV_PORT` (por defecto 8000).
- No se documentan capacidades de generacion abierta, tool calling, agentes, vision ni audio.

## Casos de uso

- Clasificacion de tickets de soporte: el modelo permite seleccionar entre categorias predefinidas en modo `choice`, adecuado para enrutado automatico de incidencias con una salida calibrada.
- Filtrado de contenido: el modo `noul` permite rechazar solicitudes o contenidos que no cumplen criterios, util en pipelines de moderacion.
- Puntuacion de relevancia: el modo `score` ofrece una puntuacion calibrada para ordenar resultados de busqueda o recomendaciones.
- Evaluacion de candidates en procesos internos: comparar opciones mediante `choice` con una salida consistente y auditable.
- Pipelines de evaluacion aislada: la imagen Docker con `--network none` permite ejecutar evaluaciones sin acceso externo, adecuada para entornos con requisitos de confidencialidad.
- Microservicio de decision en produccion: el servidor Skyfall expone `/v1/systemone` por HTTP en el puerto 8000, integrable en arquitecturas de microservicios con verificacion previa via `/health`.
- Verificacion de reproducibilidad: el uso de `sha256sum -c SHA256SUMS` permite auditoria de integridad de pesos en despliegues regulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU: RTX PRO 6000 Blackwell (compute capability 12.0) es el unico hardware documentado en la model card.
- Host: x86-64 Linux con driver NVIDIA compatible y NVIDIA Container Toolkit.
- VRAM estimada: no disponible. El repositorio ocupa 24.1 GB en disco con cuantizacion 4-bit, pero no se especifica el consumo de memoria en inferencia.
- Compatibilidad con GPU consumer: no disponible; el runtime Skyfall 1.1.34 esta documentado exclusivamente para RTX PRO 6000 Blackwell.
- Despliegue: imagen Docker sobre `nvidia/cuda:12.8.1-cudnn-runtime-ubuntu24.04`, con librerias incluidas y sin instalacion de paquetes en arranque (`docker build --platform linux/amd64` y `docker run --gpus all`).
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no disponibles en la documentacion.
- Latencia y throughput: no disponibles.
- Comprobacion de estado: es necesario esperar a que `GET /health` devuelva `"ready": true` antes de enviar peticiones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| minimodels-ai/decision-core | no disponible | no disponible | text-classification (decision calibrada) | Apache 2.0 | Hugging Face, runtime Skyfall 1.1.34 |
| google/gemma-4-31b-it | no disponible | no disponible | generacion de texto (modelo base) | no disponible | Hugging Face |
| Alternativas de clasificacion calibrada | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base google/gemma-4-31b-it es el unico referente directo identificable. No se dispone de datos suficientes para comparar con otras alternativas de la misma categoria.

## Limitaciones y advertencias

- No se documentan sesgos conocidos, pero al derivar de un modelo de lenguaje grande es probable que herede sesgos del modelo base.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Idiomas soportados: no disponible, lo que impide garantizar cobertura multilingue.
- Longitud de contexto: no disponible, lo que limita la planificacion de entradas largas.
- Requisito de hardware muy restrictivo: la model card solo documenta ejecucion en RTX PRO 6000 Blackwell (compute capability 12.0); no hay garantia de funcionamiento en otras GPU.
- Runtime propietario Skyfall 1.1.34: no se documenta soporte en frameworks estandar (vLLM, llama.cpp, Ollama, TGI), lo que complica la portabilidad.
- Licencia Apache 2.0 permite uso comercial, pero deben revisarse las atribuciones de terceros en `NOTICES.md`.
- No se han publicado benchmarks ni metricas de rendimiento, por lo que no es posible validar la calidad de las decisiones frente a alternativas.
- La model card no detalla el esquema exacto de peticion y respuesta de `/v1/systemone`, lo que obliga a consultar la documentacion del runtime antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/minimodels-ai/decision-core
- Modelo base: https://huggingface.co/google/gemma-4-31b-it
- Licencia Apache 2.0: https://huggingface.co/minimodels-ai/decision-core/blob/main/LICENSE
- Atribuciones de terceros: https://huggingface.co/minimodels-ai/decision-core/blob/main/NOTICES.md
