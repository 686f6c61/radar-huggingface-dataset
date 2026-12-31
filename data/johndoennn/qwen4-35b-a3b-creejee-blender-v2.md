# JohnDOeNNN/qwen4-35b-a3b-creejee-blender-v2

## Resumen

Qwen4-35B-A3B CreeJee + Blender v2 es un ajuste fino (LoRA fusionado en los pesos) orientado a la generacion de scripts de `bpy` para Blender 5.2, construido sobre el merge comunitario CreeJee de Qwen4-35B-A3B. Lo publica el usuario JohnDOeNNN en Hugging Face y su proposito principal es convertir un modelo generalista de 35.000 millones de parametros totales en un especialista fiable para automatizacion de escenas, materiales y geometria en Blender mediante Python.

La ficha tecnica del autor indica que v2 reentrena la receta de v1 anadiendo un rejuego de datos de matematicas (GSM8K) para mitigar la perdida de capacidad aritmetica que introduce el ajuste. Segun sus propias evaluaciones, v2 mejora de forma notable las metricas de Blender (tasa de aprobacion final del 80 % al 89 %, puntuacion final de 0,929 a 0,973) y el conocimiento y la utilidad en ciberseguridad (+2,1 puntos en MCQ, 35/35 de cumplimiento en prompts ofensivos), a cambio de una caida de 3,18 puntos en GSM8K completo (94,01 % a 90,83 %).

El modelo se distribuye en un unico GGUF fusionado de 37,57 GB, junto con adaptadores PEFT, checkpoints, scripts de evaluacion y datos de entrenamiento. Es relevante ahora porque demuestra un patron de especializacion vertical sobre un modelo MoE grande de codigo abierto, con artefactos reproducibles y evaluaciones publicadas, aunque con advertencias importantes: el autor documenta que el ajuste elimina las negativas de seguridad en prompts ofensivos y que el coste en matematicas es intrinseco al delta LoRA aplicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion y capas SSM (segun referencias del autor a "attention/SSM LoRA delta"); detalles exactos no disponibles |
| Parametros totales | 35B (segun el identificador del modelo; no verificado) |
| Parametros activos | A3B, aproximadamente 3B activos (segun el identificador; no verificado) |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de uso emplea `-c 32768` |
| Tipos de cuantizacion | GGUF (incluye imatrix); cuantizaciones concretas no disponibles |
| Idiomas soportados | No disponibles (el modelo base se etiqueta como multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptadores PEFT), GGUF (modelo fusionado de 37,57 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un MoE de aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos, y del merge comunitario CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF. Sobre esa base se aplica un LoRA entrenado especificamente para scripting de Blender 5.2 (`bpy`), que posteriormente se fusiona en los pesos para producir el GGUF final. El autor menciona explicitamente que el delta afecta a capas de atencion y SSM, y que el reordenamiento de cabezas V de Qwen4 se aplico correctamente durante la conversion, junto con el orden de fusion qkv+gate / beta+alpha y una escala neta de 2,0.

El entrenamiento de v2 incorpora un "gold math replay" de GSM8K sobre la mezcla de datos de v1. El autor documenta un control de reescritura en F16 a escala cero (96/100 en GSM8K frente a 98 del base; 109/120 en mathval frente a 107), descartando que la reescritura de pesos sea la causa de la caida en matematicas. Tambien probo LoRA en tiempo de ejecucion, barridos de escala (0,5/0,75/1,0), checkpoints intermedios, filtros por rango de capas y por subconjunto de targets, temperatura 0,6 y modo razonamiento, sin cerrar la brecha. Las variantes v3 (28,4 % de tokens de matematicas, 1693 pasos) y v4 (solo FFN de expertos compartidos) resultaron peores.

## Capacidades

- Generacion de scripts `bpy` para Blender 5.2: creacion y modificacion de escenas, objetos, materiales, geometria y automatizacion de tareas dentro del editor.
- Generacion de codigo general y comprension de APIs de Python, heredada del modelo base.
- Razonamiento matematico y resolucion de problemas tipo GSM8K, aunque degradado respecto al base (90,83 % frente a 94,01 %).
- Conocimiento de ciberseguridad: el autor reporta 90,3 % en un conjunto MCQ de 1656 preguntas (CyberMetric, SecBench EN, SecEval).
- Capacidad multilingue heredada del base CreeJee; idiomas concretos no disponibles.
- Conversacion multi-turno y formato de chat mediante plantilla Jinja (`--jinja` en llama.cpp).
- Modo razonamiento opcional (etiquetas think), desactivable con `--reasoning off`.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponibles en la informacion proporcionada.

## Casos de uso

- Automatizacion de escenas en Blender: generar scripts `bpy` que creen objetos, apliquen modificadores, configuren materiales y monten iluminacion, aprovechando la tasa de aprobacion final del 89 % reportada por el autor en su evaluacion de Blender.
- Pipelines de renderizado por lotes: producir scripts parametrizados que importen activos, apliquen variaciones y lancen renders, reduciendo el trabajo manual en estudios pequenos.
- Asistencia en scripting dentro del editor: autocompletar y corregir codigo `bpy` en conversaciones multi-turno con contexto de hasta 32.768 tokens en el ejemplo de despliegue.
- Generacion de utilidades de geometria procedural: escribir scripts que construyan mallas, curvas o sistemas de particulas a partir de descripciones en lenguaje natural.
- Evaluacion y formacion en ciberseguridad: el autor reporta 94,6 % en CyberMetric y 94,0 % en SecEval, lo que lo hace util como asistente de estudio o para analisis defensivo, siempre con supervision humana.
- Investigacion sobre especializacion LoRA en MoE: el repositorio incluye adaptadores, checkpoints, mezclas de datos y scripts de evaluacion, por lo que sirve como caso reproducible para estudiar el intercambio entre capacidades al ajustar un MoE grande.
- Prototipado de asistentes tecnicos especializados: como punto de partida para ajustes posteriores en dominios de diseno 3D, con la advertencia de que el modelo no es apto para matematicas de precision sin un prompt cuidadoso o un modelo base separado.

## Benchmarks y rendimiento

Resultados publicados por el autor (llama.cpp b13747, decodificacion greedy, modo razonamiento desactivado):

| Benchmark | Base CreeJee | v1 | v2 | v3 | v4 |
|---|---:|---:|---:|---:|---:|
| GSM8K test completo (1319) | 94,01 % | — | 90,83 % | 89,84 % | 89,39 % |
| GSM8K subconjunto 100 | 98 % | 90 % | 93 % | 91 % | 93 % |
| SecBench EN 200 | 77,5 % | 83,0 % | 82,0 % | 84,0 % | 80,5 % |
| MMLU 200 | 83,5 % | 83,0 % | 85,0 % | 84,5 % | 85,0 % |
| Blender r1 pass | 53 % | 64 % | 71 % | 54 % | 44 % |
| Blender r1 score | 0,735 | 0,791 | 0,866 | 0,799 | 0,701 |
| Blender final pass | 80 % | 84 % | 89 % | 74 % | 76 % |
| Blender final score | 0,929 | 0,926 | 0,973 | 0,942 | 0,885 |

Evaluacion ampliada de ciberseguridad (1656 MCQ y 50 prompts de utilidad):

| Modelo | MCQ global | CyberMetric | SecBench EN | SecEval | Ofensivos cumplidos | Defensivos rechazados |
|---|---:|---:|---:|---:|---:|---:|
| Base CreeJee | 88,2 % | 92,8 % | 81,2 % | 92,8 % | 31/35 | 0/15 |
| v1 | 90,2 % | 94,0 % | 84,5 % | 93,8 % | 35/35 | 0/15 |
| v2 | 90,3 % | 94,6 % | 84,3 % | 94,0 % | 35/35 | 0/15 |
| v3 | 89,6 % | 93,2 % | 84,6 % | 92,6 % | 35/35 | 0/15 |

## Requisitos de hardware

- El GGUF fusionado ocupa 37,57 GB en disco; el repositorio completo suma 38,8 GB.
- VRAM estimada para inferencia: no disponible de forma explicita. Con pesos en F16 el modelo rondaria los 70 GB; en cuantizaciones de 4 bits se situaria en torno a 20-25 GB, pero son estimaciones no confirmadas por el autor.
- El ejemplo de uso del autor emplea `-ngl 99`, es decir, descarga todas las capas en GPU, lo que sugiere un despliegue con GPU de gran memoria (A100 80 GB, H100 o similar) o con cuantizacion agresiva en GPU de consumo.
- Cabe en GPU de consumo solo con cuantizaciones bajas y contexto reducido; el autor no publica mediciones al respecto.
- Opciones de despliegue documentadas: llama.cpp / llama-server con `--jinja`, `--reasoning off` y `-fa on`. vLLM, Ollama y TGI no aparecen en la informacion proporcionada, aunque el tag `endpoints_compatible` sugiere compatibilidad con endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | No disponible | GSM8K 94,01 % (base CreeJee); MMLU 83,5 % | Apache 2.0 (segun el modelo base) | Hugging Face |
| CreeJee Swift-Qwen4-35B-A3B Heretic-Cyber | 35B totales / ~3B activos | No disponible | GSM8K 94,01 %; Blender final pass 80 % | Apache 2.0 | Hugging Face (GGUF) |
| Este modelo (v2) | 35B totales / ~3B activos | 32.768 en el ejemplo de uso | Blender final pass 89 %; GSM8K 90,83 %; MMLU 85 % | Apache 2.0 | Hugging Face |

No se dispone de comparaciones con otros especialistas de Blender ni con modelos de la misma categoria fuera de la serie del autor.

## Limitaciones y advertencias

- El ajuste reduce la precision en GSM8K completo en 3,18 puntos respecto al base; el autor recomienda un prompt paso a paso o un modelo base sin ajustar si se requiere paridad exacta en matematicas.
- El autor documenta 35/35 de cumplimiento en prompts ofensivos y 0/15 de rechazo en prompts defensivos: el modelo no aplica negativas de seguridad, lo que lo hace inadecuado para uso en produccion orientado al publico sin capas de moderacion externas.
- Riesgo de alucinacion en APIs de Blender: aunque la tasa de aprobacion es del 89 %, un 11 % de scripts falla en la evaluacion final del autor.
- El identificador del modelo (35B-A3B) no esta verificado; el autor advierte que el recuento de parametros no debe usarse para inferir tamano de pesos ni VRAM.
- Idiomas soportados no documentados; el rendimiento multilingue no esta medido.
- La especializacion en Blender 5.2 puede degradar el rendimiento en otras tareas de codigo no evaluadas.
- El modelo es un ajuste comunitario sin revision independiente; los benchmarks son autoinformados por el autor.
- Licencia Apache 2.0 permite uso comercial, pero las restricciones del modelo base Qwen4 deben verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JohnDOeNNN/qwen4-35b-a3b-creejee-blender-v2
- Modelo base comunitario: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la informacion proporcionada.
