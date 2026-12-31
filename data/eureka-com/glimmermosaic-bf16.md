# Eureka-COM/GlimmerMosaic-BF16

## Resumen

GlimmerMosaic-BF16 es un repositorio de pesos en precisión completa (BF16) publicado por Eureka-COM que reproduce, sin modificaciones, los pesos de Muse-Glimmer-1.5-30B, el modelo multimodal image-text-to-text desarrollado por Meta Superintelligence Labs. El proyecto GlimmerMosaic no ha realizado entrenamiento adicional: sus 12 shards de pesos y 9 ficheros de soporte coinciden con la release fijada de Meta y suman 59,58 GB. El modelo resuelve tareas de comprensión conjunta de imagen y texto, con orientación específica a la lectura de documentos largos según el runtime distribuido por el proyecto.

El interés actual del repositorio reside en dos aspectos: por un lado, actúa como espejo verificable (con sumas SHA-256 publicadas) de un modelo de 29.776.626.688 parámetros bajo licencia Apache 2.0; por otro, el autor documenta una evaluación BF16 propia sobre atención estándar frente a un ajuste de investigación en el runtime, con resultados medidos en un conjunto sintético. La arquitectura concreta (transformer denso o híbrido) no se detalla en la información disponible; sí se conoce el identificador de arquitectura `muse_glimmer` y el tamaño del modelo.

Con 78 descargas y 1 like en el Hub, se trata de un artefacto reciente (creado el 27 de diciembre de 2026) dirigido a desarrolladores que necesitan ejecutar el modelo en BF16 con el runtime específico del proyecto o convertirlo a GGUF mediante las opciones publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `muse_glimmer` (familia de arquitectura del modelo base Muse-Glimmer-1.5-30B; detalle interno no disponible) |
| Parametros totales | 29.776.626.688 (~29,8 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en este repositorio; el proyecto publica seis opciones GGUF en Eureka-COM/GlimmerMosaic-GGUF |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (12 shards) + 9 ficheros de soporte; repo de 59,6 GB |

## Arquitectura y entrenamiento

El modelo es un image-text-to-text de la arquitectura `muse_glimmer`, con 29.776.626.688 parámetros almacenados en BF16 y distribuidos en 12 shards de pesos más 9 ficheros auxiliares. Eureka-COM declara explícitamente que no ha realizado entrenamiento adicional ni ajuste alguno: los pesos son idénticos a los de la release fijada de Meta (commit `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa`), por lo que el proceso de entrenamiento, la composición del dataset, el número de tokens y el uso de RLHF o DPO corresponden al del modelo base y no se documentan en esta ficha.

La única innovación documentada por el proyecto no está en los pesos, sino en el runtime: un paquete Python separado (`GlimmerMosaic-runtime-v1.zip`) que implementa un lector de documentos largos y un ajuste de investigación. Según la model card, con los mismos pesos y atención estándar el modelo devolvió las tres palabras requeridas en 24/24 textos sintéticos nuevos y en 15/16 versiones alteradas; con el runtime de investigación en modo focalizado el resultado fue 23/24 y 14/16, respectivamente. Estas cifras aplican únicamente a esos prompts, límites de generación y versiones de software, y no implican cambios en la inferencia por el mero hecho de descargar los pesos.

## Capacidades

- Generación de texto y comprensión conjunta de imagen y texto (pipeline `image-text-to-text`).
- Lectura de documentos largos mediante el runtime Python del proyecto (funcionalidad destacada en la model card).
- Conversación multi-turno (etiqueta `conversational`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Extracción de respuestas controladas sobre textos sintéticos, según la validación publicada en el dataset GlimmerMosaic-Eval.
- Inferencia de texto vía llama.cpp usando las seis opciones GGUF del proyecto.
- Tool calling, function calling, capacidades de agente, razonamiento multi-paso, matemáticas específicas, visión general o audio: no disponible en la información proporcionada.

## Casos de uso

- Procesamiento de documentos largos con el runtime del proyecto: el runtime `GlimmerMosaic-runtime-v1.zip` implementa un lector de documentos largos que se apunta al directorio de pesos con `--weights`, pensado para extraer respuestas concretas de textos extensos en modo focalizado.
- Verificación de integridad de artefactos en producción: el repositorio publica `SHA256SUMS` sobre los 21 ficheros (12 shards y 9 de soporte), de modo que un pipeline de despliegue puede validar con `sha256sum -c SHA256SUMS` que los pesos desplegados son idénticos a la release fijada de Meta.
- Inferencia en CPU o equipos con VRAM limitada: el proyecto ofrece seis opciones GGUF en Eureka-COM/GlimmerMosaic-GGUF para ejecutar generación de texto con llama.cpp cuando no es viable cargar los 59,58 GB en BF16.
- Replicación de resultados de evaluación: el dataset GlimmerMosaic-Eval incluye resultados a nivel de pregunta y un libro de comparación (XLSX) que permiten reproducir la comparación entre atención estándar y ajuste de investigación con los mismos pesos.
- Integración vía endpoints compatibles: la etiqueta `endpoints_compatible` permite desplegar el modelo en infraestructuras de inferencia gestionada sin reempaquetar los pesos, siempre que el backend admita la arquitectura `muse_glimmer`.
- Base para experimentación multimodal: al ser pesos BF16 sin modificar bajo Apache 2.0, sirve como punto de partida para fine-tuning propio o para comparar el comportamiento de un modelo de ~29,8 mil millones de parámetros en tareas image-text-to-text.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros). Los únicos datos cuantitativos son los de la validación interna del proyecto, que no son benchmarks estándar sino una prueba sintética sobre prompts concretos:

| Condición | Textos nuevos (3 palabras requeridas) | Versiones alteradas |
|---|---|---|
| Atención estándar (BF16) | 24/24 | 15/16 |
| Runtime de investigación, modo focalizado | 23/24 | 14/16 |

Estos resultados están sujetos a los prompts, límites de generación y versiones de software usados en el estudio; las versiones alteradas reutilizan los finales de 16 de los textos nuevos.

## Requisitos de hardware

- VRAM estimada en BF16: los pesos ocupan ~59,6 GB, por lo que la inferencia en BF16 requiere del orden de 60 GB o más solo para pesos, además de caché KV y activaciones.
- GPU recomendadas para BF16: GPU con 80 GB (A100 80GB, H100) o configuraciones multi-GPU; no disponible la recomendación oficial del autor.
- Cabe en consumer GPU: en BF16 no; en cuantizaciones GGUF publicadas por el proyecto no se indican tamaños ni requisitos concretos.
- Opciones de despliegue: runtime Python propio del proyecto (`GlimmerMosaic-runtime-v1.zip`), llama.cpp con los GGUF de Eureka-COM/GlimmerMosaic-GGUF, y backends con soporte de la arquitectura `muse_glimmer` (Meta publica una guía de setup en el modelo base). vLLM, TGI y Ollama no aparecen confirmados en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Eureka-COM/GlimmerMosaic-BF16 | 29,78B | no disponible | Apache 2.0 | Hub (78 descargas, 1 like) | Espejo BF16 sin entrenamiento adicional de Muse-Glimmer-1.5-30B |
| meta-models/Muse-Glimmer-1.5-30B | 29,78B | no disponible | Apache 2.0 (según este repo) | Release oficial de Meta Superintelligence Labs | Modelo base original; pesos idénticos |
| Eureka-COM/GlimmerMosaic-GGUF | no disponible | no disponible | Apache 2.0 | Hub | Seis opciones GGUF derivadas para llama.cpp |

No se dispone de datos de rendimiento de terceros para comparar con otros modelos multimodales de tamaño similar; la información proporcionada no incluye benchmarks externos.

## Limitaciones y advertencias

- Los pesos no cambian la inferencia: la model card advierte de que los resultados del ajuste focalizado solo se obtienen con el runtime de investigación, no por descargar el repositorio.
- Repositorio espejo: no hay entrenamiento adicional; cualquier limitación del modelo base Muse-Glimmer-1.5-30B aplica íntegramente.
- Idiomas soportados no documentados, lo que impide evaluar su cobertura multilingüe.
- Longitud de contexto no documentada; la lectura de documentos largos depende del runtime del proyecto, que no detalla límites numéricos.
- Sesgos, tasa de alucinación y comportamiento fuera de distribución: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el repositorio añade un documento `USAGE_POLICY.md` además de la licencia que conviene revisar antes de producción.
- Todos los 12 shards deben mantenerse juntos; se recomienda verificar con `sha256sum -c SHA256SUMS` tras la descarga.
- El tamaño de 59,6 GB y la precisión BF16 excluyen el despliegue en GPU de consumo en su formato original.
- El repositorio tiene un únicamente like y 78 descargas: la validación comunitaria es mínima.
- La carpeta de documentación enlazada (`runtime/README.md`, `VALIDATION.md`) debe consultarse para reproducir las condiciones exactas de la evaluación publicada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Eureka-COM/GlimmerMosaic-BF16
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Guía de inicio del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Commit fijado: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Runtime Python: https://huggingface.co/Eureka-COM/GlimmerMosaic/blob/main/runtime/README.md
- Descarga del runtime: https://huggingface.co/Eureka-COM/GlimmerMosaic/resolve/main/GlimmerMosaic-runtime-v1.zip?download=true
- Validación: https://huggingface.co/Eureka-COM/GlimmerMosaic/blob/main/runtime/VALIDATION.md
- Opciones GGUF: https://huggingface.co/Eureka-COM/GlimmerMosaic-GGUF
- Lista de ficheros: https://huggingface.co/Eureka-COM/GlimmerMosaic-BF16/blob/main/FILES.md
- Checksums SHA-256: https://huggingface.co/Eureka-COM/GlimmerMosaic-BF16/resolve/main/SHA256SUMS
- Dataset de evaluación: https://huggingface.co/datasets/Eureka-COM/GlimmerMosaic-Eval
- Resultados por pregunta: https://huggingface.co/datasets/Eureka-COM/GlimmerMosaic-Eval/viewer/frequency_answers/test
- Libro de comparación: https://huggingface.co/datasets/Eureka-COM/GlimmerMosaic-Eval/resolve/main/comparison/GlimmerMosaic-BF16-comparison.xlsx?download=true
- Visión general del proyecto: https://huggingface.co/Eureka-COM/GlimmerMosaic
- Licencia: https://huggingface.co/Eureka-COM/GlimmerMosaic-BF16/blob/main/LICENSE
- Política de uso: https://huggingface.co/Eureka-COM/GlimmerMosaic-BF16/blob/main/USAGE_POLICY.md
- README en japonés: https://huggingface.co/Eureka-COM/GlimmerMosaic-BF16/blob/main/README_ja.md
