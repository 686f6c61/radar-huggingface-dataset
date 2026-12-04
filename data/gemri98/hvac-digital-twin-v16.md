# GeMri98/hvac-digital-twin-v16

## Resumen

HVAC digital twin diagnostics v16 es un adaptador LoRA derivado de Qwen2.5-3B-Instruct, publicado por GeMri98, orientado a la deteccion y clasificacion de fallos en sistemas de climatizacion (HVAC) sobre un gemelo digital simulado. El modelo convierte una jornada simulada en una de 16 clases conjuntas de fallo y severidad, apoyandose en 17 valores residuales de ingenieria generados por un gemelo digital upstream. No es un asistente conversacional de HVAC ni un controlador de edificios, sino un clasificador restringido de investigacion.

El repositorio combina tres semillas de adaptadores LoRA (7, 19 y 41) entrenados sobre Qwen2.5-3B-Instruct, un control con entrada cruda, cuatro baselines de arboles (gradient boosting y extra trees), modelos de referencia, calibracion y evidencia numerica reproducible. El sistema seleccionado en desarrollo no es el LLM, sino un gradient boosting (`gbm_v15_features`) con un 69,94% de exactitud conjunta; el mejor adaptador LLM (semilla 19) alcanza un 61,76%. El adaptador raiz no es un modelo fusionado: requiere descargar los pesos base por separado.

La relevancia es metodologica: el autor publica resultados negativos y controles fallidos (el control con entrada cruda solo acierta un 27,53%), documenta intervalos de confianza por bootstrap de semanas meteorologicas y advierte de que el conjunto de test se reutilizo tras la version v15. Es un ejemplo de ficha de investigacion con trazabilidad, aunque con rendimiento modesto y sin validacion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-3B-Instruct |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Qwen2.5-3B-Instruct tiene 3B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | qwen-research (Qwen Research License Agreement, licenciante Alibaba Cloud) |
| Formato de pesos | safetensors (adaptadores PEFT), joblib (modelos de arboles) |

## Arquitectura y entrenamiento

El componente LLM es un adaptador LoRA de bajo rango sobre Qwen2.5-3B-Instruct, un transformer decoder-only de 3.000 millones de parametros. El adaptador se entrena para mapear una representacion de jornada simulada (incluyendo `log_2h` y 17 residuales upstream definidos en `ENGINEERING_SPEC.md`) a una de 16 clases conjuntas de fallo y severidad. Se entrenaron tres semillas condicionadas por gemelo digital (7, 19 y 41) y un control con entrada cruda (semilla 7), ademas de cuatro baselines tabulares de gradient boosting y extra trees, modelos de referencia y capas de calibracion de probabilidad y de decision.

Los datos proceden del dataset `GeMri98/hvac-fdd-bench`, con particiones de ajuste (544 dias), desarrollo (160), calibracion de probabilidad (208) y calibracion de decision (160). El conjunto de test consta de 672 dias simulados: 192 sanos y 480 con fallo, repartidos en cinco familias de fallo (96 dias cada una, 32 por severidad) y nueve clusters de semana meteorologica. No se documenta el numero de tokens de entrenamiento ni el uso de RLHF o DPO. El autor senala que el entrenamiento mas prolongado no se ha probado y que la comparacion gemelo/entrada cruda no aisla un efecto causal limpio.

## Capacidades

- Clasificacion de jornadas simuladas de HVAC en 16 clases conjuntas de fallo y severidad.
- Deteccion de fallos con baja tasa de falsas alarmas en el sistema seleccionado (1,04%, 2 de 192 dias sanos).
- Diagnostico condicionado por residuales de ingenieria de un gemelo digital upstream.
- Replay de evidencia mediante consola HTML (`Engineer_Console.html`) sobre ficheros JSONL guardados; el visor no ejecuta inferencia.
- Inferencia reproducible mediante `inference.py` sobre artefactos versionados.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles.
- No es un asistente conversacional ni un controlador de edificios.

## Casos de uso

- Investigacion en deteccion y diagnostico de fallos (FDD) en HVAC: permite reproducir el pipeline completo (residuales upstream, clasificador GBM y adaptadores LLM) sobre el benchmark `hvac-fdd-bench` para comparar familias de modelos bajo un protocolo comun.
- Evaluacion de baselines tabulares frente a LLM: el repositorio incluye gradient boosting, extra trees y tres semillas LoRA, lo que facilita estudiar cuando un LLM aporta valor frente a un modelo de arboles con caracteristicas de ingenieria.
- Analisis de calibracion y cobertura: los conjuntos de calibracion de probabilidad y decision permiten investigar la fiabilidad de intervalos y conjuntos de prediccion (cobertura nominal del 90% frente al 84,52% observado).
- Replay forense de diagnosticos: la consola de evidencia permite cargar `engineering_evidence_console.jsonl` y revisar diagnostico a diagnostico con los residuales asociados, util en auditoria de resultados de investigacion.
- Prototipado de gemelos digitales de edificios: sirve como referencia para disenar la interfaz entre un gemelo simulado y un clasificador de fallos, sin pretension de control en lazo cerrado.
- Docencia y revision metodologica: los controles fallidos y los resultados negativos publicados sirven como caso de estudio sobre evaluacion honesta, intervalos por bootstrap y riesgo de reutilizar conjuntos de test.

## Benchmarks y rendimiento

Evaluacion sobre 672 dias simulados (192 sanos, 480 con fallo), intervalos de confianza al 95% por bootstrap de clusters de semana meteorologica (2.000 remuestreos, semilla 31).

| Sistema | Exactitud conjunta [IC 95%] | Falsas alarmas | Dias con fallo detectados |
|---|---|---|---|
| gbm_v15_features (seleccionado) | 69,94% [57,89; 82,78] | 1,04% (2/192) | 74,58% (358/480) |
| hybrid (peso LLM 0) | 69,94% [57,89; 82,78] | 1,04% (2/192) | 74,58% (358/480) |
| gbm_engineered (post-hoc) | 71,73% [60,86; 83,48] | 8,33% (16/192) | 87,29% (419/480) |
| extratrees_engineered | 71,88% [63,24; 81,25] | 13,54% (26/192) | 83,54% (401/480) |
| gbm_no_upstream | 55,21% [46,11; 66,03] | 23,44% (45/192) | 63,75% (306/480) |
| twin_s19 (adaptador raiz) | 61,76% [47,36; 77,51] | 2,08% (4/192) | 75,21% (361/480) |
| twin_s41 | 57,44% [42,78; 75,00] | 3,12% (6/192) | 72,29% (347/480) |
| twin_s7 | 46,88% [29,17; 68,34] | 1,56% (3/192) | 55,00% (264/480) |
| twin_ensemble | 49,26% [32,12; 70,04] | 1,56% (3/192) | 52,71% (253/480) |
| raw_s7 (control fallido) | 27,53% [6,09; 55,69] | 5,73% (11/192) | 13,54% (65/480) |

El autor indica que la mejora del GBM con caracteristicas de ingenieria frente al seleccionado (+1,79 puntos porcentuales, intervalo pareado [-0,89; +5,06]) no esta establecida, y que la tasa poblacional de falsas alarmas por debajo del 10% tampoco se confirma (Wilson [5,19%; 13,11%]). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el adaptador LLM: no disponible en la model card; el modelo base Qwen2.5-3B-Instruct en precision completa requiere aproximadamente 6-7 GB de VRAM, y en cuantizacion de 4 bits alrededor de 2-3 GB (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: no especificadas por el autor. Para el modelo base de 3B, una RTX 4090 o una A10 basta en precision completa; una A100 o H100 no es necesaria para este tamano.
- Cabe en GPU de consumo: si, el modelo base de 3B cabe en tarjetas de 8 GB o mas en cuantizacion, aunque el autor no publica requisitos especificos.
- Opciones de despliegue: el repositorio proporciona `inference.py` y artefactos joblib; el autor no documenta integracion con vLLM, llama.cpp, Ollama ni TGI. La consola HTML solo reproduce evidencia guardada, no ejecuta inferencia.
- Latencia y throughput: no disponibles. El autor senala que la paridad GPU local del LLM no se ha ejercitado y que queda pendiente la validacion de dependencias y contenedores especificos de hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HVAC digital twin v16 (este) | LoRA sobre 3B | no disponible | Clasificacion FDD en HVAC simulado | qwen-research (solo investigacion) | Hugging Face, 0 descargas |
| Qwen2.5-3B-Instruct | 3B | 32.768 tokens (modelo base) | LLM generalista | Apache-2.0 | Hugging Face |
| gbm_engineered (baseline del propio repo) | no aplica (arboles) | no aplica | Clasificacion tabular FDD | no disponible | Incluido en el repositorio |

La comparacion con otros modelos especializados en FDD de HVAC no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo para investigacion: los adaptadores y el tokenizer derivan de Qwen2.5-3B-Instruct bajo la Qwen Research License Agreement; el uso comercial requiere licencia separada de Alibaba Cloud. El autor no describe los adaptadores como codigo abierto.
- Prototipo de simulacion no listo para produccion: no es un asistente conversacional validado ni un controlador de edificios.
- El sistema seleccionado es un GBM, no el adaptador LLM; cargar el adaptador raiz no carga el GBM seleccionado.
- Requiere los 17 residuales upstream del gemelo digital publicado; no acepta lecturas arbitrarias de BMS.
- El conjunto de test se reutilizo tras la version v15: la evaluacion es exploratoria, no una validacion externa intacta.
- Rendimiento modesto: exactitud conjunta del 61,76% en el mejor adaptador LLM y del 69,94% en el sistema seleccionado.
- El control con entrada cruda fallo (27,53%), y la comparacion gemelo/entrada cruda no aisla un efecto causal limpio.
- El ensemble calibrado (49,26%) rinde peor que la media de semillas individuales; la agregacion y calibracion requieren mas estudio.
- La cobertura de los conjuntos de prediccion nominales al 90% es del 84,52% en test, por lo que no se garantiza cobertura estacional.
- Riesgo de alucinacion y sesgos: no evaluados en la model card; al tratarse de un clasificador restringido, el riesgo principal es la clasificacion erronea silenciosa, no la generacion libre.
- Solo idioma ingles.
- Cargar unicamente ficheros joblib de confianza.
- Queda pendiente la validacion de dependencias y contenedores especificos de hardware.

## Enlaces

- Hugging Face: https://huggingface.co/GeMri98/hvac-digital-twin-v16
- Dataset de benchmark: https://huggingface.co/datasets/GeMri98/hvac-fdd-bench
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
