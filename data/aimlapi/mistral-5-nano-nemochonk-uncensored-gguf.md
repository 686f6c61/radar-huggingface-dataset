# aimlapi/Mistral-5-Nano-NemoChonk-Uncensored-GGUF

## Resumen

Mistral 5 Nano (nombre en clave NemoChonk) es un modelo de lenguaje de tipo Mixture of Experts (MoE) publicado por Mistral AI como preview, con 95,2 mil millones de parametros totales y 6,7 mil millones activos por token. El repositorio analizado es una conversion a GGUF de una variante "uncensored" (sin mecanismos de rechazo) realizada por aimlapi, que ademas ofrece acceso gestionado via API compatible con OpenAI.

El modelo destaca por combinar una ventana de contexto de 1 millon de tokens con entrada multimodal de texto e imagen, y por su eficiencia de inferencia derivada del diseno MoE: solo se activan 6,7B de parametros por token, lo que reduce el coste computacional frente a modelos densos de tamano comparable. Su relevancia actual radica en que empuja el contexto de 1M a la categoria de pesos abiertos con licencia de ecosistema Mistral.

Segun la model card, el modelo original obtiene 35,7 en el indice Artificial Analysis Intelligence Index v5.0.2, por delante de alternativas como Inkling 2 Small (30,7) y Qwen3.8-Flash-Next (28,2). La ficha se centra en la version GGUF uncensored distribuida por aimlapi, aunque los datos de arquitectura y benchmarks corresponden al modelo base de Mistral.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | GGUF (cuantizaciones especificas no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF (repositorio); pesos originales en formato Mistral |
| Modalidades de entrada | Texto e imagen |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts con 95,2B de parametros totales y 6,7B activos por token, lo que permite un throughput alto con un coste de memoria y computo mucho menor que un modelo denso equivalente. La ventana de contexto alcanza 1.048.576 tokens, habilitando tareas de contexto largo como analisis de repositorios completos o documentos extensos. La model card indica entrada multimodal de texto e imagen, aunque no detalla el codificador visual ni el esquema de fusion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La model card menciona un parser de razonamiento (`reasoning-parser mistral`) y un parametro `reasoning_effort` con valores `low`, `high` y `max`, lo que sugiere un modo de razonamiento configurable (etiquetas think) integrado en el modelo. Tampoco se detallan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (`low`, `high`, `max`).
- Procesamiento de entrada multimodal: texto e imagen.
- Ventana de contexto de 1M tokens para tareas de contexto largo.
- Soporte de tool calling / function calling mediante `--tool-call-parser mistral` y `--enable-auto-tool-choice` en vLLM.
- Compatible con flujos de agentes y razonamiento multi-paso, segun el soporte de parsers de razonamiento y herramientas.
- Capacidades multilingues: no disponibles (no se especifican idiomas).
- Variante "uncensored": el fine-tune de aimlapi elimina o reduce los mecanismos de rechazo del modelo base.

## Casos de uso

- Analisis de repositorios completos: con 1M de tokens de contexto, el modelo puede ingerir bases de codigo extensas y responder preguntas sobre arquitectura, dependencias o vulnerabilidades sin trocear el contenido.
- Atencion al cliente automatizada: la ventana de 1M tokens permite mantener historiales de conversacion muy largos y adjuntar documentacion de producto, reduciendo la perdida de contexto en conversaciones multi-turno.
- Generacion de codigo en produccion: el soporte de tool calling y el parser de herramientas permiten integrarlo en pipelines de CI/CD para revision de codigo, generacion de tests o correccion automatica de errores.
- Procesamiento de documentos extensos con imagenes: la entrada multimodal combinada con contexto largo facilita extraer informacion de informes con tablas, graficos y texto en un unico paso.
- Agentes autonomos multi-paso: el modo de razonamiento configurable y el soporte de function calling lo hacen adecuado para tareas que requieren planificacion y ejecucion de herramientas encadenadas.
- Asistente de investigacion: el modelo puede resumir y contrastar multiples articulos o papers en una sola ventana de contexto, con capacidad de razonar sobre imagenes de figuras.
- Despliegue en entornos sin GPU: la version GGUF permite ejecucion en CPU o hardware modesto mediante llama.cpp u Ollama, util para prototipado y pruebas locales.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los del indice de Artificial Analysis para el modelo base (no para la variante GGUF uncensored):

| Modelo | Parametros totales / activos | Artificial Analysis Intelligence Index v5.0.2 |
|---|---|---|
| Mistral 5 Nano Preview (Max) | 95,2B / 6,7B | 35,7 |
| Inkling 2 Small | 594B / 17B | 30,7 |
| Qwen3.8-Flash-Next | 125B / 6B | 28,2 |
| Qwen4 35B A3B (xhigh) | 35B / 3B | 24,7 |

La model card indica que estas puntuaciones provienen de la model card de Mistral y no fueron re-ejecutadas por aimlapi. No se han publicado resultados de benchmarks especificos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ni metricas de rechazo o calidad para la variante uncensored.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, un MoE de 95,2B requiere cargar los pesos totales; en cuantizacion GGUF de 4 bits el peso rondaria los 50-55 GB, aunque este calculo no figura en la model card.
- GPU recomendadas: Mistral recomienda una H100 o H200 para los pesos originales con vLLM.
- Cabe en GPU consumer: no disponible; con cuantizacion GGUF agresiva podria requerir varias GPU de 24 GB, pero no se confirma en la informacion.
- Opciones de despliegue: fork de vLLM de Mistral (`mistral/Mistral5-NemoChonk-Preview`), llama.cpp u Ollama para los ficheros GGUF, y API gestionada de AI/ML API compatible con OpenAI.
- Latencia y throughput estimados: no disponibles.
- Parametros de muestreo recomendados: `temperature=1.0`, `top_p=1.0`, `min_p=0.005`, con `reasoning_effort` en `low`, `high` o `max`.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Indice AA v5.0.2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral 5 Nano (NemoChonk) | 95,2B / 6,7B | 1M | 35,7 | mistral-5-ecosystem-open-weight-license | Pesos abiertos + API |
| Inkling 2 Small | 594B / 17B | no disponible | 30,7 | no disponible | no disponible |
| Qwen3.8-Flash-Next | 125B / 6B | no disponible | 28,2 | no disponible | no disponible |
| Qwen4 35B A3B | 35B / 3B | no disponible | 24,7 | no disponible | no disponible |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de contexto, licencia ni disponibilidad para las alternativas.

## Limitaciones y advertencias

- La variante "uncensored" elimina o reduce los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido inapropiado, danino o no conforme a politicas; no es recomendable en produccion orientada al publico sin filtros adicionales.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado metricas de fiabilidad para esta variante.
- No se especifican los idiomas soportados, por lo que el rendimiento multilingue es desconocido.
- La licencia `mistral-5-ecosystem-open-weight-license` es de tipo "other" y puede imponer restricciones al uso comercial; es necesario revisar el enlace de licencia antes de desplegar.
- La model card advierte de que los ficheros GGUF uncensored estaban en proceso de subida y que las cifras de rechazo y calidad se publicarian junto con ellos; no hay datos verificados de calidad para esta conversion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de validacion por la comunidad.
- Los benchmarks corresponden al modelo base de Mistral, no a la conversion GGUF de aimlapi; el rendimiento real de la version cuantizada puede diferir.
- No se dispone de informacion sobre sesgos conocidos ni sobre el proceso de entrenamiento del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aimlapi/Mistral-5-Nano-NemoChonk-Uncensored-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Fork de vLLM de Mistral: https://github.com/mistral/Mistral5-NemoChonk-Preview
- API de AI/ML API (uncensored): https://aimlapi.com/uncensored-ai
- API de AI/ML API (modelos): https://aimlapi.com/models
- Discord de aimlapi: https://discord.gg/pnv9K7D3Dg
