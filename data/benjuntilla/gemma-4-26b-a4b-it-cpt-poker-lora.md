# benjuntilla/gemma-4-26B-A4B-it-cpt-poker-lora

## Resumen

`benjuntilla/gemma-4-26B-A4B-it-cpt-poker-lora` es un adaptador LoRA (Low-Rank Adaptation) construido sobre el modelo base `google/gemma-4-26B-A4B-it`, un transformer de tipo mezcla de expertos (MoE) con 26.000 millones de parametros totales y 4.000 millones activos por token, segun se deduce de su denominacion. Lo desarrolla el equipo formado por Ben Juntilla, Daniel Lee y Ash Srivastava en el contexto de la competicion White Circle Halo (pista `ft-gemma`), y su proposito es especializar el modelo en la lectura del oponente y la seleccion de accion en situaciones de póker heads-up no-limit hold'em.

El adaptador resuelve un problema muy concreto: dado un spot de juego y el historial de sesion del rival, el modelo debe inferir la actitud frente al riesgo del oponente (un oponente cuya aversion a la perdida y ponderacion de probabilidades siguen una teoria de perspectiva acumulativa, CPT, ocultas) y responder con un objeto JSON que contenga su lectura y una accion legal. Es relevante por dos motivos: demuestra que el ajuste fino con GRPO offline sobre un modelo grande de proposito general puede mejorar una habilidad de razonamiento especializada sin degradar capacidades generales, y publica un protocolo de evaluacion y auditoria de contaminacion poco habitual en adaptadores de este tipo.

El adaptador ocupa apenas 0,1 GB en el repositorio, se distribuye bajo licencia Apache 2.0 y se carga mediante la libreria PEFT. No es un modelo autonomo: requiere el modelo base de Google para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE `google/gemma-4-26B-A4B-it` |
| Parametros totales | 26B en el modelo base; el adaptador LoRA ocupa 0,1 GB |
| Parametros activos | 4B en el modelo base (segun nomenclatura A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las proyecciones de atencion q/k/v/o del modelo base, con rango 64, alpha 128 y dropout 0,05. Se entreno con GRPO offline iterativo usando la herramienta Halo 1.3.0, con `kl_beta` 0,04, tasa de aprendizaje 1e-5 y semilla 42, durante 2.131 pasos sobre 2 GPUs H100. El proceso es de dos rondas: en la ronda 1 el modelo muestreo 8 respuestas sobre cada uno de 5.000 spots de simulador etiquetados con EVs exactos de 512 rollouts (1.500 grupos tambien puntuados por White Circle); la ronda 2, que es este adaptador, se entreno desde cero sobre el modelo base con esos datos.

La funcion de recompensa combina tres terminos: 0,70 × el EV de la accion elegida contra el oponente CPT oculto, 0,15 × la precision de la lectura del oponente y 0,15 × la puntuacion de fidelidad de White Circle. El conjunto de datos de entrenamiento es `benjuntilla/gemma-4-cpt-poker-offline-grpo`. La innovacion destacable no esta en la arquitectura sino en el pipeline: GRPO offline sobre EVs exactos calculados por simulacion, con una funcion de recompensa multiobjetivo que penaliza tanto las malas decisiones como las lecturas erroneas del rival.

## Capacidades

- Generacion de texto y razonamiento especializado en póker heads-up no-limit hold'em.
- Lectura del oponente: infiere aversion a la perdida y ponderacion de probabilidades de un rival CPT oculto a partir de su historial de sesion.
- Salida estructurada en JSON con la lectura del oponente y una accion legal de entre las disponibles en el spot.
- Razonamiento multi-paso implicito: interpretar el historial, estimar el perfil del rival y seleccionar la accion con mayor EV.
- Capacidades generales del modelo base preservadas: matematicas, seguimiento de instrucciones, conocimiento y uso de herramientas (ver seccion de benchmarks).
- Soporte de tool calling y function calling heredado del modelo base.
- Capacidades multilingues heredadas del modelo base; no se documentan idiomas especificos del adaptador.

## Casos de uso

- Agentes de póker automatizados en entornos de investigacion: el adaptador produce acciones legales en formato JSON y puede integrarse en un bucle de simulacion para evaluar estrategias contra rivales con sesgos cognitivos modelados.
- Analisis de oponentes en herramientas de entrenamiento: dado el historial de un jugador, el modelo estima sus parametros de aversion a la perdida y ponderacion de probabilidades, util para generar informes de explotacion.
- Evaluacion de modelos de razonamiento bajo incertidumbre: sirve como banco de pruebas para medir si un LLM generalista puede inferir preferencias ocultas a partir de trazas de comportamiento.
- Generacion de datos sinteticos de entrenamiento: las respuestas del adaptador sobre spots nuevos pueden usarse como etiquetas aproximadas para entrenar modelos mas pequenos de decision.
- Investigacion en aprendizaje por refuerzo con recompensas compuestas: el adaptador y su receta sirven de referencia reproducible para experimentos de GRPO offline con funciones de recompensa multiobjetivo.
- Demostracion de ajuste fino eficiente: con solo 0,1 GB de pesos y 2.131 pasos en 2 H100, el equipo especializo un modelo de 26B en una tarea de decision secuencial, lo que lo convierte en un ejemplo practico para equipos con presupuesto de computo limitado.
- Auditoria de contaminacion en datasets de RL: el protocolo de comparacion de spots de entrenamiento y evaluacion (n-gramas, solapamiento de cartas, bandas disjuntas de parametros) es reutilizable en otros dominios.

## Benchmarks y rendimiento

Resultados en spots held-out nunca usados en entrenamiento, 8 respuestas por spot, EV en ciegas grandes (BB) por decision relativo a la estrategia mixta del blueprint, emparejado sobre los mismos spots, ± un error estandar. "Solo respuestas validas" puntua cada modelo sobre sus respuestas con accion legal; "protocolo" puntua todas las respuestas y juega como `check_call` las que no tienen accion legal.

| Conjunto de spots (200), muestreo, ejecucion | Ronda 2 − base, solo validas | Ronda 2 − base, protocolo | JSON valido + accion legal, base → ronda 2 |
|---|---|---|---|
| Oponentes CPT, T 0,7, top-p 0,95 (principal), primera ejecucion | +0,504 ± 0,121 (t 4,15, 189 spots) | +0,388 ± 0,103 (t 3,77) | 86,1% → 91,6% |
| Oponentes CPT, T 0,7, top-p 0,95, segunda ejecucion | +0,400 ± 0,088 (t 4,57, 188 spots) | +0,467 ± 0,102 (t 4,58) | 86,9% → 91,8% |
| Oponentes CPT, T 1,0, primera ejecucion | +0,319 ± 0,107 (t 2,97, 189 spots) | +0,558 ± 0,121 (t 4,61) | 85,7% → 81,9% |
| Control neutral (oponente sin sesgo CPT), T 0,7, segunda ejecucion | +0,030 ± 0,038 (t 0,80, 188 spots) | −0,009 ± 0,035 (t −0,25) | 86,5% → 93,8% |
| Control neutral, T 1,0, primera ejecucion | +0,119 ± 0,083 (t 1,44, 185 spots) | +0,005 ± 0,041 (t 0,13) | 85,9% → 86,4% |

Guardia de capacidad general (750 items, greedy), ronda 2 − base:

| Categoria | Items | Base | Ajustado | Ajustado − base, IC 95% |
|---|---|---|---|---|
| Matematicas | 250 | 0,980 | 0,980 | +0,000 [+0,000, +0,000] |
| Instrucciones (IFEval) | 150 | 0,880 | 0,873 | −0,007 [−0,033, +0,013] |
| Conocimiento (MMLU) | 250 | 0,864 | 0,864 | +0,000 [−0,012, +0,012] |
| Uso de herramientas (BFCL) | 100 | 0,950 | 0,940 | −0,010 [−0,030, +0,000] |
| Total | 750 | 0,917 | 0,915 | −0,003 [−0,009, +0,004] |

La mejora es especifica de los oponentes CPT: en el control neutral ninguna de las dos metricas es significativa. El equipo advierte que en los spots CPT la accion `check_call` obtiene +1,55 BB sobre la mezcla del blueprint, mas que las respuestas validas de cualquier modelo, por lo que la metrica de protocolo premia el JSON roto; la metrica de solo validas es la mas justa.

## Requisitos de hardware

- El adaptador en si ocupa 0,1 GB, pero requiere cargar el modelo base `google/gemma-4-26B-A4B-it`, cuyo peso en precision completa ronda los 52 GB en bf16 (estimacion por los 26B parametros).
- Entrenamiento: 2 GPUs H100 segun la model card.
- Evaluacion: una GPU H100 (via Modal o imagen vLLM de Halo) segun las instrucciones del autor.
- GPU recomendadas: H100 o A100 (80 GB) para inferencia en bf16; en consumer GPU solo cabe con cuantizacion agresiva del modelo base (por ejemplo, 4 bits en una RTX 4090 de 24 GB, con riesgo de degradacion).
- Despliegue: el autor documenta vLLM a traves de la imagen de Halo; al ser un adaptador PEFT, tambien puede servirse con TGI o cargarse con Transformers + PEFT. No se documenta soporte GGUF ni Ollama para el adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en póker CPT | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `benjuntilla/gemma-4-26B-A4B-it-cpt-poker-lora` | 26B (4B activos) + LoRA | no disponible | +0,400 a +0,504 BB sobre el base en spots CPT (T 0,7) | Apache 2.0 | Hugging Face |
| `google/gemma-4-26B-A4B-it` (base) | 26B (4B activos) | no disponible | Referencia (0) | Licencia Gemma 4 | Hugging Face |
| Modelos de póker especializados (por ejemplo, librerias de blueprint como Slumbot o Pluribus) | no aplica (no son LLM) | no aplica | Estrategia de referencia, sin lectura explicita del oponente | Variable | Variable |

No se dispone de datos publicos de otros adaptadores LoRA de póker sobre modelos de la misma familia, por lo que la comparativa con alternativas directas queda como no disponible.

## Limitaciones y advertencias

- El adaptador esta especializado exclusivamente en póker heads-up no-limit hold'em; fuera de ese dominio su comportamiento es el del modelo base.
- Depende del modelo base `google/gemma-4-26B-A4B-it`; no es utilizable de forma autonoma.
- Los resultados se miden contra oponentes CPT simulados con parametros en bandas concretas (aversion a la perdida en [0,35, 0,70] ∪ [1,50, 3,00] en entrenamiento, [0,72, 0,88] ∪ [1,18, 1,48] en evaluacion); el rendimiento contra oponentes reales o con otros sesgos no esta documentado.
- La metrica de protocolo premia el JSON roto en spots CPT (la accion `check_call` obtiene +1,55 BB sobre el blueprint), por lo que hay que interpretar los resultados con la metrica de solo respuestas validas.
- En T 1,0 la tasa de JSON valido con accion legal baja del 85,7% al 81,9% en la primera ejecucion, lo que indica cierta fragilidad del formato a temperaturas altas.
- Riesgo de alucinacion en la lectura del oponente: el modelo puede inferir parametros CPT inexistentes si el historial es escaso o ruidoso.
- No se documentan sesgos linguisticos ni culturales del adaptador; los del modelo base no estan detallados en la informacion disponible.
- La licencia Apache 2.0 del adaptador convive con la licencia Gemma 4 del modelo base, cuyos terminos pueden imponer restricciones adicionales al uso comercial; conviene revisar el enlace de licencia antes de desplegar.
- El repositorio no tiene descargas ni likes y fue creado en diciembre de 2026; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/benjuntilla/gemma-4-26B-A4B-it-cpt-poker-lora
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/benjuntilla/gemma-4-cpt-poker-offline-grpo
- Herramienta Halo: https://github.com/whitecircle/halo
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Perfil del autor en GitHub: https://github.com/benjuntilla
