# gc558/Qwen4-35B-A3B-G1-RL-ep025-LoRA

## Resumen

Qwen4-35B-A3B-G1-RL-ep025-LoRA es un adaptador LoRA de tipo PEFT publicado por el usuario gc558 sobre el modelo base Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales y unos 3.000 millones activos segun la nomenclatura del identificador. El adaptador se ha entrenado con aprendizaje por refuerzo para actuar como agente de interfaz grafica (GUI agent), especializandose en tareas de escritorio reales sobre entornos OSWorld a resolucion 1920x1080.

El problema que aborda es el de los agentes que operan ordenadores mediante raton y teclado: interpretar la pantalla actual, planificar acciones multi-paso y ejecutar comandos sobre aplicaciones ofimaticas. El adaptador parte de un checkpoint SFT (ep0.25) del mismo autor y aplica nueve rondas de RL online profundo, pasando del 48,17 % al 51,22 % en el conjunto oficial OSWorld-328, con una mejora estadisticamente significativa de +7,80 puntos porcentuales en el subconjunto in-domain (p = 0,0166, McNemar exacto de dos colas).

Su relevancia radica en que muestra un protocolo de RL sobre modelos MoE con LoRA de rango bajo (r=16, alpha=32) aplicado a un numero muy reducido de pasos de optimizador (33 acumulados en 9 olas), con resultados medidos sobre tareas de escritorio. El repositorio pesa 3,7 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (base Qwen4-35B-A3B) con adaptador LoRA PEFT |
| Parametros totales | 35.000 millones (modelo base); adaptador LoRA: no disponible |
| Parametros activos | 3.000 millones (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |
| Rango LoRA | r=16, alpha=32 |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Libreria | peft |
| Tamano del repositorio | 3,7 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un modelo MoE de 35B parametros totales y 3B activos por token. El entrenamiento LoRA usa la configuracion `all_linear_moe` con rango r=16 y alpha=32, es decir, se adaptan las capas lineales del bloque MoE. El procedimiento de RL consta de 9 olas de RL online profundo con 33 pasos de optimizador acumulados, 16 tareas por ola con G=8 generaciones por tarea, y una combinacion de CISPO, Score Centering, TIS=2.0 y normalizacion 1/L sobre la media de trayectoria. Los hiperparametros incluyen beta_KL=0.01 y una tasa de aprendizaje con decaimiento de 1e-5 a 7e-6.

El punto de partida es el checkpoint SFT ep0.25 del mismo autor (Qwen4-35B-A3B-G1-SFT-ep025-LoRA). Las interacciones se recogen en entornos de escritorio OSWorld a 1920x1080 en vivo, con 328 tareas evaluadas en el conjunto oficial, 205 in-domain y 123 out-of-domain held-out, mas un test100 sellado. El RL produce una ganancia in-domain de +7,80 pp (+28/-12) con McNemar p=0,0166, mientras que el rendimiento out-of-domain baja de 65,85 % a 60,98 %; el test100 sellado sube al 55,00 %, por encima del split de entrenamiento (48,78 %), lo que el autor interpreta como ausencia de sobreajuste.

## Capacidades

- Agente de interfaz grafica: ejecucion de acciones sobre escritorio a 1920x1080 en entornos OSWorld.
- Automatizacion ofimatica: mejoras especificas en LibreOffice Writer (+22,7 pp), Impress (+12,8 pp), Calc y tareas multi-aplicacion (+5,6 pp).
- Razonamiento multi-paso orientado a trayectorias: planificacion y ejecucion secuencial de acciones de computador.
- Formato de accion parseable: tasa de validez de parseo del 99,98 % en el checkpoint RL.
- Entrenado via RL con aprendizaje por refuerzo de trayectoria (CISPO), no meramente SFT.
- Soporte de function calling / tool calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades de vision o audio: no disponibles explicitamente (aunque el agente GUI implica entrada visual del escritorio).

## Casos de uso

- Automatizacion de tareas ofimaticas: el adaptador ejecuta flujos en LibreOffice Writer, Impress y Calc sobre un escritorio real, aprovechando las ganancias medidas en esas aplicaciones para tareas repetitivas de edicion y formateo.
- Evaluacion de agentes GUI en investigacion: sirve como referencia reproducible con resultados publicados sobre OSWorld-328 (51,22 %) y un test100 sellado (55,00 %) para comparar tecnicas de RL sobre MoE.
- Agentes de escritorio en pipelines internos: puede integrarse en entornos controlados tipo OSWorld para automatizar interacciones multi-paso entre aplicaciones (flujos multi_apps con +5,6 pp de mejora).
- Base para ajuste fino adicional: al ser un adaptador LoRA (r=16) sobre Qwen4-35B-A3B, permite continuar el entrenamiento con coste reducido de memoria frente al ajuste completo.
- Investigacion en RL para modelos MoE: el protocolo de 9 olas y 33 pasos con CISPO, Score Centering y TIS resulta reutilizable para experimentos de refuerzo sobre arquitecturas de mezcla de expertos.
- Generacion de trayectorias sinteticas de escritorio: el agente puede producir episodios de acciones sobre GUI que sirvan como datos de entrenamiento para otros modelos de agente.

## Benchmarks y rendimiento

Resultados oficiales OSWorld-328 (T=0.0, top_p=1.0, G=1, seed=42, 328/328 validos):

| Checkpoint | Etapa | OSWorld-328 | In-Domain (n=205) | OOD Held-Out (n=123) | test100 sellado | Parse valido |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-G1-SFT-ep025-LoRA | SFT pre-RL (ep0.25) | 48,17 % (158/328) | 37,56 % | 65,85 % | 54,00 % | 100,00 % |
| Qwen4-35B-A3B-G1-RL-ep025-LoRA | RL MoE 9 olas (33 pasos) | 51,22 % (168/328) | 45,37 % (+7,80 pp, p=0,0166) | 60,98 % | 55,00 % | 99,98 % |

Ganancia in-domain: +7,80 pp (+28/-12, McNemar exacto de dos colas, p=0,0166). El split de entrenamiento (rl_train164) alcanza 48,78 %, por debajo del test100 sellado (55,00 %).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El modelo base tiene 35B parametros totales y 3B activos, pero no se indican requisitos concretos ni cuantizaciones evaluadas.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible explicitamente; el adaptador es PEFT/LoRA y requiere cargar Qwen4-35B-A3B base para inferencia.
- Latencia y throughput estimados: no disponibles.
- Nota: el agente se evaluo sobre entornos de escritorio 1920x1080, lo que implica una carga adicional de captura e inferencia visual no cuantificada en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento OSWorld-328 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-G1-RL-ep025-LoRA (este) | 35B MoE (3B activos) + LoRA | no disponible | 51,22 % | Apache 2.0 | HF (repo gc558) |
| Qwen4-35B-A3B-G1-SFT-ep025-LoRA | 35B MoE (3B activos) + LoRA | no disponible | 48,17 % | Apache 2.0 (modelo base) | HF (mismo autor) |
| Otros agentes OSWorld | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos con otros modelos de agentes GUI en la informacion proporcionada.

## Limitaciones y advertencias

- Descenso out-of-domain: el rendimiento OOD held-out baja de 65,85 % a 60,98 % tras el RL, por lo que la mejora no se generaliza uniformemente fuera de la distribucion de entrenamiento.
- Dependencia del entorno: los resultados se obtienen en OSWorld a 1920x1080; el comportamiento fuera de ese entorno no esta documentado.
- Necesita el modelo base: es un adaptador LoRA y requiere cargar Qwen4-35B-A3B para funcionar; no es autocontenido.
- Idiomas no especificados: la model card no declara cobertura linguistica.
- Contexto no especificado: no se indica la longitud de contexto del modelo base utilizada en la evaluacion.
- Riesgo de alucinacion: no se documenta analisis de alucinacion; en tareas GUI, los errores de parseo existen (tasa de validez 99,98 %, no 100 %).
- Sesgos: no se reportan; los sesgos del modelo base Qwen4-35B-A3B no estan descritos en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar terminos del modelo base Qwen4-35B-A3B.
- Uso en produccion: no hay datos de latencia, throughput ni coste de inferencia publicados.

## Enlaces

- Hugging Face: https://huggingface.co/gc558/Qwen4-35B-A3B-G1-RL-ep025-LoRA
- Repositorio de codigo y reporte completo Stage 11: https://github.com/gcgarychen25/G1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
