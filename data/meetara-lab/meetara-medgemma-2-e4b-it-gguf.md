# meetara-lab/meetara-medgemma-2-e4b-it-gguf

## Resumen

meeTARA MedGemma 2 E4B IT GGUF es un empaquetado cuantizado en formato Q4_K_M del modelo multimodal google/medgemma-2-E4B-it, publicado por meetara-lab. El artefacto incluye los pesos de lenguaje en GGUF y un proyector de vision (mmproj) independiente, pensado para ejecucion local con llama.cpp y llama-mtmd-cli. La arquitectura corresponde a Gemma 4 y el pipeline declarado en el Hub es image-text-to-text, con soporte de conversaciones multi-turno.

El modelo resuelve el problema de desplegar un modelo medico vision-lenguaje en hardware sin GPU de datacenter, reduciendo el peso del repo a 6,3 GB mediante cuantizacion Q4_K_M. El ID del Hub declara 7.518.069.290 parametros en los metadatos de pesos completos, y el repositorio registra 2.183 descargas. Es relevante porque permite probar un modelo especializado en dominio biomedico con imagenes y texto en entornos locales, aunque con las advertencias de uso clinico propias de la licencia HAI-DEF.

No se trata de un fine-tuning de meeTARA: el autor indica expresamente que no reclama ajuste fino ni cambios de arquitectura, solo el empaquetado y la cuantizacion a partir de los pesos de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (según model card) |
| Parametros totales | 7.518.069.290 (metadatos de pesos completos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (un unico artefacto de texto) |
| Idiomas soportados | ingles (etiqueta `en`); otros idiomas no disponibles |
| Licencia | other / health-ai-developer-foundations (HAI-DEF Terms of Use) |
| Formato de pesos | GGUF (llama.cpp) + proyector multimodal GGUF |

## Arquitectura y entrenamiento

La model card del empaquetado declara arquitectura Gemma 4 para el modelo base google/medgemma-2-E4B-it. El repositorio distribuye dos artefactos: `meetara-medgemma-2-e4b-it-Q4_K_M.gguf` (pesos de texto) y `meetara-vl-medgemma-2-e4b-it.gguf` (proyector multimodal, necesario solo para inferencia con imagen). El runtime previsto es una version reciente de llama.cpp con soporte para la arquitectura Gemma correspondiente.

El autor no aporta datos sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF/DPO) ni innovaciones tecnicas del modelo base. Tampoco hay informacion sobre el proceso de cuantizacion mas alla de la eleccion de Q4_K_M. La model card advierte explicitamente que la cuantizacion puede alterar la precision, la calibracion, el comportamiento de seguridad y el estilo de salida, y recomienda validar los artefactos frente a los pesos BF16/FP16 originales.

## Capacidades

- Generacion de texto conversacional en ingles (`-cnv` en llama-cli).
- Inferencia multimodal imagen-texto mediante llama-mtmd-cli con el proyector mmproj.
- Conversaciones multi-turno con rol asistente (modelo `-it`).
- Analisis de imagenes medicas con prompts de descripcion y solicitud explicita de incertidumbre.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Razonamiento y codigo: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Triage asistido de imagenes medicas en investigacion: uso de llama-mtmd-cli con el proyector para obtener descripciones estructuradas de radiografias o fotografias clinicas en un entorno local sin datos de paciente saliendo del perimetro.
- Prototipos de educacion medica: generacion de explicaciones sobre imagenes de atlas anatomicos en aplicaciones docentes, aprovechando la ventana conversacional para repreguntas.
- Asistencia a la redaccion de informes descriptivos: el modelo puede producir borradores textuales en ingles sobre hallazgos visibles, siempre con revision clinica posterior, dado que el propio autor desaconseja decisiones sin supervision cualificada.
- Evaluacion comparativa de cuantizaciones: el artefacto Q4_K_M sirve para medir la degradacion de precision frente al modelo base BF16 en tareas de imagen y texto.
- Integracion en pipelines locales de investigacion con llama.cpp: permite procesar lotes de imagenes y prompts desde scripts sin dependencia de APIs en la nube.
- Pruebas de concepto de asistentes clinicos con requisitos de privacidad: al ejecutarse localmente, facilita cumplir obligaciones de gobernanza y consentimiento de datos.
- Validacion de incertidumbre: el prompt sugerido por el autor pide declarar explicitamente la incertidumbre, util para generar avisos en herramientas de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 6,3 GB; el artefacto Q4_K_M de texto es compatible con GPUs de 8 GB o superiores, dejando espacio para el proyector de vision y el contexto.
- GPU recomendadas: consumer como RTX 4060 Ti 16 GB, RTX 4070 Super, RTX 4090; profesionales como A10, L40S, A100 y H100. No hay datos especificos de rendimiento por GPU en la informacion proporcionada.
- Cabe en GPU consumer: si, en tarjetas con al menos 8 GB de VRAM para el modelo de texto; el uso multimodal incrementa el consumo por el proyector y las imagenes.
- Opciones de despliegue: llama.cpp (llama-cli y llama-mtmd-cli), Ollama y otros frontales compatibles con GGUF; vLLM y TGI no estan documentados para este artefacto.
- Latencia y throughput: no disponible. El autor sugiere `-t 6` hilos como ejemplo de ejecucion en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| meeTARA MedGemma 2 E4B IT GGUF (este) | 7.518.069.290 | no disponible | si (proyector mmproj) | HAI-DEF Terms | GGUF local, llama.cpp |
| google/medgemma-2-E4B-it (base) | no disponible (E4B, tamanio efectivo 4B) | no disponible | si | HAI-DEF Terms | Hugging Face, pesos originales |
| meeTARA Gemma 4 E4B IT GGUF | no disponible | no disponible | no disponible | segun repositorio | GGUF, llama.cpp |
| meeTARA Gemma 4 E2B IT GGUF | no disponible | no disponible | no disponible | segun repositorio | GGUF, llama.cpp |

No se dispone de datos de benchmark ni de contexto para establecer comparativas de rendimiento con modelos de la misma categoria.

## Limitaciones y advertencias

- Uso clinico restringido: el modelo es de investigacion y desarrollo; no sustituye juicio clinico, diagnostico ni software medico regulado.
- La cuantizacion Q4_K_M puede degradar precision, calibracion y comportamiento de seguridad respecto al modelo base; se recomienda evaluarlo por separado.
- Riesgo de alucinacion en dominios biomedicos, especialmente con imagenes fuera de distribucion o baja calidad.
- Solo ingles declarado; el rendimiento en castellano no esta verificado.
- La licencia HAI-DEF Terms of Use no es Apache-2.0 y exige acompaniar el aviso HAI-DEF en redistribuciones; las restricciones de uso comercial deben revisarse en el enlace oficial.
- El repositorio no registra likes ni evaluaciones independientes; el SHA-256 conviene verificarlo con el fichero SHA256SUMS.txt antes de desplegar.
- No hay informacion de contexto maximo, tool calling ni soporte multimodal fuera del proyector proporcionado.
- Cumplimiento de privacidad medica, consentimiento y gobernanza de datos es responsabilidad del desplegador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/meetara-lab/meetara-medgemma-2-e4b-it-gguf
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Terminos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Gemma models en el Hub: https://huggingface.co/models?search=gemma
- meeTARA Gemma 4 E2B GGUF: https://huggingface.co/meetara-lab/meetara-gemma4-e2b-it-gguf
- meeTARA Gemma 4 E4B GGUF: https://huggingface.co/meetara-lab/meetara-gemma4-e4b-it-gguf
- meeTARA EmbeddingGemma 2: https://huggingface.co/meetara-lab/meetara-embeddinggemma-2-gguf
- meeTARA EmbeddingGemma for Biomedicine: https://huggingface.co/meetara-lab/meetara-embeddinggemma-biomed-gguf
- Aplicacion meeTARA: https://github.com/rbasina/meetara
- Space meeTARA: https://huggingface.co/spaces/meetara-lab/meetara
- llama.cpp: https://github.com/ggml-org/llama.cpp
