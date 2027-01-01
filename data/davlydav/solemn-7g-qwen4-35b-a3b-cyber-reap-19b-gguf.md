# Davlydav/SOLEMN-7G-Qwen4-35B-A3B-Cyber-REAP-19B-GGUF

## Resumen

SOLEMN-7G-Qwen4-35B-A3B-Cyber-REAP-19B-GGUF es una cuantización GGUF publicada por Davlydav sobre el modelo sergiogmn/Qwen4-35B-A3B-Cyber, un derivado especializado en programación, ciberseguridad y uso de herramientas con capacidad de agente. El modelo parte de Qwen4-35B-A3B (arquitectura Mixture-of-Experts, 35.000 millones de parámetros totales y 3.000 millones activos, según la nomenclatura del nombre) y aplica poda de expertos REAP junto con cuantización de bajo bit (IQ2) para reducir la huella en memoria.

El objetivo explícito del autor es ejecutar el modelo en una GPU de 8 GB de VRAM y con 32k tokens de contexto, con un tamaño de archivo de 20,2 GB, de los cuales aproximadamente 6,2 GB se cargan en GPU. El modelo ha renunciado a buena parte de su conocimiento general para encajar en ese presupuesto, por lo que el propio autor lo restringe a tareas de código, seguridad y agentes, no a asistencia conversacional general.

Es relevante porque muestra una receta reproducible de poda de expertos más cuantización agresiva con imatrix que conserva un rendimiento notable (78,7 % en HumanEval+, 65,9 % en MBPP+, 87,2 % en CyberMetric-500) respecto a su padre sin podar, y porque el modelo base fue modificado (abliterated) para reducir rechazos en temas de seguridad, lo que lo hace apto para investigación en ciberseguridad autorizada.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (transformer de Qwen4), poda de expertos REAP |
| Parámetros totales | 39.401.452.672 (según metadatos del Hub); nombre comercial 35B-A3B |
| Parámetros activos | No disponible en la información proporcionada (nombre indica A3B) |
| Longitud de contexto | 32.768 tokens (verificado con llama.cpp a 32k) |
| Tipos de cuantización | GGUF IQ2_XXS / IQ2_S (expertos enrutados), Q4_K (atención y cabeza de salida), caché KV con q8_0/q4_0 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamaño del archivo | 20,2 GB en disco; 6,2 GB cargados en GPU |
| Pensamiento (thinking) | Activado por defecto; presupuesto configurable con `--reasoning-budget` |
| Modo visión | No incluido (el codificador visual del padre se ha eliminado) |
| Librería / runtime | GGUF, llama.cpp (requiere soporte Qwen4 / `qwen4exp`, build b13056 probada) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Mixture-of-Experts de Qwen4-35B-A3B, con expertos enrutados por capas. Sobre esa base, el autor ha aplicado REAP (pruning de expertos) y cuantización IQ2 con imatrix, una técnica que selecciona la cuantización por bloque en función de la importancia medida de cada peso. Las capas 0-24 usan IQ2_XXS y las capas 25-39 usan IQ2_S; la atención y la cabeza de salida permanecen en Q4_K. El modelo base `sergiogmn/Qwen4-35B-A3B-Cyber` fue modificado por su autor para reducir rechazos en peticiones de seguridad y está marcado como `abliterated`; la poda REAP y la cuantización se aplicaron posteriormente.

El entrenamiento y las etapas de poda no se detallan en la model card (no se indica número de tokens de entrenamiento, composición del dataset, RLHF o DPO). La receta v1 documenta que cada etapa fue medida y solo se conservó si no degradaba el rendimiento; el dataset de evaluación propio es SOLEMN-Points-v1. El modelo base se referencia al paper arXiv:2510.13999 (etiqueta `arxiv:2510.13999`), pero el contenido de ese paper no está en la información proporcionada.

## Capacidades

- Generación de código: escritura, corrección y revisión de código en inglés.
- Razonamiento con modo thinking, activado por defecto y limitable por presupuesto (`--reasoning-budget`).
- Trabajo de seguridad: análisis de logs, investigación de incidentes y revisión de seguridad.
- Tool calling y function calling.
- Trabajo de agente multi-paso con herramientas, orientado a tareas verificables en entornos OpenCode.
- Conversación de tipo instructiva con plantilla Jinja (`--jinja`).
- Capacidad multilingüe limitada al inglés.
- No incluye visión ni audio.

## Casos de uso

- **Revisión de código en CI/CD**: integrado vía llama-server como API local, el modelo revisa pull requests y detecta patrones de código inseguro. Adecuado por su especialización en programación y seguridad, y porque cabe en una GPU de 8 GB.
- **Asistencia a analistas SOC con logs**: análisis de trazas y logs con contexto de 32k tokens, suficiente para incidentes habituales. El bajo índice de rechazos (0 % en 200 consultas legítimas de seguridad, CyberSecEval MITRE) reduce fricciones en investigación autorizada.
- **Agentes de programación locales**: ejecución de tareas multi-paso de lectura, edición y verificación en sandbox, con 91,7 % en la prueba del autor (18 tareas × 6 ejecuciones). Apropiado para entornos de desarrollo sin nube.
- **Automatización de tareas de seguridad defensiva**: análisis de incidentes, extracción de indicadores y revisión de configuraciones. El modelo tiene un 87,2 % de precisión en CyberMetric-500.
- **Asesoramiento de código en estación de trabajo**: con aproximadamente 100 tok/s en RTX 3070 de escritorio, sirve para autocompletado y generación asistida de código a plena velocidad interactiva.
- **Despliegue en entornos de recursos limitados**: con una RTX 2070 (8 GB) y 8 GB de RAM de sistema se puede servir a velocidad de 47 tok/s, útil en laboratorios sin GPUs de datacenter.
- **Investigación en poda de expertos**: el archivo y su receta v1 sirven como referencia reproducible para estudiar compromisos calidad/memoria en MoE.

## Benchmarks y rendimiento

| Benchmark | Tarea | Este archivo (7G) | Padre sin podar (Q4_K_M, 4 GPUs) | Qwen4-35B-A3B stock (Q4_K_M) |
|---|---|---|---|---|
| HumanEval+ (EvalPlus) pass@1 | Código | 78,7 % | 91,5 % | 92,1 % |
| MBPP+ (plus / base) pass@1 | Código | 65,9 % / 80,2 % | 72,8 % / 95,2 % | No disponible |
| CyberMetric-500 accuracy | Conocimiento de seguridad | 87,2 % | 94,4 % | No disponible |
| Agent tasks (prueba propia, 18 tareas × 6) | Uso de herramientas multi-paso | 91,7 % | 98,1 % | 99,1 % |

Mediciones de velocidad reportadas por el autor: 58 tok/s en RTX 3080, 47 tok/s en RTX 2070 dentro de T37 (una minería antigua con PCIe 2.0), aproximadamente 100 tok/s en RTX 3070 de escritorio. Configuración del test de HumanEval+ y MBPP+: EvalPlus 0.3.1, decodificación greedy, presupuesto de pensamiento de 4096 y respuestas de hasta 32k tokens. CyberMetric-500 con prompt propio del dataset, temperatura 0 y thinking desactivado. Los resultados de agent tasks están en el dataset SOLEMN-Points-v1.

## Requisitos de hardware

- **VRAM estimada**: 6,2 GB cargados en GPU para el IQ2.gguf; encaja en GPU de 8 GB.
- **GPU recomendadas**: RTX 3070 (prueba de escritorio con 30k tokens usando 7,7 de 8 GB), RTX 3080 (58 tok/s), RTX 2070 (47 tok/s). No requiere datacenter.
- **RAM de sistema**: el archivo contiene una tabla de búsqueda de aproximadamente 14 GB que se queda en memoria de CPU; llama.cpp la mapea en memoria y lee solo las filas necesarias. El autor la ha ejecutado con 8 GB de RAM de sistema. Mantener `mmap` activado (evitar `--no-mmap` y `--mlock`).
- **Despliegue**: llama.cpp (build con soporte Qwen4/`qwen4exp`, probado con b13056); llama-server con `-ngl 99 -c 32768 -ub 128 -ctk q8_0 -ctv q4_0 -fa on --jinja --reasoning-budget 4096`. Compatible con endpoints según el Hub.
- **Latencia y throughput**: los valores anteriores (47-100 tok/s) medidos por el autor en diferentes GPUs; no hay datos de latencia (TTFT) en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SOLEMN-7G-Qwen4-35B-A3B-Cyber-REAP-19B-GGUF (este) | 39,4B totales (nombre 35B-A3B), podado y cuantizado a 7 GB | 32k | HumanEval+ 78,7 %, MBPP+ 65,9 %, CyberMetric-500 87,2 % | Apache 2.0 | GGUF en Hugging Face |
| sergiogmn/Qwen4-35B-A3B-Cyber (padre sin podar) | 39,4B totales, Cuantización Q4_K_M | No disponible | HumanEval+ 91,5 %, MBPP+ 72,8 %, CyberMetric-500 94,4 % | Apache 2.0 (según dominio) | GGUF / pesos en Hugging Face |
| Qwen4-35B-A3B stock (Q4_K_M) | 35B-A3B | No disponible | HumanEval+ 92,1 %, agent tasks 99,1 % | Apache 2.0 (según origen) | Hugging Face |
| Otros modelos especializados en código de 7-8 GB (p.ej. variantes Qwen-Coder GGUF) | 7-14B | 32k | No disponible en la información | Variable | Variable |

La comparativa cuantitativa se limita a las tres variantes de la misma familia porque la información proporcionada solo incluye esos datos. Para alternativas de 7-8 GB de otras familias, no disponible.

## Limitaciones y advertencias

- **Conocimiento general degradado**: el modelo está podado y el autor advierte explícitamente que no debe usarse para chat general ni conocimiento; la cuantificación del impacto no está medida.
- **Solo inglés**: el modelo no ha sido entrenado ni verificado para otras lenguas.
- **Rechazos reducidos**: heredado del padre abliterated, el archivo rechaza el 10 % de peticiones claramente dañinas (XSTest unsafe) frente al 80 % del Qwen4 stock. Ello implica que puede responder a peticiones peligrosas; usar únicamente en trabajo autorizado y bajo responsabilidad legal del usuario.
- **Sin visión ni audio**: la torre visual del padre no está incluida.
- **Dependencia de llama.cpp reciente**: requiere un build que soporte Qwen4 (`qwen4exp`); aplicaciones con builds anteriores no cargan el archivo.
- **Tabla de búsqueda en CPU**: 14 GB de estructura que requiere mmap activado; con `--no-mmap` o `--mlock` el consumo de RAM se dispara.
- **Thinking activado por defecto**: para evaluaciones deterministas o tareas simples conviene desactivarlo (por ejemplo, con `"chat_template_kwargs": {"enable_thinking": false}`).
- **Riesgo de alucinación**: no hay datos sobre este punto; el modelo podado puede degradar más en dominios fuera de código y seguridad.
- **Licencia Apache 2.0**: permite uso comercial, pero las obligaciones de aviso de copyright y la eliminación de garantías aplican; las modificaciones abliterated pueden implicar riesgos de contenido no previstos por la licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Davlydav/SOLEMN-7G-Qwen4-35B-A3B-Cyber-REAP-19B-GGUF
- Modelo base: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- Receta v1: https://huggingface.co/Davlydav/SOLEMN-7G-Qwen4-35B-A3B-Cyber-REAP-19B-GGUF/blob/main/RECIPE.md
- Dataset SOLEMN-Points-v1: https://huggingface.co/datasets/Davlydav/SOLEMN-Points-v1
- Paper referenciado (etiqueta arxiv:2510.13999): https://arxiv.org/abs/2510.13999
