# banyaaiofficial/laguna-xs-2.1-banya-ko-r4-lora

## Resumen

Laguna XS 2.1 Banya Korean Agent LoRA (4.ª ronda) es un adaptador LoRA entrenado por banyaaiofficial sobre el modelo base poolside/Laguna-XS-2.1, un transformer de tipo mezcla de expertos (MoE) con 33.000 millones de parámetros totales y 3.000 millones activos por token. El adaptador se distribuye como un repositorio PEFT de 0,1 GB y su objetivo declarado es doble: reforzar las capacidades de agente de terminal (ejecución de tareas en línea de comandos, uso de herramientas, razonamiento multi-paso) y mejorar el seguimiento de instrucciones en coreano, sin degradar las capacidades de agente de código del modelo base.

El modelo resuelve un problema concreto: los modelos de código de propósito general rinden peor en instrucciones y evaluaciones en coreano, y este adaptador busca mantener el rendimiento en tareas de ingeniería de software (SWE-bench Multilingual) mientras se preserva o mejora ligeramente el comportamiento en coreano con ejemplos (3-shot). Es relevante ahora porque demuestra que un adaptador ligero (LoRA sobre un MoE de 33B) puede conservar el rendimiento de agente del base con un coste de entrenamiento y distribución muy reducido, y porque publica una evaluación honesta con intervalos de confianza y comparaciones contra el base medido en las mismas condiciones.

La ficha se centra en el adaptador y en el modelo base que lo sustenta; los datos de arquitectura, contexto y cuantización del base se indican cuando están disponibles en la información proporcionada y se marcan como "no disponible" cuando no lo están.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE; modelo base poolside/Laguna-XS-2.1 |
| Parámetros totales | 33B en el modelo base; el adaptador LoRA no declara su número de parámetros (no disponible) |
| Parámetros activos | 3B por token (modelo base MoE) |
| Longitud de contexto | 262.144 tokens (configuración de evaluación del adaptador con vLLM) |
| Tipos de cuantización | El adaptador se evaluó sobre Laguna-XS-2.1-INT4; el base dispone de BF16 e INT4 (no se detallan otras cuantizaciones) |
| Idiomas soportados | Coreano (ko) e inglés (en) |
| Licencia | openmdw-1.1 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el base en safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango bajo aplicado sobre poolside/Laguna-XS-2.1, un modelo MoE con 33B parámetros totales y 3B activos por token. El checkpoint publicado corresponde a la cuarta ronda de entrenamiento (paso 925). El entrenamiento combina trayectorias de agente de terminal con datos de instrucciones en coreano; la model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO, por lo que esos datos deben considerarse no disponibles.

La innovación principal no está en la arquitectura del adaptador, sino en la metodología de evaluación: todas las métricas se midieron con el arnés de agente de poolside (pool v1.0.16) sobre Harbor 0.25.0, con el base INT4 y el adaptador servidos en el mismo servidor y con la misma configuración (vLLM 0.32.0, TP2, contexto 262.144, temperature 1.0, top_k 20, top_p 1.0, modo thinking activado). El adaptador mantiene el modo thinking del base mediante etiquetas think. Esta comparación controlada permite separar el efecto del ajuste fino del efecto de la cuantización INT4 y del entorno de ejecución.

## Capacidades

- Generación de texto y razonamiento en coreano e inglés.
- Agente de terminal: ejecución de tareas en línea de comandos con razonamiento multi-paso y uso de herramientas.
- Agente de código: resolución de incidencias en repositorios reales (SWE-bench Multilingual), con soporte de PHP, C, Rust, C++, Java, JavaScript/TypeScript, Ruby y Go.
- Seguimiento de instrucciones en coreano (IFEval-Ko) con rendimiento equivalente al base.
- Comprensión lectora y tareas NLU en coreano (KLUE: YNAT, NLI, STS, MRC), con rendimiento dependiente del número de ejemplos (3-shot mejor que 0-shot).
- Modo thinking (etiquetas think) heredado del modelo base.
- Capacidad de function calling y tool calling: no se detalla explícitamente en la información disponible, aunque el uso como agente de terminal implica invocación de herramientas.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Automatización de tareas de mantenimiento en terminal: el adaptador puede ejecutar secuencias de comandos, inspeccionar repositorios y aplicar parches en entornos de CI/CD, con un rendimiento en SWE-bench Multilingual del 64,3 % y una tasa de timeouts reducida (30 de 288 intentos frente a 42 del base).
- Resolución de incidencias en repositorios multilingües: útil en equipos con código en PHP, Rust, C, Java, JavaScript/TypeScript, Ruby y Go, donde el adaptador mantiene la tasa de resolución del base (por ejemplo, 77 % en PHP, 70 % en C y Rust).
- Asistente de desarrollo para equipos coreanos: combina instrucciones en coreano con tareas de código, manteniendo IFEval-Ko en el 64,15 % y mejorando NLI 3-shot en 2,36 puntos porcentuales.
- Agente de operaciones en servidores: con contexto de 262.144 tokens, puede manejar sesiones largas de diagnóstico y ejecución de comandos sin perder el hilo de la tarea.
- Clasificación y extracción de información en coreano con ejemplos (3-shot): adecuado para pipelines de análisis documental donde se dispone de ejemplos etiquetados (YNAT 3-shot 64,79 % macro F1, NLI 3-shot 70,43 % de exactitud).
- Evaluación comparativa de adaptadores LoRA: sirve como referencia metodológica para equipos que quieran medir el efecto de un ajuste fino sobre un MoE de 33B con intervalos de confianza y comparaciones controladas contra el base.
- Prototipado de agentes de terminal de bajo coste: al ser un adaptador de 0,1 GB sobre un base INT4, permite desplegar el comportamiento de agente sin reentrenar el modelo completo.

## Benchmarks y rendimiento

Los datos proceden de la model card y comparan el adaptador con el base INT4 medido en las mismas condiciones, salvo en SWE-bench Multilingual, donde se usa la puntuación oficial del base.

| Evaluación | Base (INT4) | Adaptador | Diferencia |
|---|---|---|---|
| SWE-bench Multilingual (300 tareas, 1 intento) | 63,42 % ± 1,37 % (oficial) | 64,3 % (193/300) | Equivalente (SE ≈ ±2,8 pp) |
| Terminal-Bench 2.0 (89 tareas × 5 intentos) | 30,8 % (137/445) | 28,5 % (127/445) | No significativa (p = 0,31) |
| IFEval-Ko (159 preguntas, por prompt) | 64,78 % | 64,15 % | Equivalente (1 pregunta) |
| KLUE YNAT 3-shot (macro F1) | 63,98 | 64,79 | +0,81 pp |
| KLUE NLI 3-shot (exactitud) | 68,07 | 70,43 | +2,36 pp |
| KLUE YNAT 0-shot (macro F1) | 47,24 | 47,22 | −0,02 pp |
| KLUE NLI 0-shot (exactitud) | 58,90 | 57,80 | −1,10 pp |
| KLUE STS 0-shot (Pearson r) | 81,67 | 79,23 | −2,44 pp |
| KLUE MRC 0-shot (EM, media de 2 medidas) | 51,99 (51,81/52,17) | 48,58 (48,45/48,71) | −3,41 pp |
| Agente de terminal interno (48 tareas, 288 intentos) | reward 227, timeouts 42 | reward 224, timeouts 30 | Timeouts reducidos |
| Instrucciones de terminal en coreano (10 tareas, 30 intentos) | clean 19, timeouts 4 | clean 21, timeouts 1 | Ligera mejora |

En SWE-bench Multilingual, el desglose por lenguaje del adaptador es: PHP 33/43 (77 %), C 21/30 (70 %), Rust 30/43 (70 %), C++ 8/12 (67 %), Java 28/43 (65 %), JavaScript/TypeScript 26/43 (60 %), Ruby 26/44 (59 %) y Go 21/42 (50 %). En la comparativa con el leaderboard oficial (no enviada), el adaptador quedaría en el puesto 12 de 14 y en cuarto lugar entre los modelos de pesos abiertos. En Terminal-Bench 2.0, el base oficial de poolside obtiene 37,5 %; la diferencia con el 30,8 % medido en este entorno se atribuye a la cuantización INT4 y al entorno de ejecución, no al adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA añade un coste despreciable (repositorio de 0,1 GB); el requisito real lo marca el base de 33B parámetros. En INT4 se estima un rango aproximado de 18-22 GB de VRAM para los pesos, más el espacio para KV cache; la model card no publica una cifra oficial.
- GPU recomendadas: la evaluación se realizó con tensor paralelo 2 (TP2) sobre vLLM 0.32.0, lo que sugiere GPUs de 24-80 GB en par; para BF16 se necesita un mínimo de 66 GB de pesos, por lo que se requieren A100/H100 de 80 GB o varias GPUs.
- GPU de consumo: en INT4 podría caber en una RTX 4090 (24 GB) si se ajusta el contexto; con contexto de 262.144 tokens el KV cache hace inviable una única GPU de consumo. No hay mediciones publicadas.
- Opciones de despliegue: vLLM 0.32.0 con TP2 es el entorno validado; el adaptador es compatible con el ecosistema PEFT y podría cargarse sobre el base en otros servidores compatibles con safetensors, aunque no se documentan pruebas con llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. La model card solo reporta tasas de éxito y timeouts (27,6 % de timeouts en el base frente a 25,2 % en el adaptador en Terminal-Bench 2.0).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SWE-bench Multilingual | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Laguna XS 2.1 INT4 + Banya LoRA 4.ª ronda | 33B totales / 3B activos | 262.144 | 64,3 % (1 intento) | openmdw-1.1 | Pesos abiertos (adaptador) |
| Laguna XS 2.1 INT4 (oficial) | 33B totales / 3B activos | No disponible | 63,42 % ± 1,37 % (4 intentos) | openmdw-1.1 | Pesos abiertos |
| Laguna XS.2 (oficial) | No disponible | No disponible | 57,7 % | No disponible | Pesos abiertos |
| DeepSeek V3.2 | No disponible | No disponible | 59,0 % | No disponible | Pesos abiertos |
| GLM 5 | No disponible | No disponible | 69,7 % | No disponible | Pesos abiertos |
| MiniMax M2.5 | No disponible | No disponible | 68,3 % | No disponible | Pesos abiertos |
| Kimi K2.5 | No disponible | No disponible | 67,3 % | No disponible | Pesos abiertos |

La comparación con los modelos del leaderboard es orientativa: las puntuaciones oficiales usan 4 intentos por tarea y hasta 500 pasos, mientras que el adaptador se midió con 1 intento, lo que amplía su error estándar a aproximadamente ±2,8 pp. La comparación más fiable es contra el base INT4 medido en las mismas condiciones, donde el adaptador se mantiene equivalente.

## Limitaciones y advertencias

- El adaptador no mejora el rendimiento del base en SWE-bench Multilingual ni en Terminal-Bench 2.0; la diferencia en Terminal-Bench no es estadísticamente significativa (p = 0,31).
- Degradación en coreano 0-shot: MRC cae 3,4 pp y STS 2,4 pp respecto al base. Para tareas de comprensión lectora sin ejemplos, el adaptador es peor opción que el base.
- El rendimiento en coreano depende del formato few-shot: con 3-shot se mantiene o mejora, pero con 0-shot empeora en varias tareas KLUE.
- La evaluación de IFEval-Ko usa un subconjunto de 159 preguntas y un evaluador propio que no coincide exactamente con el oficial; los resultados son válidos solo para comparar contra el base.
- La puntuación de SWE-bench Multilingual es de un solo intento, con un error estándar de ±2,8 pp; no debe interpretarse como una mejora sobre el base.
- El adaptador se evaluó sobre el base cuantizado en INT4; el comportamiento sobre BF16 no está documentado.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos en la información disponible; al ser un ajuste sobre un modelo de código, hereda los sesgos del base.
- Licencia openmdw-1.1: es una licencia "other" que debe revisarse antes de uso comercial; la model card no detalla restricciones adicionales.
- El adaptador solo declara soporte para coreano e inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- El repositorio tiene 0 likes y 110 descargas, por lo que no cuenta con validación comunitaria amplia.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/banyaaiofficial/laguna-xs-2.1-banya-ko-r4-lora
- Modelo base: https://huggingface.co/poolside/Laguna-XS-2.1
- Agente pool de poolside: https://github.com/poolsideai/pool
- Harbor: https://github.com/harbor-framework/harbor
- Dataset IFEval-Ko: https://huggingface.co/datasets/allganize/IFEval-Ko
- Dataset KLUE: https://huggingface.co/datasets/klue/klue
- Leaderboard SWE-bench: https://www.swebench.com/
