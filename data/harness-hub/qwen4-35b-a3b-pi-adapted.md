# harness-hub/Qwen4-35B-A3B-pi-adapted

## Resumen

Qwen4-35B-A3B-pi-adapted es un adaptador LoRA publicado por harness-hub sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo mixture-of-experts con 35.000 millones de parametros totales y 3.000 millones activos por token (de ahi el sufijo A3B). El adaptador no es un modelo autonomo: es un conjunto de pesos PEFT que debe cargarse junto al checkpoint base para funcionar. Su proposito concreto es servir como cerebro del agente de programacion pi (earendil-works/pi) en los tres niveles de esfuerzo de razonamiento que este soporta: low, high y xhigh.

La relevancia de esta publicacion es metodologica tanto como practica. Se trata de un "model soup" (promedio en espacio de pesos) de dos checkpoints de una misma ejecucion de aprendizaje por refuerzo con TRL y GRPO asincrono, disenado para que un unico adaptador cubra todos los niveles de esfuerzo en lugar de entrenar uno por nivel. El autor reporta mejoras de eficiencia (entre un 2 % y un 13 % menos de tokens de salida por tarea resuelta) y mejoras de fiabilidad (pass^3) en la mayoria de configuraciones, aunque con intervalos de confianza amplios.

El modelo esta pensado para entornos de agente con acceso a terminal, sandbox e internet, con ventanas de contexto de 256k tokens y hasta 64k tokens de salida por llamada en la evaluacion reportada. La licencia es Apache 2.0, lo que facilita su uso comercial, aunque el adaptador hereda las limitaciones del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) sobre Qwen4-35B-A3B; adaptador LoRA (PEFT) |
| Parametros totales | 35.000 millones (modelo base); adaptador LoRA de bajo rango |
| Parametros activos | 3.000 millones por token (modelo base, segun nomenclatura A3B) |
| Longitud de contexto | 256k tokens en la configuracion de evaluacion reportada |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; la cuantizacion depende del checkpoint base) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el base en safetensors |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen4-35B-A3B, un MoE con 35B parametros totales y 3B activos, lo que permite servir el modelo con un coste computacional por token mucho menor que el de un denso equivalente. El adaptador en si es un LoRA de bajo rango entrenado con TRL mediante GRPO asincrono (async-grpo), una variante de aprendizaje por refuerzo con preferencias que optimiza recompensas verificables en tareas de agente. El checkpoint final es un "model soup": un promedio en espacio de pesos de dos checkpoints de la misma ejecucion de RL, lo que produce un unico adaptador que funciona razonablemente bien en los tres niveles de esfuerzo (low, high, xhigh) en lugar de degradarse en alguno de ellos.

El entrenamiento esta orientado especificamente al agente pi, un agente de programacion que opera en terminal con acceso a sandbox e internet, y las recompensas se derivan de la resolucion de tareas de ingenieria de software y de terminal. La innovacion principal no es arquitectonica sino de receta: un solo adaptador multi-esfuerzo obtenido por model soup, con evaluacion pareada por tarea contra el base bajo identicas condiciones (pi 1.8.0, temperatura 1.0, 256k de contexto, hasta 64k tokens de salida por llamada, 100 pasos de agente, vLLM 0.35.0rc1 con el adaptador como LoRA en runtime).

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (etiquetas think) activable en tres niveles de esfuerzo: low, high y xhigh.
- Programacion y edicion de codigo en entornos reales: el adaptador esta entrenado para el agente pi, que opera sobre terminal y repositorios.
- Uso de herramientas y function calling, con parser de tool-calls qwen3_xml en la configuracion de servicio reportada.
- Razonamiento multi-paso y ejecucion de agentes con hasta 100 pasos por intento en la evaluacion.
- Interaccion con sandbox y acceso a internet a traves del harness del agente.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Agente de programacion autonomo en terminal: el adaptador esta disenado para pi, de modo que puede resolver tareas de reparacion de bugs y cambios en repositorios con acceso a shell, ejecutando comandos y verificando resultados. Es adecuado porque el entrenamiento RL se hizo precisamente sobre este harness.
- Reparacion de issues en produccion (SWE-bench Pro): con 256k de contexto puede cargar fragmentos amplios del repositorio y del historial de issues, y el autor reporta mejoras de pass^3 de 43,1 % a 52,9 % en esfuerzo high sobre las 51 tareas mas duras.
- Automatizacion de tareas de administracion de sistemas: al operar en terminal y con acceso a internet, puede ejecutar diagnosticos, aplicar parches de configuracion y validar el estado del sistema dentro de un sandbox.
- Pipelines de CI/CD con verificacion: integrado como paso de agente que ejecuta tests, interpreta fallos y propone correcciones, con un coste de tokens por tarea resuelta entre un 2 % y un 13 % inferior al base segun el autor.
- Asistente de investigacion sobre codebases grandes: la ventana de 256k tokens permite razonar sobre varios modulos y su historial de cambios en una sola llamada, con salida de hasta 64k tokens.
- Despliegue multi-esfuerzo con un solo adaptador: en productos que ofrecen modos "rapido" y "profundo", un unico LoRA sirve para low, high y xhigh, simplificando la infraestructura de servicio en vLLM.
- Evaluacion de agentes y generacion de trayectorias: util como modelo de referencia en harness de evaluacion tipo Terminal-Bench o SWE-bench, dado que el autor publica la receta y los resultados pareados.

## Benchmarks y rendimiento

Resultados reportados por el autor bajo pi 1.8.0, temperatura 1.0, contexto de 256k, hasta 64k tokens de salida por llamada, 100 pasos y 3 ejecuciones por tarea. Las diferencias por esfuerzo tienen intervalos del 95 % de aproximadamente ±10 puntos, por lo que deben leerse como patron, no como victorias individuales.

| Benchmark | Esfuerzo | pass^3 base → adaptador | avg@3 base → adaptador | Tokens de salida por intento resuelto |
|---|---|---|---|---|
| Terminal-Bench 2.1 | low | 43,8 % → 48,8 % | 65,8 % → 66,3 % | 12,3k → 11,7k (0,95x) |
| Terminal-Bench 2.1 | high | 51,3 % → 50,0 % | 69,6 % → 68,3 % | 14,3k → 13,9k (0,97x) |
| Terminal-Bench 2.1 | xhigh | 58,2 % → 64,6 % | 74,3 % → 74,7 % | 32,4k → 31,2k (0,96x) |
| SWE-bench Pro (hard 51) | low | 51,0 % → 51,0 % | 69,3 % → 74,5 % | 18,9k → 17,1k (0,91x) |
| SWE-bench Pro (hard 51) | high | 43,1 % → 52,9 % | 68,6 % → 71,2 % | 23,0k → 20,1k (0,87x) |
| SWE-bench Pro (hard 51) | xhigh | 68,8 % → 70,8 % | 82,6 % → 82,6 % | 47,3k → 46,2k (0,98x) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El modelo base tiene 35B parametros totales y 3B activos; en BF16 requiere aproximadamente 70 GB de pesos, y en cuantizaciones de 4 bits del orden de 18-20 GB, aunque estas cifras no las publica el autor.
- GPU recomendadas: el autor evaluo con vLLM 0.35.0rc1 sobre infraestructura no especificada; para servir el base en BF16 se necesitan GPUs de 80 GB (A100, H100) o varias GPUs menores con tensor parallelism.
- Cabe en GPU de consumo: no disponible como dato verificado; por tamano, un base de 35B en 4 bits podria caber en una RTX 4090 de 24 GB, pero no hay confirmacion del autor.
- Opciones de despliegue: vLLM con carga del adaptador como LoRA en runtime (configuracion reportada, con `--tokenizer-mode hf`, parser de tool-calls `qwen3_xml` y parser de razonamiento `qwen3`). Otras opciones como llama.cpp, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles. El autor solo reporta tokens de salida por intento resuelto (entre 0,87x y 0,98x del base segun esfuerzo y benchmark).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en agente | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 256k (config. evaluacion) | Referencia de la tabla anterior | Apache 2.0 (segun el adaptador) | Hugging Face |
| Qwen4-35B-A3B-pi-adapted | 35B totales / 3B activos + LoRA | 256k (config. evaluacion) | Mejora pass^3 en 4 de 6 ajustes; menos tokens por tarea resuelta | Apache 2.0 | Hugging Face |
| Otros adaptadores de agente sobre Qwen4 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables (por ejemplo, densos de 30-40B o MoE de tamano similar) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere cargar Qwen/Qwen4-35B-A3B como base; el repositorio del adaptador ocupa 0,0 GB y no incluye los pesos completos.
- Las diferencias reportadas tienen intervalos de confianza de aproximadamente ±10 puntos por esfuerzo; el autor advierte que deben leerse como patron global, no como seis victorias independientes.
- En Terminal-Bench 2.1 con esfuerzo high el adaptador queda ligeramente por debajo del base en pass^3 (51,3 % → 50,0 %) y avg@3 (69,6 % → 68,3 %).
- La evaluacion se realizo exclusivamente con el agente pi 1.8.0 y vLLM 0.35.0rc1; el comportamiento con otros harness, parsers o versiones de vLLM no esta caracterizado.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; como modelo de agente con acceso a herramientas, los errores pueden propagarse a acciones reales en terminal, por lo que se recomienda sandbox y revision humana.
- Idiomas soportados: no disponible; no hay evaluacion multilingue reportada.
- Licencia Apache 2.0 declarada por el autor del adaptador; conviene verificar la licencia efectiva del checkpoint base antes de uso comercial.
- El autor reporta fallos de infraestructura en algunos intentos (sandbox o servicio), lo que puede afectar a la reproducibilidad de las cifras.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Agente pi: https://github.com/earendil-works/pi
- Bundles de agente usados en la evaluacion: https://huggingface.co/datasets/harness-hub/agent-bundles
- TRL (entrenamiento con GRPO): no se proporciona enlace directo en la informacion disponible
- Paper o blog tecnico: no disponible
