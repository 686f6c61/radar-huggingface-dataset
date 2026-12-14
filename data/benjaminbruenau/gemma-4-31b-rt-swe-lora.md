# BenjaminBruenau/gemma-4-31b-rt-swe-lora

## Resumen

Gemma 4 31B RT-SWE LoRA es un adaptador LoRA (PEFT) que especializa el modelo base google/gemma-4-31B-it para actuar como agente de programación sobre código C++ que se ejecuta en bucles de tiempo real, como los que controlan robots. El problema que aborda es concreto: en un bucle de tiempo real no se pueden hacer llamadas que bloqueen de forma indefinida (reservar memoria, tomar un lock o imprimir), y los tests convencionales no detectan esas llamadas, por lo que los agentes de código las dejan pasar. El adaptador se entrenó para eliminarlas.

Lo desarrollan Benjamin Bruenau y Andreas Loeffler para la competición White Circle Halo (pista `ft-gemma`) y se entrenó con la herramienta Halo. Es un adaptador de rango 128 sobre las capas de atención y MLP del modelo base, que se carga junto al modelo original en el mismo servidor. Solo se entrenó la parte de texto de Gemma; no se probó con imágenes. El repositorio ocupa 2,0 GB y el modelo base declara 31B parámetros con una ventana de contexto de 131.072 tokens según la configuración de despliegue proporcionada.

Su relevancia es acotada pero clara: demuestra que un ajuste fino con SFT más GRPO offline sobre trazas de agente puede mejorar el comportamiento en una dimensión de seguridad de sistemas embebidos (llamadas bloqueantes en el bucle) sin degradar habilidades generales medidas en GPQA Diamond e IFBench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer google/gemma-4-31B-it; rango 128 en capas de atencion y MLP |
| Parametros totales | 31B (modelo base); tamano del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (configuracion de despliegue con vLLM) |
| Tipos de cuantizacion | no disponible; el autor indica que uso pesos bf16 completos |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT) |
| Libreria | peft |
| Pipeline | text-generation |
| Modelo base | google/gemma-4-31B-it |
| Datasets de entrenamiento | BenjaminBruenau/rt-swe-train-traces, BenjaminBruenau/rt-swe-train |
| Descargas / likes | 7 / 0 |
| Fecha de creacion | 2026-12-14 |

## Arquitectura y entrenamiento

El adaptador se construye en dos etapas, cada una con un LoRA de rango 64 sobre las capas de atención y MLP, que después se fusionan en un único adaptador de rango 128. La etapa 1 es SFT supervisado partiendo de `google/gemma-4-31B-it`, con 509 ejemplos (486 usados) en las propias palabras de Gemma: sesiones de agente, preguntas sobre código, ediciones exactas, clases pequeñas y preguntas generales. Se entrenó 2 épocas, 122 pasos de 8 ejemplos, learning rate 1e-4 con decaimiento coseno, ejemplo más largo de 40.960 tokens, 38 minutos en dos B200.

La etapa 2 es GRPO offline partiendo del modelo tras la etapa 1, con 94 sesiones del modelo sobre 26 tareas, cada una con una puntuación. Se entrenó 3 épocas, 36 pasos de 8 sesiones, learning rate 5e-5 coseno, máximo de 49.152 tokens tras la tarea, 65 minutos en dos B200. Las recompensas provienen de builds, tests ocultos y una comprobación que cuenta asignaciones de heap, locks, esperas y salida dentro del bucle. El entrenamiento se hizo con el fork de Halo del autor, carpeta `competition/rtsafe`, y también mediante `modal_sft.py` en tarjetas alquiladas.

## Capacidades

- Generación de texto y razonamiento con modo thinking activado (etiquetas think) en el despliegue recomendado.
- Edición de código C++ orientada a bucles de tiempo real: evita reservas de memoria, locks, esperas e impresión dentro del bucle.
- Uso como agente multi-paso con acciones de búsqueda, lectura, edición, compilación y test.
- Soporte de tool calling / function calling mediante los parsers `gemma4` de vLLM (`--enable-auto-tool-choice --tool-call-parser gemma4`).
- Razonamiento multi-paso con `--reasoning-parser gemma4`.
- Capacidad multilingüe limitada al inglés (`language: [en]`).
- Capacidad de visión: no aplica al adaptador; solo se entrenó la parte de texto y no se probó con imágenes.

## Casos de uso

- Agente de mantenimiento de firmware robótico: el adaptador puede revisar y editar código C++ que corre en el lazo de control de un robot, detectando y eliminando llamadas bloqueantes (malloc, mutex, printf) que los tests funcionales no ven, gracias a que se entrenó con una recompensa que las penaliza explícitamente.
- Integración en pipelines de CI para sistemas de tiempo real: se puede desplegar en vLLM con `--enable-lora` y pedir el modelo `rt-swe-lora` para que un bot revise pull requests de bibliotecas de control, audio o radio 5G, señalando rutas de código que podrían bloquear el bucle.
- Revisión de código de vuelo y sistemas críticos: en bibliotecas de software de vuelo, el adaptador puede auditar funciones candidatas a ejecutarse en tiempo real y proponer ediciones que sustituyan operaciones bloqueantes por alternativas sin asignación dinámica.
- Asistente de programación para radio 5G: en bibliotecas de procesado de señal con requisitos de latencia estricta, el modelo puede generar y corregir código C++ que cumpla restricciones de no bloqueo en rutas críticas.
- Automatización de tareas de refactorización con tests ocultos: el modelo se entrenó con tareas que tienen tests ocultos y recompensas basadas en builds y comprobaciones estáticas, por lo que es adecuado para flujos donde la corrección se mide con pruebas que el agente no ve.
- Evaluación comparativa de agentes de código: el adaptador sirve como referencia para medir hasta qué punto un ajuste fino con GRPO mejora el comportamiento en una dimensión concreta (llamadas bloqueantes) frente al modelo base, usando RT-SWE-Bench como banco de 162 tareas.
- Despliegue dual en un mismo servidor: al cargarse como LoRA junto al modelo base, una sola instancia de vLLM puede atender tanto consultas generales con `google/gemma-4-31B-it` como consultas especializadas con `rt-swe-lora`, lo que simplifica la infraestructura.

## Benchmarks y rendimiento

Resultados en RT-SWE-Bench (162 tareas en diez bibliotecas C++ no presentes en los datos de entrenamiento; una tarea se considera resuelta solo si pasan los tests ocultos y el bucle no contiene llamadas bloqueantes; tres ejecuciones por modelo):

| Tareas resueltas | Gemma 4 31B | Este modelo | Diferencia en puntos, intervalo del 95 % |
|---|---|---|---|
| Todas las 162 tareas, por ejecución | 80, 90, 88 | 92, 87, 87 | +1,6 (-2,6 a +5,7) |
| 19 tareas con causas ocultas, por ejecución | 3, 5, 5 | 9, 5, 6 | +12,3 (+1,6 a +25,5) |
| 45 tareas del comando de evaluación propio, por ejecución | 18, 19, 19 | 20, 21, 17 | +1,5 (-6,8 a +9,8) |

Habilidades generales:

| Benchmark | Gemma 4 31B | Este modelo |
|---|---|---|
| GPQA Diamond | 164 de 198 preguntas | 162 de 198 preguntas |
| IFBench | 210 de 300 prompts | 210 de 300 prompts |

El autor concluye que, sobre el total de tareas, el modelo está a la par con Gemma 4 31B; la ganancia más clara está en las causas ocultas, que es lo que se entrenó. La mayor parte proviene de la primera ejecución, por lo que se trata de una tendencia y no de una prueba. En tareas con funcionalidades nuevas y fallos plantados el modelo no mejoró.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el autor ejecutó el modelo base con pesos bf16 completos, lo que implica del orden de 62 GB solo para pesos, más caché KV para 131.072 tokens.
- GPU recomendadas: una B200 o una H200 con pesos bf16 completos, según el autor.
- GPU de consumo: no cabe en GPU de consumo con pesos bf16 completos; no se documentan cuantizaciones del adaptador ni del modelo base.
- Opciones de despliegue: vLLM 0.32.0 con `--enable-lora --max-lora-rank 128 --lora-modules rt-swe-lora=...`, `--max-model-len 131072`, `--enable-prefix-caching`, `--language-model-only`, `--reasoning-parser gemma4`, `--enable-auto-tool-choice --tool-call-parser gemma4`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 31B RT-SWE LoRA | 31B (base) + adaptador rango 128 | 131.072 | RT-SWE-Bench: 92/87/87 en 162 tareas; GPQA Diamond 162/198; IFBench 210/300 | Apache-2.0 | Hugging Face (PEFT) |
| google/gemma-4-31B-it | 31B | 131.072 | RT-SWE-Bench: 80/90/88; GPQA Diamond 164/198; IFBench 210/300 | Apache-2.0 | Hugging Face |
| Otros adaptadores LoRA para agentes C++ | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada. La comparación natural es con el modelo base, que aparece en la tabla.

## Limitaciones y advertencias

- No ofrece garantía de seguridad: el autor indica explícitamente que el código para una máquina que puede herir a alguien requiere revisión humana y pruebas en el hardware real.
- Aprendizaje limitado a su propio trabajo: solo aprendió de sesiones sobre las tareas de entrenamiento que Gemma 4 31B resolvió por sí mismo y de sus propios intentos en GRPO; las tareas que nunca resolvió no pudieron enseñarle nada nuevo.
- Evaluado solo en C++: las pruebas se hicieron en bibliotecas de robótica, control, audio, software de vuelo y radio 5G.
- Sesiones de entrenamiento con recordatorios privados: 88 de 117 sesiones se celebraron con recordatorios privados que los ejemplos no muestran; la tarjeta del dataset de entrenamiento explica qué implica.
- Cobertura lingüística limitada al inglés.
- Solo texto: no se probó el adaptador con imágenes.
- Mejora no demostrada de forma concluyente: la ganancia en causas ocultas proviene en su mayoría de la primera ejecución y el intervalo de confianza del total incluye el cero.
- Restricciones de licencia: el adaptador es Apache-2.0, pero los datos de entrenamiento tienen partes bajo otras licencias y cinco de sus prompts proceden de un dataset solo para uso no comercial.
- Riesgo de alucinación: no se documenta de forma específica; aplican los riesgos generales del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BenjaminBruenau/gemma-4-31b-rt-swe-lora
- Writeup con método y resultados: https://huggingface.co/spaces/BenjaminBruenau/rt-swe-bench
- Benchmark RT-SWE-Bench: https://huggingface.co/datasets/BenjaminBruenau/rt-swe-bench
- Datos de entrenamiento (trazas): https://huggingface.co/datasets/BenjaminBruenau/rt-swe-train-traces
- Tareas de entrenamiento: https://huggingface.co/datasets/BenjaminBruenau/rt-swe-train
- Fork de Halo: https://github.com/BenjaminBruenau/halo
- Carpeta de la competición: https://github.com/BenjaminBruenau/halo/tree/work/competition/rtsafe
- Agente usado: https://github.com/BenjaminBruenau/halo/blob/work/competition/rtsafe/realcode/agent.py
- Script de entrenamiento: https://github.com/BenjaminBruenau/halo/blob/work/competition/rtsafe/train/modal_sft.py
- Halo (herramienta original): https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
