# loeee/log-analysis-slm-adapters

## Resumen

Log-analysis SLM es una coleccion de adaptadores LoRA publicada por el usuario loeee como parte de un proyecto de fin de estudios (capstone) centrado en destilar y alinear por preferencias un modelo de lenguaje pequeno para analisis de logs de extremo a extremo. El repositorio no contiene pesos completos, sino un conjunto de adaptadores PEFT entrenados sobre la familia Qwen2.5-Instruct en tres tamanos (1.5B, 3B y 7B), cubriendo tareas de parseo de plantillas de log, deteccion de anomalias, diagnostico de fallos, resumen de incidentes y traduccion de lenguaje natural a SQL.

El modelo seleccionado y desplegado es la combinacion SFT+DPO sobre Qwen2.5-3B-Instruct (ejecucion `compatibility_style-bal-s42`), que alcanza un compuesto de 0.566 en la evaluacion interna del autor, frente a 0.304 del modelo base 3B. El entrenamiento combina SFT con LoRA (r 16, alpha 32), DPO con termino adicional de perdida SFT y una ablacion con GRPO, todas ellas apiladas sobre el adaptador SFT correspondiente.

La relevancia practica esta en que demuestra que un modelo de 3B parametros, ajustado con LoRA sobre unas 431 trazas filtradas de un modelo profesor, puede ejecutarse en CPU (existe una build GGUF q8_0) y cubrir tareas de AIOps donde el coste por token y la privacidad de los logs son criticos. La licencia del adaptador 3B hereda la Qwen Research License, de uso exclusivamente no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Instruct) con adaptadores LoRA (PEFT) |
| Parametros totales | 1.5B, 3B y 7B segun el modelo base (los adaptadores anaden un numero reducido de parametros LoRA) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-Instruct; no confirmada en la model card) |
| Tipos de cuantizacion | GGUF q8_0 para la build desplegada de 3B; el resto de cuantizaciones no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | 1.5B y 7B: Apache 2.0; 3B: Qwen Research License (solo uso no comercial) |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA); GGUF q8_0 para la build de 3B |

## Arquitectura y entrenamiento

El proyecto se apoya en la familia Qwen2.5-Instruct (transformers decoder-only densos de 1.5B, 3B y 7B parametros) y anade adaptadores LoRA con rango 16, alpha 32 y aplicados a todas las capas lineales. El pipeline tiene tres etapas: SFT con 3 epocas a learning rate 2e-4 sobre 431 ejemplos filtrados generados por un modelo profesor alojado; DPO con beta 0.1 y un termino adicional de perdida SFT, 2 epocas a learning rate 1e-5, sobre pares minados a partir de fallos; y una ablacion con GRPO y recompensas verificables solo para el tamano 3B. Los adaptadores DPO y GRPO se apilan sobre el adaptador SFT correspondiente, por lo que la carga requiere fusionar primero SFT y aplicar despues DPO.

Los datos de entrenamiento provienen exclusivamente de benchmarks publicos de logs (Loghub, Loghub-2.0, LogEval y BGL). Las trazas del profesor se filtraron por validez de esquema, acuerdo con etiquetas publicas, ejecucion correcta de SQL y fundamentacion de los resumenes. Todas las etiquetas del profesor y del juez son generadas por maquina y no se utilizo ningun log privado o propietario. Se entrenaron tres semillas (13, 21 y 42) por etapa y tamano, y se documentan ablaciones adicionales con entradas atacadas (`adv-s42`, `adv2-s42`) y con pares extra de fundamentacion de resumenes (`sumdpo`), ninguna de ellas adoptada.

## Capacidades

- Parseo de plantillas de log: extraccion de la plantilla estructural a partir de lineas de log en bruto.
- Deteccion de anomalias: clasificacion de lineas o secuencias de log como normales o anomalas.
- Diagnostico de fallos: identificacion de la causa raiz a partir del contexto de log.
- Resumen de incidentes: generacion de resumenes fundamentados en las lineas de log de entrada.
- Traduccion de lenguaje natural a SQL: generacion de consultas SQL ejecutables sobre datos de logs.
- Ajuste por preferencias: los adaptadores DPO mejoran ligeramente la calidad respecto al SFT puro.
- Idioma: entrenado y evaluado exclusivamente en ingles.
- Tool calling, function calling, agentes multi-paso, vision y audio: no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Triaje automatico de incidentes en produccion: el modelo recibe lineas de log y devuelve un diagnostico de causa raiz y un resumen del incidente, lo que permite enrutar alarmas a los equipos adecuados sin intervencion humana inicial. Es adecuado porque el ajuste SFT se realizo especificamente sobre tareas de diagnostico y resumen fundamentado.
- Deteccion de anomalias en pipelines de observabilidad: integrado como paso previo al envio a un sistema de alertas, clasifica secuencias de log y reduce el ruido de falsos positivos. El modelo base de 3B cabe en CPU, lo que abarata el despliegue a gran volumen.
- Parseo de plantillas para indexacion de logs: convierte lineas crudas en plantillas normalizadas antes de almacenarlas en un motor de busqueda o en un almacen de series temporales, mejorando la agregacion y la busqueda.
- Consultas en lenguaje natural sobre logs historicos: el modulo de text-to-SQL permite a un analista preguntar en lenguaje natural y obtener una consulta SQL ejecutable sobre el almacen de logs, sin conocer el esquema.
- Asistente interno de operaciones (AIOps): desplegado en CPU con la build GGUF q8_0 de 3B, sirve como asistente de guardia para resumir incidentes y sugerir diagnosticos sin enviar logs a un proveedor externo, lo que ayuda con requisitos de privacidad.
- Generacion de informes post-incidente: a partir de un lote de lineas de log de un incidente cerrado, produce un resumen estructurado que se incorpora al runbook o al sistema de tickets.
- Evaluacion y benchmarking de pipelines de logs: el arnes de evaluacion del repositorio (`capstone.eval.runner`) permite comparar variantes de adaptadores sobre LogEval y Loghub-2.0, util para equipos que quieran medir su propio modelo frente a esta linea base.

## Benchmarks y rendimiento

Resultados en held-out, media de tres semillas, segun la model card del autor. El compuesto es la media de parseo LogEval, parseo Loghub-2.0, F1 de anomalias, exactitud de diagnostico y exactitud de ejecucion SQL.

| Candidato | Compuesto | Delta al mejor [IC 95%] |
|---|---:|---|
| 7B SFT+DPO | 0.593 | — |
| 7B SFT | 0.590 | −0.002 [−0.006, +0.002] |
| 3B SFT+DPO (desplegado) | 0.566 | −0.027 [−0.041, −0.013] |
| 3B SFT | 0.557 | no disponible |
| 3B SFT+GRPO (semilla 13) | 0.559 | no disponible |
| 1.5B SFT+DPO | 0.531 | no disponible |
| 1.5B SFT | 0.514 | no disponible |
| 3B base | 0.304 | no disponible |
| 1.5B base | 0.324 | no disponible |
| 7B base | 0.388 | no disponible |

El autor senala que la mayor parte de la ganancia proviene del SFT y que el DPO aporta poco: +0.009 en 3B (solo en una de tres semillas) y +0.003 en 7B. No se publican resultados desglosados por tarea ni comparaciones con modelos externos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card. Como referencia de la familia base, un 3B en bfloat16 requiere del orden de 6-7 GB de VRAM para pesos, mas memoria para el contexto; en q8_0 la build desplegada esta pensada para CPU.
- GPU recomendadas: no especificadas por el autor. Por tamano, un 3B en bfloat16 cabe en GPUs consumer de 8-12 GB (RTX 3060 12 GB, RTX 4070, RTX 4090) y en A100/H100 para mayor throughput; el 7B requiere 16 GB o mas en bfloat16.
- Cabe en GPU consumer: si, el 3B en bfloat16 y el 1.5B con holgura; el 7B en GPUs de 16 GB o mas.
- Opciones de despliegue: la build GGUF q8_0 de 3B esta pensada para CPU (compatible con llama.cpp y derivados como Ollama, aunque el autor no lo confirma explicitamente); los adaptadores PEFT se cargan con transformers + peft; el arnes de evaluacion usa `capstone.eval.runner` con el predictor `hf`. vLLM y TGI no estan mencionados en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Log-analysis SLM 3B SFT+DPO | 3B + LoRA | no disponible | Compuesto 0.566 en evaluacion propia | Qwen Research License (no comercial) | Adaptadores en HF; GGUF q8_0 en repo aparte |
| Log-analysis SLM 7B SFT+DPO | 7B + LoRA | no disponible | Compuesto 0.593 en evaluacion propia | Apache 2.0 | Adaptadores en HF |
| Qwen2.5-3B-Instruct (base) | 3B | no disponible | Compuesto 0.304 en la misma evaluacion | Qwen Research License | Pesos completos en HF |
| Qwen2.5-7B-Instruct (base) | 7B | no disponible | Compuesto 0.388 en la misma evaluacion | Apache 2.0 | Pesos completos en HF |

No se dispone de comparaciones con otros modelos especializados en analisis de logs en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador 3B hereda la Qwen Research License, de uso exclusivamente no comercial; solo los adaptadores de 1.5B y 7B son Apache 2.0.
- El modelo solo esta entrenado y evaluado en ingles; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Las etiquetas del profesor y del juez son generadas por maquina, por lo que los sesgos y errores del modelo profesor pueden haberse transferido al adaptador.
- El SFT se realizo sobre solo 431 ejemplos filtrados, un volumen pequeno que limita la generalizacion a dominios de log no representados en Loghub, Loghub-2.0, LogEval y BGL.
- El DPO aporta una mejora marginal (+0.009 en 3B, en una sola semilla), por lo que el beneficio del alineamiento por preferencias es limitado y podria no reproducirse.
- El modelo espera el paquete de prompts condicionados por tarea del proyecto; usarlo fuera de ese formato puede degradar notablemente la calidad.
- La carga requiere fusionar primero el adaptador SFT y aplicar despues el DPO; cargar solo el DPO sin el SFT produce un modelo incorrecto.
- Riesgo de alucinacion en resumenes de incidentes y en SQL generado: el propio pipeline de entrenamiento filtro por fundamentacion y ejecucion SQL, pero no hay garantia en produccion.
- La longitud de contexto efectiva no se documenta en la model card; conviene verificarla contra la del Qwen2.5-Instruct base antes de usarla con logs muy largos.
- No hay resultados publicados de latencia, throughput ni comportamiento bajo cargas concurrentes.

## Enlaces

- Repositorio de adaptadores en Hugging Face: https://huggingface.co/loeee/log-analysis-slm-adapters
- Build GGUF q8_0 de 3B desplegada en CPU: https://huggingface.co/loeee/log-analysis-slm-3b-GGUF
- Codigo, arnes de evaluacion, servicio y paper: https://github.com/loeeeee/capstone-log-analysis-slm
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Modelo base Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Modelo base Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Licencia Qwen Research (aplicable al 3B): https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
