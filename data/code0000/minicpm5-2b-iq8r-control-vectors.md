# Code0000/minicpm5-2b-iq8r-control-vectors

## Resumen

Este repositorio no contiene un modelo de lenguaje completo, sino un paquete de vectores de control (control vectors) de tipo CAST v3 diseñado para el modelo `minicpm5-2b-iq8r` en formato GGUF. Los vectores de control son artefactos de inferencia que permiten la manipulación de activaciones (activation steering) durante la generación, modificando el comportamiento del modelo objetivo sin reentrenar sus pesos. El autor es el usuario de Hugging Face Code0000, y el paquete está pensado para su uso con el runtime Radiance (PR #932).

El paquete se distribuye bajo licencia Apache 2.0 y se compone de un fichero `control-vector.gguf` junto con un fichero de configuración `control-vector.json`. Según la model card, aplica un perfil etiquetado como "universal" con una banda de steering sobre las capas 14 a 23 y un router lineal de dominio en la capa 15. El objetivo declarado es mejorar agregadamente el rendimiento del modelo base en tareas de instrucciones, estilo, tool calling y uso de herramientas multi-paso.

La relevancia de este artefacto es acotada: no es un modelo autónomo, sino un complemento que requiere el modelo base `minicpm5-2b-iq8r` y el runtime Radiance para funcionar. Su interés técnico reside en que documenta una metodología de steering por fases con resultados medidos por dominio, aunque con muestras pequeñas y sin evaluación completa de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vectores de control (activation steering) para un modelo transformer subyacente; no es un modelo independiente |
| Parametros totales | 247.808 (dato reportado en safetensors del repo; corresponde al artefacto, no al modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo base `minicpm5-2b-iq8r`) |
| Tipos de cuantizacion | El modelo base se distribuye en IQ8R; el artefacto de control se entrega en GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`control-vector.gguf`) mas `control-vector.json` de configuracion |

## Arquitectura y entrenamiento

El artefacto es un paquete de vectores de control CAST v3, una técnica de activation steering que inyecta direcciones en el espacio de activaciones de capas intermedias para modular el comportamiento del modelo sin modificar sus pesos. La configuración reportada especifica un perfil "universal", una banda de steering que abarca las capas 14 a 23, un router lineal de dominio en la capa 15, y parámetros de intensidad `alpha_think = 0.085` y `alpha_answer = 0.02`. El valor `think_end_id = -1` indica que no se define un token de fin de razonamiento explícito para el steering.

No se detalla en la información disponible el procedimiento de construcción de los vectores (número de prompts de calibración, composición del dataset, método de extracción de direcciones ni proceso de validación). Tampoco se especifica si hubo entrenamiento supervisado, RLHF o DPO asociado. La model card únicamente indica que la evaluación se realizó sobre subconjuntos reducidos por dominio, típicamente `n = 25` prompts por dominio, lo que limita la robustez estadística de los resultados.

## Capacidades

- Modulación del comportamiento del modelo base `minicpm5-2b-iq8r` mediante steering de activaciones en las capas 14 a 23.
- Enrutamiento por dominio mediante un router lineal en la capa 15, que selecciona la dirección de control adecuada según el tipo de tarea.
- Mejora reportada en tareas de estilo y anti-slop (WildBench: +3,64 pp).
- Mejora reportada en tool calling (BFCL: +5,00 pp) con reducción de tokens del 11,7 %.
- Mejora reportada en uso de herramientas multi-paso (Agentic-Long: +4,00 pp).
- No altera el rendimiento en instrucciones (IFEval), ciencia de posgrado (GPQA), QA factual (SimpleQA) ni control corto de seguridad según los datos del autor.
- No incorpora capacidades nuevas (visión, audio, agentes) por sí mismo; solo modula las del modelo base.
- No soporta tool calling ni razonamiento multi-paso de forma autónoma: depende enteramente del modelo subyacente.

## Casos de uso

- Ajuste de estilo en asistentes conversacionales: el vector de control reduce el estilo "slop" en las respuestas (mejora de +3,64 pp en WildBench) y puede aplicarse sobre el modelo base para producir respuestas más naturales sin reentrenar.
- Optimización de pipelines de tool calling: la mejora de +5,00 pp en BFCL y la reducción del 11,7 % en tokens generados lo hacen adecuado para escenarios donde el coste por token y la precisión de llamadas a funciones son críticos.
- Agentes multi-paso con presupuesto de tokens limitado: la mejora en Agentic-Long (+4,00 pp) y la reducción de tokens (-4,0 %) permiten ejecutar flujos de razonamiento encadenado con menor consumo.
- Experimentación en activation steering: sirve como caso de estudio reproducible de la metodología CAST v3 con parámetros y bandas de capas documentados, útil para investigadores que quieran replicar o adaptar la técnica.
- Despliegue en entornos con runtime Radiance: integrable mediante configuración YAML (`control-vector: on`) junto al fichero `.rad` del modelo base, sin necesidad de modificar el pipeline de inferencia existente.
- Evaluación comparativa de técnicas de control: permite medir el impacto de un paquete de vectores sobre un modelo pequeño (2B) en dominios acotados, como base para decidir si merece la pena adoptar steering en producción.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor y comparan el modelo base (stock) frente al modelo con vectores aplicados (steered), sobre subconjuntos reducidos por dominio (típicamente `n = 25`).

| Benchmark | Stock | Steered | Delta | Tokens stock | Tokens steered | Delta tokens |
|---|---:|---:|---:|---:|---:|---:|
| IFEval (instrucciones) | 0,8500 | 0,8500 | +0,00 pp | 363,7 | 374,9 | +3,1 % |
| GPQA (ciencia de posgrado) | 0,0500 | 0,0500 | +0,00 pp | 1.987,5 | 1.974,2 | -0,7 % |
| WildBench (estilo / anti-slop) | 0,6470 | 0,6834 | +3,64 pp | 1.562,9 | 1.549,7 | -0,8 % |
| BFCL (tool calling) | 0,8000 | 0,8500 | +5,00 pp | 792,0 | 699,5 | -11,7 % |
| SimpleQA (grounding factual) | 0,0000 | 0,0000 | +0,00 pp | 173,8 | 182,8 | +5,2 % |
| Agentic-Long (multi-paso) | 0,0800 | 0,1200 | +4,00 pp | 640,5 | 614,7 | -4,0 % |
| Short-QA Control (seguridad) | 0,9500 | 0,9500 | +0,00 pp | 45,5 | 46,7 | +2,8 % |
| **Media macro** | **0,4824** | **0,5005** | **+1,81 pp** | **795,1** | **777,5** | **-2,2 %** |

## Requisitos de hardware

- El artefacto no requiere hardware propio más allá del necesario para el modelo base `minicpm5-2b-iq8r`; el coste adicional de aplicar los vectores es despreciable.
- Al tratarse de un modelo de 2B en cuantización IQ8R, la inferencia cabe holgadamente en GPUs de consumo: una RTX 3060 de 12 GB o superior es suficiente; también en GPUs de 8 GB con margen.
- GPU profesionales (A100, H100) no son necesarias para el modelo base, aunque pueden usarse para despliegues de alto throughput.
- El despliegue requiere el runtime Radiance (PR #932) con soporte de control vectors; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- No se proporcionan datos de latencia ni throughput. La reducción de tokens generados (-2,2 % de media, hasta -11,7 % en BFCL) puede traducirse en una mejora proporcional de throughput, pero no se cuantifica.

## Comparativa con modelos similares

No disponible. No se conocen en la información proporcionada otros paquetes de vectores de control CAST v3 comparables para este modelo base, ni se ofrecen alternativas de la misma categoría con datos de rendimiento contrastables.

## Limitaciones y advertencias

- Evaluación incompleta: los vectores no se han evaluado sobre suites completas de benchmarks, solo sobre subconjuntos reducidos (típicamente `n = 25` prompts por dominio), lo que implica baja potencia estadística y posible existencia de regresiones no detectadas.
- Dependencia total del modelo base: sin `minicpm5-2b-iq8r` y el runtime Radiance, el artefacto no es funcional.
- Riesgo de regresión en dominios no cubiertos: el autor advierte explícitamente de posibles regresiones en otros benchmarks, casos límite o cargas de trabajo específicas.
- Rendimiento factual nulo en SimpleQA (0,0000 en ambos casos): el steering no corrige la falta de grounding factual del modelo base.
- GPQA muy bajo (0,0500): el modelo base tiene capacidad limitada en ciencia de posgrado y el steering no la mejora.
- Sesgos: no se documentan sesgos específicos, pero al no haber evaluación amplia no puede descartarse que el steering amplifique sesgos del modelo base.
- Idiomas: no se especifican los idiomas soportados; dependen del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad de validar el comportamiento en producción recae en el integrador.
- El repositorio tiene un tamaño de 0,0 GB y 31 descargas, con 0 likes: madurez y adopción muy limitadas, sin evidencia de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Code0000/minicpm5-2b-iq8r-control-vectors
- Radiance (PR #932): https://codeberg.org/StillDeadcode/radiance/pulls/932
