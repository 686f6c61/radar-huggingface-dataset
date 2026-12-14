# harness-hub/Nanbeige4.3-3B-pi-adapted

## Resumen

`harness-hub/Nanbeige4.3-3B-pi-adapted` es un adaptador LoRA (r=32, alpha=64, 47,9 M de parametros entrenables) sobre el modelo base `Nanbeige/Nanbeige4.3-3B`, publicado por el usuario `harness-hub`. Su proposito no es ser un modelo generalista, sino especializar al base para operar como agente de programacion detras del arnes `pi` (de earendil-works), con modo de razonamiento multi-turno activado (`enable_thinking=true`, `preserve_thinking=true`). El adaptador se entreno con aprendizaje por refuerzo asincrono (async GRPO) en TRL sobre el dataset `harness-hub/UltraTerminal`.

La relevancia es practica y medible: en las evaluaciones del propio autor, el adaptador eleva Terminal-Bench 2.1 Pass@1 del 46,0 % al 58,0 % y SWE-bench Pro (hard-51) del 35,3 % al 43,1 %, con menos tokens de razonamiento por turno y menor tiempo de pared en tareas resueltas por ambos modelos. Es, por tanto, un ejemplo de ajuste fino por refuerzo orientado a eficiencia de agentes, no a conocimiento general.

Conviene leer las cifras con cautela: las comparaciones son internas a esta model card, con un arnes, presupuesto de salida y muestreo concretos, y el propio autor advierte de que su puntuacion base en Terminal-Bench 2.1 (46,0 %) difiere de la publicada en la ficha del modelo base (68,57 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Nanbeige4.3-3B (22 capas, `num_loops=2`) |
| Parametros totales | 4,17 B en el modelo base; 47,9 M entrenables en el adaptador |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131 000 tokens (configuracion de evaluacion; el base declara contexto largo) |
| Tipos de cuantizacion | No disponible (el adaptador se sirve en BF16; cuantizacion del base no especificada) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT; requiere fusionar o cargar sobre el base) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Nanbeige/Nanbeige4.3-3B` en la revision `e46ac262e4e8baad8ac4c34ea96e49ab4d3a81de`, un transformer de 22 capas con `num_loops=2` y 3 B de parametros no-embedding (4,17 B totales). El adaptador es un LoRA de rango 32 y alpha 64 con 47,9 M de parametros entrenables, entrenado con TRL mediante GRPO asincrono (`async-grpo`) sobre el dataset `harness-hub/UltraTerminal`, orientado a trazas de terminal y tareas de ingenieria de software.

La innovacion no esta en la arquitectura del base sino en el procedimiento de ajuste: el entrenamiento por refuerzo se ejecuta en el bucle del agente `pi` con razonamiento preservado entre turnos, de modo que la politica aprende a razonar de forma mas compacta y a usar herramientas con mayor eficiencia. El resultado reportado es una reduccion del 14 % en tokens de razonamiento por turno en Terminal-Bench 2.1 y del 9 % en SWE-bench Pro, junto con menos llamadas a herramientas y menos tiempo de pared en las tareas resueltas por ambos modelos.

## Capacidades

- Generacion de texto y razonamiento multi-turno con etiquetas think activadas (`enable_thinking=true`, `preserve_thinking=true`).
- Ejecucion de tareas de agente en terminal: interpretacion de salida de comandos, edicion de ficheros y ciclos de correccion.
- Uso de herramientas (tool calling) dentro del arnes `pi`, con hasta 100 pasos por tarea en la evaluacion.
- Resolucion de incidencias de software en repositorios reales (SWE-bench Pro) y tareas de terminal de proposito general (Terminal-Bench 2.1).
- Razonamiento preservado entre turnos, lo que evita repetir el analisis en cada iteracion del bucle del agente.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Agente de terminal autonomo: el adaptador esta entrenado especificamente para el arnes `pi`, por lo que se usaria como politica de un agente que ejecuta comandos, lee errores y corrige hasta resolver la tarea, con un limite de pasos configurable.
- Resolucion automatica de incidencias en repositorios: en SWE-bench Pro (hard-51) pasa del 35,3 % al 43,1 % Pass@1, lo que lo hace adecuado para triaje y parcheo de bugs en pipelines internos donde un humano revisa el diff antes de fusionar.
- Integracion en CI/CD como paso de auto-reparacion: ante un fallo de build o de tests, el agente puede inspeccionar logs, localizar el fichero afectado y proponer un parche, con el modelo servido en vLLM y el adaptador cargado sobre el base.
- Auditoria y refactorizacion asistida con contexto largo: la ventana de 131k tokens permite cargar varios ficheros y el historial de la sesion sin truncar, algo util en monorepos pequenos y medianos.
- Evaluacion comparativa de tecnicas de RL para agentes: el repositorio sirve como referencia reproducible de GRPO asincrono con LoRA sobre un modelo de 3 B, util para investigacion en ajuste por refuerzo de agentes.
- Despliegue en hardware modesto para prototipado: al ser un adaptador de 0,2 GB sobre un base de 4,17 B, se puede servir en una unica GPU consumer para pruebas de arnes y desarrollo de herramientas, antes de escalar a un modelo mayor.
- Generacion de trazas de razonamiento compactas: con 826 tokens por turno frente a 964 del base en Terminal-Bench 2.1, encaja en escenarios donde el coste por token de salida es el cuello de botella.

## Benchmarks y rendimiento

Evaluacion Pass@1 de una sola pasada bajo `pi`, con `enable_thinking=true`, `preserve_thinking=true`, cache KV en BF16, temperatura 1,0, `top_p=1.0`, contexto de 131k, 20 480 tokens de salida maximos por turno, limite de 100 pasos y timeout de 2 horas por tarea en HF Sandboxes. Base y adaptador se emparejan por tarea.

| Benchmark | Base | Adaptador | Delta emparejado (IC 95 %) | Victorias / derrotas | McNemar p |
|---|---:|---:|---|---:|---:|
| Terminal-Bench 2.1 | 45,98 % (40/87) | 57,95 % (51/88) | +12,79 pp [+2,6; +22,9] | +16 / −5 | 0,0266 |
| SWE-bench Pro (hard 51) | 35,29 % (18/51) | 43,14 % (22/51) | +7,84 pp [−6,5; +22,2] | +9 / −5 | 0,4240 |
| Media macro combinada | 40,64 % | 50,55 % | +10,32 pp | +25 / −10 | — |

Eficiencia en tareas resueltas por ambos modelos:

| Benchmark | Subconjunto | Tokens de salida | Llamadas a herramientas | Tiempo de pared (media / mediana) | Tokens por turno |
|---|---|---:|---:|---:|---:|
| Terminal-Bench 2.1 | Ambos resuelven (n=34) | 24,6k → 22,5k (−8 %) | 29,1 → 33,0 (+13 %) | 24,9 → 19,4 min (−22 %) / 12,0 → 10,7 min | 964 → 826 (−14 %) |
| Terminal-Bench 2.1 | Todos evaluados (87/88) | 40,8k → 36,9k (−10 %) | 46,8 → 50,1 (+7 %) | 34,7 → 33,9 min (−2 %) / 25,0 → 23,8 min | 964 → 826 (−14 %) |
| SWE-bench Pro (hard 51) | Ambos resuelven (n=13) | 61,7k → 47,4k (−23 %) | 83,8 → 77,2 (−8 %) | 49,8 → 41,0 min (−18 %) / 51,7 → 37,5 min | 734 → 665 (−9 %) |
| SWE-bench Pro (hard 51) | Todos evaluados (51/51) | 52,5k → 49,2k (−6 %) | 84,2 → 84,7 (+1 %) | 44,7 → 43,1 min (−4 %) / 44,3 → 41,6 min | 734 → 665 (−9 %) |

Vista por presupuesto de tokens (estimada a posteriori, sin limite estricto): a 80k tokens totales de salida, el adaptador alcanza 58,1 % frente a 43,0 % en Terminal-Bench 2.1 y 43,1 % frente a 31,4 % en SWE-bench Pro; a 60k la ventaja es de +14,0 y +11,8 puntos respectivamente.

## Requisitos de hardware

- El adaptador pesa 0,2 GB; el coste real lo marca el modelo base de 4,17 B de parametros.
- VRAM estimada en BF16 para el base: en torno a 8-9 GB de pesos mas cache KV; con cuantizacion de 4 bits en el base, aproximadamente 3-4 GB, aunque la cuantizacion no esta documentada en la informacion disponible.
- GPU recomendadas: A100 40/80 GB o H100 para las evaluaciones con contexto de 131k y hasta 20 480 tokens de salida por turno; RTX 4090 (24 GB) es suficiente en BF16 para contexto moderado.
- Cabe en GPU consumer: si, en tarjetas de 16-24 GB con el base en BF16 y contexto reducido; con cuantizacion de 4 bits, en tarjetas de 8-12 GB.
- Opciones de despliegue: el autor evalua con `vllm==0.35.0` y `transformers==5.25.1` con `--dtype bfloat16`; el adaptador PEFT se puede fusionar con el base o cargar en tiempo de ejecucion. llama.cpp u Ollama requeririan fusionar y convertir el base a GGUF, no documentado.
- Latencia y throughput: no se reportan tok/s. Como referencia de coste, las tareas resueltas por ambos modelos tardan de media 19,4 min en Terminal-Bench 2.1 y 41,0 min en SWE-bench Pro con el adaptador, con timeout de 2 h por tarea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en agente | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B (base) | 4,17 B (3 B no-embedding) | 131k en evaluacion | 45,98 % TB 2.1; 35,29 % SBP-51 | Apache 2.0 | Hugging Face |
| Nanbeige4.3-3B-pi-adapted | 4,17 B + 47,9 M LoRA | 131k en evaluacion | 57,95 % TB 2.1; 43,14 % SBP-51 | Apache 2.0 | Hugging Face |
| Alternativas de ~3-4 B para agentes | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa con datos verificables en la informacion disponible es frente a su propio modelo base. No se aportan cifras frente a otros modelos de la misma categoria, por lo que no se incluyen.

## Limitaciones y advertencias

- Las mejoras son especificas del arnes `pi` con `enable_thinking=true` y `preserve_thinking=true`; fuera de esa configuracion el adaptador puede no aportar ventaja.
- La puntuacion base de 46,0 % en Terminal-Bench 2.1 no es comparable con el 68,57 % publicado en la ficha de Nanbeige4.3-3B, que uso otros arneses, presupuestos de salida y muestreo. Solo son comparables base y adaptador dentro de esta ficha.
- La mejora en SWE-bench Pro no es estadisticamente significativa (p = 0,4240, IC 95 % [−6,5; +22,2]); el autor senala intervalos de ±14 puntos en evaluaciones de una sola pasada.
- El adaptador aumenta las llamadas a herramientas en Terminal-Bench 2.1 (+13 % en tareas resueltas por ambos), lo que puede encarecer ejecuciones con coste por llamada.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento fuera del dominio de agentes de terminal y edicion de codigo.
- Riesgo de alucinacion en tareas abiertas no evaluado; el modelo esta orientado a tareas verificables con feedback del entorno, donde el error se detecta por ejecucion.
- Licencia Apache 2.0 en el adaptador; el uso comercial queda sujeto tambien a la licencia del modelo base.
- El adaptador requiere cargar o fusionar el base; no es un modelo autonomo y su repo de 0,2 GB no contiene los pesos completos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/harness-hub/Nanbeige4.3-3B-pi-adapted
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Arnes pi: https://github.com/earendil-works/pi
- Dataset de entrenamiento: https://huggingface.co/datasets/harness-hub/UltraTerminal
