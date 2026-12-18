# hauchieh/truthlens-models

## Resumen

TruthLens models (archive mirror) es un repositorio de Hugging Face mantenido por el usuario hauchieh que actúa como espejo de archivo de modelos de detección de texto generado por IA (ai-detection) en formato ONNX INT8. El repositorio no contiene modelos entrenados por el autor, sino exportaciones sin modificar de dos modelos upstream con licencia Apache-2.0, seleccionados específicamente porque permiten redistribución comercial.

El repositorio incluye dos artefactos: un detector de contenido generado por IA en chino (`aigc_detector_zhv3_int8.onnx`), derivado de `yuchuantian/AIGC_detector_zhv3`, y un modelo de cálculo de perplejidad basado en Qwen2.5-0.5B (`qwen05b_ppl_int8.onnx`), exportado vía onnx-community y sin fine-tuning. Ambos se distribuyen en cuantización INT8 con sus tokenizadores correspondientes en JSON.

Es relevante ahora porque el 5 de diciembre de 2026 el autor retiró los detectores entrenados con HC3 (`mbert_detector_*`, `adversarial_*`, `truthlens_zh_detector_*`) al detectar que sus datos de entrenamiento (HC3, NLPCC-2025) no permitían redistribución comercial y que la etiqueta Apache-2.0 previa era incorrecta. Este repositorio queda como el subconjunto legalmente redistribuible, orientado a la aplicación TruthLens, que descarga sus modelos desde el repositorio de GitHub `hauchiehlin-ops/TruthLens-models`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (clasificador de texto tipo transformer para detección AIGC; modelo causal Qwen2.5-0.5B para perplejidad) |
| Parametros totales | No disponible (el repo ocupa 0.6 GB en total; Qwen2.5-0.5B tiene ~0.5B parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (ONNX) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (+ tokenizer.json) |

## Arquitectura y entrenamiento

El repositorio agrupa dos modelos distintos. El primero, `aigc_detector_zhv3_int8.onnx`, es una exportación INT8 ONNX del modelo `yuchuantian/AIGC_detector_zhv3`, un clasificador de texto en chino orientado a distinguir contenido generado por IA de contenido humano. El segundo, `qwen05b_ppl_int8.onnx`, es una exportación INT8 ONNX de `Qwen/Qwen2.5-0.5B` realizada por onnx-community, sin fine-tuning, que se utiliza para calcular perplejidad como señal auxiliar de detección.

No se proporcionan datos sobre el número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO en ninguno de los dos modelos upstream. La model card indica explícitamente que las exportaciones son "unmodified INT8 ONNX exports" de los modelos Apache-2.0 originales, por lo que las innovaciones técnicas corresponden a los modelos upstream y no al repositorio en sí.

## Capacidades

- Clasificación de texto para detección de contenido generado por IA (etiqueta `text-classification`, tag `ai-detection`).
- Detección especializada en chino mediante `aigc_detector_zhv3_int8.onnx`.
- Cálculo de perplejidad sobre texto mediante el modelo Qwen2.5-0.5B exportado, útil como señal complementaria en pipelines de detección.
- Inferencia en formato ONNX, lo que permite despliegue con ONNX Runtime sin dependencias de framework de deep learning completo.
- Soporte de idiomas inglés y chino según los tags del repositorio.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Detección de ensayos o trabajos académicos generados por IA en chino: el modelo `aigc_detector_zhv3_int8.onnx` puede clasificar textos enviados por estudiantes o autores y devolver una puntuación de probabilidad de generación por IA, integrándose en flujos de revisión editorial o académica.
- Moderación de contenido en plataformas de publicación: el clasificador puede ejecutarse en servidor con ONNX Runtime para marcar artículos o comentarios sospechosos de ser generados automáticamente antes de su publicación.
- Pipeline de detección combinada: el modelo de perplejidad basado en Qwen2.5-0.5B permite calcular la perplejidad de un texto y combinarla con la salida del clasificador para reducir falsos positivos en la detección.
- Aplicación de escritorio o móvil TruthLens: el repositorio sirve como fuente de modelos redistribuibles para la app TruthLens, que descarga los pesos desde `hauchiehlin-ops/TruthLens-models` y los ejecuta localmente con ONNX.
- Auditoría de contenido en entornos con restricciones de licencia: al ser exportaciones de modelos Apache-2.0, pueden integrarse en productos comerciales sin necesidad de revisar licencias de datasets como HC3 o NLPCC-2025.
- Investigación en detección AIGC: como baseline reproducible en formato ONNX INT8 para comparar técnicas de detección en inglés y chino sin depender de pesos con licencias restrictivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio completo ocupa 0.6 GB, por lo que ambos modelos INT8 caben holgadamente en menos de 1 GB de memoria.
- GPU recomendadas: no disponible; al ser modelos ONNX INT8 de pequeño tamaño, pueden ejecutarse en CPU o en GPUs consumer.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 1-2 GB de VRAM, aunque no se documentan requisitos oficiales.
- Opciones de despliegue: ONNX Runtime (formato nativo del repositorio); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TruthLens models (este repo) | No disponible (~0.5B para el modelo de perplejidad) | No disponible | No disponible | Apache-2.0 | Hugging Face (espejo) |
| yuchuantian/AIGC_detector_zhv3 | No disponible | No disponible | No disponible | Apache-2.0 | Hugging Face (upstream) |
| Qwen/Qwen2.5-0.5B | ~0.5B | No disponible | No disponible | Apache-2.0 | Hugging Face (upstream) |

Los modelos comparables directos son los propios upstream de los que derivan las exportaciones; no se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de detección AIGC.

## Limitaciones y advertencias

- El repositorio es un espejo de archivo, no un modelo entrenado por el autor; las capacidades y limitaciones dependen íntegramente de los modelos upstream.
- Los detectores entrenados con HC3 y NLPCC-2025 fueron retirados por restricciones de licencia; no deben usarse versiones anteriores con etiqueta Apache-2.0 incorrecta en producción comercial.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Limitaciones de idioma: solo inglés y chino según los tags; no se garantiza funcionamiento en castellano.
- La detección de contenido generado por IA es intrínsecamente propensa a falsos positivos y falsos negativos; no se documentan métricas de precisión o recall.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero debe verificarse que los modelos upstream mantengan esa licencia en el momento de la redistribución.
- El modelo de perplejidad es Qwen2.5-0.5B sin fine-tuning; su uso como detector es una señal auxiliar, no un clasificador entrenado para esa tarea.
- La aplicación TruthLens descarga modelos desde GitHub, no desde este repositorio de Hugging Face; verificar la fuente antes de integrar.

## Enlaces

- Hugging Face: https://huggingface.co/hauchieh/truthlens-models
- Upstream detector chino: https://huggingface.co/yuchuantian/AIGC_detector_zhv3
- Upstream Qwen2.5-0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio de la app TruthLens: https://github.com/hauchiehlin-ops/TruthLens-models
