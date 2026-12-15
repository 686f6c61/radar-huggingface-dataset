# GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-oMLX

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF-oMLX es una cuantizacion en formato GGUF del modelo Qwen4-35B-A3B-Uncensored, publicada por GCSA-AiLab. Se trata de un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con un total de 55.518.065.792 parametros en pesos completos, disenado para generacion de texto conversacional en ingles y chino. El sufijo "Uncensored" indica que se ha modificado el comportamiento de rechazo del modelo base para reducir las negativas a responder.

El repositorio ofrece tres precisiones de cuantizacion (Q4_K_M, Q6_K y Q8_0) junto con un proyector de vision (`mmproj`) en Q8_0, lo que sugiere capacidad de entrada de imagenes. El modelo se distribuye bajo licencia Apache-2.0 y esta orientado a despliegue local mediante runtimes compatibles con GGUF y con las extensiones tecnicas especificas que requiere (qwen4exp, PLE IQ4_NL y HC). El repo ocupa 99.8 GB y el modelo se divide en 21 partes por precision.

La relevancia de esta ficha radica en que el modelo combina un tamano MoE grande con cuantizacion agresiva para ejecucion local, pero carece de datos publicados de benchmarks, documentacion detallada de arquitectura y metricas de rendimiento, lo que limita su evaluacion rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), segun tags del repositorio |
| Parametros totales | 55.518.065.792 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0; proyector de vision en Q8_0 |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (21 partes por precision) + mmproj GGUF |

## Arquitectura y entrenamiento

El modelo es una variante Mixture-of-Experts del modelo base Qwen4-35B-A3B-Uncensored. Los tags del repositorio confirman la arquitectura MoE y la nomenclatura "35B-A3B" sugiere aproximadamente 35.000 millones de parametros totales y 3.000 millones activos, aunque los metadatos del Hub reportan 55.518.065.792 parametros totales, una discrepancia que no se aclara en la informacion disponible. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La model card menciona requisitos tecnicos especificos del runtime: soporte para `qwen4exp`, el tokenizador nativo, `PLE IQ4_NL` y `HC`. Tambien se referencian archivos opcionales de MTP (Multi-Token Prediction) en el repositorio original, lo que indica que el modelo puede soportar decodificacion especulativa o prediccion multi-token si el backend lo permite. No se detalla la innovacion tecnica concreta detras de estas siglas.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Entrada de imagenes mediante el proyector de vision `mmproj` en Q8_0.
- Comportamiento "uncensored": el modelo ha sido modificado para reducir rechazos, segun la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a ingles y chino segun los tags.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Generacion de texto conversacional local en ingles y chino: el modelo puede desplegarse en entornos con GPU consumer mediante cuantizacion Q4_K_M (32.072 GiB) o Q6_K (38.517 GiB), adecuado para asistentes personales o prototipos sin dependencia de API externa.
- Analisis de imagenes con el proyector de vision: al incluir `mmproj` en Q8_0, el modelo puede procesar imagenes junto con texto, util para tareas de descripcion, extraccion de informacion o dialogos sobre contenido visual.
- Investigacion sobre alineacion y seguridad: al ser una variante "uncensored", puede usarse para estudiar el impacto de eliminar mecanismos de rechazo en modelos MoE, comparando respuestas frente al modelo base.
- Evaluacion de cuantizacion GGUF: las tres precisiones permiten medir el compromiso entre calidad y memoria en un MoE de gran tamano, util para equipos que calibran despliegues locales.
- Generacion de codigo y texto tecnico en entornos restringidos: si el modelo hereda capacidades del Qwen4 base, podria usarse para asistencia de programacion, aunque no hay benchmarks que lo confirmen.
- Procesamiento de documentos bilingues en/zh: el soporte de ambos idiomas permite tareas de traduccion, resumen o extraccion en flujos de trabajo con contenido chino e ingles.
- Despliegue en infraestructura con runtimes GGUF compatibles: integracion en pipelines locales con llama.cpp u otros backends que soporten las extensiones requeridas (qwen4exp, PLE IQ4_NL, HC).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: segun la model card, el tamano en disco es de 32.072 GiB (Q4_K_M), 38.517 GiB (Q6_K) y 45.783 GiB (Q8_0), sin contar memoria de runtime. El proyector de vision anade 32.644 / 39.089 / 46.355 GiB respectivamente con el mmproj incluido.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: no disponible; los tamanos en disco (32-46 GiB) superan la VRAM de la mayoria de GPU consumer, aunque el modelo es MoE y los parametros activos podrian reducir la memoria de computo, dato no confirmado.
- Opciones de despliegue: runtimes GGUF compatibles con `qwen4exp`, tokenizador nativo, `PLE IQ4_NL` y `HC`. La model card menciona oMLX como backend, pero advierte que una descarga correcta no garantiza que oMLX u otro backend pueda ejecutar el modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF-oMLX | 55.518.065.792 (MoE) | no disponible | Apache-2.0 | GGUF, 3 precisiones |
| Qwen4-35B-A3B-Uncensored (base) | no disponible | no disponible | Apache-2.0 | Repositorio original |
| Alternativas MoE de ~35B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa rigurosa con modelos de la misma categoria; la informacion proporcionada solo referencia el modelo base del que deriva esta cuantizacion.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; al ser una variante "uncensored", la model card advierte que los cambios en el comportamiento de rechazo pueden debilitar las salvaguardas.
- Limitaciones de contexto o idioma: solo se declaran ingles y chino; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben conservarse los avisos de licencia, copyright y atribucion al redistribuir. El software de runtime tiene sus propios terminos.
- Caveats para produccion: la model card advierte explicitamente de no usar el modelo para causar dano o infringir la ley, y recomienda revisar la calidad y seguridad de las salidas para la tarea concreta.
- Dependencia de runtimes especificos: requiere builds con soporte para `qwen4exp`, tokenizador nativo, `PLE IQ4_NL` y `HC`; la ausencia de estos puede impedir la ejecucion.
- Discrepancia de parametros: la nomenclatura "35B" no coincide con los 55.518.065.792 parametros reportados por el Hub; no se aclara en la documentacion.
- Sin benchmarks publicados: no hay datos de rendimiento que permitan validar calidad frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-oMLX
- Modelo base: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored
- Repositorio GGUF original: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF
- Archivos fuente (commit c28a8af8): https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF/tree/c28a8af8a2563af17b2e2b1f9d7b2d9eaf5164f2
- Guia original: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF/blob/c28a8af8a2563af17b2e2b1f9d7b2d9eaf5164f2/README.md
- Licencia Apache-2.0: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-oMLX/blob/main/LICENSE
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-oMLX/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-oMLX/blob/main/docs/zh-CN.md
- Documentacion en chino tradicional: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-oMLX/blob/main/docs/zh-TW.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-oMLX/blob/main/docs/ja.md
- Documentacion en coreano: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-oMLX/blob/main/docs/ko.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-oMLX/blob/main/docs/fr.md
- Documentacion en portugues: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-oMLX/blob/main/docs/pt.md
- Archivo MTP opcional: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF/blob/c28a8af8a2563af17b2e2b1f9d7b2d9eaf5164f2/mtp/mtp-Qwen4-35B-A3B-Uncensored-Q8_0.gguf
