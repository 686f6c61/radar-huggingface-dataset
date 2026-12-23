# LOPATA-AI-Hub/WaveCut-Qwen4-35B-A3B-ngram-table-NInfer-all

## Resumen

LOPATA-AI-Hub/WaveCut-Qwen4-35B-A3B-ngram-table-NInfer-all es un espejo de preservación de una conversión del modelo Qwen4-35B-A3B (una variante de tipo Mixture-of-Experts con 35.000 millones de parámetros totales y 3.000 millones activos, según la nomenclatura del identificador) realizada por WaveCut al formato propietario NInfer v3. El repositorio no contiene pesos en safetensors ni GGUF estándar, sino una tabla PLE cuantizada en IQ4_NL junto con su informe de conversión, orientada al uso dentro de la aplicación LOPATA, un asistente de guionización de vídeos musicales.

El modelo original fue desarrollado por el equipo de Qwen y posteriormente convertido desde un GGUF de Unsloth al formato NInfer v3 por WaveCut, y finalmente replicado por LOPATA-AI-Hub el 20 de diciembre de 2026. La relevancia de este repositorio es limitada fuera de su ecosistema: se trata de un artefacto de un solo archivo (11.520.262.144 bytes, SHA-256 3e80ff27db61a06ada8e8357b68be81318159396b86e38254c9fa235d56c7c24) pensado para ser consumido por el runtime NInfer-all, no para despliegue general con vLLM, llama.cpp u Ollama.

La licencia declarada es Apache 2.0 y el repositorio ocupa 74,2 GB en total, aunque el archivo principal de la tabla PLE ronda los 11,5 GB. No se publican idiomas soportados ni resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la model card (el identificador sugiere Mixture-of-Experts de tipo Qwen4) |
| Parametros totales | 35B (según el identificador del modelo) |
| Parametros activos | 3B (según el identificador del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL (tabla PLE); el repositorio hermano ofrece IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | NInfer v3 (`.ninfer`), derivado de GGUF de Unsloth |
| Tamano del repo | 74,2 GB (archivo principal `.ninfer` de 11.520.262.144 bytes) |
| Runtime | NInfer-all (librería `ninfer`) |
| Modelo base | WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all |
| Fecha de creación | 2026-12-19 |
| Descargas | 44 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna, los datos de entrenamiento ni si hubo fases de RLHF o DPO. Por el identificador `Qwen4-35B-A3B` se infiere que se trata de un modelo de la familia Qwen4 con arquitectura Mixture-of-Experts de 35.000 millones de parámetros totales y 3.000 millones activos por token, pero esta inferencia no está confirmada por documentación del repositorio.

El proceso documentado es una cadena de conversiones: el equipo Qwen creó el modelo original, Unsloth lo distribuyó en GGUF, WaveCut lo convirtió a NInfer v3 y LOPATA-AI-Hub replicó el resultado como espejo de preservación. La conversión conserva el binario, el informe de conversión, la licencia y el aviso de atribución sin cambios. El repositorio incluye un informe `Qwen4-35B-A3B-ngram-table-IQ4_NL-ninfer-v3.ninfer.conversion.json` y un archivo `SHA256SUMS` para verificación de integridad, además de un `NOTICE` con los créditos upstream. La revisión original de WaveCut es `f11ba7adcab2d13907ca6d264c7428484bf76ff3`.

## Capacidades

- Generación de texto y guionización: el repositorio está destinado a un escenario de "canción → videoclip" dentro de la aplicación LOPATA.
- Análisis previo de imágenes: según el estudio relacionado enlazado, este conjunto WaveCut se empleó para análisis de referencias visuales; para las pruebas del encoder v5 se usaron pesos W4A8 separados.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la model card está redactada en ruso e inglés, pero no declara idiomas del modelo.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Guionización de videoclips musicales dentro de LOPATA: el modelo se integra en el flujo de la aplicación, que verifica el conjunto de archivos y descarga las piezas que falten antes de ejecutar el escenario de guionista.
- Análisis de referencias visuales en pipelines de preproducción: el estudio relacionado documenta el uso de este conjunto para el análisis preliminar de imágenes de referencia, lo que permite ordenar referencias y evaluar similitud de personajes.
- Preservación y auditoría de artefactos de modelos: al conservar binario, informe de conversión, licencia, `NOTICE` y `SHA256SUMS`, el repositorio sirve como punto de verificación reproducible de la conversión de WaveCut.
- Investigación sobre formatos de cuantización no estándar: la comparación entre la tabla PLE IQ4_NL de este repositorio y los pesos IQ4_XS del repositorio hermano permite estudiar el impacto de la cuantización en el runtime NInfer.
- Despliegue local en Windows con NInfer-all: el enlace a la release `2026-12-19.9` indica que el runtime tiene distribución para Windows, lo que facilita pruebas en estaciones de trabajo sin infraestructura de servidor.
- Reproducción de estudios de encoder: el dataset `minimax-h3-qwen4-encoder-study` incluye herramientas de verificación y datos que permiten repetir los experimentos descritos en el informe en inglés y ruso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo principal `.ninfer` ocupa 11.520.262.144 bytes (aproximadamente 11,5 GB), por lo que la inferencia requiere al menos esa cantidad de memoria más el overhead del runtime; no se especifica el pico real.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el tamaño del archivo es compatible con GPUs de 16 GB o más, pero no hay confirmación del autor.
- Opciones de despliegue: exclusivamente NInfer-all (librería `ninfer`, release para Windows `2026-12-19.9`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| LOPATA-AI-Hub/WaveCut-Qwen4-35B-A3B-ngram-table-NInfer-all | 35B totales / 3B activos (según identificador) | no disponible | Apache 2.0 | NInfer v3 (.ninfer) | Hugging Face, 44 descargas |
| WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all | 35B totales / 3B activos (según identificador) | no disponible | Apache 2.0 | NInfer v3 (.ninfer) | Hugging Face (upstream de este espejo) |
| LOPATA-AI-Hub/WaveCut-Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all | 35B totales / 3B activos (según identificador) | no disponible | Apache 2.0 | NInfer v3 (.ninfer) | Hugging Face (repositorio hermano, pesos IQ4_XS) |

No se dispone de datos de benchmarks ni de contexto para comparar el rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- El repositorio es un espejo de preservación con un único artefacto (tabla PLE IQ4_NL) y su informe de conversión; no contiene el conjunto completo de pesos necesarios para ejecutar el modelo por sí solo.
- El formato NInfer v3 es propietario del runtime NInfer-all; no hay evidencia de compatibilidad con herramientas estándar como vLLM, llama.cpp, Ollama o TGI.
- La model card no documenta arquitectura, contexto, idiomas, datos de entrenamiento ni benchmarks, lo que impide evaluar el modelo con rigor fuera de su caso de uso previsto.
- El uso previsto está acoplado a la aplicación LOPATA y a su escenario de guionista; no se documenta su comportamiento en otras tareas.
- La licencia Apache 2.0 permite uso comercial, pero el `NOTICE` y el informe de conversión deben conservarse según los términos de atribución del proyecto.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- El repositorio tiene 44 descargas y 0 likes, lo que indica una validación comunitaria mínima.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LOPATA-AI-Hub/WaveCut-Qwen4-35B-A3B-ngram-table-NInfer-all
- Repositorio upstream de WaveCut: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all/tree/f11ba7adcab2d13907ca6d264c7428484bf76ff3
- Repositorio hermano con pesos IQ4_XS: https://huggingface.co/LOPATA-AI-Hub/WaveCut-Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all
- Descarga directa de la tabla PLE: https://huggingface.co/LOPATA-AI-Hub/WaveCut-Qwen4-35B-A3B-ngram-table-NInfer-all/resolve/main/Qwen4-35B-A3B-ngram-table-IQ4_NL-ninfer-v3.ninfer
- Runtime NInfer-all para Windows: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-19.9
- Aplicación LOPATA: https://github.com/PiTrolKun/LOPATA
- Estudio relacionado MiniMax H3 × Qwen4 (ruso): https://huggingface.co/datasets/LOPATA-AI-Hub/minimax-h3-qwen4-encoder-study/blob/main/docs/report.ru.md
- Estudio relacionado MiniMax H3 × Qwen4 (inglés): https://huggingface.co/datasets/LOPATA-AI-Hub/minimax-h3-qwen4-encoder-study/blob/main/docs/report.en.md
- Dataset con datos y herramientas de verificación: https://huggingface.co/datasets/LOPATA-AI-Hub/minimax-h3-qwen4-encoder-study
