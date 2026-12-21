# Atlas3D/Huihui-Qwen3.8-27B-Coder390-EfficientThink-abliterated-GGUF

## Resumen

Este repositorio contiene una cuantizacion GGUF en formato Q4_K_M del modelo Huihui-Qwen3.8-27B-Coder390-EfficientThink-abliterated, publicado por el usuario Atlas3D bajo licencia Apache-2.0. Se trata de un fine-tune derivado de la familia Qwen 3.8 de 27B orientado a generacion de codigo y razonamiento, que ha sido sometido a un proceso de "abliteration" (eliminacion de mecanismos de rechazo) por parte de huihui-ai y posteriormente cuantizado a 4 bits para su ejecucion local con llama.cpp.

El archivo GGUF pesa 16,81 GB (15,66 GiB), contiene 866 tensores con arquitectura `qwen35` y preserva la capa de prediccion especulativa MTP (`nextn_predict_layers = 1`, 15 tensores `blk.64.*`), lo que permite a llama.cpp realizar decodificacion especulativa nativa. El modelo esta pensado para inferencia local en una unica GPU de 24 GB de VRAM con ventanas de contexto de hasta 65.536 tokens; los metadatos del GGUF declaran un limite de 262.144 tokens, aunque no verificado.

Su relevancia radica en ofrecer un modelo de 27B con capacidades de codigo y razonamiento ejecutable en hardware de consumo, con soporte de decodificacion especulativa y etiqueta `image-text-to-text` (aunque el proyector de vision no viene incluido). Es importante senalar que el autor no ha publicado benchmarks de calidad, divergencia KL ni evaluaciones de seguridad para este archivo concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen35 (transformer denso con capa MTP de prediccion especulativa) |
| Parametros totales | 27.320.697.856 (~27,3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens verificados en uso diario; 262.144 tokens como limite en metadatos GGUF (no verificado) |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repo; `general.file_type = 15`, sin imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF v3 (866 tensores) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de 27,3 mil millones de parametros de la familia Qwen 3.8, especializado en codigo y razonamiento ("Coder390-EfficientThink"). La cadena de derivacion es: `nerkyor/Qwen3.8-27B-Coder390-EfficientThink-Opus5.5-GPT6Astra-Grok4.7-DSV4Pro-K3-SFT-RLOO-MTP-DFlash2` como checkpoint base, sobre el que huihui-ai aplico abliteration, y finalmente Atlas3D realizo la cuantizacion Q4_K_M. El nombre del checkpoint base sugiere un entrenamiento SFT con RLOO (REINFORCE Leave-One-Out) y soporte de MTP (Multi-Token Prediction).

La innovacion tecnica destacable es la preservacion de la capa MTP (`nextn_predict_layers = 1`), que permite a llama.cpp ejecutar decodificacion especulativa con `--spec-type draft-mtp`. El proceso de abliteration elimina los mecanismos de rechazo del modelo, de modo que no incorpora guardrails de seguridad. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni detalles del proceso de RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento en un modelo de 27B con modo "thinking" eficiente (segun el nombre EfficientThink).
- Generacion y asistencia de codigo, con especializacion declarada en el nombre del checkpoint (Coder390).
- Capacidades multimodales declaradas en la pipeline tag `image-text-to-text`, pero requieren un proyector de vision externo (`.mmproj-f16.gguf`), que no viene incluido en el repositorio.
- Decodificacion especulativa nativa mediante la capa MTP, con hasta 2 tokens de borrador (`--spec-draft-n-max 2`).
- Conversacion multi-turno (tag `conversational`).
- El modelo esta "abliterated" y "uncensored": no aplica filtros de rechazo en sus respuestas.
- No se especifica soporte de tool calling, function calling ni uso de agentes en la informacion disponible.

## Casos de uso

- **Asistente de programacion local**: el modelo puede generar y revisar codigo en un entorno sin conexion, ejecutandose en una RTX 3090 de 24 GB con Q4_K_M y contexto de 65.536 tokens, lo que permite cargar repositorios de tamano medio en la ventana de contexto.
- **Autocompletado y generacion de codigo en IDE**: integrado via `llama-server` como backend compatible con la API de OpenAI, puede servir peticiones de completado con decodificacion especulativa MTP para reducir latencia por token generado.
- **Razonamiento tecnico de contexto largo**: con 65.536 tokens verificados, es adecuado para analizar documentacion extensa, ficheros de configuracion o logs largos en una sola pasada.
- **Investigacion en seguridad y alineamiento**: al estar abliterated y sin guardrails, sirve como objeto de estudio para medir tasas de rechazo, sesgos y comportamiento de modelos sin filtros, siempre en entornos controlados.
- **Procesamiento de imagenes con proyector externo**: aunque el repo no incluye `--mmproj`, el modelo puede procesar imagenes si se le proporciona un proyector externo compatible (por ejemplo, de `mradermacher/Huihui-Qwen3.8-27B-Coder390-EfficientThink-abliterated-GGUF`).
- **Prototipado de pipelines de inferencia con MTP**: permite experimentar con decodificacion especulativa en llama.cpp (`--spec-type draft-mtp`) y medir tasas de aceptacion de borrador en un modelo denso de 27B.
- **Generacion de codigo en entornos air-gapped**: al ser un GGUF autonomo de 16,81 GB, puede desplegarse en maquinas sin acceso a internet para tareas de codigo y documentacion tecnica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no existen metricas de calidad (divergencia KL, top-1 agreement, perplejidad ni puntuaciones de codigo) para este archivo GGUF frente a los pesos BF16 originales, y que la comparativa planificada nunca se completo.

Los unicos datos de rendimiento son de logs diarios no archivados en una RTX 3090 (24 GB) con `llama.cpp` master `f74e2fa` (2026-10-16), con otras cargas en el host: medianas de 42,5-62,9 tok/s en distintas bandas de aceptacion de borrador, excluyendo peticiones de menos de 100 tokens y las bandas de aceptacion 0-40% y 55-80%.

## Requisitos de hardware

- **VRAM estimada**: el archivo Q4_K_M ocupa 16,81 GB (15,66 GiB); con KV cache para 65.536 tokens y `-np 1` encaja en una GPU de 24 GB. No hay datos para cuantizaciones menores ni para contextos de 262.144 tokens.
- **GPU probada**: una unica RTX 3090 (24 GB) con `-ngl 999 -c 65536 -np 1 --spec-type draft-mtp --spec-draft-n-max 2` y proyector de vision en CPU.
- **GPU recomendadas**: por tamano del archivo, GPUs de 24 GB o mas (RTX 3090, RTX 4090, A100 40/80 GB, H100). No hay datos verificados en otras GPUs.
- **Cabe en consumer GPU**: si, en RTX 3090 y RTX 4090 de 24 GB con la configuracion indicada; no se ha verificado en GPUs de 16 GB o menos.
- **Opciones de despliegue**: `llama.cpp` (requiere una build igual o posterior a `f74e2fa` del 2026-10-16 para soportar `--spec-type draft-mtp`), via `llama-server` o `llama-cli`. No se mencionan vLLM, Ollama ni TGI.
- **Latencia y throughput**: medianas de 42,5-62,9 tok/s en RTX 3090 segun banda de aceptacion de borrador, con peticiones de 100 tokens o mas; datos de logs no archivados y no controlados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Atlas3D/Huihui-Qwen3.8-27B-Coder390-EfficientThink-abliterated-GGUF (este) | 27,3B | 65.536 verificado / 262.144 en metadatos | Q4_K_M GGUF | Apache-2.0 | Abliterated, con capa MTP, sin proyector de vision incluido |
| huihui-ai/Huihui-Qwen3.8-27B-Coder390-EfficientThink-abliterated | 27,3B (upstream) | no disponible | pesos completos (no GGUF) | Apache-2.0 | Checkpoint original del que se deriva esta cuantizacion |
| mradermacher/Huihui-Qwen3.8-27B-Coder390-EfficientThink-abliterated-GGUF | 27,3B | no disponible | GGUF (varias) | Apache-2.0 | Cuantizaciones alternativas del mismo upstream; incluye `.mmproj-f16.gguf` para vision |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas de la misma categoria.

## Limitaciones y advertencias

- **Sin benchmarks de calidad**: no existen metricas de divergencia KL, top-1 agreement, perplejidad ni puntuaciones de codigo para este GGUF frente a los pesos BF16; la comparativa planificada nunca se completo.
- **Modelo abliterated sin guardrails**: el checkpoint upstream ha eliminado los mecanismos de rechazo y no se ha realizado ninguna evaluacion de seguridad ni de tasa de rechazo; los operadores downstream asumen la responsabilidad de la politica de seguridad.
- **Riesgo de alucinacion**: no cuantificado; al tratarse de un modelo sin evaluacion de calidad, no hay datos que acoten su tasa de alucinacion.
- **Vision no incluida**: pese a la etiqueta `image-text-to-text`, el repo no incluye proyector `--mmproj`; para vision hay que aportar un `.mmproj-f16.gguf` externo, probado solo con una imagen de muestra no archivada.
- **Requisito de version de llama.cpp**: la decodificacion especulativa MTP requiere una build igual o posterior a `f74e2fa` (2026-10-16); builds anteriores pueden no soportar `--spec-type draft-mtp`.
- **Datos de rendimiento no controlados**: las cifras de throughput provienen de logs diarios no archivados en un host compartido con otras cargas, excluyendo peticiones cortas y ciertas bandas de aceptacion.
- **Metadatos inconsistentes**: el campo `general.base_model.0.repo_url` del GGUF apunta al repo de `nerkyor` en lugar de al de `huihui-ai`.
- **Contexto maximo no verificado**: los 262.144 tokens de los metadatos GGUF no se han probado; solo 65.536 tokens estan verificados en uso diario.
- **Idiomas no documentados**: no se especifica que idiomas soporta el modelo.
- **Licencia**: Apache-2.0 permite uso comercial, pero la ausencia de guardrails y de evaluacion de seguridad traslada al operador la responsabilidad sobre el uso en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Atlas3D/Huihui-Qwen3.8-27B-Coder390-EfficientThink-abliterated-GGUF
- Modelo base (huihui-ai): https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-Coder390-EfficientThink-abliterated
- Cuantizaciones alternativas con proyector de vision (mradermacher): https://huggingface.co/mradermacher/Huihui-Qwen3.8-27B-Coder390-EfficientThink-abliterated-GGUF
- Checkpoint de origen (nerkyor): https://huggingface.co/nerkyor/Qwen3.8-27B-Coder390-EfficientThink-Opus5.5-GPT6Astra-Grok4.7-DSV4Pro-K3-SFT-RLOO-MTP-DFlash2
