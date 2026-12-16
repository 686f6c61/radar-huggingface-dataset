# Giuliocc/doxa-evidence-verifier

## Resumen

`Giuliocc/doxa-evidence-verifier` es un modelo de clasificación de texto basado en un cross-encoder DeBERTa-v3 small, afinado por el autor Giuliocc para la tarea de verificación de evidencia en discurso político. Dado un pasaje fuente y una afirmación, el modelo devuelve una etiqueta que describe la relación de la afirmación con ese pasaje (por ejemplo, si está respaldada, contradicha o si el contexto es insuficiente). Forma parte del proyecto DOXA/TACITUS, un conjunto de herramientas locales para evaluación de evidencia con contratos de procedencia y trazabilidad.

El modelo se distribuye con artefactos ONNX Runtime y está pensado para ejecutarse en CPU x86-64 con AVX2, lo que lo hace adecuado para entornos sin GPU. Su licencia es Apache 2.0 y su único idioma declarado es el inglés. El autor lo marca explícitamente como de estado experimental (`experimental_source_relative`), con límites de alcance documentados y una advertencia sobre un fallo conocido en la distinción entre requisitos y eventos.

Su relevancia radica en su enfoque: en lugar de producir probabilidades calibradas o juicios absolutos de veracidad, el modelo emite etiquetas relativas al pasaje suministrado, integradas en un contrato de SDK local que separa juicios de fuente, predicciones del modelo y revisión humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en DeBERTa-v3 small (encoder transformer) |
| Parametros totales | no disponible (el modelo base es DeBERTa-v3 small; el recuento exacto no se indica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye con artefactos ONNX Runtime para CPU) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX Runtime (artefactos para CPU) y pesos del modelo base; `adapter.json` como fichero de configuracion de inferencia |

## Arquitectura y entrenamiento

El modelo es un cross-encoder derivado de `cross-encoder/nli-deberta-v3-small`, una arquitectura DeBERTa-v3 en configuracion small orientada a inferencia de lenguaje natural (NLI). Se ha afinado sobre el dataset `Giuliocc/doxa-evidence-benchmark`, un benchmark propio del autor orientado a la tarea de soporte de evidencia en discurso político. La tarea nativa y las etiquetas de salida se identifican como `claim_evidence_support`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El autor advierte que el solapamiento de preentrenamiento del encoder congelado es desconocido, y que la prueba publicada se refiere a grupos de documentos retenidos del proceso de ajuste de DOXA. La inferencia se realiza mediante ONNX Runtime en CPU x86-64 con AVX2, y el SDK local `verifier` expone las funciones `infer` y `load_adapter`.

## Capacidades

- Clasificacion de la relacion entre una afirmacion y un pasaje fuente (soporte de evidencia), con etiquetas como `contradicted` o `insufficient_context`.
- Inferencia de lenguaje natural (NLI) aplicada a discurso politico.
- Ejecucion local en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Integracion con el SDK local DOXA (`doxa portfolio fetch` y `doxa portfolio run`) con contratos de procedencia y hashes fijados.
- Soporte de revision separada entre juicio de fuente, prediccion del modelo y revision humana.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Verificacion de afirmaciones contra un pasaje concreto: el modelo compara una afirmacion con el texto fuente suministrado y devuelve una etiqueta de soporte, util para revisiones documentales donde el pasaje relevante ya esta identificado.
- Analisis de discurso politico en entornos locales: permite clasificar relaciones entre afirmaciones y fuentes sin enviar datos a servicios externos, gracias a la ejecucion en CPU con ONNX Runtime.
- Auditoria de contratos y plazos en documentos: aunque con la advertencia del fallo conocido, puede usarse como primera capa de revision para detectar afirmaciones que contradicen un pasaje, siempre con revision humana posterior.
- Pipelines de evaluacion reproducibles: el manifiesto de tarea (`portfolio-task.json`) fija artefactos y hashes, lo que facilita la reproducibilidad en investigacion.
- Filtrado previo en revisiones humanas: el modelo puede priorizar que afirmaciones requieren atencion de un revisor, separando predicciones de juicios de fuente.
- Integracion en SDK de investigacion DOXA: como componente de un flujo local con contratos de procedencia, para estudios sobre evidencia y discurso politico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona un benchmark propio (`Giuliocc/doxa-evidence-benchmark`) y una prueba sobre grupos de documentos retenidos, pero no se proporcionan cifras concretas de rendimiento.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo esta disenado para ejecutarse en CPU.
- CPU recomendada: x86-64 Linux con AVX2.
- GPU: no requerida; no se documentan requisitos de GPU.
- Despliegue: ONNX Runtime en CPU, mediante el SDK local `verifier` (`infer`, `load_adapter`) y el SDK DOXA Methods.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Giuliocc/doxa-evidence-verifier | no disponible (base DeBERTa-v3 small) | no disponible | Soporte de evidencia / NLI en discurso politico | Apache 2.0 | Hugging Face, ONNX CPU |
| cross-encoder/nli-deberta-v3-small | no disponible | no disponible | NLI generico | no disponible | Hugging Face |
| Otros cross-encoders NLI | no disponible | no disponible | NLI | variable | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas; la comparacion se limita al modelo base y a la categoria de cross-encoders NLI.

## Limitaciones y advertencias

- El veredicto es relativo al pasaje suministrado; no establece la veracidad absoluta de una afirmacion.
- No debe usarse para juzgar afirmaciones sin el pasaje fuente especifico.
- No debe usarse para establecer resultados de politicas, responsabilidad o hallazgos legales.
- No devuelve probabilidades calibradas ni busqueda de evidencia en todo el corpus.
- No debe usarse para intencion del autor, auditorias de equidad ni certificacion de neutralidad politica.
- Fallo conocido: en una prueba local, el modelo devolvio `contradicted` cuando la fuente dejaba sin resolver la fecha real de publicacion; el autor recomienda revisar por separado requisitos, plazos y eventos registrados.
- El solapamiento de preentrenamiento del encoder congelado es desconocido.
- Las puntuaciones requieren calibracion para despliegue.
- La mejora en el dominio de articulos cientificos no esta establecida por el benchmark antiguo.
- El registro de revisores nuevos de produccion parte vacio; el modelo no certifica neutralidad politica ni infiere creencias personales.
- Solo soporta ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Giuliocc/doxa-evidence-verifier
- Dataset de benchmark: https://huggingface.co/datasets/Giuliocc/doxa-evidence-benchmark
- Fundacion DOXA Methods: https://huggingface.co/datasets/Giuliocc/doxa-methods
- Guia de investigacion: https://huggingface.co/spaces/Giuliocc/doxa-lab/blob/main/RESEARCH_FOUNDATION.md
- Modelo base: https://huggingface.co/cross-encoder/nli-deberta-v3-small
