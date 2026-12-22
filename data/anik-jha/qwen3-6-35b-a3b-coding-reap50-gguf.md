# anik-jha/Qwen3.6-35B-A3B-coding-reap50-GGUF

## Resumen

Qwen3.6-35B-A3B-coding-reap50-GGUF es una version podada del modelo MoE Qwen3.6-35B-A3B de Qwen, publicada por el autor independiente anik-jha. Se ha eliminado el 50 % de los expertos (128 de 256 por capa) mediante puntuacion REAP sobre una mezcla de calibracion con fuerte peso en codigo, y despues se ha cuantizado con una importance matrix (imatrix) para su uso en llama.cpp. El resultado es un especialista en codigo de unos 19 000 millones de parametros (18 543 997 568 segun los metadatos del Hub) que cabe en presupuestos de memoria donde el modelo completo no entra.

El artefacto principal es el paper *Half the Experts, All the Code* (arXiv:2607.16721), aceptado en el COLM 2026 Workshop on Efficient Reasoning. La motivacion es concreta: con el mismo presupuesto de memoria, esta version podada supera a la cuantizacion a 2 bits del modelo completo en HumanEval+ (0,915 frente a 0,896 en Q5_K_M). El precio es una perdida clara de capacidades generales: la perplejidad en dominios no relacionados con codigo aproximadamente se duplica.

Se distribuye en formato GGUF, con licencia Apache-2.0 heredada del modelo base, y esta pensado para ejecucion local, investigacion sobre poda de expertos y desarrollo de software. No es un asistente generalista y el propio autor desaconseja desplegarlo como tal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), podada al 50 % de expertos por capa |
| Parametros totales | 18 543 997 568 (metadatos del Hub); el autor lo describe como especialista de 19B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M y Q5_K_M, ambos con imatrix |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.6-35B-A3B, un transformer con mezcla de expertos de 35 000 millones de parametros totales y 256 expertos por capa. Sobre ese checkpoint se aplica una poda one-shot de dominio: se eliminan 128 de los 256 expertos de cada capa, seleccionados con puntuacion REAP calculada sobre una mezcla de calibracion cargada hacia codigo. No hay reentrenamiento posterior; la cirugia se hace directamente sobre el checkpoint base y el JSON exacto de seleccion de expertos esta publicado en el repositorio `moep` del autor, bajo `artifacts/selections/`, de modo que la poda es reproducible.

Tras la poda, el modelo se cuantiza con una importance matrix (imatrix) para mejorar la fidelidad de la cuantizacion en el dominio de codigo. El autor indica que el modelo base no ha sido modificado en su arquitectura ni en su tokenizador, solo en el conjunto de expertos activos por capa. No se documenta en la informacion disponible el regimen de entrenamiento del modelo original (numero de tokens, composicion del dataset, RLHF o DPO).

## Capacidades

- Generacion de codigo en multiples lenguajes, evaluada con EvalPlus (HumanEval+ y MBPP+).
- Razonamiento sobre codigo y resolucion de problemas de programacion en modo greedy pass@1.
- Conversacion basica: la etiqueta `conversational` aparece en los metadatos del Hub.
- Ejecucion en llama.cpp en cualquier plataforma donde este disponible, incluida CPU.
- Capacidades generales de lenguaje y conocimiento: presentes pero degradadas de forma significativa frente al modelo base.
- Tool calling, function calling, agentes y razonamiento multi-paso: no documentados en la informacion disponible.
- Capacidades multilingues: no documentadas en la informacion disponible.
- Modo de razonamiento explicito: las evaluaciones publicadas se hicieron con el razonamiento desactivado; no se detalla el comportamiento con etiquetas think activas.

## Casos de uso

- Autocompletado y generacion de codigo en local: el modelo cabe en 11,4 GB en Q4_K_M y 13,3 GB en Q5_K_M, por lo que puede ejecutarse en un portatil con GPU consumer de 16 GB o en CPU con llama.cpp, sin depender de APIs externas.
- Asistente de programacion integrado en el IDE: con 0,915 en HumanEval+ en Q5_K_M, es adecuado para sugerencias de funciones, tests unitarios y refactorizaciones acotadas donde la latencia local importa mas que el conocimiento general.
- Generacion de tests y datos sinteticos de codigo: el rendimiento en MBPP+ (0,749 en Q5_K_M) lo hace util para producir baterias de pruebas y ejemplos de entrenamiento en pipelines de datos.
- Investigacion sobre poda de expertos: el modelo es el artefacto reproducible del paper, con el JSON de seleccion publicado, lo que permite replicar la cirugia y comparar estrategias de poda sobre el mismo checkpoint base.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir la perdida de calidad entre Q4_K_M y Q5_K_M con imatrix frente a cuantizaciones de baja precision del modelo completo.
- Despliegue en entornos con memoria restringida: cuando el presupuesto es de 12-14 GB y no se puede servir el modelo completo ni siquiera en IQ2_M, esta version podada ofrece mejor calidad en codigo que la cuantizacion agresiva del original.
- Traduccion y explicacion de codigo entre lenguajes: tareas de dominio acotado donde la perdida de perplejidad general no afecta al resultado.

## Benchmarks y rendimiento

Resultados publicados por el autor, greedy pass@1 via EvalPlus contra llama.cpp, con el razonamiento desactivado:

| Modelo / cuantizacion | Tamano | HumanEval+ | MBPP+ |
|---|---|---|---|
| Podado 50 %, Q4_K_M (imatrix) | 11,4 GB | 0,902 | 0,720 |
| Podado 50 %, Q5_K_M (imatrix) | 13,3 GB | 0,915 | 0,749 |
| Modelo completo, IQ2_M (referencia, no incluido) | 13,0 GB | 0,896 | 0,730 |
| Modelo completo, Q8 (referencia, no incluido) | 38 GB | 0,890 | 0,772 |

La comparacion relevante es Q5_K_M podado (13,3 GB) frente a IQ2_M del modelo completo (13,0 GB): el podado gana en HumanEval+ (0,915 frente a 0,896) y en MBPP+ (0,749 frente a 0,730) con un tamano practicamente identico. Frente a Q8 del modelo completo (38 GB), el podado pierde en MBPP+ (0,749 frente a 0,772) pero gana en HumanEval+ (0,915 frente a 0,890) con un tercio del tamano.

## Requisitos de hardware

- VRAM estimada para inferencia: 11,4 GB para Q4_K_M y 13,3 GB para Q5_K_M, mas overhead de contexto KV. Con contexto largo, conviene reservar 2-4 GB adicionales.
- GPU recomendadas: RTX 4090 (24 GB) y RTX 3090 (24 GB) para Q5_K_M con contexto amplio; RTX 4080 (16 GB) y RTX 4070 Ti Super (16 GB) para Q4_K_M o Q5_K_M con contexto moderado.
- GPU consumer: si cabe en tarjetas de 16 GB o mas en Q4_K_M; en 12 GB solo con cuantizaciones mas agresivas no publicadas en este repo.
- CPU: viable en llama.cpp, aunque con throughput bajo; el modelo podado reduce el numero de expertos evaluados por token, lo que ayuda en escenarios limitados por memoria.
- Opciones de despliegue: llama.cpp (libreria declarada), Ollama, LM Studio y cualquier runtime compatible con GGUF; los metadatos indican `endpoints_compatible`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval+ | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-coding-reap50 (Q5_K_M) | 18,5B (podado) | no disponible | 0,915 | Apache-2.0 | GGUF en el Hub |
| Qwen3.6-35B-A3B completo (IQ2_M) | 35B | no disponible | 0,896 | Apache-2.0 | Cuantizaciones GGUF de terceros |
| Qwen3.6-35B-A3B completo (Q8) | 35B | no disponible | 0,890 | Apache-2.0 | Cuantizaciones GGUF de terceros |

La comparativa natural es contra el propio modelo base en distintas cuantizaciones, que es lo que el autor reporta. No se dispone de datos comparativos frente a otros especialistas en codigo de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Especialista en codigo, no asistente general: la perplejidad en dominios no relacionados con codigo aproximadamente se duplica respecto al modelo base. No debe desplegarse como chatbot generalista.
- La eliminacion de expertos puede alterar el comportamiento del modelo, incluida la forma en que rechaza peticiones; el autor advierte que el comportamiento de seguridad solo se ha medido donde la model card lo reporta.
- Riesgo de alucinacion en codigo: como cualquier modelo de generacion, puede producir APIs inexistentes o fragmentos que compilan pero son incorrectos; conviene validar con tests.
- No hay datos publicados sobre sesgos, idiomas soportados ni contexto maximo en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial, pero el aviso de copyright y la atribucion del modelo base deben conservarse.
- Proyecto personal del autor, sin afiliacion con su empleador ni con Qwen; se ofrece "as is", sin garantia ni responsabilidad.
- Uso prohibido segun el autor: cualquier actividad ilegal, malware, acceso no autorizado, fraude, acoso o armas.
- El modelo es una derivacion no oficial del checkpoint base; no ha pasado por el proceso de evaluacion de seguridad del modelo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anik-jha/Qwen3.6-35B-A3B-coding-reap50-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Preprint: https://arxiv.org/abs/2607.16721
- Version de workshop (OpenReview): https://openreview.net/forum?id=dICmf64NCY
- Workshop COLM 2026 on Efficient Reasoning: https://wdlctc.github.io/efficient-reasoning-2026/
- Repositorio de poda `moep`: https://github.com/anik-jha/moep
