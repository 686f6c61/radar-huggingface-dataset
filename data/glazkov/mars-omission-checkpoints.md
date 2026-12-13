# Glazkov/MARS-omission-checkpoints

## Resumen

MARS-omission-checkpoints es un repositorio de artefactos de investigación publicado por Glazkov que contiene los checkpoints congelados de un sistema de detección de omisiones en resúmenes. No se trata de un modelo generativo al uso, sino de un conjunto de verificadores y segmentadores entrenados para determinar si un texto candidato omite información presente en la fuente original. El repositorio agrupa varios componentes: el detector principal MARS-C (tres semillas), un control de etiquetas de juez (B21, tres semillas), la línea base MARS-2 (seis checkpoints) y un segmentador de inventario destilado basado en LongT5.

El sistema se apoya en dos modelos base: google/long-t5-tglobal-base para el segmentador de inventario y microsoft/deberta-large-mnli para los componentes de verificación y control. La relevancia del release es fundamentalmente metodológica: está diseñado para reproducibilidad exacta de resultados de investigación, con hashes SHA-256 de checkpoints y salidas esperadas, semillas fijas (20260906, 20260907 y 20260908) y scripts de puntuación que replican convenciones originales de evaluación.

El repositorio tiene 16,7 GB y está etiquetado para la tarea de summarization, aunque su función real es la evaluación de fidelidad de resúmenes mediante detección de omisiones. Está orientado a inglés y su licencia es específica por componente, detallada en un fichero LICENSES.md aparte.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Verificadores cross-encoder sobre DeBERTa-large para MARS-C y B21; backbone LongT5 (tglobal) para el segmentador; MARS-2 con backbone y cabezas auxiliares (no detallado) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin variantes cuantizadas publicadas) |
| Idiomas soportados | inglés (en) |
| Licencia | component-specific (ver LICENSES.md en el repo) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El repositorio contiene varios componentes con arquitecturas distintas. MARS-C y el control B21 son verificadores tipo cross-encoder construidos sobre microsoft/deberta-large-mnli, que puntúan pares (candidato, unidad de información) para estimar la probabilidad de omisión; MARS-C aplica una convención de verificación de un solo logit, mientras que B21 implementa la construcción de hipótesis original y puntuación en tres vías. MARS-2 dispone de seis checkpoints (variantes direct_enabled y full_recovery, cada una con tres semillas en epoch1) que cargan un backbone junto con cabezas auxiliares mediante el módulo mars_v2.dump.

El segmentador de inventario se basa en google/long-t5-tglobal-base y se emplea para construir inventarios de entidades y proposiciones a partir de los textos fuente, con preprocesamiento y decodificación históricos implementados en replay/e5_segmenter.py. El entrenamiento se realizó con semillas fijas (20260906, 20260907, 20260908) para garantizar reproducibilidad bit a bit; no se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron RLHF o DPO. La innovación principal es la trazabilidad: hashes de checkpoints, hashes de entradas y salidas esperadas permiten verificar la reproducción exacta de los resultados publicados.

## Capacidades

- Detección de omisiones: puntúa unidades de información (proposiciones, entidades) frente a un texto candidato; una puntuación mayor indica más evidencia de omisión.
- Verificación de fidelidad de resúmenes: evalúa si un resumen cubre el contenido factual de la fuente.
- Segmentación de inventario: extrae entidades y proposiciones de textos fuente mediante el segmentador LongT5.
- Puntuación multi-semilla: ejecución con tres semillas para análisis de varianza.
- Control de etiquetas de juez: componente B21 para validar la construcción de hipótesis y la puntuación en tres vías.
- Reproducibilidad verificable: comprobación sha256sum de checkpoints y comparación de salidas esperadas.
- No soporta generación de texto libre, tool calling, agentes ni visión; es un sistema de evaluación, no un modelo conversacional.
- Capacidades multilingües: limitadas a inglés.

## Casos de uso

- Evaluación de sistemas de resumen: puntuar resúmenes generados por otros modelos frente a la fuente para cuantificar omisiones de contenido, usando mc_score_units.py con los checkpoints MARS-C.
- Investigación en fidelidad de resúmenes: replicar experimentos publicados sobre RoSE, CNN/DailyMail, XSum y SAMSum con semillas fijas y verificación de hashes.
- Auditoría de pipelines de resumen en producción: integrar el verificador como etapa de control de calidad que marque resúmenes con omisiones por encima de un umbral.
- Construcción de inventarios de proposiciones: usar el segmentador LongT5 para derivar unidades de información de documentos largos antes de la evaluación.
- Validación de metodologías de evaluación: emplear B21 como control para comprobar que las hipótesis de evaluación no introducen sesgo en las puntuaciones.
- Análisis de robustez entre semillas: ejecutar las tres semillas y comparar la dispersión de puntuaciones para estimar la estabilidad del detector.
- Reproducción de resultados académicos: verificar salidas contra reference_scores/ y EXPECTED_OUTPUTS.sha256 para confirmar paridad con la ejecución histórica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona el conjunto de evaluación RoSE y los corpus CNN/DailyMail, XSum y SAMSum como entradas de benchmark, pero no incluye cifras de rendimiento. El único dato numérico concreto es el ejemplo ilustrativo del ferry, con una puntuación de omisión aproximada de 0,997 para la unidad "The fare is five dollars".

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio completo ocupa 16,7 GB, pero cada checkpoint individual es sustancialmente menor. Los verificadores basados en DeBERTa-large requieren del orden de varios GB en fp16.
- GPU recomendadas: no especificadas. El segmentador requiere CUDA para la comparación (replay/e5_segmenter.py se ejecuta en CUDA).
- GPU de consumo: probablemente viable para los verificadores DeBERTa-large en fp16 en GPUs con 8-16 GB; no confirmado en la documentación.
- Opciones de despliegue: scripts Python propios (mc_score_units.py, m31_score_pipeline_all.py, mars_v2.dump, replay/e5_segmenter.py) sobre transformers; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.
- Dependencia adicional: MARS-2 requiere el modelo de spaCy en_core_web_sm.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MARS-omission-checkpoints | Verificador de omisiones y segmentador | no disponible | no disponible | component-specific | Hugging Face |
| microsoft/deberta-large-mnli | Clasificador NLI (base de MARS-C) | ~435 M | 512 | MIT | Hugging Face |
| google/long-t5-tglobal-base | Seq2seq de contexto largo (base del segmentador) | ~248 M | 16 384 | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre MARS y alternativas de detección de omisiones en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no debe emplearse para resumen, chat ni generación de texto.
- Solo inglés: no hay soporte multilingüe documentado.
- Licencia component-specific: es imprescindible revisar LICENSES.md antes de cualquier uso comercial; los términos pueden variar entre componentes.
- Reproducibilidad condicionada: la reproducción a nivel de byte exige entradas idénticas (INPUTS.sha256) y no basta con descargar el benchmark; los shards de proposiciones e inventarios congelados no están incluidos en la descarga del benchmark.
- Datos omitidos deliberadamente: el release excluye el texto original de los benchmarks y las respuestas individuales de los anotadores.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las puntuaciones del verificador son probabilísticas y pueden producir falsos positivos o negativos según el umbral.
- Dependencia de versiones: el comportamiento depende de versiones históricas de software y plataforma registradas en environment/; desviaciones pueden romper la paridad de resultados.
- Uso previsto: investigación y evaluación; no hay evidencia de validación en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Glazkov/MARS-omission-checkpoints
- Licencias por componente: https://huggingface.co/Glazkov/MARS-omission-checkpoints/blob/main/LICENSES.md
- Paquete de evaluación MARS: https://github.com/Glazkoff/mars
- Repositorio RoSE: https://github.com/Yale-LILY/ROSE
- Modelo base del segmentador: https://huggingface.co/google/long-t5-tglobal-base
- Modelo base de los verificadores: https://huggingface.co/microsoft/deberta-large-mnli
