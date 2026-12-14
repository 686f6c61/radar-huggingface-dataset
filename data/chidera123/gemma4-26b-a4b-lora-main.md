# Chidera123/gemma4-26b-a4b-lora-main

## Resumen

Gemma 4 26B-A4B LoRA adapter es un adaptador PEFT (LoRA) entrenado sobre el modelo base google/gemma-4-26B-A4B-it, un transformer MoE de 26.000 millones de parametros totales y 4.000 millones activos por token. Lo desarrolla el equipo liderado por @ChideraIbe123 para la competicion White Circle Halo (pista ft-gemma) y se entreno con la herramienta Halo 1.3.0 mediante SFT con LoRA aplicado a las proyecciones de atencion.

El adaptador resuelve un problema muy concreto: convertir una unica frase de tarea robotica, del estilo "put the blue pen in the bowl", en una especificacion JSON de escena que un compilador fijo construye en MuJoCo 3.17.0 y un verificador por etapas valida. No es un modelo de proposito general, sino un ajuste especializado que mejora drasticamente la tasa de exito en la generacion de escenas fisicamente plausibles (tamanos realistas, geometria dentro de limites, compilacion y asentamiento en el simulador).

Su relevancia actual radica en el salto de rendimiento medido: sobre el conjunto de test sellado pasa del 34,5% del Gemma base al 84,7% con el adaptador y el voto del donante, manteniendo practicamente intactas las capacidades generales del modelo base (MMLU 817 frente a 820, GSM8K 290 frente a 293). El repositorio ocupa 0,5 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE google/gemma-4-26B-A4B-it |
| Parametros totales | 26B en el modelo base; el adaptador LoRA ocupa 0,5 GB en safetensors |
| Parametros activos | 4B (modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de Gemma) |
| Idiomas soportados | no disponible (la model card no declara idiomas; las tareas de entrenamiento estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-4-26B-A4B-it, un modelo Mixture-of-Experts con 26.000 millones de parametros totales y 4.000 millones activos por token, cargado con `AutoModelForImageTextToText` y atencion SDPA en bfloat16. El ajuste es un LoRA sobre las proyecciones de atencion, entrenado con Halo 1.3.0 (SFT con LoRA) sobre el dataset Chidera123/gemma4-lora-main-files. La generacion de referencia usa plantilla de chat con `enable_thinking=False`, decodificacion greedy (`do_sample=False`) y un maximo de 256 tokens nuevos.

El entrenamiento es de tipo supervisado (SFT) y no se documenta en la model card el uso de RLHF o DPO. La innovacion principal no esta en la arquitectura sino en el pipeline: el prompt se construye con `scenespec.prompt.build_prompt`, que recibe la frase y un contrato fijo (objeto, objetivo y relacion) fuera de la respuesta del modelo; la salida JSON se compila en MuJoCo y se valida con un verificador de tres etapas (JSON valido dentro de limites, geometria y rangos de tamano realistas, y compilacion y asentamiento en el simulador). El sistema de evaluacion combina el adaptador con un "voto de donante" (self-splice) que eleva el resultado final.

## Capacidades

- Generacion de especificaciones JSON de escenas roboticas a partir de una frase de tarea en lenguaje natural, con unidades en metros y radianes.
- Razonamiento geometrico y fisico: produce tamanos, posiciones y orientaciones (yaw) plausibles para objetos y contenedores.
- Generacion de escenas multiobjeto (version 1 del spec, de 2 a 4 cajas por escena).
- Generalizacion a nombres de objetos no vistos en entrenamiento (conjunto held-out A de 70 nombres: 80,0% con el voto del donante).
- Capacidades generales heredadas del base: MMLU (817/1000), GSM8K (290/300), IFEval (171/200) y tool calling estilo glaive (164/200), practicamente identicas al base.
- Soporte de tool calling y function calling heredado del modelo base.
- Capacidades multilingues: no documentadas en la model card; el entrenamiento especifico esta en ingles.
- No se documenta vision, audio ni modo thinking activado (la inferencia de referencia lo desactiva).

## Casos de uso

- Generacion automatica de escenas de simulacion para robotica: dado un comando como "put the blue pen in the bowl", el adaptador emite un JSON que el compilador construye directamente en MuJoCo, eliminando el trabajo manual de definir geometrias y posiciones.
- Benchmarking de planificadores roboticos: permite generar miles de escenas validas (el conjunto generado de 1.000 tareas alcanza el 69,0% de exito) para evaluar politicas de manipulacion en simulacion antes de pasar a hardware.
- Aumento de datos sinteticos: al generar escenas fisicamente plausibles con el verificador de tres etapas, se pueden producir datasets de entrenamiento para modelos de percepcion o control sin intervencion humana.
- Prototipado rapido en competiciones de robotica: el pipeline frase -> JSON -> MuJoCo permite iterar sobre tareas de manipulacion en minutos, con una tasa de exito del 84,7% en el test sellado.
- Validacion de instrucciones en lenguaje natural para interfaces humano-robot: el contrato fijo (objeto, objetivo, relacion) separa la interpretacion semantica de la generacion geometrica, lo que facilita auditar errores.
- Extension multiobjeto para tareas de ordenacion o apilamiento: con 2 a 4 cajas por escena, el adaptador alcanza el 56,0% en el primer test multiobjeto, adecuado para escenarios de pick-and-place multiple.
- Fine-tuning de referencia para otros dominios estructurados: el patron LoRA + verificador por etapas es reutilizable en tareas que exigen salidas JSON validables (configuraciones, planos, parametros de simulacion).

## Benchmarks y rendimiento

Conjunto de test sellado (evaluado una vez, 2026-12-08, semilla 0; 229 tareas puntuadas de 300):

| Conjunto | Gemma base | Adaptador solo | Self-splice | Entrada (voto de donante) |
|---|---|---|---|---|
| Todas, 229 | 79 (34,5%) | 177 (77,3%) | 184 (80,3%) | 194 (84,7%) |
| Objeto visto, 56 | 18 | 50 | 49 | 50 |
| Objeto no visto, 89 | 39 | 52 | 60 | 69 |
| Objeto y objetivo no vistos, 84 | 22 | 75 | 75 | 75 |

Otros conjuntos (semilla 0):

| Conjunto | Tareas | Gemma base | Entrada (voto de donante) | Adaptador solo | Self-splice |
|---|---|---|---|---|---|
| Dev (dev_v0 + dev2_v0) | 257 | 75 (29,2%) | 220 (85,6%) | 198 (77,0%) | 212 (82,5%) |
| Held-out A (70 nombres no vistos) | 210 | 59 (28,1%) | 168 (80,0%) | 171 (81,4%) | 180 (85,7%) |
| Tareas generadas (semilla 20261208) | 1.000 | 156 (15,6%) | 690 (69,0%) | 687 (68,7%) | 702 (70,2%) |

Extension multiobjeto (spec v1, 2 a 4 cajas, verificador etapas 1 a 3):

| Test | Gemma base, prompt simple | Gemma base, few-shot | Adaptador |
|---|---|---|---|
| Segundo test (plantillas no vistas, semilla 20261212) | no disponible | 14 (4,7%) | 155 (51,7%) |
| Primer test (gramatica de entrenamiento, semilla 20261209) | 1 (0,3%) | 6 (2,0%) | 168 (56,0%) |

Comparacion con modelos frontera en 1.000 tareas generadas (500 nombres vistos, 500 no vistos):

| Sistema | Aprobadas de 1.000 | Nombres vistos, de 500 | Nombres no vistos, de 500 | Coste API (USD) | Multiobjeto, de 300 |
|---|---|---|---|---|---|
| Gemma base, prompt simple | 156 | 110 | 46 | n/a (GPU propia) | 14 (few-shot) |
| Este adaptador (voto de donante) | 690 | 452 | 238 | n/a (GPU propia) | 155 |
| openai: gpt-6.2-sol, few-shot | 677 | 411 | 266 | 9,71 | 119 |
| xai: grok-4.7, few-shot | 567 | 346 | 221 | 12,68 | 78 |

Capacidades generales sin prompt de escena (exact match, adaptador frente a base): MMLU 817 frente a 820 de 1.000; GSM8K 290 frente a 293 de 300; IFEval 171 frente a 169 de 200; tool calls (glaive) 164 frente a 166 de 200.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El modelo base es un MoE de 26B con 4B activos; en bfloat16 requiere aproximadamente 52 GB de pesos, por lo que necesita GPU de centro de datos o cuantizacion para consumer.
- GPU recomendadas: A100 80 GB, H100 80 GB o similares para bfloat16 sin cuantizar; el adaptador se cargo en el ejemplo con `device_map={"": 0}` sobre una sola GPU.
- Cabe en consumer GPU solo con cuantizacion agresiva del modelo base (no documentada en la ficha); en RTX 4090 (24 GB) no cabe en bfloat16.
- Opciones de despliegue: transformers + PEFT (metodo de referencia de la model card), vLLM y TGI para el base, llama.cpp/Ollama solo si se dispone de GGUF del base con el adaptador fusionado (no documentado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Gemma 4 26B-A4B) | 26B totales / 4B activos + LoRA | no disponible | 84,7% test sellado; 69,0% en 1.000 generadas | Apache 2.0 | Hugging Face (22 descargas) |
| google/gemma-4-26B-A4B-it (base) | 26B / 4B activos | no disponible | 34,5% test sellado; 15,6% en generadas | Apache 2.0 (segun la ficha) | Hugging Face |
| openai: gpt-6.2-sol | no disponible | no disponible | 67,7% en 1.000 generadas; 266/500 en nombres no vistos | propietaria | API |
| xai: grok-4.7 | no disponible | no disponible | 56,7% en 1.000 generadas; 221/500 en nombres no vistos | propietaria | API |

## Limitaciones y advertencias

- Especializacion estrecha: el adaptador esta entrenado para una unica tarea (frase de robotica -> JSON de escena); fuera de ese dominio su comportamiento equivale al del base.
- Dependencia del pipeline: la salida solo es valida si se usa el prompt de `scenespec.prompt.build_prompt` y el contrato fijo; el propio autor advierte que el contrato se fija fuera de la respuesta del modelo.
- Brecha en nombres no vistos: en las 500 tareas con nombres fuera de entrenamiento, gpt-6.2-sol supera al adaptador (266 frente a 238), lo que indica menor generalizacion lexica.
- Dependencia del voto de donante: el 84,7% del test sellado corresponde a la entrada con self-splice; el adaptador solo obtiene 77,3%, por lo que el resultado final no es puramente del adaptador.
- Tareas no puntuadas: 71 de las 300 tareas del test no se evaluan por falta de rango de tamano del objeto u objetivo, lo que limita la cobertura real.
- Idiomas: no se declaran idiomas soportados; el entrenamiento especifico esta en ingles, por lo que el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion: puede generar geometrias fisicamente implausibles que el verificador rechaza; por eso el pipeline exige validacion por etapas antes de usar la escena.
- Sesgos: no documentados en la model card; hereda los del modelo base Gemma.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base google/gemma-4-26B-A4B-it antes de desplegar en produccion.
- Repositorio con muy poca traccion (22 descargas, 0 likes) y sin publicacion de hiperparametros de entrenamiento ni composicion detallada del dataset.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Chidera123/gemma4-26b-a4b-lora-main
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/Chidera123/gemma4-lora-main-files
- Codigo (repositorio Halo, carpeta scenespec): https://github.com/ChideraIbe123/halo
- Demo: https://huggingface.co/spaces/Chidera123/demo
- Writeup: https://huggingface.co/spaces/Chidera123/writeup
- Video: https://youtu.be/kJhezc3-rQQ
- Paper de referencia citado (arXiv:1502.03143): https://arxiv.org/abs/1502.03143
