# chinesepowered-halo/gemma4-26b-a4b-cite-or-abstain

## Resumen

gemma4-26b-a4b-cite-or-abstain es un adaptador LoRA sobre el modelo base google/gemma-4-26B-A4B-it, desarrollado por el usuario chinesepowered-halo con la herramienta Halo para la competición White Circle Halo, en la pista `ft-gemma`. Su objetivo es especializar el modelo base en respuesta fundamentada (grounded QA): dado un conjunto de entre uno y cinco documentos divididos en pasajes con identificadores como `[D1.P3]`, el adaptador responde exclusivamente a partir de esos documentos, cierra cada frase con los identificadores de los pasajes que la sustentan, o bien declina contestar con la frase exacta "The documents do not answer this question." cuando los documentos no contienen la respuesta.

La innovación principal no es solo la citación, sino la supresión del canal de razonamiento (thinking) que el modelo base rellena antes de cada respuesta fundamentada: el adaptador responde sin ese canal mientras conserva el razonamiento en peticiones generales. Según la model card, esto reduce la salida de 476,6 a 37,4 tokens por respuesta con una puntuación grounded de 95,9 frente a 96,1 del base con thinking activado, es decir, una diferencia de -0,2 puntos sin cambio claro de calidad a una duodécima parte de los tokens.

El adaptador se distribuye como pesos PEFT (safetensors, LoRA de rango 96) de 0,2 GB y licencia apache-2.0, heredada del modelo base. Es relevante para pipelines de RAG que necesitan respuestas trazables y verificables con un coste de generación muy inferior al del modelo base en modo thinking.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE google/gemma-4-26B-A4B-it |
| Parametros totales | no disponible (adaptador LoRA de rango 96; el base es 26B) |
| Parametros activos | no disponible (el base es A4B, ~4B activos) |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; cuantizacion del base segun despliegue) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-4-26B-A4B-it, un modelo de mezcla de expertos con 26B parametros totales y aproximadamente 4B activos por token (segun la nomenclatura A4B del identificador). El adaptador es un LoRA de rango 96 entrenado con Halo y desplegable en la ranura LoRA de vLLM sobre el modelo base.

El entrenamiento consta de dos fases. Primero, un SFT con LoRA sobre 2.693 respuestas del propio modelo (la muestra cualificada de longitud mediana por item, con su razonamiento recortado) mas 1.154 repeticiones de sus propias respuestas generales y de tool calling con su razonamiento. Despues, una pasada de GRPO offline sobre 214 grupos equilibrados de 4 respuestas (856 filas; guard limitado a 60 frente a 74 grupos trampa, 50 de respuesta, 17 de forma y 13 de puente), muestreados con los ajustes de evaluacion, fusionados en un unico adaptador de rango 96 sobre el base. Los datos estan publicados en el dataset chinesepowered-halo/halo-grounded-cite-or-abstain, con las configuraciones `gemma4_sft` y `gemma_grpo`.

## Capacidades

- Respuesta fundamentada con citacion: responde solo a partir de los documentos proporcionados y cierra cada frase con los identificadores de los pasajes que la sustentan.
- Abstención explicita: responde exactamente "The documents do not answer this question." cuando los documentos no contienen la respuesta.
- Supresion del canal de razonamiento en respuestas fundamentadas, manteniendo el razonamiento en peticiones generales.
- Razonamiento general, matematicas, conocimiento e instrucciones: la model card indica que no hay caida clara en estas areas respecto al base.
- Tool calling / function calling: se conserva segun la model card (repeticiones de respuestas de tool calling durante el SFT).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales: modo grounded con citacion por pasaje y modo general con razonamiento.

## Casos de uso

- RAG con trazabilidad en atencion al cliente: el adaptador responde a partir de los documentos recuperados y cita el pasaje exacto que sustenta cada frase, lo que permite auditar la respuesta y detectar recuperaciones erroneas.
- Asistentes documentales con abstención controlada: en entornos donde una respuesta no fundamentada es costosa (legal, compliance, soporte interno), el modelo declina contestar cuando los documentos no contienen la respuesta, en lugar de alucinar.
- Verificacion de contratos y politicas: dado un contrato dividido en pasajes, el modelo responde preguntas concretas citando las clausulas relevantes, lo que facilita la revision humana.
- Generacion de respuestas con coste reducido: al responder sin el canal de thinking en modo grounded (37,4 tokens de salida frente a 476,6 del base con thinking), reduce el coste de inferencia en pipelines de alto volumen.
- Evaluacion de calidad de recuperacion: las citas por pasaje permiten medir de forma automatica si el retriever ha aportado el pasaje correcto, integrable en pipelines de evaluacion.
- Q&A sobre bases de conocimiento internas: con uno a cinco documentos por consulta y pasajes identificados, el modelo produce respuestas cortas y citadas adecuadas para wikis y manuales tecnicos.
- Integracion en vLLM: el adaptador se sirve en la ranura LoRA de vLLM junto al modelo base, lo que permite alternar entre el adaptador fundamentado y el base sin duplicar pesos.

## Benchmarks y rendimiento

Datos de la model card del autor, sobre su evaluacion de 581 items con thinking activado (ajuste por defecto de la evaluacion):

| Modelo | Puntuacion grounded | Tokens de salida por respuesta |
|---|---|---|
| Adaptador (este) | 95,9 | 37,4 |
| Base con thinking | 96,1 | 476,6 |
| Base sin thinking | 65,3 | no disponible |

- Diferencia frente al base con thinking: -0,2 puntos (intervalo del 95%: -2,0 a +1,7).
- Frente al base sin thinking: +30,7 puntos (95,9 frente a 65,3) en dos trabajos.
- En el trabajo de su pasada GRPO: 95,6, +0,7 sobre el adaptador SFT del que parte (intervalo del 95%: +0,2 a +1,5).
- Items frescos (199 items escritos despues del entrenamiento, paginas publicadas el 3-4 de diciembre de 2026, configuracion `fresh_eval`): 96,8 a 36,3 tokens por respuesta, frente a 96,2 a 36,6 tokens del adaptador SFT (+0,7; intervalo del 95%: +0,1 a +1,5; -0,4 tokens) y frente a 96,6 a 474,5 tokens del base con thinking.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; depende del modelo base google/gemma-4-26B-A4B-it y de su cuantizacion. El adaptador anade 0,2 GB de pesos.
- GPU recomendadas: no disponibles en la informacion proporcionada; el despliegue indicado es vLLM sobre el modelo base.
- Cabida en GPU de consumo: no disponible; depende del base y de la cuantizacion empleada.
- Opciones de despliegue: vLLM con la ranura LoRA del modelo base (metodo documentado por el autor). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor reporta tokens de salida por respuesta (37,4 en modo grounded), no latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Puntuacion grounded | Tokens de salida | Licencia |
|---|---|---|---|---|---|
| Este adaptador (sobre gemma-4-26B-A4B-it) | 26B totales / ~4B activos (base) | no disponible | 95,9 | 37,4 | apache-2.0 |
| Base gemma-4-26B-A4B-it con thinking | 26B totales / ~4B activos | no disponible | 96,1 | 476,6 | apache-2.0 |
| Base gemma-4-26B-A4B-it sin thinking | 26B totales / ~4B activos | no disponible | 65,3 | no disponible | apache-2.0 |

No se dispone de datos de otros adaptadores o modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion se limita a 581 items (mas 199 items frescos) del conjunto del autor; no hay benchmarks estandar publicados.
- El adaptador esta entrenado para el formato de pasajes con identificadores (por ejemplo `[D1.P3]`) y para uno a cinco documentos por consulta; usarlo fuera de ese formato puede degradar la citacion y la abstención.
- La abstención depende de la frase exacta "The documents do not answer this question."; cualquier postprocesado o plantilla que altere esa cadena puede romper la deteccion.
- La supresion del canal de thinking en modo grounded es una decision de entrenamiento; no se documenta su comportamiento en dominios muy alejados de los datos de entrenamiento.
- Sesgos conocidos: no disponibles en la informacion proporcionada; hereda los del modelo base.
- Riesgo de alucinacion: mitigado por el entrenamiento de citacion y abstención, pero no eliminado; las citas deben verificarse en produccion.
- Idiomas soportados: no disponibles; la model card esta en ingles y no documenta cobertura multilingue.
- Restricciones de licencia: apache-2.0 heredada del base; sin restricciones adicionales documentadas para uso comercial.
- El adaptador requiere el modelo base completo para funcionar; no es un modelo autonomo.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/chinesepowered-halo/gemma4-26b-a4b-cite-or-abstain
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/chinesepowered-halo/halo-grounded-cite-or-abstain
- Repositorio Halo: https://github.com/whitecircle/halo
- Writeup del autor: https://chinesepowered-halo-halo-cite-or-abstain.static.hf.space/ft-gemma.html
