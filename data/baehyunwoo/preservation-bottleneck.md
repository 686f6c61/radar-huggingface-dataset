# BAEHYUNWOO/preservation-bottleneck

## Resumen

Preservation Bottleneck es un conjunto de artefactos de investigación abiertos (no un modelo de lenguaje en sí) publicado por el usuario BAEHYUNWOO bajo el identificador `BAEHYUNWOO/preservation-bottleneck`. Contiene detectores congelados de "answerability" (saber si una pregunta es respondible dado un contexto), predictores adaptativos de steering y vectores de dirección de activación (activation steering) pensados para intervenir en las capas internas de cuatro modelos base: Llama-3.2-3B-Instruct, Qwen3-4B, Qwen3-8B y Gemma-3-12B-it.

El problema que abordan es la detección y mitigación de respuestas no fundamentadas en tareas de question answering con contexto: mediante sondas lineales entrenadas sobre activaciones y direcciones que empujan la representación hacia estados más "respondibles" o conservadores, se busca que el modelo reconozca cuándo no debe responder. Los artefactos cubren cuatro folds de evaluación: MuSiQue, Natural Questions, RepLiQA y SQuAD 2.0.

Es relevante ahora porque propone un método ligero (sondas congeladas + steering sobre activaciones, sin reentrenar el modelo base) para mejorar la calibración de "answerability" en asistentes de QA documental, y libera los artefactos de forma reproducible. El repositorio pesa 0,1 GB y no distribuye los pesos del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No es un modelo de lenguaje; sondas lineales (joblib) y vectores de dirección sobre activaciones del modelo base. Modelos base soportados: Llama-3.2-3B-Instruct, Qwen3-4B, Qwen3-8B y Gemma-3-12B-it |
| Parámetros totales | No disponible (el repositorio no incluye pesos de modelos base) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible; depende del modelo base y del formato de prompt del workflow |
| Tipos de cuantización | No aplicable |
| Idiomas soportados | No disponibles; dependen de los modelos base y de los datasets (MuSiQue, Natural Questions, RepLiQA, SQuAD 2.0) |
| Licencia | No disponible; la model card indica explícitamente que no se concede licencia con el borrador y que deben revisarse las condiciones del modelo base |
| Formato de pesos | joblib (probes y predictors), CSV (selecciones y pesos), JSON (action grid), NPZ (direcciones de steering y direcciones aleatorias) |

## Arquitectura y entrenamiento

El repositorio no contiene un transformer propio, sino artefactos de investigación congelados. Por cada modelo base hay un directorio con: `detector/frozen_selections.csv` y un `frozen_probe.joblib` por fold; un directorio `adaptive/` con metadatos y checkpoints del predictor seleccionado por fold (en Gemma con nombres específicos `selected_predictors.csv`, `selected_predictor.joblib`, `frozen_penalty_weights.csv` y `action_grid.json`); y `directions/directions.npz` junto con `directions/random_directions.npz`.

El enfoque consiste en sondas de "answerability" entrenadas sobre activaciones del modelo base y direcciones de steering aplicadas en inferencia para modificar el comportamiento. Los cuatro folds retenidos son MuSiQue, Natural Questions, RepLiQA y SQuAD 2.0. Los artefactos dependen de la arquitectura del modelo base, el tokenizador, el formato de prompt y la convención de capa y alcance de tokens; el código del workflow no se detalla en la información disponible. No se reportan en la model card datos de tokens de entrenamiento, composición del dataset, ni uso de RLHF/DPO.

## Capacidades

- Detección de "answerability": estimar, a partir de activaciones, si una pregunta admite respuesta en el contexto dado.
- Steering de activaciones: aplicar direcciones para modular la tendencia del modelo a responder o abstenerse.
- Predicción adaptativa: además de detectores congelados, predictors adaptativos con pesos de penalización y una rejilla de acciones (`action_grid.json` en Gemma).
- Comparativa interna con direcciones aleatorias (`random_directions.npz`) como control.
- Compatibilidad con cuatro modelos base y sus formatos de prompt y tokenización correspondientes.
- No proporciona generación de texto por sí mismo: requiere un modelo base separado.

## Casos de uso

- QA documental con abstención: usar el detector para marcar preguntas no respondibles a partir del contexto y evitar que el modelo base alucine respuestas.
- Evaluación de calibración en sistemas RAG: medir, en los cuatro folds (MuSiQue, Natural Questions, RepLiQA, SQuAD 2.0), la capacidad del sistema de distinguir preguntas respondibles de no respondibles.
- Steering en producción controlada: aplicar la dirección de activación en una capa concreta para sesgar el comportamiento del modelo base hacia la abstención ante baja evidencia.
- Investigación reproducible en interpretabilidad: reutilizar las sondas congeladas y los archivos de selección para replicar experimentos sin reentrenar.
- Ajuste de umbrales de respuesta en asistentes de atención al cliente: combinar el score del detector con reglas de negocio para derivar a un humano cuando no hay base documental.
- Benchmarking interno de modelos base: comparar Llama-3.2-3B, Qwen3-4B, Qwen3-8B y Gemma-3-12B-it con el mismo protocolo de answerability y steering.
- Línea base en investigación de alineación: usar los vectores de dirección como referencia para estudiar efectos de steering en honestidad o seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 0,1 GB; la inferencia requiere cargar el modelo base correspondiente.
- Llama-3.2-3B-Instruct: cabe en GPU de consumo con 6-8 GB de VRAM en cuantización de 4-8 bits (estimación habitual para 3B; no confirmada en la información disponible).
- Qwen3-4B: aproximadamente 8-10 GB en FP16 y 3-5 GB en cuantización de 4 bits (estimación; no disponible en la ficha).
- Qwen3-8B: aproximadamente 16 GB en FP16; requiere cuantización para GPU de consumo de 8-12 GB.
- Gemma-3-12B-it: aproximadamente 24 GB en BF16; GPU profesional recomendada (A100 40GB, H100) o cuantización agresiva en RTX 4090.
- Despliegue: el modelo base puede servirse con vLLM, llama.cpp, Ollama o TGI; los artefactos de sondas y direcciones se cargan desde Python con joblib y NumPy (`allow_pickle=False` para NPZ).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | Preservation Bottleneck | Sondas de answerability genéricas | Fine-tuning de rechazo (p. ej. modelos alineados) |
|---|---|---|---|
| Naturaleza | Artefactos de probes y steering | Requiere reentrenar por modelo | Requiere entrenar pesos del modelo |
| Modelos base | Cuatro (3B-12B) con soporte específico | Variable | Variable |
| Formato | joblib, NPZ, CSV, JSON | Variable | Pesos del modelo |
| Licencia | No disponible en la ficha | Habitualmente abierta | Depende del modelo resultante |
| Reproducibilidad | Alta (folds y selecciones congelados) | Media | Baja (coste de entrenamiento) |

No se dispone de modelos comparables concretos en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de seguridad: los archivos joblib usan serialización de objetos Python y pueden ejecutar código al cargarse; deben usarse solo artefactos verificados en un entorno compatible y aislado. El hash verifica integridad, no seguridad.
- Las matrices de dirección NPZ deben cargarse con `allow_pickle=False`.
- Dependencia estricta del modelo base: arquitectura, tokenizador, formato de prompt, capa y convención de alcance de tokens deben coincidir; no es transferible sin reentrenar o recalibrar.
- Licencia no disponible: la model card indica que el borrador no concede licencia y que deben revisarse las condiciones del modelo base y los permisos de redistribución antes de cualquier uso público o comercial.
- No se distribuyen pesos del modelo base, por lo que su licencia (Llama, Qwen, Gemma) rige su uso.
- La model card se autodescribe como "release candidate privado" y borrador; el estado de madurez y los resultados no están validados públicamente.
- Repositorio con 0 descargas y 0 likes: sin evidencia de uso o validación externa.
- Sesgos conocidos y tasas de alucinación: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/BAEHYUNWOO/preservation-bottleneck
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información proporcionada.
