# jstarks/Rock-Soup-Lunch-Majorana-1-WSP

## Resumen

Rock-Soup-Lunch-Majorana-1-WSP es un ajuste de pesos en espacio de pesos (*weight-space programming*) sobre el modelo Apache-2.0 SyzygyResearch/Majorana-1, publicado por jstarks en Hugging Face como un GGUF autónomo y listo para usar sin adaptadores LoRA en tiempo de ejecución. Empaqueta seis mejoras de consolidación y de ejecución procedentes de distintos repositorios en un único artefacto de 5,887 GiB pensado para GPUs de consumo de 12 GB.

El modelo base Majorana-1 es un MoE de 26,07B parámetros con arquitectura *inkling2_loop* de bucle triple. El artefacto distribuido cuantiza los pesos a 3.555.288.180 parámetros efectivos y se publica bajo licencia Apache-2.0 con formato GGUF para llama.cpp, lo que permite su despliegue con servidor compatible con endpoints.

Su relevancia reside en la mejora medida sobre el modelo base: una ganancia media de +3,36 puntos porcentuales (104,21% de retención) en una batería de 1.362 tareas repartidas entre gsm8k, ifeval, humaneval_plus, math_500, mmlu_redux y bfcl_v3, con menos VRAM (-505 MiB) que servir un adaptador LoRA en tiempo de ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE inkling2_loop (bucle triple), base SyzygyResearch/Majorana-1 |
| Parametros totales | 26,07B en el modelo base; 3.555.288.180 parametros efectivos en el GGUF cuantizado |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible de forma nativa; las evaluaciones usaron -c 8192, -c 16384 y -c 24576 |
| Tipos de cuantizacion | GGUF cuantizado; KV cache q5_1/q4_0 en las evaluaciones |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (5,887 GiB; tamano de repo 7,1 GB) |

## Arquitectura y entrenamiento

El modelo base SyzygyResearch/Majorana-1 emplea una arquitectura MoE denominada inkling2_loop con tres bucles de apilamiento y 26,07B parametros. Rock-Soup-Lunch-Majorana-1-WSP aplica programacion en espacio de pesos (WSP), una tecnica que fusiona directamente en los pesos los efectos de un adaptador de tipo *control vector* sin necesidad de cargar LoRA en tiempo de ejecucion. El autor describe seis mejoras de consolidacion y ejecucion combinadas en un unico fichero GGUF autocontenido.

No se dispone de informacion sobre el corpus de entrenamiento original del modelo base (numero de tokens, composicion del dataset, procesos de RLHF o DPO). La model card menciona un bucle de autoaprendizaje recursivo (*recursive self-learning*, RSL) evaluado en cinco pilares con conjuntos publicos de Hugging Face (CounterFact, MQuAKE-Remastered, MemoryAgentBench, SQuAD y una bateria de seguridad y retencion), pero no detalla el procedimiento de entrenamiento subyacente.

## Capacidades

- Generacion de texto conversacional en formato GGUF.
- Razonamiento matematico: evaluado en math_500 (500/500) y gsm8k.
- Generacion y resolucion de codigo: evaluado en humaneval_plus (164/164).
- Seguimiento de instrucciones: evaluado en ifeval (541/541, 834 instrucciones).
- Conocimiento general y seleccion multiple: evaluado en mmlu_redux.
- Llamada a funciones y herramientas: evaluado en bfcl_v3 (subconjuntos simple, multiple, parallel, irrelevance y live_simple).
- Soporte de plantilla de chat Jinja (--jinja) y servidor compatible con endpoints.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente conversacional en local para equipos de desarrollo: el GGUF cabe en GPUs de 12 GB y se despliega con llama.cpp o un servidor compatible con endpoints, lo que permite ofrecer un chatbot interno sin depender de la nube.
- Generacion de codigo en pipelines de integracion: la puntuacion de 88,41% en humaneval_plus (145/164) con tool calling bfcl_v3 lo hace apto para asistentes de codigo que ejecutan herramientas y validan resultados antes de abrir un pull request.
- Resolucion de problemas matematicos en entornos academicos: con un 79,60% en math_500 puede emplearse como tutor o corrector en plataformas de ejercicios, con supervision humana en el nivel 5 de dificultad, donde la retencion baja al 92,59%.
- Automatizacion de agentes con llamadas a funciones: la puntuacion del 84,00% en bfcl_v3 permite integrar el modelo en orquestadores que invocan APIs mediante function calling en flujos multi-paso.
- Evaluacion de tecnicas de programacion en espacio de pesos: como artefacto de referencia, sirve para reproducir experimentos de consolidacion WSP y de autoaprendizaje recursivo sobre un modelo base Apache-2.0.
- Prototipado en estaciones de trabajo de 12 GB: la reduccion de 505 MiB de VRAM frente a servir un LoRA en tiempo de ejecucion facilita ejecutar el modelo junto a otros procesos en una unica GPU de consumo.
- Cumplimiento de instrucciones en tareas de formato: la puntuacion de 69,18% en inst_level_strict de ifeval permite usarlo para generar informes estructurados y salidas con restricciones de formato en pipelines internos.

## Benchmarks y rendimiento

Las cifras proceden de EvalScope con temperature=0.0 y max_tokens=2048; la columna Base corresponde a Majorana-1 sin el ajuste WSP.

| Benchmark | Split | Metrica | Base (%) | Rock-Soup-Lunch (%) | Delta |
|---|---|---:|---:|---:|---:|
| gsm8k | 50/1.319 | accuracy | 96,00 | 98,00 | +2,00 |
| ifeval | 541/541 | prompt_level_strict | 68,95 | 67,84 | -1,11 |
| humaneval_plus | 164/164 | accuracy | 82,32 | 88,41 | +6,09 |
| math_500 | 500/500 | accuracy | 79,20 | 79,60 | +0,40 |
| mmlu_redux | 57/5.700 | accuracy | 71,93 | 80,70 | +8,77 |
| bfcl_v3 | 50/4.441 | accuracy | 80,00 | 84,00 | +4,00 |
| Media de 6 benchmarks | 1.362 tareas | — | 79,73 | 83,09 | +3,36 |

Desglose por dificultad de math_500:

| Nivel | Num | Base (%) | Rock-Soup-Lunch (%) | Delta |
|---|---:|---:|---:|---:|
| Level 1 | 43 | 95,35 | 97,67 | +2,32 |
| Level 2 | 90 | 96,67 | 92,22 | -4,45 |
| Level 3 | 105 | 85,71 | 90,48 | +4,77 |
| Level 4 | 128 | 75,78 | 80,47 | +4,69 |
| Level 5 | 134 | 60,45 | 55,97 | -4,48 |

Datos adicionales de la model card: en humaneval_plus completo el modelo genera 377,2 tokens por tarea frente a 472,6 del base (-20,2%) resolviendo 10 tareas mas; la densidad de inteligencia pasa de 13,51 a 14,08 puntos/GB.

## Requisitos de hardware

- VRAM estimada: el artefacto pesa 5,887 GiB; con -np 2 -c 8192 el consumo medido es de 7.301 MiB frente a 7.806 MiB del base con LoRA en tiempo de ejecucion (-505 MiB).
- GPU recomendadas: el autor indica que es un artefacto directo para GPUs de consumo de 12 GB; no se han publicado recomendaciones para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB con las configuraciones probadas (-c 8192, -np 2).
- Opciones de despliegue: llama.cpp (etiqueta library_name: gguf), servidor compatible con endpoints; las evaluaciones usaron --jinja, --cache-ram 0, -ctk q5_1 -ctv q4_0 y -fa on.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rock-Soup-Lunch-Majorana-1-WSP | 3,55B efectivos en GGUF (base 26,07B MoE) | no disponible | Media 83,09% en 6 benchmarks | Apache-2.0 | GGUF en Hugging Face |
| SyzygyResearch/Majorana-1 (base) | 26,07B MoE inkling2_loop | no disponible | Media 79,73% en los mismos 6 benchmarks | Apache-2.0 | Hugging Face |
| Modelos comparables de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos del modelo base ni del ajuste.
- Riesgo de alucinacion no cuantificado; en math_500 el nivel 2 y el nivel 5 retroceden frente al base (-4,45 y -4,48 puntos), lo que sugiere degradacion localizada.
- En ifeval la mejora no se mantiene: prompt_level_strict baja 1,11 puntos y inst_level_strict 0,24 puntos frente al base.
- El subconjunto multi_turn_long_context de bfcl_v3 se excluyo porque el bucle de llamadas multi-turno de EvalScope superaba los 16.384 tokens por slot; el contexto efectivo en flujos agenticos largos no esta validado.
- Los resultados de mmlu_redux y bfcl_v3 usan subconjuntos reducidos (57 y 50 tareas), por lo que la incertidumbre estadistica es elevada; solo ifeval, humaneval_plus y math_500 se evaluaron completos.
- Idiomas soportados no disponibles: no se garantiza calidad fuera del ingles, que es el idioma de los benchmarks.
- Licencia Apache-2.0 permite uso comercial, pero la citada informacion no especifica terminos adicionales del modelo base.
- La model card no documenta la arquitectura interna real del cuantizado ni los parametros activos del MoE, lo que limita estimar el coste por token aparte de las mediciones del autor.

## Enlaces

- [Hugging Face: jstarks/Rock-Soup-Lunch-Majorana-1-WSP](https://huggingface.co/jstarks/Rock-Soup-Lunch-Majorana-1-WSP)
- Modelo base: SyzygyResearch/Majorana-1 (enlace no disponible en la informacion proporcionada)
