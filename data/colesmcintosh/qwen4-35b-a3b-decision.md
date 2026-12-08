# colesmcintosh/Qwen4-35B-A3B-Decision

## Resumen

Qwen4-35B-A3B-Decision es un adaptador LoRA publicado por el desarrollador independiente colesmcintosh sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos por token, con Per-Layer Embeddings y una combinacion hibrida de Gated DeltaNet y atencion dispersa. El adaptador no esta orientado a la generacion de texto libre, sino a lo que el autor denomina "modelo de decision": en lugar de producir cadenas de razonamiento en prosa o JSON fragil, emite distribuciones de probabilidad calibradas en un unico pase forward para tres primitivas nativas de Hugging Face `pipeline("decision")`: verificacion binaria (`noul`), enrutamiento categorico o seleccion de herramienta (`choice`) y puntuacion ordinal (`score`).

El modelo resuelve un problema concreto de ingenieria: convertir tareas de decision (verificar si una afirmacion es cierta, enrutar una peticion a la herramienta correcta, asignar una puntuacion ordinal o abstenerse) en salidas probabilisticas calibradas y de baja latencia, en lugar de depender de la generacion autoregresiva de texto y su posterior parseo. El autor reporta una latencia p50 de 128,5 ms en GPU para el adaptador liberado, con una puntuacion media autoevaluada de 74,92 sobre tres benchmarks publicos (EvalSafe-O*NET, When2Call y HLE-MultiChoice, 10.513 decisiones).

La relevancia actual radica en su enfoque de "system-one": decisiones rapidas y calibradas, con una temperatura de calibracion OOD por primitiva (`T = {"noul": 1.0, "choice": 1.15, "score": 1.0}`). El repositorio incluye el "soup" exacto de tres etapas de LoRA con r=96 (439 MiB) y el fichero `decision.json` de calibracion, cargable con `peft` y `transformers` estandar. La licencia es Apache 2.0 y el modelo base es de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE sobre Qwen4-35B-A3B: transformer con Per-Layer Embeddings y atencion hibrida Gated DeltaNet + atencion dispersa; adaptador LoRA (r=96) |
| Parametros totales | 35.000 millones (modelo base); adaptador LoRA de 439 MiB |
| Parametros activos | 3.000 millones (modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en (ingles, segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA: `adapter_model.safetensors` + `decision.json`) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen4-35B-A3B, un modelo MoE con 35.000 millones de parametros totales y 3.000 millones activos, que combina Per-Layer Embeddings con una atencion hibrida de Gated DeltaNet y atencion dispersa. El adaptador en si es un LoRA de rango 96 consolidado como "soup" exacto de tres etapas de entrenamiento (Stage 1 `v1_cal`, Stage 2 `v2_cal`, Stage 3 `v3_cal`), con 439 MiB de pesos. La salida no es texto generado token a token, sino una distribucion de probabilidad calibrada sobre las opciones de cada primitiva, obtenida en un unico pase forward.

El entrenamiento utiliza varios conjuntos de datos: LocalLLaMA/typed-decisions, tasksource/tasksource-jev-typed-decisions, nvidia/When2Call, m-a-p/SuperGPQA y TIGER-Lab/MMLU-Pro. La calibracion es un componente central: se aplica una temperatura de calibracion out-of-distribution por primitiva (`T = {"noul": 1.0, "choice": 1.15, "score": 1.0}`) almacenada en `decision.json`, que ajusta las probabilidades emitidas. La evaluacion se realiza con separacion estricta entre entrenamiento y test (zero train/test overlap) sobre los tres benchmarks publicos. El autor publica el codigo completo de entrenamiento, evaluacion, calibracion y reproduccion de benchmarks en el repositorio de GitHub asociado.

## Capacidades

- Verificacion binaria calibrada (`noul`): emite una distribucion de probabilidad sobre Yes/No para una afirmacion dada.
- Enrutamiento categorico calibrado (`choice`): selecciona entre opciones etiquetadas de A a Z o de a a z, incluyendo la posibilidad de abstenerse.
- Puntuacion ordinal calibrada (`score`): asigna una puntuacion ordinal de A a Z con valor esperado y confianza.
- Salida de probabilidades calibradas en un unico pase forward, sin generacion de prosa ni parseo de JSON.
- Seleccion de herramientas (tool selection) mediante la primitiva `choice`.
- Abtencion explicita: la primitiva `choice` permite declinar responder (el autor reporta una tasa de declinacion del 96,66% en HLE-MultiChoice).
- Evaluacion de calibracion: el autor reporta ECE (Expected Calibration Error) de 0,0104 en EvalSafe-O*NET y 0,0132 en When2Call.
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio ni modo "thinking" en la informacion disponible.

## Casos de uso

- Verificacion de hechos en pipelines de moderacion o control de calidad: la primitiva `noul` permite comprobar si una afirmacion es cierta con una probabilidad calibrada, lo que facilita fijar umbrales de aceptacion y derivar casos dudosos a revision humana.
- Enrutamiento de peticiones a herramientas o APIs: la primitiva `choice` selecciona la herramienta adecuada entre un conjunto etiquetado, con probabilidades calibradas que permiten detectar casos de baja confianza y aplicar fallback.
- Atencion al cliente automatizada: el modelo puede decidir si una consulta debe responderse directamente, escalarse a un agente humano o derivarse a un departamento concreto, usando la calibracion para gestionar la incertidumbre.
- Clasificacion ordinal de contenido: la primitiva `score` asigna puntuaciones ordinales (por ejemplo, severidad de un incidente o calidad de una respuesta) con valor esperado y confianza, util en triaje automatizado.
- Filtrado y abstencion en sistemas RAG: el modelo puede decidir si la evidencia recuperada es suficiente para responder o si conviene abstenerse, reduciendo alucinaciones en produccion.
- Evaluacion automatica de respuestas de otros modelos: la verificacion binaria y la puntuacion ordinal permiten construir un juez ligero y calibrado para comparar salidas, con latencias de ~130 ms por decision en GPU.
- Enrutamiento de bajo coste en agentes multi-paso: al ser un modelo "system-one" de decision rapida, puede insertarse como primer filtro antes de invocar un LLM mayor, reduciendo coste y latencia en pipelines de agentes.

## Benchmarks y rendimiento

Resultados declarados por el autor (autoevaluados, `verified: false`) sobre el adaptador liberado (r=96 soup, choice T=1.15, 10.513 decisiones):

| Metrica | Valor |
|---|---|
| Media de 3 benchmarks publicos (decision_score) | 74,92 |
| Brier score de 3 benchmarks (menor es mejor) | 0,1028 |
| EvalSafe-O*NET (n=6.581, ECE 0,0104) | 87,44 |
| When2Call (n=3.423, ECE 0,0132) | 93,71 |
| HLE-MultiChoice (n=509, NHR 97,04%, ECE 0,4527, decline 96,66%) | 49,88 |

Progresion de entrenamiento y comparacion con el modelo base (evaluacion autoevaluada):

| Modelo | Tipo | EvalSafe-O*NET | When2Call | HLE-MC | Media 3 benchmarks | Brier (menor es mejor) | Latencia p50 |
|---|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Decision r=96 soup (completo, 10.513) | Decision nativo HF | 87,44 | 93,71 | 49,88 | 74,92 | 0,1028 | 128,5 ms |
| Stage 3 (`v3_cal`, fast 1.484) | Decision nativo HF | 84,94 | 95,20 | 50,05 | 74,42 | 0,1065 | 109,4 ms |
| Stage 1 (`v1_cal`, fast 1.484) | Decision nativo HF | 86,33 | 93,34 | 47,26 | 73,43 | 0,1217 | 116,1 ms |
| Base Qwen/Qwen4-35B-A3B (zero-shot, fast 1.484) | MoE base | 80,06 | 69,12 | 34,15 | 60,11 | 0,3099 | 110,5 ms |

El autor cita tambien sub-puntuaciones publicadas por Artificial Analysis (no recalculadas en el repositorio) para modelos comparables:

| Modelo | Tipo | EvalSafe-O*NET | When2Call | HLE-MC | Renormalizacion 3 de 6 | Latencia reportada |
|---|---|---|---|---|---|---|
| baseten/bison-1 (publicado AA) | Decision (31B) | 93,5 | 98,4 | 50,8 | 78,71 | 154 ms |
| liquid/d1.3-ultra (publicado AA) | Decision | 89,7 | 97,0 | 48,3 | 76,00 | 191 ms |
| Claude Haiku 5.5 (Max) (publicado AA) | LLM frontier | 90,6 | 84,3 | 54,9 | 75,64 | 32.300 ms |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. El adaptador LoRA ocupa 439 MiB, pero requiere cargar el modelo base Qwen4-35B-A3B (35.000 millones de parametros totales), cuyo requisito de VRAM depende de la cuantizacion elegida.
- GPU recomendadas: no disponible en la informacion proporcionada. El autor reporta latencias p50 de ~110-130 ms en GPU sin especificar el modelo de GPU utilizado.
- Ajuste en GPU de consumo: no disponible. Con 35.000 millones de parametros totales, el modelo base completo no cabe en GPU de consumo sin cuantizacion; la viabilidad en tarjetas como RTX 4090 depende de la cuantizacion, dato no proporcionado.
- Opciones de despliegue: carga mediante `peft` y `transformers` con `pipeline("decision")`; el autor menciona el codigo de evaluacion `eval_qwen4_decision.py`. No se documentan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: latencia p50 de 128,5 ms por decision para el adaptador liberado (10.513 decisiones); 109,4 ms para Stage 3 en la porcion rapida de 1.484 decisiones. No se reporta throughput.

## Comparativa con modelos similares

Comparacion con los modelos citados por el autor a partir de sub-puntuaciones publicadas por Artificial Analysis (no recalculadas en este repositorio):

| Modelo | Parametros | Tipo | Media 3 benchmarks (renormalizada) | Latencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Decision | 35B totales / 3B activos | Decision nativo HF (LoRA) | 74,92 (autoevaluado) | 128,5 ms | apache-2.0 | Hugging Face |
| baseten/bison-1 | 31B | Decision | 78,71 (publicado AA) | 154 ms | no disponible | no disponible |
| liquid/d1.3-ultra | no disponible | Decision | 76,00 (publicado AA) | 191 ms | no disponible | no disponible |
| Claude Haiku 5.5 (Max) | no disponible | LLM frontier | 75,64 (publicado AA) | 32.300 ms | propietaria | API comercial |

Nota: las cifras de los modelos comparables proceden de Artificial Analysis y no son directamente equivalentes a la media autoevaluada de 74,92 del modelo del autor, que se calcula sobre los tres benchmarks publicos con una renormalizacion distinta. El autor senala que la Decision Index oficial es una puntuacion separada de seis benchmarks.

## Limitaciones y advertencias

- Resultados autoevaluados: todas las metricas del model-index estan marcadas como `verified: false`; el autor indica que la media de 74,92 es una autoevaluacion sobre tres benchmarks publicos y no la Decision Index oficial de seis benchmarks.
- Rendimiento bajo en HLE-MultiChoice: 49,88 de decision_score con ECE de 0,4527, muy por encima de los otros benchmarks, lo que indica una calibracion deficiente en ese conjunto; la tasa de declinacion del 96,66% sugiere que el modelo evita responder en la mayoria de los casos.
- Idiomas: la model card solo declara ingles; no se documenta soporte multilingue.
- Longitud de contexto: no disponible en la informacion proporcionada.
- Ambito restringido: el modelo esta disenado para tareas de decision (verificacion binaria, eleccion categorica, puntuacion ordinal), no para generacion de texto libre; usarlo fuera de ese ambito no esta soportado por la documentacion.
- Dependencia del modelo base: requiere cargar Qwen4-35B-A3B, con el coste de VRAM e infraestructura asociado a un modelo de 35.000 millones de parametros totales.
- Licencia Apache 2.0: permite uso comercial, pero el autor no detalla restricciones adicionales ni condiciones de atribucion mas alla de la licencia.
- Riesgo de alucinacion: no evaluado de forma directa en la informacion disponible; la calibracion reportada (ECE bajo en dos de los tres benchmarks) mitiga pero no elimina el riesgo de decisiones erroneas con alta confianza.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Repositorio con pocas descargas (63) y un solo "like" en el momento de la consulta, lo que limita la validacion independiente de los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/colesmcintosh/Qwen4-35B-A3B-Decision
- Repositorio de codigo (entrenamiento, evaluacion, calibracion): https://github.com/colesmcintosh/qwen4-35b-a3b-decision
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset LocalLLaMA/typed-decisions: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Dataset tasksource/tasksource-jev-typed-decisions: https://huggingface.co/datasets/tasksource/tasksource-jev-typed-decisions
- Dataset nvidia/When2Call: https://huggingface.co/datasets/nvidia/When2Call
- Dataset m-a-p/SuperGPQA: https://huggingface.co/datasets/m-a-p/SuperGPQA
- Dataset TIGER-Lab/MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
