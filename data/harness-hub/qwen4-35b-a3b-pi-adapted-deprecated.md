# harness-hub/Qwen4-35B-A3B-pi-adapted-deprecated

## Resumen

Qwen4-35B-A3B-pi-adapted-deprecated es un adaptador LoRA (formato PEFT) para el modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario harness-hub. Su proposito es convertir el modelo base en el motor del agente de programacion pi (earendil-works/pi) en todos los niveles de esfuerzo de razonamiento (`low`, `high` y `xhigh`). Se trata de una media en el espacio de pesos ("model soup") de dos checkpoints de una ejecucion de aprendizaje por refuerzo con TRL y GRPO asincrono.

El modelo esta marcado como obsoleto (deprecated): su sucesor, entrenado simultaneamente con los esfuerzos `low`, `high` y `xhigh`, es harness-hub/Qwen4-35B-A3B-pi-adapted, con una version GGUF fusionada en harness-hub/Qwen4-35B-A3B-pi-adapted-GGUF. Aun asi, la ficha documenta el adaptador original porque sus resultados de evaluacion son la referencia publicada para el agente pi.

La relevancia practica radica en que el adaptador reduce el numero de tokens de salida por tarea resuelta (entre un 2 % y un 13 % menos) en todos los niveles de esfuerzo y en ambos benchmarks evaluados (Terminal-Bench 2.1 y SWE-bench Pro), manteniendo o mejorando la tasa de exito en la mayoria de configuraciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un modelo base MoE (Qwen4-35B-A3B) |
| Parametros totales | No disponible para el adaptador; el base se denomina 35B-A3B (35B totales, 3B activos segun la nomenclatura) |
| Parametros activos | No disponible (heredado del base: ~3B segun nomenclatura) |
| Longitud de contexto | 256k tokens en la configuracion de evaluacion |
| Tipos de cuantizacion | No disponible para el adaptador; existe GGUF fusionado en el sucesor |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Tamano del repo | 0.0 GB (adaptador) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El adaptador es un LoRA entrenado con TRL mediante GRPO asincrono (`async-grpo`) sobre el modelo base Qwen/Qwen4-35B-A3B, que es un transformer MoE con 35B parametros totales y aproximadamente 3B activos. El adaptador final es una media en el espacio de pesos (model soup) de dos checkpoints de una misma ejecucion de RL, entrenada unicamente con esfuerzo de razonamiento `high`.

La evaluacion se realizo con el harness pi 1.8.0, temperatura 1.0, contexto de 256k tokens, hasta 64k tokens de salida por llamada al modelo y un limite de 100 pasos de agente, en HF Sandboxes con acceso a internet. El servido se hizo con vLLM 0.35.0rc1.dev384 (commit 486a9b171), cargando el adaptador como LoRA en tiempo de ejecucion. Cada configuracion (base y adaptador) se ejecuto 3 veces por tarea, emparejadas por tarea.

## Capacidades

- Generacion de texto orientada a tareas de agente de programacion (edicion de codigo, uso de terminal, resolucion de issues).
- Soporte de niveles de esfuerzo de razonamiento (`low`, `high`, `xhigh`) con modo de pensamiento activado.
- Integracion con el agente pi para flujos multi-paso (hasta 100 pasos por intento).
- Uso de herramientas y terminal en entornos con acceso a internet (HF Sandboxes).
- Reduccion del consumo de tokens de salida por tarea resuelta frente al modelo base.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision y audio: no disponible.

## Casos de uso

- Agente de programacion autonomo en terminal: el adaptador esta disenado para funcionar como motor de pi, resolviendo tareas de Terminal-Bench 2.1 con tasas de exito (pass^3) de hasta el 64,6 % en esfuerzo `xhigh`, lo que lo hace adecuado para automatizar tareas de shell y edicion de ficheros en entornos aislados.
- Resolucion de issues en repositorios (SWE-bench Pro): con un 82,6 % de avg@3 en `xhigh` y un 74,5 % en `low`, es util para pipelines de correccion automatica de bugs en proyectos reales.
- Optimizacion de coste en produccion: al consumir entre un 0,87x y un 0,98x de los tokens de salida del base por intento resuelto, reduce el coste por tarea en despliegues con facturacion por token.
- Evaluacion comparativa de agentes: sirve como referencia reproducible para medir el efecto de un adaptador RL sobre un harness concreto (pi 1.8.0) en condiciones controladas.
- Investigacion en model soups y RL para agentes: el recipe (media de checkpoints de una ejecucion GRPO) es un caso documentado de como promediar pesos mejora la eficiencia sin degradar la precision.
- Despliegue con vLLM y LoRA dinamico: al ser un adaptador PEFT, puede cargarse en tiempo de ejecucion sobre el base en vLLM, permitiendo servir varias variantes sin duplicar los pesos completos.
- Migracion a la version sucesora: como punto de partida documentado para comparar con harness-hub/Qwen4-35B-A3B-pi-adapted, que cubre los tres niveles de esfuerzo en un solo adaptador.

## Benchmarks y rendimiento

Resultados publicados en la model card (pass^3 = proporcion de tareas resueltas en las 3 ejecuciones; avg@3 = tasa media de resolucion en 3 ejecuciones):

| Benchmark | Esfuerzo | pass^3: base → adaptador | avg@3: base → adaptador | Tokens de salida por intento resuelto | Tareas |
|---|---|---|---|---|---|
| Terminal-Bench 2.1 | low | 43,8 % → 48,8 % | 65,8 % → 66,3 % | 12,3k → 11,7k (0,95x) | 80 |
| Terminal-Bench 2.1 | high | 51,3 % → 50,0 % | 69,6 % → 68,3 % | 14,3k → 13,9k (0,97x) | 80 |
| Terminal-Bench 2.1 | xhigh | 58,2 % → 64,6 % | 74,3 % → 74,7 % | 32,4k → 31,2k (0,96x) | 79 |
| SWE-bench Pro (hard 51) | low | 51,0 % → 51,0 % | 69,3 % → 74,5 % | 18,9k → 17,1k (0,91x) | 51 |
| SWE-bench Pro (hard 51) | high | 43,1 % → 52,9 % | 68,6 % → 71,2 % | 23,0k → 20,1k (0,87x) | 51 |
| SWE-bench Pro (hard 51) | xhigh | 68,8 % → 70,8 % | 82,6 % → 82,6 % | 47,3k → 46,2k (0,98x) | 48 |

Notas de la evaluacion: configuracion pi 1.8.0, temperatura 1,0, contexto de 256k tokens, hasta 64k tokens de salida por llamada, limite de 100 pasos, HF Sandboxes con internet. Las diferencias por esfuerzo tienen intervalos de confianza del 95 % de aproximadamente ±10 puntos, por lo que deben leerse como una tendencia global y no como seis victorias independientes. En la vista de presupuesto de tokens (estimada a posteriori), el adaptador resuelve antes: entre 16k y 32k tokens de salida por intento esta 7-12 puntos por delante en SWE-bench Pro en `low` y `high`, y 2-4 puntos por delante en Terminal-Bench 2.1 en `low`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Depende del modelo base Qwen4-35B-A3B (35B parametros totales, ~3B activos) y de la cuantizacion empleada.
- GPU recomendadas: no disponible en la informacion proporcionada. La evaluacion se ejecuto con vLLM 0.35.0rc1.dev384 en HF Sandboxes, sin detallar el hardware.
- Compatibilidad con GPU de consumo: no disponible. El modelo base de 35B parametros totales probablemente requiera cuantizacion agresiva o descarga de expertos para caber en GPU de consumo, pero no hay datos confirmados.
- Opciones de despliegue: vLLM (con el adaptador cargado como LoRA en tiempo de ejecucion, segun la evaluacion); el sucesor dispone de una version GGUF fusionada (harness-hub/Qwen4-35B-A3B-pi-adapted-GGUF) para llama.cpp/Ollama.
- Latencia y throughput: no disponibles de forma directa; la metrica publicada es el numero de tokens de salida por intento resuelto (entre 11,7k y 46,2k segun benchmark y esfuerzo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-pi-adapted-deprecated (este) | LoRA sobre 35B-A3B | 256k (evaluacion) | Terminal-Bench 2.1 pass^3 hasta 64,6 %; SWE-bench Pro hasta 82,6 % avg@3 | Apache 2.0 | Hugging Face (obsoleto) |
| harness-hub/Qwen4-35B-A3B-pi-adapted (sucesor) | LoRA sobre 35B-A3B | no disponible | no disponible en la informacion | Apache 2.0 (presumible, no confirmado) | Hugging Face, con GGUF fusionado |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos | 256k (evaluacion) | Terminal-Bench 2.1 pass^3 hasta 58,2 %; SWE-bench Pro hasta 68,8 % pass^3 | Apache 2.0 (segun tags del adaptador) | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo obsoleto (deprecated): el autor recomienda migrar al sucesor harness-hub/Qwen4-35B-A3B-pi-adapted, entrenado con los tres niveles de esfuerzo simultaneamente.
- Entrenado solo con esfuerzo `high`: el adaptador es una media de dos checkpoints de una ejecucion con esfuerzo `high`; su comportamiento en `low` y `xhigh` es una extrapolacion no entrenada explicitamente.
- Diferencias dentro del ruido: los intervalos de confianza del 95 % son de aproximadamente ±10 puntos por esfuerzo; no debe interpretarse cada mejora como significativa.
- En Terminal-Bench 2.1 con esfuerzo `high`, el adaptador empeora ligeramente (pass^3 51,3 % → 50,0 %; avg@3 69,6 % → 68,3 %).
- Requiere el modelo base Qwen/Qwen4-35B-A3B y la libreria PEFT; no es un modelo autonomo.
- Evaluado unicamente bajo el harness pi 1.8.0 con configuracion concreta (temperatura 1,0, 256k de contexto, 64k de salida, 100 pasos); el rendimiento fuera de ese entorno no esta garantizado.
- Idiomas soportados no disponibles; no se documentan capacidades multilingues.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse la licencia del modelo base y del harness pi por separado.

## Enlaces

- Hugging Face (este adaptador): https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted-deprecated
- Sucesor: https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted
- Sucesor en GGUF: https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del agente pi: https://github.com/earendil-works/pi
- Bundles del harness: https://huggingface.co/datasets/harness-hub/agent-bundles
