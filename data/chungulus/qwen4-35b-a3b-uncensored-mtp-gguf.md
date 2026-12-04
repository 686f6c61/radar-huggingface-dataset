# Chungulus/Qwen4-35B-A3B-Uncensored-MTP-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-MTP-GGUF es una distribucion cuantizada en formato GGUF del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, publicada por el usuario Chungulus. Se trata de una variante "uncensored" (sin los filtros de rechazo habituales del modelo original) de la familia Qwen4, con arquitectura Mixture of Experts (MoE) de 35B parametros nominales y aproximadamente 3B parametros activos por token, según indica el sufijo A3B. El repositorio empaqueta tres piezas: el modelo objetivo cuantizado en Q4_K_M, una cabeza nativa de prediccion multi-token (MTP) en Q8_0 y un proyector de vision en F16, lo que habilita el pipeline image-text-to-text.

La particularidad tecnica de esta publicacion es el soporte de decodificacion especulativa mediante la cabeza MTP integrada, pensada para acelerar la generacion en llama.cpp con el flag `--spec-type draft-mtp`. El modelo esta pensado para desarrolladores que quieren ejecutar localmente un modelo multimodal con contexto conversacional y sin restricciones de contenido, usando tooling de llama.cpp.

El repositorio tiene 38,4 GB de tamano y, según los metadatos de safetensors del modelo base, 55.518.065.792 parametros totales. La licencia declarada es Apache 2.0. No consta informacion de benchmarks, idiomas soportados ni detalles del dataset de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture of Experts (MoE), con cabeza de prediccion multi-token (MTP) y proyector de vision |
| Parametros totales | 55.518.065.792 (dato de safetensors del modelo base) |
| Parametros activos | aproximadamente 3B (según denominacion A3B; no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (modelo objetivo), Q8_0 (cabeza MTP), F16 (proyector de vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE), segun la denominacion 35B-A3B: 35B parametros nominales y aproximadamente 3B activos por token. El modelo incorpora una cabeza de prediccion multi-token (MTP) que actua como modelo borrador nativo para decodificacion especulativa, y un proyector de vision que habilita la entrada de imagenes (pipeline image-text-to-text). Esta publicacion concreta no entrena el modelo: redistribuye los pesos del modelo base OpenUncensored/Qwen4-35B-A3B-Uncensored en formato GGUF con tres componentes separados (objetivo Q4_K_M, cabeza MTP Q8_0 y proyector F16).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si hubo RLHF, DPO u otras etapas de alineacion. El caracter "uncensored" del modelo base sugiere la eliminacion o reduccion de los filtros de rechazo, pero no se detalla la metodologia empleada. La innovacion destacable de esta distribucion es la decodificacion especulativa con `--spec-type draft-mtp` y `--spec-draft-n-max 3`, que permite usar la cabeza MTP nativa como borrador para acelerar la generacion en llama.cpp.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagenes y texto (image-text-to-text) mediante el proyector de vision en F16.
- Razonamiento y generacion de codigo (capacidades heredadas de la familia Qwen4; no confirmadas con benchmarks en la informacion disponible).
- Decodificacion especulativa con cabeza MTP nativa para acelerar la inferencia.
- Modo de razonamiento desactivable mediante el flag `--reasoning off`.
- Comportamiento sin censura (sin filtros de rechazo) heredado del modelo base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en estaciones de trabajo: el modelo en Q4_K_M (38,4 GB de repositorio) se puede ejecutar con llama.cpp en equipos con suficiente VRAM o RAM, usando la cabeza MTP para acelerar la generacion.
- Aceleracion de generacion con decodificacion especulativa: el flag `--spec-type draft-mtp` con `--spec-draft-n-max 3` permite usar la cabeza MTP nativa como borrador, reduciendo la latencia en comparacion con la generacion autoregresiva estandar.
- Procesamiento de documentos con imagenes: el proyector de vision F16 permite pasar imagenes junto con texto para tareas de descripcion, extraccion o analisis visual.
- Conversacion sin restricciones de contenido: util para investigacion sobre alineacion, evaluacion de sesgos o generacion creativa donde los filtros de rechazo resultan un obstaculo.
- Prototipado de asistentes conversacionales: el modelo se puede integrar en aplicaciones de chat multi-turno usando llama.cpp como backend.
- Investigacion sobre arquitecturas MoE: el modelo permite estudiar el comportamiento de un MoE de 35B con 3B activos y una cabeza MTP en un entorno local.
- Experimentacion con cuantizacion: el repositorio proporciona componentes en distintas precisiones (Q4_K_M, Q8_0, F16) para evaluar el impacto de la cuantizacion en calidad y velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo objetivo en Q4_K_M requiere aproximadamente 20-24 GB de VRAM o RAM unificada; la cabeza MTP en Q8_0 anade un consumo adicional menor; el proyector de vision F16 es de menor tamano. El repositorio completo ocupa 38,4 GB.
- GPU recomendadas: A100 40 GB, H100, RTX 4090 (24 GB) para el modelo objetivo en Q4_K_M; GPUs con 16 GB o menos requeriran descarga parcial a RAM o cuantizaciones mas agresivas (no incluidas en este repositorio).
- Cabe en consumer GPU: si, en RTX 4090 (24 GB) y GPUs de gama alta con 24 GB o mas; en GPUs de 16 GB probablemente requiera offloading.
- Opciones de despliegue: llama.cpp (build con soporte Qwen4, commit 59b7165), llama-cli. No se confirma soporte de vLLM, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible; la decodificacion especulativa con MTP deberia reducir la latencia respecto a la generacion estandar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MTP-GGUF (este) | 55,5B totales, ~3B activos | no disponible | Apache 2.0 | GGUF | Incluye cabeza MTP y proyector de vision |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (base) | 55,5B totales, ~3B activos | no disponible | Apache 2.0 | safetensors (presumible) | Modelo original sin cuantizar |
| Chungulus/Qwen4-35B-A3B-Uncensored-Q4_K_M-GGUF | 55,5B totales, ~3B activos | no disponible | Apache 2.0 | GGUF | Misma cuantizacion sin cabeza MTP separada |

No se dispone de datos de benchmarks para comparar el rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- El caracter "uncensored" implica la ausencia o reduccion de filtros de rechazo: el modelo puede generar contenido ofensivo, ilegal o danino sin advertencia. No es apto para aplicaciones de cara al publico sin moderacion externa.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; al ser un modelo sin alineacion estricta, la tasa de alucinacion puede ser elevada.
- No se dispone de informacion sobre sesgos conocidos, idiomas soportados ni limitaciones de contexto.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado por un modelo sin censura puede incumplir normativas locales o terminos de servicio de plataformas.
- Requiere un build especifico de llama.cpp con soporte Qwen4 (commit 59b7165); versiones anteriores pueden no cargar el modelo o la cabeza MTP.
- El modelo base tiene 55,5B parametros totales, aunque solo ~3B activos; el consumo de memoria depende del total, no de los activos.
- No se confirma soporte de tool calling, agentes ni capacidades multilingues.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-Uncensored-MTP-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Version sin MTP: https://huggingface.co/Chungulus/Qwen4-35B-A3B-Uncensored-Q4_K_M-GGUF
- Build de llama.cpp con soporte Qwen4: https://github.com/ggml-org/llama.cpp/tree/59b716523f1ba73be12a9f0f51eb4c072b7fa523
