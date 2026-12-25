# meetara-lab/meetara-medgemma-2-e4b-it-gguf

## Resumen

meeTARA MedGemma 2 E4B IT GGUF es un empaquetado en formato GGUF Q4_K_M del modelo multimodal google/medgemma-2-E4B-it, publicado por meetara-lab (meeTARA) el 19 de diciembre de 2026. Se trata de una cuantizacion de un modelo vision-lenguaje orientado a aplicaciones medicas que combina pesos de lenguaje en un fichero GGUF Q4_K_M con un proyector visual independiente (mmproj), lo que permite ejecutar inferencia multimodal de texto e imagen sobre llama.cpp sin GPU de gran formato.

El modelo resuelve el problema de llevar un modelo medico multimodal de ~7.500 millones de parametros a entornos locales o de recursos limitados, manteniendo el pipeline image-text-to-text del modelo base de Google. Es relevante ahora porque el modelo original acaba de publicarse bajo los terminos HAI-DEF (Health AI Developer Foundations) y este paquete ofrece la ruta practica de despliegue en llama.cpp con checksums SHA-256 y metadatos de procedencia verificables.

El autor no reclama fine-tuning ni cambios de arquitectura propios: es un artefacto de cuantizacion y empaquetado. El modelo text queda en ~6,3 GB de repositorio, lo que lo hace apto para equipos de consumo con cuantizacion Q4_K_M, a cambio de la perdida de precision inherente a esta cuantizacion frente a los pesos BF16/FP16 originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (vision-lenguaje multimodal, segun model card) |
| Parametros totales | 7.518.069.290 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica cuantizacion publicada en el repo) |
| Idiomas soportados | en (segun model card; metadatos de idioma no disponibles) |
| Licencia | health-ai-developer-foundations (Health AI Developer Foundations Terms of Use) |
| Formato de pesos | GGUF (llama.cpp) + proyector multimodal GGUF (mmproj) |
| Modelo base | google/medgemma-2-E4B-it |
| Tamano del repositorio | 6,3 GB |
| Runtime previsto | llama.cpp reciente con soporte para la arquitectura Gemma y el proyector |
| Descargas / likes | 1774 / 0 |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La arquitectura corresponde a Gemma 4, segun la model card del empaquetado, con un componente de lenguaje y un proyector multimodal que habilita la entrada de imagenes junto a texto. El paquete distribuye dos artefactos: `meetara-medgemma-2-e4b-it-Q4_K_M.gguf` (pesos de lenguaje cuantizados a Q4_K_M) y `meetara-vl-medgemma-2-e4b-it.gguf` (proyector visual compatible). El proyector no es un modelo de lenguaje autonomo y se carga con `llama-mtmd-cli --mmproj` en el flujo multimodal.

No hay informacion sobre el entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO ni datos de preentrenamiento) en la informacion proporcionada. Tampoco se documentan innovaciones tecnicas especificas del empaquetado: el autor declara explicitamente que no reclama fine-tuning ni cambios de arquitectura propios, y que la cuantizacion puede alterar precision, calibracion, comportamiento de seguridad y estilo de salida. La model card cita como referencia el articulo de Sellergren et al., "An open vision-language model for diverse medical applications" (Nature Medicine, 2026), sobre el trabajo upstream de MedGemma.

## Capacidades

- Generacion de texto conversacional en ingles (artefacto Q4_K_M con soporte `-cnv` en llama.cpp).
- Comprension de imagen y texto (image-text-to-text) mediante el proyector multimodal `meetara-vl-medgemma-2-e4b-it.gguf`, con prompts orientados a descripcion de imagenes medicas y declaracion explicita de incertidumbre.
- Razonamiento multimodal orientado a dominio medico, segun el proposito declarado del modelo base (MedGemma).
- Uso en modo conversacional multi-turno a traves de llama.cpp.
- Compatibilidad con endpoints (tag `endpoints_compatible` en el Hub).
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, codigo, matematicas ni modos de razonamiento extendido (thinking).
- Idiomas: ingles declarado en la model card; no hay lista explicita de idiomas adicionales.

## Casos de uso

- Triage asistido de imagenes medicas en investigacion: cargar una imagen con `llama-mtmd-cli --mmproj` y pedir una descripcion estructurada con nivel de incertidumbre, util como primer filtro en estudios o prototipos academicos, siempre con revision clinica independiente.
- Analisis de imagenes en entornos sin conectividad: el paquete GGUF Q4_K_M (~6,3 GB de repo) permite ejecutar inferencia local en equipos de consumo y portatiles con GPU modesta, algo relevante en escenarios de privacidad de datos de paciente.
- Educacion medica y simulacion: generacion de descripciones comentadas de casos ilustrativos para materiales docentes, con el prompt pidiendo explicitamente limitaciones y no diagnosticos.
- Prototipado de asistentes de anamnesis multimodal: conversaciones multi-turno combinando texto de sintomas e imagenes de apoyo mediante llama.cpp, adecuado para validar pipelines antes de pasar a modelos de mayor tamano.
- Integracion en herramientas de investigacion biomedica: el peso del modelo y la licencia HAI-DEF lo enmarcan en proyectos de I+D sujetos a sus terminos, con evaluacion propia de calibracion respecto al BF16/FP16 original.
- Evaluacion comparativa de cuantizacion: el repo incluye SHA-256 y provenance.json, lo que facilita replicar experimentos y medir la degradacion de Q4_K_M frente al modelo base en tareas de vision y texto.
- Despliegue en servidores de bajo coste: exposicion via endpoints compatibles con llama.cpp para demos internas o pruebas controladas, fuera de uso clinico regulado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 6,3 GB; con Q4_K_M y el proyector multimodal, se puede estimar un consumo en torno a los 6-8 GB de VRAM en GPU (el texto cuantizado mas el mmproj), sin cifras oficiales publicadas.
- GPU recomendadas: no disponible en la informacion proporcionada. Segun el tamano típico de un modelo de ~7.500 millones de parametros en Q4_K_M, cabe en GPUs de consumo como RTX 3090/4090 (24 GB) y, con margen menor, en GPUs de 8-12 GB; no hay validacion oficial en la documentacion disponible.
- Ejecucion en CPU: viable con llama.cpp, dado el tamano del fichero; el rendimiento exacto (tokens/s) no esta documentado.
- Opciones de despliegue: llama.cpp (`llama-cli` para texto y `llama-mtmd-cli` con `--mmproj` para multimodal). No se documentan soporte oficial para vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| meeTARA MedGemma 2 E4B IT GGUF | 7.518.069.290 | no disponible | health-ai-developer-foundations | GGUF Q4_K_M + mmproj, llama.cpp |
| google/medgemma-2-E4B-it (base) | no disponible | no disponible | health-ai-developer-foundations | Pesos originales (BF16/FP16, no confirmado en la informacion) |
| meeTARA Gemma 4 E4B | no disponible | no disponible | no disponible | GGUF, llama.cpp |
| meeTARA Gemma 4 E2B | no disponible | no disponible | no disponible | GGUF, llama.cpp |

El modelo base google/medgemma-2-E4B-it es la referencia directa: el empaquetado herede arquitectura y licencia y solo cambia la cuantizacion. Las demas referencias de meeTARA enlazadas en la model card (Gemma 4 E4B/E2B y EmbeddingGemma 2) son variantes del mismo laboratorio de las que no se dispone de datos tecnicos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es de investigacion y desarrollo: la model card declara que no sustituye el juicio clinico, el diagnostico, el tratamiento ni el software medico regulado.
- Riesgo de alucinacion: el propio autor recomienda prompts que pidan incertidumbre explicita; no debe usarse para decisiones diagnosticas o terapeuticas sin revision clinica cualificada e independiente.
- La cuantizacion Q4_K_M puede alterar la precision, la calibracion, el comportamiento de seguridad y el estilo de salida; los artefactos cuantizados deben evaluarse por separado del modelo upstream.
- Idiomas: la tarjeta declara solo ingles; no hay confirmacion de capacidades en castellano ni en otros idiomas.
- Licencia: Health AI Developer Foundations Terms of Use (no Apache-2.0); la redistribucion exige acompanar el aviso HAI-DEF y las restricciones de uso. El paquete no reemplaza los terminos originales.
- Privacidad y gobernanza: se deben respetar requisitos de privacidad medica, consentimiento y gobierno del dato.
- El proyector multimodal no es autonomo: sin `--mmproj` correcto no hay capacidad de imagen; la version de llama.cpp debe soportar la arquitectura Gemma y el proyector.
- El rendimiento puede variar por modalidad, tipo de dato, prompt y poblacion.
- No hay datos publicados de contexto maximo, benchmarks ni de sucursales/latencia en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/meetara-lab/meetara-medgemma-2-e4b-it-gguf
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Terminos HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Aplicacion meeTARA: https://github.com/rbasina/meetara
- Space meeTARA: https://huggingface.co/spaces/meetara-lab/meetara
- meeTARA Gemma 4 E2B: https://huggingface.co/meetara-lab/meetara-gemma4-e2b-it-gguf
- meeTARA Gemma 4 E4B: https://huggingface.co/meetara-lab/meetara-gemma4-e4b-it-gguf
- meeTARA EmbeddingGemma 2: https://huggingface.co/meetara-lab/meetara-embeddinggemma-2-gguf
- meeTARA EmbeddingGemma for Biomedicine: https://huggingface.co/meetara-lab/meetara-embeddinggemma-biomed-gguf
- Referencia bibliografica (upstream): Sellergren et al., "An open vision-language model for diverse medical applications", Nature Medicine, 2026.
