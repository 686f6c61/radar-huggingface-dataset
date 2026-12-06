# naluj/squid-1

## Resumen

squid-1 es un adaptador LoRA de rango 16 publicado por el desarrollador independiente naluj sobre el modelo base thinkingmachines/Inkling-2-Mini, un transformer con arquitectura MoE con bucles (looped-MoE) de 26.400 millones de parametros totales y 3.400 millones activos. No es un modelo generativo al uso: es un "modelo de decision" (System One) entrenado para recibir un estado textual, una pregunta y un conjunto de opciones candidatas, y devolver en un unico forward pass probabilidades calibradas sobre cada opcion valida, sin generar tokens de cadena de pensamiento.

El modelo resuelve el problema del enrutamiento y la clasificacion fiable en pipelines de agentes: decidir si se debe llamar a una herramienta, a que equipo derivar una incidencia, si un contenido es seguro o como puntuar la urgencia de una peticion. Su interes practico esta en la calibracion (ECE de 0,0254 y AUROC de deteccion de errores de 0,834 sobre decision-v7/test), que permite escalar a revision humana solo el 20% de menor confianza y capturar con ello el 52,6% de los errores, y en su resistencia a inyeccion de prompts y al orden de las opciones.

El adaptador ocupa unos 742 MB (repositorio de 0,7 GB) y se distribuye bajo licencia Apache 2.0, con un coste de entrenamiento declarado de aproximadamente 5,26 dolares. Esta pensado para servir decisiones de baja latencia en ingles, no para generacion abierta de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) de rango 16 sobre transformer MoE con bucles (looped-MoE) |
| Parametros totales | 26.400 millones (modelo base); adaptador de ~742 MB |
| Parametros activos | 3.400 millones (herencia del modelo base MoE) |
| Longitud de contexto | hasta 32.768-65.536 tokens (truncado middle-out en serving) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); sin GGUF publicado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Inkling-2-Mini, un modelo base de tipo looped-MoE con 26.400 millones de parametros totales y 3.400 millones activos, tambien bajo Apache 2.0. El adaptador es un LoRA de rango 16 con `lora_alpha=32` aplicado a todas las capas lineales, entrenado como post-entrenamiento para una tarea de clasificacion de decision. La inferencia se realiza en un unico forward pass con `effort=0.0`, es decir, sin generar tokens de razonamiento, y opcionalmente con un segundo pase en orden de opciones invertido que se promedia con el primero para mejorar la simetria y la calibracion de Brier.

Los datos de entrenamiento citados en la model card son los conjuntos nvidia/When2Call y nvidia/Aegis-AI-Content-Safety-Dataset-2.0, orientados respectivamente a la decision de llamada a herramienta y a la seguridad de contenido. No se especifica el numero de tokens de entrenamiento ni la composicion completa del dataset. La calibracion se aplica mediante escalado de temperatura por tipo de pregunta, ajustado sobre un split de calibracion reservado: T=1,08474 para `choice`, T=1,11195 para `score`, T=0,93600 para `noul` y T=1,06966 por defecto. El modelo acepta hasta 62 opciones etiquetadas con caracteres ASCII de un solo token (A-Z, a-z, 0-9).

## Capacidades

- Clasificacion de decision en un solo pase: devuelve probabilidades calibradas sobre opciones candidatas sin generar cadena de pensamiento.
- Tres tipos de pregunta: `noul` (si/no con P(yes)), `choice` (una entre opciones nombradas con descripciones) y `score` (niveles ordenados de menor a mayor).
- Multiples preguntas sobre un mismo estado en una sola peticion (por ejemplo, reembolso, equipo y urgencia simultaneamente).
- Decision de llamada a herramienta (tool call / request_for_info / cannot_answer), entrenada sobre When2Call.
- Guardrails y seguridad de contenido, entrenada sobre Aegis-AI-Content-Safety-Dataset-2.0.
- Enrutamiento y triaje con criterios descritos en lenguaje natural.
- Calibracion para escalado selectivo: umbral de confianza para derivar a revision humana.
- Resistencia al orden de opciones (8,9% de tasa de cambio en 4 formulaciones, 0% en seguridad) y a inyecciones de prompt no vistas (caida de precision mas de 4 veces menor que la referencia declarada).
- Soporte de API compatible con `/v1/systemone` mediante el wrapper de serving del repositorio.
- Capacidades multilingues: solo ingles.
- No soporta generacion de texto libre, vision ni audio como tarea objetivo del adaptador.

## Casos de uso

- Triaje de tickets de soporte: dado el texto de una incidencia, el modelo devuelve la probabilidad de que sea facturacion, tecnico o fraude, y la urgencia en una escala ordenada, en un solo forward pass. Es adecuado porque combina varias preguntas sobre el mismo estado y expone probabilidades calibradas para priorizar la cola.
- Enrutamiento de llamadas a herramientas en agentes: antes de invocar una API, el modelo decide entre `tool_call`, `request_for_info` y `cannot_answer` (88,12 en When2Call), lo que evita llamadas erroneas y reduce coste en pipelines multi-paso.
- Guardrails de contenido: clasificacion de seguridad sobre entradas de usuario con el conjunto Aegis, con resistencia a inyeccion de prompts declarada, adecuado como filtro previo a un LLM generativo.
- Escalado selectivo a revision humana: usando la confianza calibrada (ECE 0,0254), se deriva solo el 20% de menor confianza y se captura el 52,6% de los errores, lo que reduce el coste de supervision en produccion.
- Decisiones de negocio estructuradas: aprobacion o denegacion de reembolsos, elegibilidad de descuentos o clasificacion de risk scoring con niveles ordenados, aprovechando el tipo `score` y el escalado de temperatura por tipo.
- Evaluacion de respuestas en pipelines de RLHF o QA: puntuar la calidad de una respuesta candidata en niveles ordenados sin generar texto, con bajo coste por item al ser un unico pase.
- Moderacion en tiempo real: al no generar tokens, la latencia es la de un forward pass del modelo base, adecuada para filtros de entrada en chat o comentarios.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el proxy local de AA Decision Index v2.1 (componentes publicos, 40% del peso total del indice, 5.556 items reservados, 0 solapamientos entrenamiento-evaluacion, promediado de simetria de 2 pases). No es una puntuacion oficial del leaderboard de Artificial Analysis.

| Benchmark (peso en el indice) | squid-1 | Notas |
|---|---:|---|
| EvalSafe-O*NET-AA (15%) | 87,57 | n=3.272; noul 93,79, choice 81,66, score 78,63 |
| When2Call (10%) | 88,12 | n=1.775; request_for_info 95,49, tool_call 86,09, cannot_answer 85,10 |
| HLE-MultiChoice v1.1 (15%) | 47,75 | n=509; tasa de declive del 60,9% |
| Proxy ponderado de 3 componentes (40%) | 72,77 | proxy local, no puntuacion oficial |

Metricas adicionales de calibracion y robustez declaradas sobre decision-v7/test:

| Metrica | Valor |
|---|---:|
| ECE | 0,0254 |
| AUROC de deteccion de errores | 0,834 |
| Errores capturados al escalar el 20% de menor confianza | 52,6% |
| Tasa de cambio en 4 formulaciones de orden | 8,9% (0% en seguridad) |
| Caida de precision bajo inyecciones no vistas | mas de 4 veces menor que la referencia |

## Requisitos de hardware

- El adaptador pesa unos 742 MB, pero requiere cargar el modelo base Inkling-2-Mini de 26.400 millones de parametros (3.400 millones activos) en bf16, lo que implica del orden de 50-55 GB de VRAM solo para pesos, mas overhead de activaciones y cache.
- GPU recomendadas: A100 80 GB o H100 80 GB para inferencia comoda en bf16; multiples GPU con `device_map="auto"` para configuraciones menores.
- No cabe en GPU de consumo (RTX 4090 de 24 GB) en bf16 sin cuantizacion del modelo base; no se publican pesos cuantizados del adaptador ni del base en el repositorio.
- Opciones de despliegue: PEFT + Transformers (`PeftModel.from_pretrained`), y el wrapper FastAPI del repositorio (`scripts/serve.py`) que expone `/v1/systemone`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras concretas; al ser un unico forward pass sin generacion, la latencia equivale a la del modelo base y es sustancialmente menor que la de un modelo generativo con cadena de pensamiento.
- El truncado middle-out en serving preserva el prefijo del estado y el bloque de pregunta/opciones, lo que permite estados largos de hasta 32.768-65.536 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| squid-1 | 26,4B totales / 3,4B activos (adaptador 742 MB) | 32.768-65.536 | Clasificacion de decision calibrada, un pase | Apache 2.0 |
| Inkling-2-Mini (base) | 26,4B / 3,4B activos | no disponible | Modelo generativo looped-MoE | Apache 2.0 |
| Clasificadores BERT/RoBERTa ajustados | 0,1-0,4B | 512-4.096 | Clasificacion supervisada por tarea | variable |
| LLM generativos con salida JSON para enrutamiento | 7-70B | 8.000-128.000 | Generacion con CoT y parseo de salida | variable |

Frente a un clasificador BERT ajustado, squid-1 ofrece multiples preguntas por peticion, opciones descritas en lenguaje natural y calibracion explicita, a cambio de un coste de inferencia mucho mayor por el modelo base de 26,4B. Frente a usar un LLM generativo como enrutador, evita la generacion de tokens y el parseo de JSON, con calibracion medida, pero no permite razonamiento abierto ni respuestas libres. No se dispone de comparaciones directas publicadas con alternativas especificas de la misma categoria.

## Limitaciones y advertencias

- Solo ingles: el modelo declara el idioma `en` y no se documenta rendimiento en castellano ni en otros idiomas.
- No es un modelo generativo: no produce texto libre, solo distribuciones sobre opciones predefinidas; no sirve para chat, redaccion ni codigo.
- Limite de 62 opciones por pregunta, etiquetadas con caracteres ASCII de un solo token; opciones fuera de ese conjunto no son representables.
- La puntuacion de 72,77 es un proxy local sobre componentes publicos del indice, no una puntuacion oficial de Artificial Analysis; el autor lo advierte explicitamente.
- HLE-MultiChoice v1.1 con 47,75 y una tasa de declive del 60,9% indica que el modelo rechaza responder en la mayoria de items de razonamiento complejo, lo que limita su uso fuera de decisiones estructuradas.
- Riesgo de alucinacion en el sentido de asignar alta probabilidad a opciones incorrectas cuando el estado es ambiguo; la calibracion mitiga pero no elimina el problema, y se recomienda usar el escalado selectivo.
- La robustez a inyeccion se declara frente a una referencia no identificada en la informacion disponible; conviene validar en el dominio propio.
- Depende del modelo base Inkling-2-Mini: hay que cargar 26,4B de parametros aunque el adaptador sea pequeno, con el coste de VRAM y latencia asociado.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia y los terminos del modelo base y de los datasets de entrenamiento (When2Call y Aegis) para el caso de uso concreto.
- No se publican pesos cuantizados ni soporte para motores de inferencia de alto rendimiento, lo que limita el despliegue en hardware de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naluj/squid-1
- Modelo base Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio GitHub con serving y benchmarks: https://github.com/naluj/squid
- Dataset When2Call: https://huggingface.co/datasets/nvidia/When2Call
- Dataset Aegis-AI-Content-Safety-Dataset-2.0: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
- Tarjeta de resultados de benchmarks: https://huggingface.co/naluj/squid-1/resolve/main/assets/benchmark_scorecard.png
