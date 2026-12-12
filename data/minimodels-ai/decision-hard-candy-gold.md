# minimodels-ai/decision-hard-candy-gold

## Resumen

decision-hard-candy-gold es un modelo de decisión calibrado publicado por minimodels-ai, derivado del modelo base google/gemma-4-31B-it mediante adaptación (adapter) y pesos especulativos propios. No es un modelo generativo de propósito general: está especializado en producir decisiones estructuradas a través de un endpoint propio (`/v1/systemone`) con tres modos declarados (`choice`, `score`, `noul`), servido por un runtime nativo C++20/CUDA llamado Skyfall 1.1.4.

El modelo resuelve el problema de convertir un LLM grande en un componente de decisión determinista y calibrado, con configuración de calibración versionada (`configs/gold_v1.json`) y pesos de draft especulativo empaquetados en el mismo repositorio. Todo el stack (pesos del modelo, adaptadores, speculator, fuentes C++ y configuración) se distribuye de forma autocontenida y ejecutable offline con `--network none`, lo que facilita despliegues en entornos aislados.

Con 31.273.088.876 parámetros reales según los safetensors y un repositorio de 24,3 GB, es relevante ahora como ejemplo de empaquetado de un modelo de decisión de gran tamaño con runtime propio y calibración incluida, aunque su adopción pública es todavía muy baja (87 descargas, 0 likes) y la documentación disponible es mínima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de google/gemma-4-31B-it); no se detalla la arquitectura interna en la informacion disponible |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (etiqueta del repositorio); no se detallan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con adaptadores (`adapter/`), pesos de draft especulativo (`speculator/`) y fuentes C++ (`skyfall/`) incluidos en el repositorio |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-31B-it y se distribuye con pesos en safetensors de 31.273.088.876 parámetros, junto con un adaptador y un conjunto de pesos de draft especulativo (speculator) empaquetados en el mismo repositorio. La model card no describe la arquitectura interna más allá de la referencia al modelo base, ni detalla el proceso de entrenamiento, el número de tokens utilizados, la composición del dataset o si hubo fases de RLHF o DPO.

La innovación técnica documentada es el runtime Skyfall 1.1.4, escrito en C++20 con soporte CUDA, que sirve el modelo con decodificación especulativa nativa y una configuración de calibración versionada (`configs/gold_v1.json`). El autor indica un consumo de 18,4 GiB de VRAM activa y un arranque en frío de 45 a 90 segundos por el calentamiento de PTX en CUDA. No hay información sobre la metodología de calibración ni sobre los datos usados para ajustar el adaptador.

## Capacidades

- Clasificación de texto y decisión estructurada mediante el endpoint `POST /v1/systemone` (alias `/v1/systemone/decide`), con modos `choice`, `score` y `noul`.
- Salida calibrada: la configuración `configs/gold_v1.json` sugiere puntuaciones ajustadas, aunque no se documenta el método de calibración.
- Decodificación especulativa integrada mediante los pesos de `speculator/`.
- Despliegue offline autocontenido: pesos, adaptadores, configuración y fuentes C++ en un único repositorio ejecutable con `--network none`.
- Endpoints de servicio: `GET /health` (`/healthz`, `/v1/health`) y `GET /v1/models`.
- No se documentan capacidades de generación abierta, tool calling, agentes, visión, audio ni multilingüismo; el pipeline declarado es text-classification.

## Casos de uso

- Clasificación binaria o multiclase en pipelines internos: el endpoint `/v1/systemone` en modo `choice` permite integrar el modelo como clasificador calibrado dentro de un servicio existente, con la configuración de calibración ya incluida.
- Puntuación de candidatos en sistemas de ranking: el modo `score` devuelve puntuaciones que pueden ordenar respuestas, documentos o acciones candidatas en un flujo de decisión.
- Filtrado de abstención: el modo `noul` permite descartar entradas que el modelo no debe procesar, útil en pipelines donde una decisión de baja confianza debe derivarse a revisión humana.
- Despliegue en entornos aislados: al ejecutarse con `--network none` y empaquetar todas las dependencias, encaja en infraestructuras con requisitos estrictos de aislamiento de red.
- Evaluación de modelos de decisión: sirve como referencia para comparar estrategias de calibración y decodificación especulativa en un runtime C++ propio.
- Servicio interno de decisión con GPU dedicada: con 18,4 GiB de VRAM activa, puede ejecutarse en una GPU de 24 GB o superior como componente de decisión de baja concurrencia.
- Reproducibilidad de experimentos: la inclusión de fuentes, configuración y pesos en un solo repositorio facilita replicar exactamente el entorno de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 18,4 GiB de VRAM activa según el autor, con pesos en 4-bit.
- GPU recomendadas: no se especifican modelos concretos; por el consumo declarado, encaja en GPUs con 24 GB o más (por ejemplo, RTX 4090, L4, A10G, A100 o H100).
- GPU de consumo: sí es viable en tarjetas de 24 GB como la RTX 4090, siempre que el runtime CUDA de Skyfall sea compatible con la plataforma.
- Despliegue: runtime nativo Skyfall 1.1.4 empaquetado en Docker; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor solo indica un arranque en frío de 45 a 90 segundos por calentamiento de PTX en CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| decision-hard-candy-gold | 31.273.088.876 | no disponible | Apache 2.0 | Hugging Face, runtime propio | Modelo de decisión calibrado sobre gemma-4-31B-it |
| google/gemma-4-31B-it | no disponible en la informacion proporcionada | no disponible | no disponible en la informacion proporcionada | Hugging Face | Modelo base generativo del que deriva |
| Alternativas de clasificación calibrada | no disponible | no disponible | no disponible | no disponible | No se dispone de datos para una comparación rigurosa |

No se dispone de información suficiente para comparar rendimiento, contexto o benchmarks con alternativas de la misma categoría.

## Limitaciones y advertencias

- Documentación muy escasa: la model card no detalla arquitectura interna, datos de entrenamiento, idiomas ni metodología de calibración.
- Adopción mínima: 87 descargas y 0 likes en el momento de la consulta, sin evidencia pública de validación por terceros.
- Sin benchmarks publicados: no hay métricas de precisión, calibración real ni latencia que permitan evaluar su calidad frente a alternativas.
- Dependencia de un runtime propietario del autor (Skyfall 1.1.4) escrito en C++20/CUDA, lo que limita la portabilidad y complica la integración con stacks estándar como vLLM o TGI.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible; al derivar de un LLM generativo, los modos de decisión pueden heredar sesgos del modelo base.
- Idiomas soportados no declarados: no se puede garantizar un comportamiento correcto fuera del idioma o idiomas usados en la calibración.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar `NOTICES.md` por las atribuciones de terceros y las condiciones del modelo base gemma-4-31B-it.
- El arranque en frío de 45 a 90 segundos exige planificación en despliegues con autoescalado o reinicios frecuentes.

## Enlaces

- Hugging Face: https://huggingface.co/minimodels-ai/decision-hard-candy-gold
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
