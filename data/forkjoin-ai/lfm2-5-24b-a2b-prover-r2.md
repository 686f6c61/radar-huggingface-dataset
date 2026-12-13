# forkjoin-ai/lfm2.5-24b-a2b-prover-r2

## Resumen

LFM2.5-24B-A2B prover LoRA r2 es un adaptador LoRA de rango 8 entrenado sobre el modelo base LiquidAI/LFM2.5-24B-A2B, una arquitectura MoE de 24.000 millones de parametros totales con aproximadamente 2.000 millones de parametros activos. Lo publica el usuario forkjoin-ai como parte de una "season" de seis rondas pre-registradas orientadas a la demostracion automatica de teoremas en Lean. El adaptador se entrena sobre el fichero prover-train.jsonl y se evalua exclusivamente con el kernel de Lean sobre un conjunto congelado de objetivos de validacion (holdout 0-5).

El resultado declarado por el autor es contundente: 0 de 6 objetivos admitidos en el holdout congelado, con un intervalo de confianza de Wilson al 95% de [0,00, 0,39]. A lo largo de 36 intentos acumulados en las seis rondas no se produjo ninguna admision. La model card califica explicitamente el artefacto como "registro de temporada, no un prover utilizable", y remite al veredicto registrado en receipts/prover-24b/season-none.json.

Por tanto, este repositorio no debe evaluarse como un modelo listo para produccion ni como una mejora funcional sobre el modelo base. Su relevancia es metodologica: documenta un experimento de entrenamiento con criterios de evaluacion estrictos (kernel de Lean) y resultados negativos publicados de forma transparente. El adaptador requiere el payload cuantizado int4 del modelo base y un loader especifico (patch_moe_quant), por lo que no es un modelo autonomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) sobre transformer, modelo base LFM2.5-24B-A2B |
| Parametros totales | 24.000 millones (modelo base) |
| Parametros activos | aproximadamente 2.000 millones (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (payload requerido para cargar el adaptador) |
| Idiomas soportados | no disponible |
| Licencia | MPL-2.0 (segun enlace a LICENSE del repositorio del autor); la etiqueta de Hugging Face figura como "other" |
| Formato de pesos | safetensors (adaptador LoRA en final/adapter_model.safetensors) |
| Rango LoRA | 8, con objetivos all-linear |
| Pasos acumulados de entrenamiento | 48 |
| Tipo de artefacto | adaptador LoRA, no modelo autonomo |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 8 aplicado sobre todas las capas lineales del modelo base LFM2.5-24B-A2B, un MoE de 24.000 millones de parametros totales con unos 2.000 millones activos por token. El adaptador se entrena en seis rondas pre-registradas, cada una sobre las siguientes 24 filas de prover-train.jsonl, acumulando 48 pasos en el momento de la publicacion de esta ronda (r2). El estado de entrenamiento se conserva en state.json (filas vistas y pasos) para permitir la reanudacion.

La evaluacion se realiza unicamente mediante el kernel de Lean sobre un conjunto congelado de objetivos de validacion (holdout 0-5), sin metricas de perdida comparables entre rondas: segun el autor, solo la direccion dentro de cada ronda (de loss_first20 a loss_last20) tiene significado, porque cada ronda entrena sobre filas distintas. El resultado de esta ronda es 0/6 admisiones, con intervalo de Wilson al 95% de [0,00, 0,39], y el autor senala que persistieron fallos de tool-calling y de generacion en prosa. No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, RLHF/DPO) en la informacion disponible.

## Capacidades

- El adaptador no demuestra capacidad funcional de demostracion de teoremas: 0 de 6 objetivos admitidos en el holdout congelado y 0 de 36 intentos acumulados en la season.
- El autor reporta fallos persistentes de tool-calling (llamadas a herramientas) y de generacion en prosa durante las rondas.
- No se documentan capacidades de generacion de texto general, codigo, matematicas, vision, audio ni modo thinking en la informacion disponible.
- No se documenta soporte multilingue ni un conjunto de idiomas evaluados.
- Cualquier capacidad heredada del modelo base LFM2.5-24B-A2B queda fuera del alcance de esta ficha, ya que la model card no la describe ni la evalua.

## Casos de uso

- Registro de experimentos negativos: el adaptador sirve como evidencia reproducible de una season de entrenamiento con evaluacion por kernel de Lean, util para investigadores que estudien por que el ajuste fino de un MoE de 24.000 millones no mueve la tasa de admision en tareas de proving.
- Auditoria metodologica: permite revisar el diseno pre-registrado (season-plan.json), el particionado de datos por rondas y el criterio de evaluacion congelado, como plantilla para experimentos con criterios estrictos.
- Reproduccion de pipelines de evaluacion: el par adaptador + payload int4 + loader patch_moe_quant puede reutilizarse para probar infraestructura de evaluacion con Lean sin necesidad de que el modelo resuelva objetivos.
- Estudio de fallos de tool-calling: los fallos documentados en llamadas a herramientas permiten analizar modos de error de adaptadores LoRA de rango bajo sobre modelos MoE.
- Formacion y docencia: ejemplo realista de publicacion de resultados negativos con intervalos de confianza, util en cursos de metodologia de evaluacion de modelos.
- No se recomienda su uso en produccion, atencion al cliente, generacion de codigo ni ninguna tarea de proving real, dado que el propio autor lo califica como no utilizable para ese fin.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Objetivos admitidos en holdout congelado (0-5) | 0 de 6 |
| Intervalo de confianza de Wilson al 95% | [0,00, 0,39] |
| Intentos acumulados en la season | 36 |
| Admisiones acumuladas | 0 |
| Pasos de entrenamiento acumulados | 48 |
| Fallos de tool-calling y prosa | persistentes segun el autor |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador requiere cargar el payload int4 del modelo base de 24.000 millones de parametros, lo que en int4 supone del orden de 12-14 GB solo para los pesos, mas overhead de activaciones y contexto.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano del payload int4, una GPU de 24 GB (RTX 4090, A10G, L4 con margen limitado) podria ser el minimo practico, y A100/H100 para mayor comodidad, aunque el autor no lo especifica.
- Cabe en GPU de consumo: probablemente en RTX 4090 de 24 GB con el payload int4, sujeto a verificacion; no confirmado por el autor.
- Opciones de despliegue: carga mediante peft (PeftModel) junto con patch_moe_quant.load_payload_model y el payload forkjoin-ai/lfm2.5-24b-a2b-moe-int4pack; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en proving | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| forkjoin-ai/lfm2.5-24b-a2b-prover-r2 | 24B totales, ~2B activos (base) | no disponible | 0/6 en holdout congelado | MPL-2.0 (etiqueta HF: other) | Hugging Face, 0 descargas |
| LiquidAI/LFM2.5-24B-A2B (modelo base) | 24B totales, ~2B activos | no disponible | no evaluado en proving en esta ficha | no disponible | Hugging Face |
| Adaptadores prover de referencia (p. ej. basados en Llama o DeepSeek) | variable | variable | no disponible | variable | no disponible |

No se dispone de datos comparativos de rendimiento en proving para modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no admite ningun objetivo en el holdout congelado: 0 de 6, y 0 de 36 intentos acumulados en la season. No es un prover utilizable.
- La perdida no es comparable entre rondas: cada ronda entrena sobre las siguientes 24 filas, de modo que solo la direccion dentro de ronda (loss_first20 a loss_last20) aporta informacion.
- El autor califica el artefacto como registro de temporada, no como modelo funcional; el veredicto registrado es season-none.json.
- Requiere el payload int4 del modelo base y un loader especifico (patch_moe_quant); no es un modelo autonomo y no puede cargarse solo con transformers.
- Persisten fallos de tool-calling y de generacion en prosa, lo que limita cualquier uso en pipelines con herramientas.
- Riesgo de alucinacion: no evaluado de forma independiente; los fallos de prosa sugieren salidas poco fiables.
- Sesgos conocidos: no documentados en la informacion disponible.
- Restricciones de licencia: la model card declara MPL-2.0, pero la etiqueta de Hugging Face figura como "other"; conviene verificar la licencia efectiva antes de cualquier uso comercial.
- Uso en produccion: desaconsejado por el propio autor; no se documentan evaluaciones de seguridad, robustez ni multilingue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/forkjoin-ai/lfm2.5-24b-a2b-prover-r2
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B
- Payload int4 requerido: https://huggingface.co/forkjoin-ai/lfm2.5-24b-a2b-moe-int4pack
- Licencia (MPL-2.0): https://github.com/forkjoin-ai/monorepo/blob/main/LICENSE
- Repositorio del autor: https://github.com/forkjoin-ai/monorepo
