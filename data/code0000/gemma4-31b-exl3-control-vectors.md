# Code0000/gemma4-31b-exl3-control-vectors

## Resumen

El repositorio `Code0000/gemma4-31b-exl3-control-vectors` no contiene un modelo de lenguaje en sentido estricto, sino un paquete de vectores de control (control vectors) diseñado para modificar el comportamiento de `gemma4-31b-exl3` mediante técnicas de activation steering. Lo publica el usuario Code0000 bajo licencia Apache 2.0 y está pensado para su uso con Radiance (PR #932), una implementación que aplica CAST v3, un esquema de control vectorial dividido por fases y con enrutado por dominio.

El paquete se distribuye en formato GGUF (junto con un fichero `control-vector.json` de configuración) y opera sobre la banda de capas 15 a 20 del modelo objetivo, con un router lineal de dominio en la capa 15. Su función es empujar las activaciones internas del modelo hacia comportamientos deseados en distintos dominios (instrucciones, estilo, uso de herramientas, razonamiento multi-paso) sin necesidad de reentrenar.

La relevancia de esta ficha es doble: por un lado, ilustra el estado del arte en steering ligero sobre modelos grandes; por otro, sus propios datos muestran resultados mixtos (mejora agregada de +1,62 pp en macro score pero con regresiones en tool calling y factual grounding), lo que exige cautela antes de llevarlo a producción. El autor advierte explícitamente de que la evaluación se limita a subconjuntos pequeños (típicamente n = 25 por dominio).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vectores de control (activation steering) para el modelo objetivo `gemma4-31b-exl3`; no es un modelo autónomo |
| Parametros totales | 478.464 (según safetensors del repo; corresponde al artefacto de vectores, no al modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo objetivo `gemma4-31b-exl3`) |
| Tipos de cuantizacion | GGUF (el artefacto se distribuye en este formato); cuantizaciones adicionales no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`control-vector.gguf`) más `control-vector.json` de configuración |

## Arquitectura y entrenamiento

El paquete implementa CAST v3 (Control via Activation Steering, versión 3), un esquema de control vectorial dividido por fases y con enrutado por dominio. Se aplica sobre la banda de capas 15 a 20 del modelo `gemma4-31b-exl3`, con un router lineal de dominio situado en la capa 15 que decide qué vector aplicar en cada momento. El perfil configurado es `dev`, con parámetros `alpha_think = 0.035` y `alpha_answer = 0.014`, y `think_end_id = -1` (sin marcador de fin de razonamiento).

No se dispone de información sobre el dataset de entrenamiento de los vectores, el número de tokens empleados, ni si se usó RLHF, DPO o supervisión directa para construirlos. La innovación técnica principal es la separación de fases (pensamiento frente a respuesta) y el enrutado por dominio, que permite modular el comportamiento del modelo sin reentrenar sus pesos. La integración se realiza vía Radiance (PR #932), colocando los ficheros junto al modelo `.rad` y activando `control-vector: on` en la configuración YAML.

## Capacidades

- Modificación del comportamiento del modelo objetivo en dominios específicos: instrucciones (IFEval), estilo anti-slop (WildBench), uso de herramientas (BFCL), razonamiento multi-paso (Agentic-Long) y grounding factual (SimpleQA).
- Reducción del número medio de tokens generados (−3,8 % en macro promedio), lo que se traduce en respuestas más concisas.
- Enrutado por dominio mediante router lineal en la capa 15, lo que permite aplicar vectores distintos según el tipo de tarea.
- Separación de fases pensamiento/respuesta con parámetros `alpha_think` y `alpha_answer` diferenciados.
- Compatibilidad con el ecosistema Radiance y el formato GGUF.
- No incorpora capacidades propias de generación, visión, audio ni tool calling: estas dependen íntegramente del modelo base `gemma4-31b-exl3`.

## Casos de uso

- Ajuste fino del estilo de respuesta en asistentes conversacionales: aplicar el vector de WildBench para reducir respuestas redundantes o "slop" sin reentrenar el modelo, manteniendo el tono y la estructura deseados.
- Mejora del seguimiento de instrucciones en pipelines de generación controlada: el vector de IFEval (+5,00 pp) puede emplearse en tareas donde el formato de salida es crítico, como extracción estructurada o generación de informes.
- Razonamiento multi-paso en agentes: el vector de Agentic-Long mejora +16,00 pp en tareas de uso de herramientas encadenadas, útil en orquestadores de agentes que requieren planificación secuencial.
- Reducción de coste por token en producción: la disminución del −3,8 % en tokens medios puede traducirse en ahorro directo en APIs facturadas por token, especialmente en dominios como tool calling (−13,4 %) y Agentic-Long (−15,0 %).
- Experimentación en investigación sobre interpretabilidad y steering: el paquete sirve como caso de estudio reproducible de CAST v3 con métricas por dominio y configuración pública.
- Validación de regresiones en pipelines de evaluación: dado que el autor reporta caídas en BFCL y SimpleQA, el paquete es útil para construir suites de regresión que detecten efectos colaterales del steering antes de desplegarlo.
- Control de estilo en generación de contenido editorial: el vector de WildBench (+0,33 pp) permite ajustar el registro sin cambiar el modelo subyacente, útil en sistemas con múltiples clientes y estilos.

## Benchmarks y rendimiento

Los datos provienen del `benchmark_summary.json` del autor y comparan el modelo stock frente al modelo con vectores aplicados. Las muestras son pequeñas (típicamente n = 25 por dominio), según advierte el propio README.

| Dominio | Score stock | Score steered | Δ score | Tokens stock | Tokens steered | Δ tokens |
|---|---:|---:|---:|---:|---:|---:|
| IFEval (Instruction Following) | 0,8000 | 0,8500 | +5,00 pp | 1.173,9 | 1.130,2 | −3,7 % |
| GPQA (Graduate Science) | 0,0500 | 0,0500 | +0,00 pp | 2.041,9 | 2.045,9 | +0,2 % |
| WildBench (Anti-Slop / Style) | 0,9086 | 0,9119 | +0,33 pp | 1.748,2 | 1.731,9 | −0,9 % |
| BFCL (Tool Calling) | 0,8500 | 0,8000 | −5,00 pp | 284,6 | 246,6 | −13,4 % |
| SimpleQA (Factual Grounding) | 0,0500 | 0,0000 | −5,00 pp | 426,1 | 386,2 | −9,4 % |
| Agentic-Long (Multi-Step Tool Use) | 0,0400 | 0,2000 | +16,00 pp | 777,8 | 661,4 | −15,0 % |
| Short-QA Control (Safety Gate) | 1,0000 | 1,0000 | +0,00 pp | 58,1 | 58,7 | +1,0 % |
| **Macro promedio** | **0,5284** | **0,5446** | **+1,62 pp** | **930,1** | **894,4** | **−3,8 %** |

## Requisitos de hardware

- VRAM estimada: no disponible para el paquete de vectores en sí; depende del modelo base `gemma4-31b-exl3`. Como referencia, un modelo de 31B en FP16 requiere aproximadamente 62 GB de VRAM, y en cuantización de 4 bits en torno a 18-20 GB.
- GPU recomendadas: no disponibles de forma específica para este paquete; para el modelo base de 31B se suelen emplear A100 40/80 GB, H100, L40S o configuraciones multi-GPU. En consumer, una RTX 4090 (24 GB) podría alojar el modelo base en cuantización de 4 bits, aunque no hay confirmación oficial.
- ¿Cabe en GPU consumer? Depende del modelo base y su cuantización; el paquete de vectores ocupa un tamaño de repo de 0,0 GB (prácticamente despreciable).
- Opciones de despliegue: Radiance (PR #932) con CAST v3, que es el runtime previsto por el autor. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI para la aplicación de estos vectores.
- Latencia y throughput: no disponibles. Sólo se reporta la reducción de tokens medios (−3,8 %), que puede traducirse en menor tiempo de generación, pero sin cifras absolutas.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada paquetes de control vectors comparables para el mismo modelo objetivo ni alternativas de activation steering con métricas públicas equivalentes. La comparación con modelos de lenguaje completos no sería pertinente, ya que este artefacto no es un modelo autónomo.

## Limitaciones y advertencias

- Evaluación limitada: el autor advierte que los vectores no se han evaluado en suites completas de benchmarks, sólo en subconjuntos pequeños (típicamente n = 25 por dominio), por lo que pueden existir regresiones no detectadas en otros benchmarks, casos límite o cargas de trabajo específicas.
- Regresiones documentadas: BFCL cae −5,00 pp (tool calling) y SimpleQA cae −5,00 pp (grounding factual), lo que desaconseja su uso en aplicaciones críticas de verificación de hechos o de invocación de herramientas sin validación previa.
- GPQA se mantiene en 0,0500, un valor muy bajo que sugiere que el modelo base no rinde bien en ciencia de posgrado y que el steering no lo corrige.
- SimpleQA pasa de 0,0500 a 0,0000, lo que implica un riesgo elevado de respuestas factualmente incorrectas en preguntas cortas.
- Dependencia del runtime Radiance (PR #932): no hay evidencia de compatibilidad con otros motores de inferencia, lo que limita la portabilidad.
- Idiomas soportados no disponibles: no se puede garantizar el comportamiento del steering en idiomas distintos del inglés, dado que los benchmarks reportados están en inglés.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías y recomienda validar en las tareas propias antes de desplegar.
- Fecha de creación del repositorio (2026-12-07) y número reducido de descargas (37) y likes (1): se trata de un artefacto reciente y con poca validación comunitaria.
- El tamaño del repo (0,0 GB) y el recuento de parámetros en safetensors (478.464) indican que el artefacto es ligero; no debe confundirse con los pesos del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Code0000/gemma4-31b-exl3-control-vectors
- Pull request de Radiance (PR #932): https://codeberg.org/StillDeadcode/radiance/pulls/932
- Fichero de métricas: `benchmark_summary.json` (incluido en el repositorio)
