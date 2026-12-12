# ayjays132/Phillnet-Genesis

## Resumen

Phillnet-Genesis es un modelo de generacion de texto de tipo transformer, desarrollado por el usuario ayjays132 y publicado en Hugging Face bajo el identificador `ayjays132/Phillnet-Genesis`. Con 163.447.296 parametros (aproximadamente 163 millones), se situa en la categoria de modelos pequenos, disenado para tareas de instruccion, generacion de codigo, uso de herramientas (tool-use) y recuperacion aumentada (RAG). El modelo se distribuye con pesos en safetensors y requiere `custom_code` para su carga mediante la libreria transformers.

El modelo ha sido afinado mediante supervised fine-tuning (SFT) sobre una mezcla de datasets publicos que incluyen HelpSteer3, OpenCodeInstruct, schema_guided_dstc8, hermes-function-calling-v1, MBPP, OpenR1-Math-220k y Bespoke-Stratos-17k. Su enfoque declarado es el de un "generalista" con soporte para tool calling, RAG y conversacion, aunque los resultados de evaluacion publicados por el autor muestran un rendimiento muy limitado en pruebas estrictas de formato y codigo.

La relevancia actual del modelo es limitada: se trata de un experimento de investigacion con una licencia restrictiva ("inherited-private-research-terms"), solo soporta ingles y sus benchmarks internos reflejan un rendimiento bajo en tareas estandarizadas. No obstante, su interes radica en el estudio de pipelines de SFT sobre datasets diversos y en el analisis de las limitaciones de modelos de 163M en tareas de razonamiento y codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles; requiere `custom_code`) |
| Parametros totales | 163.447.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan GGUF u otras) |
| Idiomas soportados | en (ingles) |
| Licencia | inherited-private-research-terms (other) |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repo | 3.3 GB |
| Pipeline | text-generation |
| Fecha de creacion | 2026-12-06 |
| Ultima actualizacion | 2026-12-09 |
| Descargas | 52 |
| Likes | 1 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un transformer con `custom_code`, lo que implica que el modelo requiere codigo personalizado para su carga y no es compatible directamente con implementaciones estandar de transformers sin ese codigo. No se especifican el numero de capas, dimensiones ocultas, mecanismos de atencion ni si emplea innovaciones como atencion lineal o decodificacion especulativa.

El entrenamiento se basa en supervised fine-tuning (SFT) sobre una composicion de datasets publicos: HelpSteer3 (instrucciones y preferencias), OpenCodeInstruct (codigo), schema_guided_dstc8 (dialogo guiado por esquemas), hermes-function-calling-v1 (tool calling), MBPP (problemas de programacion), OpenR1-Math-220k (matematicas) y Bespoke-Stratos-17k (razonamiento). No se documenta el numero total de tokens de entrenamiento, la composicion exacta de la mezcla ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona "supervised-fine-tuning" y "retrieval-augmented-generation" como tags, pero no se detalla el proceso de RAG ni si forma parte del entrenamiento o solo del uso previsto.

## Capacidades

- Generacion de texto conversacional en ingles.
- Soporte de tool calling / function calling (segun el tag `tool-use` y el dataset hermes-function-calling-v1).
- Capacidades de generacion de codigo (entrenado con OpenCodeInstruct y MBPP), aunque los resultados publicados son muy limitados.
- Razonamiento matematico basico (entrenado con OpenR1-Math-220k y Bespoke-Stratos-17k).
- Recuperacion aumentada (RAG) segun el tag `retrieval-augmented-generation`, aunque no se detalla la implementacion.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno (entrenado con HelpSteer3 y schema_guided_dstc8).
- No se documentan capacidades de vision, audio ni modo "thinking" explicito.
- Soporte multilingue limitado al ingles.

## Casos de uso

- **Prototipado de asistentes conversacionales en ingles**: el modelo puede gestionar conversaciones multi-turno simples gracias a su entrenamiento con HelpSteer3 y schema_guided_dstc8, aunque su ventana de contexto no esta documentada y su rendimiento en formato estricto es bajo (33,3% en el panel de 12 prompts).
- **Generacion de codigo en entornos controlados**: entrenado con OpenCodeInstruct y MBPP, puede generar fragmentos de codigo, pero solo el 6,25% de las funciones HumanEval completas pasaron la evaluacion, por lo que no es adecuado para produccion sin revision humana.
- **Integracion de tool calling en agentes ligeros**: el tag `tool-use` y el dataset hermes-function-calling-v1 sugieren capacidad para invocar funciones, util en pipelines de automatizacion donde el modelo actua como enrutador de llamadas a APIs.
- **Recuperacion aumentada en documentacion tecnica**: el tag RAG indica un uso previsto para responder preguntas sobre documentos recuperados, aunque no se especifica la longitud de contexto soportada.
- **Experimentos de investigacion sobre SFT**: util para estudiar el efecto de mezclas de datasets diversos en modelos de 163M, comparando el rendimiento en tareas de codigo, matematicas e instrucciones.
- **Evaluacion de pipelines de formato estricto**: el modelo incluye un protocolo de evaluacion con 12 prompts congelados y un informe de auditoria de formato, util para investigar la adherencia a formatos estructurados en modelos pequenos.
- **Despliegue en entornos con recursos limitados**: con 163M de parametros, puede ejecutarse en CPU o GPUs de gama baja, aunque la licencia restrictiva limita su uso comercial.

## Benchmarks y rendimiento

Los siguientes resultados son los declarados por el autor en el model-index de la model card. No estan verificados de forma independiente.

| Evaluacion | Metrica | Valor | Verificado |
|---|---|---|---|
| Genesis runtime v2 · 12 frozen text prompts · strict format | Strict request passes (4/12, %) | 33,33% | No |
| Historical · Unified · frozen transfer | Requests fully completed (1/14, %) | 7,14% | No |
| Historical · Unified · fresh memory | Source-checked responses passing (28/30, %) | 93,33% | No |
| Historical · Unified · mixed requests, first exposure | Requests passing (20/26, %) | 76,92% | No |
| Historical · Raw SFT 3 · fixed public coding subset | Complete HumanEval functions passing (1/16, %) | 6,25% | No |
| Historical · Unified · Afterlight Editions | Desktop browser checks passing (12/12, %) | 100,0% | No |

No se han publicado resultados en benchmarks estandarizados como MMLU, GSM8K o HumanEval completo mas alla del subconjunto de 16 funciones mencionado. Los datos disponibles corresponden a evaluaciones internas del proyecto con protocolos propios.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con 163M de parametros en fp32, el modelo ocupa aproximadamente 654 MB; en fp16, unos 327 MB; en int8, unos 163 MB. El repo pesa 3,3 GB, lo que sugiere que puede incluir pesos en multiples precisiones o artefactos adicionales.
- **GPU recomendadas**: cualquier GPU con al menos 1 GB de VRAM puede ejecutar el modelo en fp16. Una RTX 4090, A100 o H100 no son necesarias; una GTX 1650 o incluso CPU son suficientes.
- **Cabe en consumer GPU**: si, en practicamente cualquier GPU consumer moderna (GTX 1050 en adelante) e incluso en CPU.
- **Opciones de despliegue**: transformers con `custom_code` (requerido), y el tag `ollama` sugiere compatibilidad con Ollama, aunque no se documenta el procedimiento. No se mencionan vLLM, llama.cpp ni TGI.
- **Latencia y throughput**: no disponibles. Dado el tamano, se espera una latencia muy baja en GPU y moderada en CPU, pero no hay datos publicados.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Los modelos de 163M parametros con licencias restrictivas y soporte solo en ingles son poco frecuentes en el ecosistema open source. Se indica "no disponible" para una comparativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| Phillnet-Genesis | 163M | no disponible | inherited-private-research-terms | en | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Licencia restrictiva**: la licencia "inherited-private-research-terms" limita el uso comercial y cualquier despliegue en produccion sin autorizacion explicita. Es imprescindible revisar el enlace de licencia antes de cualquier uso.
- **Rendimiento bajo en tareas estandarizadas**: solo el 33,3% de los prompts estrictos pasaron y solo el 6,25% de las funciones HumanEval completas fueron correctas, lo que indica una adherencia limitada a formatos y una capacidad de codigo muy reducida.
- **Solo ingles**: no soporta otros idiomas, lo que limita su uso en entornos multilingues.
- **Riesgo de alucinacion**: como modelo pequeno entrenado con SFT, es propenso a generar respuestas plausibles pero incorrectas, especialmente en matematicas y codigo.
- **Contexto no documentado**: se desconoce la longitud maxima de contexto, lo que impide planificar su uso en tareas que requieran ventanas largas.
- **Requiere `custom_code`**: no es compatible con implementaciones estandar de transformers sin el codigo personalizado, lo que complica su integracion en pipelines existentes.
- **Sesgos**: no se documentan sesgos especificos, pero al entrenarse con datasets publicos en ingles, puede heredar sesgos de esos corpus.
- **Verificacion de benchmarks**: todos los resultados son declarados por el autor y no han sido verificados de forma independiente; deben interpretarse con cautela.
- **Baja adopcion**: con 52 descargas y 1 like, no hay evidencia de uso en produccion ni de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ayjays132/Phillnet-Genesis
- Licencia (NOTICE_PARENT): https://huggingface.co/ayjays132/Phillnet-Genesis/blob/main/provenance/NOTICE_PARENT.md
- Informe de benchmark runtime v2: https://huggingface.co/ayjays132/Phillnet-Genesis/blob/main/verification/runtime_v2/benchmark/REPORT.md
- Resultados de transferencia final: https://huggingface.co/ayjays132/Phillnet-Genesis/blob/main/unified/evidence/final_transfer_results.json
- Resultados de memoria: https://huggingface.co/ayjays132/Phillnet-Genesis/blob/main/unified/evidence/memory.json
- Resultados de holdout mixto: https://huggingface.co/ayjays132/Phillnet-Genesis/blob/main/unified/evidence/mixed_holdout.json
- Resultados SFT3: https://huggingface.co/ayjays132/Phillnet-Genesis/blob/main/SFT3_RESULTS.md
- Comprobaciones de navegador (Afterlight Editions): https://huggingface.co/ayjays132/Phillnet-Genesis/blob/main/showcase/web/browser-checks.json
