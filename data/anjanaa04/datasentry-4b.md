# anjanaa04/datasentry-4b

## Resumen

DataSentry-4B es un adaptador LoRA sobre el modelo base Qwen/Qwen3-4B-Base, desarrollado por el usuario anjanaa04 para la Adaption Adaptive Intelligence Challenge. Su proposito es el diagnostico y la remediacion de problemas de calidad de datos tabulares: recibe un perfil JSON de un lote de datos (estadisticas y anomalias detectadas) y devuelve un unico objeto JSON con la clase de problema, una hipotesis de causa raiz, una valoracion de severidad, una remediacion recomendada, el impacto esperado de esa remediacion (calidad antes, calidad despues, delta y riesgo) y un paso de validacion.

El modelo se entrenó mediante SFT con LoRA (r=16, alpha=32) sobre 1.800 ejemplos sinteticos, con etiquetas medidas de forma determinista en pandas en lugar de generadas por un LLM. Incluye casos deliberadamente benignos en los que la respuesta correcta es no hacer nada, lo que permite evaluar si el modelo evita danar datos validos. Es relevante ahora porque demuestra una via de especializacion de modelos pequenos (4B) para tareas estructuradas de ingenieria de datos con metricas verificables, aunque su alcance es de prototipo de investigacion sobre un unico esquema de tabla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B-Base) con adaptador LoRA (r=16, alpha=32, dropout 0, todas las capas de proyeccion de atencion y MLP) |
| Parametros totales | No disponible (modelo base Qwen3-4B-Base de 4B; el adaptador LoRA anade parametros no especificados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (segun metadatos de la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen/Qwen3-4B-Base, un transformer de 4.000 millones de parametros. El entrenamiento se realizo mediante SFT con LoRA (r=16, alpha=32, dropout 0) aplicado a todas las capas de proyeccion de atencion y MLP, durante 5 epocas con tasa de aprendizaje 5e-5 (coseno, 5% de warmup), calculando la perdida solo sobre las completions y sobre 1.800 ejemplos de entrenamiento. Se utilizo la plataforma Adaption AutoScientist (Tiny AutoScientist, para modelos por debajo de 10B). La perdida de entrenamiento descendio de aproximadamente 2,0 a 0,2, con una perdida de validacion final de 0,200.

La innovacion principal esta en la generacion de datos: las etiquetas no las escribio un LLM, sino que `generate.py` construye una tabla sintetica, inyecta un fallo conocido, aplica en pandas cada correccion candidata y mide la calidad real de cada tabla reparada frente a la tabla limpia. Esto proporciona ground truth para la mejor correccion y para el impacto esperado. El conjunto cubre 11 escenarios en 6 clases de problema (datos faltantes, duplicados, valores atipicos, drift, violaciones de esquema y corrupcion), con 1.800 ejemplos de entrenamiento y 220 de test, con semillas disjuntas y deduplicados frente a entrenamiento. El autor documenta tambien un hallazgo relevante: el paso de "enhancement" automatico de Adaption reescribio las completions y degradó las etiquetas (solo el 5% de `root_cause_type` quedo intacto y el 72% de las completions se envolvieron en bloques de codigo markdown, rompiendo la salida JSON).

## Capacidades

- Generacion de salida JSON estructurada con un unico objeto: `problem_class`, `root_cause_type`, `root_cause`, `severity`, `remediation` (`strategy`, `column`, `params`), `expected_impact` (`quality_before`, `quality_after`, `delta`, `risk`) y `validation`.
- Clasificacion de problemas de calidad de datos en 6 clases: datos faltantes, duplicados, valores atipicos, drift, violaciones de esquema y corrupcion.
- Diagnostico de causa raiz y propuesta de remediacion concreta (por ejemplo `keep_last_by_key`).
- Estimacion cuantitativa del impacto de la remediacion (calidad antes y despues, delta) y del riesgo asociado.
- Deteccion de casos benignos en los que la accion correcta es no modificar los datos (outliers legitimos de cola pesada, transacciones repetidas legitimas, drift genuino).
- Capacidades de tool calling, agentes, razonamiento multi-paso general, vision o audio: no disponibles; el modelo esta especializado en la tarea descrita.

## Casos de uso

- Auditoria de lotes de datos en pipelines ETL: el modelo recibe el perfil JSON de un lote y devuelve una remediacion concreta con su impacto estimado, lo que permite priorizar que lotes requieren intervencion manual antes de que lleguen a un almacen.
- Triage automatizado de alertas de calidad: en lugar de revisar manualmente cada anomalia detectada por un sistema de monitorizacion, el modelo clasifica el problema, asigna severidad y propone un paso de validacion.
- Generacion de informes de calidad de datos: la salida JSON es directamente consumible por un panel o un sistema de ticketing para documentar causa raiz, riesgo y validacion de cada incidencia.
- Prototipado de asistentes de limpieza de datos: como componente de un asistente interno que sugiere correcciones en pandas sobre tablas perfiladas, siempre con revision humana antes de aplicar cambios.
- Evaluacion de guardarrailes frente a sobrecorreccion: gracias a los casos benignos incluidos, el modelo sirve como referencia para medir si un sistema de limpieza automatica danaria datos validos.
- Investigacion sobre datos sinteticos con etiquetas medidas: el enfoque de generacion (inyectar fallo, aplicar todas las correcciones y medir calidad real) es reutilizable como metodologia para entrenar otros modelos de tareas estructuradas.
- Base para ajuste fino adicional: al ser un adaptador LoRA sobre Qwen3-4B-Base, puede combinarse o reentrenarse con datos propios de un esquema de tabla concreto.

## Benchmarks y rendimiento

Evaluado con `eval.py` sobre el conjunto de test retenido (n=220), decodificacion greedy y maximo 400 tokens nuevos:

| Metrica | Baseline de reglas | DataSentry-4B |
|---|---|---|
| json_valid | 1.000 | 0.950 |
| problem_class_acc | 0.868 | 0.732 |
| root_cause_acc | 0.600 | 0.650 |
| best_fix_match | 0.327 | 0.614 |
| acceptable_fix | 0.368 | 0.700 |
| harmful_fix_rate (menor es mejor) | 0.318 | 0.023 |
| mean_regret (menor es mejor) | 0.110 | 0.117 |
| impact_mae (menor es mejor) | 0.248 | 0.072 |

Comparacion sobre los primeros 60 prompts de test (mismos prompts para ambos):

| Metrica | Qwen3-4B-Base sin ajustar | DataSentry-4B |
|---|---|---|
| json_valid | 0.883 | 0.950 |
| problem_class_acc | 0.183 | 0.750 |
| root_cause_acc | 0.000 | 0.667 |
| best_fix_match | 0.117 | 0.667 |
| acceptable_fix | 0.150 | 0.717 |
| harmful_fix_rate | 0.000 | 0.033 |
| mean_regret | 0.309 | 0.145 |
| impact_mae | 0.049 | 0.080 |

Tasa de correccion aceptable por escenario (n=220):

| Escenario | Baseline de reglas | DataSentry-4B |
|---|---|---|
| duplicates_conflicting | 0.95 | 1.00 |
| duplicates_exact | 1.00 | 1.00 |
| duplicates_legit | 0.00 | 1.00 |
| drift_unit_change | 1.00 | 0.75 |
| outliers_legit | 0.00 | 0.75 |
| schema_violation | 0.25 | 0.75 |
| missing_systematic | 0.35 | 0.70 |
| missing_random | 0.50 | 0.60 |
| outliers_errors | 0.00 | 0.50 |
| drift_genuine | 0.00 | 0.35 |
| corruption_sentinel | 0.00 | 0.30 |

Notas del autor: el baseline de reglas supera al modelo en precision de clase de problema y en mean_regret, y el 5% de las salidas del modelo ajustado no son JSON valido. La comparacion con el base sin ajustar se hizo solo sobre 60 prompts, por lo que tiene intervalos de confianza amplios. AutoScientist reporto una tasa de victoria de 99 a 1 del modelo adaptado frente al base, pero procede del evaluador propio de Adaption y debe tratarse solo como evidencia de apoyo.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El repositorio ocupa 0,1 GB (solo el adaptador LoRA); la inferencia requiere cargar el modelo base Qwen3-4B-Base, cuyo peso en precision completa (fp16/bf16) ronda los 8 GB, aunque este dato no aparece en la model card.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible de forma explicita; al tratarse de un modelo base de 4B, es plausible en GPUs de consumo con cuantizacion, pero no hay datos confirmados en la informacion.
- Opciones de despliegue: libreria PEFT (segun metadatos); no se indican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DataSentry-4B | 4B (base) + adaptador LoRA | No disponible | acceptable_fix 0.700; harmful_fix_rate 0.023 (n=220) | apache-2.0 | Hugging Face (adaptador PEFT) |
| Qwen3-4B-Base sin ajustar | 4B | No disponible | acceptable_fix 0.150; problem_class_acc 0.183 (n=60) | No disponible en la informacion | Hugging Face (Qwen/Qwen3-4B-Base) |
| Baseline de reglas | No aplica | No aplica | acceptable_fix 0.368; harmful_fix_rate 0.318 (n=220) | No aplica | Incluido en eval.py |

No se han identificado en la informacion proporcionada otros modelos comparables especializados en diagnostico de calidad de datos tabulares.

## Limitaciones y advertencias

- Prototipo de investigacion entrenado exclusivamente con datos sinteticos y un unico esquema de tabla; los resultados no generalizan a datos reales. El autor advierte explicitamente de no aplicar sus recomendaciones sobre datos de produccion sin revision.
- El baseline de reglas supera al modelo en precision de clase de problema (0.868 frente a 0.732) y en mean_regret (0.110 frente a 0.117).
- Un 5% de las salidas del modelo ajustado no son JSON valido, lo que exige validacion y reintentos en cualquier pipeline.
- Areas debiles: corrupcion por valores centinela (0.30 de correccion aceptable), drift genuino (0.35) y valores atipicos erroneos (0.50). En `drift_unit_change` el baseline de reglas supera al modelo (1.00 frente a 0.75).
- La comparacion con el modelo base sin ajustar se realizo solo sobre 60 prompts, con intervalos de confianza amplios.
- Riesgo de alucinacion en la hipotesis de causa raiz y en las cifras de impacto esperado: no hay datos sobre tasas de alucinacion fuera del conjunto de test sintetico.
- El modelo solo soporta ingles segun los metadatos; no se documenta soporte multilingue.
- La tasa de victoria 99 a 1 reportada por AutoScientist procede del evaluador propio de Adaption y no debe tomarse como resultado independiente.
- El proceso de "enhancement" de datos de Adaption degradó las etiquetas en el propio experimento del autor (solo el 5% de `root_cause_type` quedo intacto y el 72% de las completions se envolvieron en bloques markdown), lo que es una advertencia sobre la fiabilidad de pipelines de datos automatizados.
- Licencia apache-2.0: permite uso comercial, pero las limitaciones de generalizacion hacen que el uso en produccion requiera validacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/anjanaa04/datasentry-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
