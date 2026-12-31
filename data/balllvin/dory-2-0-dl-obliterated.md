# balllvin/dory-2.0-DL-OBLITERATED

## Resumen

Dory 2.0 Dynamic Looping (DL) es un checkpoint en precisión completa BF16 derivado de Dory2.0-4B-OBLITERATED, publicado por el desarrollador balllvin. Implementa un transformer con "looping" dinámico: en lugar de ejecutar siempre el mismo número de pasadas por los bloques del transformer, incluye un router (`router.d2rt`) que inspecciona cada prompt antes de la generación y elige 1, 2 o 4 pasadas (loops) para ese turno. El modelo tiene 4.116.202.816 parámetros y ocupa unos 8,3 GB en disco.

La propuesta resuelve un compromiso típico de los modelos con "looped transformer": más pasadas mejoran la calidad en razonamiento y código, pero disparan el coste computacional, especialmente en tareas agénticas de múltiples turnos donde muchas interacciones son triviales. El router permite reducir la profundidad efectiva en esos pasos. El autor publica además comparativas entre 1, 2 y 4 loops sobre el mismo checkpoint.

Es relevante ahora porque es una versión preliminar de una línea de trabajo más amplia (el "super dynamic looping" por token está en desarrollo) y porque ilustra un mecanismo poco común en modelos abiertos: control dinámico de profundidad de cómputo por turno. El modelo está marcado como "abliterated" (eliminación de mecanismos de rechazo), lo que condiciona sus usos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con "dynamic looping" (looped transformer) derivado de Nemotron, con router de profundidad por turno |
| Parametros totales | 4.116.202.816 (~4,1 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la información proporcionada; el repositorio se distribuye en BF16 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | openmdw-1.1 (etiquetada como `other` en el Hub) |
| Formato de pesos | safetensors (BF16), más fichero `router.d2rt` |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo "looped": los bloques se reutilizan en varias pasadas antes de producir la salida, y el número de pasadas (1, 2 o 4) puede variar. La variante DL añade un router pequeño que lee el prompt una vez por turno y decide la profundidad; la decisión se mantiene fija durante toda la respuesta de ese turno. El modelo base es Dory2.0-4B-OBLITERATED, que a su vez se apoya en una arquitectura de tipo Nemotron. No se detallan en la model card el número de capas, la dimensión oculta ni el mecanismo de atención concreto.

No hay información pública sobre el dataset de entrenamiento, el número de tokens, la composición de datos ni si se aplicó RLHF o DPO. El único dato diferencial de entrenamiento que aparece es el ajuste del router y la comparativa entre configuraciones de profundidad. El autor señala que el "super dynamic looping" (SDL), que ajustaría la profundidad token a token dentro de una misma respuesta, está en desarrollo; esta versión solo decide una vez por turno.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento y generación de código, con resultados medidos en BigCodeBench Hard.
- Uso agéntico en entornos de terminal (Terminal Bench 2 1), con turnos múltiples de shell.
- Modo "natural thinking" habilitado en las evaluaciones (razonamiento extendido antes de responder).
- Control dinámico de profundidad de cómputo por turno mediante el router incluido.
- No se documentan capacidades de visión, audio, tool calling estructurado ni ventana de contexto concreta.

## Casos de uso

- Agentes de terminal y automatización de shell: el modelo está evaluado específicamente en Terminal Bench 2 1, donde con profundidad dinámica completa más del doble de turnos de media que con 4 loops (10 frente a 5) y sin paradas por repetición. Es adecuado para flujos de diagnóstico, revisión de sistemas y tareas de tipo `git fix`.
- Asistentes de código en producción: puede integrarse en pipelines que generen parches o scripts, con la ventaja de que el router reduce la profundidad en prompts sencillos y la mantiene en los difíciles.
- Evaluación e investigación sobre dynamic compute: el checkpoint y sus trazas (publicadas en el dataset `dory-2-dl-eval-results`) sirven para estudiar el compromiso entre profundidad, tokens generados y precisión en modelos con looping.
- Razonamiento de un solo turno con presupuesto de cómputo variable: útil en entornos donde se quiere adaptar el coste por petición según la dificultad estimada del prompt.
- Prototipado de agentes multi-turno con control de coste: al reducir loops en comprobaciones rutinarias, se evita quemar presupuesto en pasos triviales, como ilustra la comparativa de Terminal Bench 2 1.
- Servicio local de generación de texto vía API compatible con OpenAI: el repositorio `dory2-infer` expone un servidor CUDA en Python (`serve_dory2_openai.py`) que sirve el modelo con el router en un puerto local.

## Benchmarks y rendimiento

Datos publicados por el autor con decodificación greedy y "natural thinking" habilitado, sobre el mismo checkpoint BF16:

| Benchmark | Dynamic | 4 loops | 2 loops | 1 loop |
|---|---|---|---|---|
| BigCodeBench Hard | 2 / 15 (13%) | 4 / 15 (27%) | 4 / 15 (27%) | 2 / 15 (13%) |
| Terminal Bench 2 1 | 2 / 12 (17%) | 0 / 12 (0%) | 1 / 12 (8%) | 3 / 12 (25%) |
| BigCodeBench Hard tokens | 58.551 | 52.695 | 75.655 | 72.275 |
| BigCodeBench Hard pases efectivos | 234.204 | 210.780 | 151.310 | 72.275 |
| Terminal Bench 2 1 tokens | 30.650 | 8.311 | 18.902 | 54.379 |
| Terminal Bench 2 1 pases efectivos | 47.586 | 33.244 | 37.804 | 54.379 |

Observaciones del autor: en BigCodeBench Hard el router mantuvo los 15 prompts a 4 loops; en Terminal Bench 2 1 obtuvo 0 paradas por bucle de repetición frente a 2 con 1 loop. Los porcentajes están redondeados. No hay datos de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- Tamaño del checkpoint: 4,1 B parámetros en BF16, unos 8,3 GB en disco, lo que implica aproximadamente 8-9 GB de VRAM solo para pesos en BF16.
- No se proporcionan requisitos de VRAM ni GPUs recomendadas en la información disponible.
- Por tamaño de pesos, cabe en GPUs de consumo con 16 GB o más (por ejemplo, RTX 4080/4090); no hay confirmación oficial de comportamiento en GPUs más pequeñas.
- El despliegue documentado es el servidor CUDA en Python del repositorio `dory2-infer`, con API compatible con OpenAI.
- No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, ni se publican datos de latencia o throughput.
- El router `router.d2rt` debe pasarse como argumento al servidor (`--router`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Dory 2.0 Dynamic Looping (este) | 4,1 B | No disponible | openmdw-1.1 | Router de profundidad por turno; BF16 |
| Dory2.0-4B-OBLITERATED (base) | ~4 B | No disponible | No disponible | Modelo del que deriva; sin el router DL |
| Alternativas de 4 B con contexto largo | No disponible | No disponible | No disponible | No se han encontrado comparables en la información proporcionada |

No se aporta información suficiente para comparar con otros modelos abiertos de tamaño similar; las únicas referencias del autor son las configuraciones 1, 2 y 4 loops del propio checkpoint.

## Limitaciones y advertencias

- Solo soporta inglés (`en`); no hay datos de rendimiento en castellano.
- Es un modelo "abliterated": los mecanismos de rechazo del modelo base han sido eliminados deliberadamente, por lo que puede generar contenido que otros modelos rechazarían. Requiere filtros de salida si se usa en producción.
- El router decide la profundidad una sola vez por turno; no ajusta la profundidad token a token (SDL está en desarrollo), por lo que los turnos largos de razonamiento mantienen una profundidad fija.
- En BigCodeBench Hard, la configuración dinámica obtiene 13 % frente al 27 % de 4 loops: la ganancia no es uniforme y depende de la tarea.
- Riesgo de bucles de repetición documentado: 2 paradas por repetición con 1 loop en BigCodeBench Hard, frente a 0 con la configuración dinámica.
- No hay datos publicados de sesgos, alucinación ni evaluación de seguridad.
- El modelo tiene solo 49 descargas y 1 like en el Hub y fue creado el 27 de diciembre de 2026: es un lanzamiento muy reciente y poco validado por la comunidad.
- La licencia aparece como `other` en los metadatos del Hub y como `openmdw-1.1` en la model card; conviene revisar los términos concretos antes de un uso comercial.
- No se especifica la longitud de contexto soportada, lo que limita la planificación de aplicaciones con entradas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balllvin/dory-2.0-DL-OBLITERATED
- Modelo base: https://huggingface.co/balllvin/Dory2.0-4B-OBLITERATED
- Dataset de resultados de evaluación: https://huggingface.co/datasets/balllvin/dory-2-dl-eval-results
- Repositorio de inferencia: https://github.com/Balllvin/dory2-infer
