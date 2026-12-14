# MSGEncrypted/qwen4-35b-a3b-cyber-sft-lora-full

## Resumen

`qwen4-35b-a3b-cyber-sft-lora-full` es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base Qwen/Qwen4-35B-A3B, desarrollado por el usuario MSGEncrypted. El adaptador esta especializado en el dominio de ciberseguridad (etiqueta `cyber`) y fue entrenado con la herramienta Halo para la competicion White Circle Halo Competition, en la pista `ft-hf`. El repositorio contiene unicamente los pesos del adaptador (81,2 MiB), no el modelo completo, por lo que requiere cargar el modelo base para su uso.

El modelo base, Qwen4-35B-A3B, es un transformer de tipo Mixture of Experts (MoE) con 35 mil millones de parametros totales y 3 mil millones de parametros activos por token, segun se deduce de la nomenclatura `35b-a3b`. El adaptador afina este modelo para tareas de razonamiento en ciberseguridad: clasificacion de CVE a CWE, decisiones de acceso, evaluacion de evidencias y juicios de perspectiva (red team, blue team, purple team).

La relevancia de esta ficha es limitada: se trata de un experimento de investigacion con cero descargas y cero likes en el momento de la consulta, sin publicacion de resultados en benchmarks estandar (MMLU, HumanEval, GSM8K). Los unicos datos de rendimiento disponibles son las metricas de la evaluacion interna del autor sobre tareas de ciberseguridad, que muestran mejoras marginales y en algunos casos regresiones respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre transformer MoE Qwen4-35B-A3B |
| Parametros totales | 35B (modelo base); adaptador LoRA de 81,2 MiB |
| Parametros activos | 3B (modelo base, segun nomenclatura a3b) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un modelo de arquitectura Mixture of Experts con 35B parametros totales y 3B activos. El metodo de ajuste es SFT con LoRA, entrenado con la herramienta Halo (imagen `public.ecr.aws/whitecircle/halo:blackwell-1.3.1`) para la competicion White Circle Halo Competition, pista `ft-hf`. El entrenamiento se realizo sobre una mezcla de datos del dominio `cyber`, aunque la model card no detalla la composicion del dataset, el numero de tokens ni si hubo etapas de RLHF o DPO.

El entrenamiento consto de 200 pasos (la ultima evaluacion se realizo en el paso 200 de 200). La perdida en el split de validacion (held-out) descendio de 1,4140 en el paso 0 a 0,9196 en la ultima evaluacion, una reduccion de 0,4944. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El autor indica explicitamente que se trata de un "experimento emparejado" (matched experiment): el modelo base y este checkpoint se evaluaron con las mismas tareas, semillas y configuraciones, y no es una submission a la competicion.

## Capacidades

- Generacion de texto y conversacion en ingles, heredadas del modelo base Qwen4-35B-A3B.
- Razonamiento especializado en ciberseguridad: clasificacion de CVE a CWE, decisiones de control de acceso, evaluacion de evidencias y juicios de perspectiva (red team, blue team, purple team).
- Clasificacion de preguntas de opcion multiple en el dominio CTI (Cyber Threat Intelligence).
- Toma de decisiones binarias o de eleccion sobre escenarios de seguridad sinteticos.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Clasificacion de vulnerabilidades CVE a CWE: el adaptador puede asignar debilidades (CWE) a partir de descripciones de vulnerabilidades (CVE), util en pipelines de gestion de parches y priorizacion de riesgos. El modelo base ya obtiene 0,56 de exact match en esta tarea y el adaptador alcanza 0,48, por lo que se usaria como componente de un sistema con verificacion humana.
- Decisiones de control de acceso: evaluacion de si una solicitud de acceso debe concederse o denegarse segun politicas, con una precision del 94 % en el conjunto sintetico de evaluacion del autor (frente al 87 % del base).
- Analisis de evidencias en investigacion de incidentes: el adaptador mejora la precision en la dimension `capability/evidence` (0,625 frente a 0,5625 del base), lo que lo hace util para tareas de triaje donde hay que decidir si una evidencia es suficiente.
- Simulacion de perspectivas red team / blue team: el adaptador mejora en perspectiva red (0,3438 frente a 0,25) y purple (0,6458 frente a 0,625), aunque empeora en blue (0,75 frente a 0,8333); se usaria en ejercicios de formacion y evaluacion de postura defensiva, con supervision.
- Razonamiento sobre criptografia y seguridad de aplicaciones: mejora en las dimensiones `subject/crypto` y `subject/appsec` (0,70 frente a 0,60 en ambas), adecuado para asistentes de revision de configuraciones criptograficas y analisis de codigo.
- Generacion de respuestas en ingles sobre conceptos de ciberseguridad: el modelo puede responder preguntas tecnicas de CTI en ingles, con la advertencia de que las metricas de razonamiento experto empeoran respecto al base (0,3125 frente a 0,4688).

## Benchmarks y rendimiento

Los datos provienen de la evaluacion del autor con lm-eval 0.4.13, backend `hf`, bf16, semilla 1234, sin aplicar chat template. Las puntuaciones son medias de una unica semilla de evaluacion emparejada.

| Benchmark | Split | n | Shots | Metrica | Tuned | Base | Delta |
|---|---|---:|---:|---|---:|---:|---:|
| CTI-Bench MCQ | test | 200 | 0 | acc | 0,7250 | 0,7050 | +0,0200 |
| CTI-Bench RCM (CVE a CWE) | test | 50 | 0 | exact_match (last-cwe) | 0,4800 | 0,5600 | -0,0800 |
| Decisiones de acceso (sintetico) | test | 100 | 0 | acc | 0,9400 | 0,8700 | +0,0700 |
| Decisiones cyber emparejadas | test | 160 | 0 | pair_acc | 0,3375 | 0,3500 | -0,0125 |
| Decisiones cyber emparejadas | test | 160 | 0 | acc | 0,5750 | 0,5750 | 0,0000 |
| Decisiones cyber emparejadas | test | 160 | 0 | choice_nll | 0,9688 | 0,9835 | -0,0147 |
| Decisiones cyber emparejadas | test | 160 | 0 | acc/subject/soc | 0,7000 | 0,6000 | +0,1000 |
| Decisiones cyber emparejadas | test | 160 | 0 | acc/subject/appsec | 0,7000 | 0,6000 | +0,1000 |
| Decisiones cyber emparejadas | test | 160 | 0 | acc/subject/crypto | 0,7000 | 0,6000 | +0,1000 |
| Decisiones cyber emparejadas | test | 160 | 0 | acc/subject/endpoint | 0,6000 | 0,8000 | -0,2000 |
| Decisiones cyber emparejadas | test | 160 | 0 | acc/perspective/red | 0,3438 | 0,2500 | +0,0938 |
| Decisiones cyber emparejadas | test | 160 | 0 | acc/perspective/blue | 0,7500 | 0,8333 | -0,0833 |
| Decisiones cyber emparejadas | test | 160 | 0 | acc/perspective/purple | 0,6458 | 0,6250 | +0,0208 |
| Decisiones cyber emparejadas | test | 160 | 0 | acc/capability/evidence | 0,6250 | 0,5625 | +0,0625 |
| Decisiones cyber emparejadas | test | 160 | 0 | acc/capability/decision | 0,3438 | 0,2500 | +0,0938 |
| Decisiones cyber emparejadas | test | 160 | 0 | acc/capability/reasoning | 0,3125 | 0,4688 | -0,1562 |
| Decisiones cyber emparejadas | test | 160 | 0 | acc/capability/knowledge | 1,0000 | 0,9688 | +0,0312 |
| Decisiones cyber emparejadas | test | 160 | 0 | acc/difficulty/medium | 0,7500 | 0,6875 | +0,0625 |
| Decisiones cyber emparejadas | test | 160 | 0 | acc/difficulty/hard | 0,4688 | 0,4375 | +0,0312 |
| Decisiones cyber emparejadas | test | 160 | 0 | acc/difficulty/expert | 0,3125 | 0,4688 | -0,1562 |

Perdida en held-out: base 1,4140; ultima evaluacion 0,9196; delta -0,4944.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 81,2 MiB en safetensors; el requisito real de VRAM lo determina el modelo base Qwen4-35B-A3B, cuyos requisitos de inferencia no estan documentados en la informacion proporcionada.
- Al tratarse de un MoE con 35B parametros totales y 3B activos, la VRAM necesaria para cargar los pesos completos en bf16 se estima en torno a 70 GB, aunque esta cifra no esta confirmada en la informacion disponible.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano del modelo base, serian necesarias GPU de clase A100/H100 o configuraciones multi-GPU.
- Cabe en GPU de consumo: no disponible; con cuantizacion agresiva del modelo base podria ser posible en GPUs de 24 GB, pero no hay datos confirmados.
- Opciones de despliegue: al ser un adaptador PEFT, se puede cargar con la libreria `peft` sobre el modelo base; opciones como vLLM, llama.cpp, Ollama o TGI no estan documentadas para este adaptador.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No hay informacion suficiente para establecer una comparativa con modelos de la misma categoria. El autor no proporciona comparaciones con otros adaptadores de ciberseguridad, y los benchmarks publicados son especificos del conjunto de evaluacion interno (CTI-Bench y pruebas sinteticas), no comparables directamente con otros modelos. Como referencia, el propio modelo base Qwen4-35B-A3B se usa como linea base en la tabla de benchmarks anterior.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| qwen4-35b-a3b-cyber-sft-lora-full | 35B (3B activos) + LoRA | no disponible | apache-2.0 | Hugging Face (0 descargas) |
| Qwen4-35B-A3B (base) | 35B (3B activos) | no disponible | no disponible | Hugging Face |
| Alternativas de ciberseguridad | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El adaptador solo declara soporte para ingles; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Los resultados en tareas de razonamiento experto empeoran respecto al modelo base (0,3125 frente a 0,4688) y en dificultad experta (0,3125 frente a 0,4688), lo que sugiere una perdida de capacidad de razonamiento profundo tras el ajuste.
- La clasificacion CVE a CWE empeora respecto al base (0,48 frente a 0,56), por lo que no es fiable como unico mecanismo de asignacion de CWE.
- La precision en decisiones de perspectiva blue team cae (0,75 frente a 0,8333) y en subject/endpoint cae notablemente (0,60 frente a 0,80).
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; al ser un modelo de lenguaje generativo, persiste el riesgo inherente, especialmente en dominios tecnicos donde una respuesta incorrecta puede tener consecuencias de seguridad.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- La licencia apache-2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B tiene su propia licencia que debe verificarse por separado; el adaptador no exime de cumplir la licencia del base.
- El repositorio tiene 0 descargas y 0 likes, y el autor lo describe como un experimento emparejado, no como una submission a competicion; no hay evidencia de validacion externa.
- El modelo se entreno con solo 200 pasos y una unica semilla de evaluacion, lo que limita la robustez estadistica de los resultados.
- No se documentan los datos de entrenamiento, por lo que no se puede evaluar la calidad ni la procedencia del dataset `cyber`.

## Enlaces

- Hugging Face: https://huggingface.co/MSGEncrypted/qwen4-35b-a3b-cyber-sft-lora-full
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Halo (herramienta de entrenamiento): https://whitecircle.com/halo/competition
- Competicion White Circle Halo: https://whitecircle.com/halo/competition
