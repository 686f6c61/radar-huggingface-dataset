# Ex0bit/Inkblot-2-mini

## Resumen

Inkblot-2-mini es un checkpoint editado de thinkingmachines/Inkling-2-Mini, un modelo de lenguaje de tipo transformer con bucles (looped transformer) y mezcla de expertos (MoE) desarrollado por Ex0bit mediante la herramienta rse_looper de Eric E. (Tensorbend.ai Research). El modelo base ejecuta por defecto las capas 6 a 17 tres veces por token; Inkblot-2-mini modifica únicamente 327 pesos de control de bucle (compuertas de memoria, routers MoE, convoluciones cortas y proyecciones de salida de atención) para mejorar el comportamiento del modelo cuando se aumenta la profundidad del bucle en inferencia.

La propuesta central es la "mejora recursiva sin retropropagación": en lugar de reentrenar los 26.390 millones de parámetros, se editan solo el 0,84 % de los pesos de control (media de cambio), dejando intactos los 24.400 millones de parámetros de expertos cuantizados. El resultado es un modelo que mantiene exactamente el mismo número de parámetros (26.386.412.544) y que mejora de forma medible en matemáticas, código y razonamiento cuando se ejecuta con 3 o 4 pasadas del bucle, corrigiendo el colapso que sufre el modelo base al forzar 4 pasadas.

Es relevante porque demuestra que ajustes quirúrgicos sobre un subconjunto mínimo de pesos pueden recuperar y superar el rendimiento de un modelo grande con bucles, sin coste de reentrenamiento completo y con licencia Apache 2.0. La arquitectura es Inkling2LoopForCausalLM, con 24 capas, 128 expertos MoE con top-8, 3,4B parámetros activos y soporte de entrada imagen-texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Inkling2LoopForCausalLM (transformer con bucles, MoE) |
| Parametros totales | 26.386.412.544 (26,39B) |
| Parametros activos | 3,4B (MoE top-8 sobre 128 expertos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (modelopt); pesos de bucle en BF16/FP32 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (1.244 claves, 20,2 GB de repo) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer con bucles: las capas 6 a 17 se ejecutan tres veces por token por defecto, lo que equivale a una profundidad efectiva mayor sin aumentar el número de parámetros. Incorpora mezcla de expertos con 128 expertos y enrutamiento top-8, con 24,4B parámetros en expertos cuantizados y 3,4B activos por token. El checkpoint editado conserva la arquitectura y los pesos de expertos y visión sin cambios.

El entrenamiento de Inkblot-2-mini no usa retropropagación sobre el modelo completo: rse_looper edita solo 327 tensores BF16/FP32 correspondientes a los mecanismos de control del bucle (compuertas de memoria, routers MoE, convoluciones cortas y proyecciones de salida de atención), con un cambio medio del 0,84 %. La receta es de dos pasos y se apoya en FP-Solve (0-backprop) para reparar el colapso del modelo base al forzar 4 pasadas (que cae a 3,1 % en GSM8K y DeepScaleR con un 95,3 % de bucles repetidos). No se especifican en la información disponible el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento matemático y resolución de problemas (GSM8K, DeepScaleR, olimpiadas 2025-2026).
- Generación de código y resolución de problemas de programación (LiveCodeBench v6).
- Conocimiento general y razonamiento de sentido común (MMLU, ARC-Challenge, HellaSwag, WinoGrande).
- Entrada imagen-texto (pipeline image-text-to-text en los tags).
- Control de profundidad de bucle en inferencia (3, 4 o 5 pasadas) mediante LoopConfig.
- Compatible con endpoints (tag endpoints_compatible).
- No se documenta soporte explícito de tool calling, function calling ni modo thinking en la información disponible.

## Casos de uso

- Razonamiento matemático en producción: el modelo mantiene un 96,1 % en GSM8K con 4 pasadas y 0 % de bucles repetidos, lo que lo hace adecuado para pipelines de resolución de problemas aritméticos donde el modelo base colapsaba al forzar profundidad.
- Generación de código en entornos de evaluación: con 40,6 % en LiveCodeBench v6, puede integrarse en sistemas de asistencia a programación o generación de soluciones con tests automáticos.
- Investigación en arquitecturas con bucles: sirve como caso de estudio reproducible para experimentar con profundidad de bucle en inferencia y edición selectiva de pesos.
- Razonamiento de nivel olimpiada: con 34,4 % en problemas de olimpiada 2025-2026 a 4 pasadas, útil para tutores automáticos o generación de soluciones paso a paso en dominios STEM.
- Evaluación comparativa de técnicas de auto-mejora: al compartir parámetros exactos con el base, permite aislar el efecto de la edición de pesos de control en experimentos controlados.
- Despliegue con cuantización 8-bit: el formato modelopt 8-bit y los 20,2 GB de repo facilitan servir el modelo en infraestructura con VRAM limitada frente a un BF16 completo.
- Clasificación y respuesta a preguntas de conocimiento general: con 83,5 % en MMLU, adecuado para tareas de QA y evaluación de conocimiento en 57 materias.

## Benchmarks y rendimiento

| Benchmark (n) | Passes | Base 3-pass | Inkblot-2-mini | Ganancia |
|---|---:|---:|---:|---:|
| DeepScaleR-Test (n=64) | 3 | 50,0 % | 68,8 % | +18,8 pp |
| DeepScaleR-Test (n=64) | 4 | 3,1 %* | 70,3 % | +20,3 pp |
| DeepScaleR-Test (n=64) | 5 | 18,8 %* | 65,6 % | +15,6 pp |
| GSM8K (n=128) | 3 | 93,8 % | 94,5 % | +3,1 pp |
| GSM8K (n=128) | 4 | 3,1 %* | 96,1 % | +2,3 pp |
| LiveCodeBench v6 (n=32) | 3/4 | 34,4 % / 3,1 %* | 40,6 % / 40,6 % | +6,2 pp |
| Olympiad 2025-2026 (n=64) | 3/4 | 20,3 % / 0,0 %* | 32,8 % / 34,4 % | +14,1 pp |
| MMLU (n=285) | 3/4 | 82,5 % / 74,7 %* | 83,5 % / 83,2 % | +1,0 pp |
| ARC-Challenge (n=300) | 3/4 | 94,3 % / 90,0 %* | 94,0 % / 93,7 % | -0,3 pp |
| HellaSwag (n=300) | 3/4 | 61,7 % / 59,7 %* | 61,0 % / 63,3 % | +1,6 pp |
| WinoGrande (n=300) | 3/4 | 68,7 % / 60,7 %* | 67,0 % / 64,7 % | +1,3 pp |

\*Filas de Base a 4 y 5 pasadas reflejan la sobreescritura del bucle por defecto de 3 pasadas mediante LoopConfig(num_passes=4/5). Evaluaciones con slices públicas fijas (n=32-300), decodificación greedy y grading determinista abierto (rse_looper/grader.py).

## Requisitos de hardware

- VRAM estimada: el repo pesa 20,2 GB en safetensors; en BF16 completo se requiere aproximadamente 53 GB solo para pesos, más activaciones y caché KV.
- La cuantización 8-bit (modelopt) reduce el peso a unos 26-27 GB, lo que permite servir el modelo en una GPU de 40 GB o en configuraciones multi-GPU.
- GPU recomendadas: A100 80GB o H100 para BF16 sin cuantizar; A100 40GB o L40S para 8-bit; no cabe en GPUs de consumo de 24 GB ni siquiera cuantizado a 8-bit.
- Opciones de despliegue: transformers con Inkling2LoopForCausalLM y experts_implementation="grouped_mm"; rse_looper para control de profundidad de bucle; compatible con endpoints.
- Latencia y throughput: no disponibles en la información proporcionada. El coste computacional escala con el número de pasadas del bucle (3 por defecto, 4 o 5 configurables).

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---:|---|---|---|
| Inkblot-2-mini | 26,39B | 3,4B | no disponible | apache-2.0 | Editado de Inkling-2-Mini; 4 pasadas estables |
| thinkingmachines/Inkling-2-Mini (base) | 26,39B | 3,4B | no disponible | no disponible | 3 pasadas por defecto; colapsa a 4 pasadas |
| Alternativas de mismo tamaño MoE | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información |

## Limitaciones y advertencias

- Solo soporta inglés; no se documentan capacidades multilingües.
- La longitud de contexto no está especificada en la información disponible.
- El modelo base colapsa con 4 pasadas (3,1 % en GSM8K y DeepScaleR, 95,3 % de bucles repetidos); Inkblot-2-mini corrige esto, pero la estabilidad a 5 pasadas es inferior a 4 pasadas en varios benchmarks.
- Las evaluaciones usan slices fijas pequeñas (n=32-300) y decodificación greedy; los autores piden reproducción independiente, por lo que los resultados pueden no generalizar a otros slices.
- Riesgo de alucinación no cuantificado en la información disponible; como todo LLM, puede generar contenido incorrecto con apariencia de veracidad.
- Sesgos conocidos no documentados en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base es de thinkingmachines y conviene verificar las condiciones del checkpoint original.
- Requiere código externo (rse_looper) para el control de profundidad de bucle; sin él, el modelo opera con el comportamiento por defecto.
- El checkpoint se publicó en noviembre de 2026 y las evaluaciones son del propio autor; no hay validación de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Ex0bit/Inkblot-2-mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio rse_looper (código, tests y paper de 4 páginas): https://github.com/eelbaz/Recursive-Self-Improving-Loopers
