# harness-hub/Qwen4-35B-A3B-pi-adapted-xhigh-preview

## Resumen

Qwen4-35B-A3B-pi-adapted-xhigh-preview es un adaptador LoRA publicado por harness-hub sobre el modelo base Qwen/Qwen4-35B-A3B. No es un modelo completo, sino un ajuste fino orientado a un agente concreto: pi, el harness de agentes de earendil-works. El adaptador se entrena mediante aprendizaje por refuerzo con TRL (GRPO y async-GRPO) para operar con un esfuerzo de razonamiento `xhigh`, es decir, con el modo de pensamiento extendido activado.

El objetivo del adaptador no es mejorar la precision bruta del modelo base, sino reducir el coste computacional de operar en modo `xhigh`. Segun la model card, en las tareas que ambos resuelven genera entre un 36% y un 47% menos de tokens de salida y realiza entre un 27% y un 29% menos llamadas a herramientas, manteniendo una precision sin diferencia estadisticamente significativa respecto al modelo base en `xhigh`. En Terminal-Bench 2.1 resuelve esas tareas en aproximadamente la mitad del tiempo de reloj.

Es una version preview, con cero descargas en el momento de la consulta y un unico like, publicada el 7 de diciembre de 2026. Su relevancia es acotada: solo tiene sentido si se ejecuta pi con esfuerzo `xhigh`. La propia model card advierte que el modelo base en `low` o `high` es una alternativa mas barata con precision similar, por lo que el adaptador no debe interpretarse como una mejora universal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen4-35B-A3B; arquitectura del base no detallada en la informacion disponible |
| Parametros totales | no disponible (corresponde al modelo base Qwen4-35B-A3B; el adaptador LoRA no declara recuento) |
| Parametros activos | no disponible (el nombre del base sugiere un esquema MoE con 3B activos, sin confirmacion en la informacion proporcionada) |
| Longitud de contexto | 256k tokens (configuracion de evaluacion declarada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA entrenado con TRL sobre el checkpoint base Qwen/Qwen4-35B-A3B (revision `849378c8`). El entrenamiento emplea aprendizaje por refuerzo con GRPO y async-GRPO, segun las etiquetas del repositorio, orientado a tareas de agente: uso de herramientas, razonamiento multi-paso y resolucion de problemas de ingenieria de software y de terminal. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon trayectorias de agente concretas; la propia model card incluye un comentario TODO del autor indicando que aun no se han nombrado los datos ni las trayectorias de entrenamiento.

La innovacion tecnica principal es la reduccion del coste de razonamiento en modo `xhigh`. Segun las mediciones, el adaptador recorta la proporcion de razonamiento sobre el total de salida (del 67% al 59% en SWE-bench Pro y del 64% al 59% en Terminal-Bench 2.1) y reduce las llamadas a herramientas por tarea resuelta (de 87,1 a 66,4 en SWE-bench Pro y de 43,6 a 30,3 en Terminal-Bench 2.1). El adaptador se carga como LoRA en tiempo de ejecucion sobre el checkpoint base en vLLM, con parser de tool calls `qwen3_xml` y parser de razonamiento `qwen3`.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento extendido (etiquetas think), calibrado para esfuerzo `xhigh`.
- Ejecucion de tareas de agente multi-paso con uso de herramientas en entornos de terminal y de ingenieria de software.
- Reduccion del consumo de tokens de salida y de llamadas a herramientas respecto al modelo base en `xhigh`.
- Soporte de tool calling segun el parser `qwen3_xml` de vLLM.
- Integracion especifica con el harness pi 1.8.0; no se documenta su comportamiento en otros harness.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes de resolucion de incidencias en repositorios (estilo SWE-bench): el adaptador reduce a 0,64x los tokens de salida y a 0,73x las llamadas a herramientas por tarea resuelta, lo que abarata el coste por incidencia en pipelines de agentes que ya operan en modo `xhigh`.
- Automatizacion de tareas de terminal: en Terminal-Bench 2.1 resuelve las tareas comunes en aproximadamente la mitad del tiempo de reloj (0,47x), adecuado para agentes que ejecutan comandos y verifican resultados en sandboxes.
- Reduccion de coste en produccion con pi: si la infraestructura ya fija `xhigh` por requisitos de precision, el adaptador mantiene la precision sin diferencia significativa y recorta el gasto en tokens facturados.
- Evaluacion comparativa de harness: util para equipos que investigan el efecto del ajuste por RL sobre el comportamiento de agentes, ya que la model card publica intervalos de confianza por tarea y mediciones de trabajo por tarea resuelta.
- Despliegue con vLLM y LoRA en caliente: al cargarse como adaptador en tiempo de ejecucion sobre el checkpoint base, permite alternar entre el modelo base y el adaptador sin duplicar pesos completos.
- Experimentacion en sandboxes con acceso a internet: el adaptador esta evaluado en HF Sandboxes con red, por lo que encaja en entornos de prueba de agentes con herramientas externas.
- Investigacion sobre eficiencia de razonamiento: los datos de reparto entre razonamiento y respuesta permiten estudiar como el RL modifica la asignacion de tokens en modelos con modo de pensamiento.

## Benchmarks y rendimiento

Resultados declarados en la model card, bajo pi 1.8.0 con esfuerzo `xhigh`, temperatura 1.0, contexto de 256k, hasta 64k tokens de salida por llamada y limite de 100 pasos. Modelo base y adaptador con los mismos ajustes, 3 ejecuciones cada uno, emparejados por tarea.

| Benchmark | Qwen4-35B-A3B | Adaptador | Diferencia (puntos) [IC 95%] |
|---|---|---|---|
| SWE-bench Pro (hard 51), avg@3 | 83,0% | 80,4% | −2,6 [−13,1, +7,8] |
| SWE-bench Pro (hard 51), pass@3 | 94,1% | 94,1% | 0,0 [−9,8, +9,8] |
| Terminal-Bench 2.1, avg@3 | 79,4% | 74,6% | −4,8 [−12,9, +3,6] |
| Terminal-Bench 2.1, pass@3 | 88,1% | 86,5% | −1,6 [−8,3, +5,6] |

Comparacion por esfuerzo de razonamiento en pi (2 ejecuciones cada uno, avg@2):

| Configuracion | Terminal-Bench 2.1: avg@2 / tokens de salida por intento | SWE-bench Pro: avg@2 / tokens de salida por intento |
|---|---|---|
| Base, `low` | 71,0% / 17,4k | 77,5% / 20,3k |
| Base, `high` | 75,3% / 18,0k | 72,5% / 22,4k |
| Base, `xhigh` | 81,5% / 42,1k | 82,4% / 49,5k |
| Adaptador, `xhigh` | 75,3% / 24,4k | 79,4% / 30,5k |

Trabajo por tarea resuelta (media por tarea sobre las tareas que ambos resuelven, base → adaptador):

| Metrica | SWE-bench Pro | Terminal-Bench 2.1 |
|---|---|---|
| Tareas resueltas por ambos | 45 | 70 |
| Llamadas a herramientas | 87,1 → 66,4 (0,73x) | 43,6 → 30,3 (0,71x) |
| Tokens de salida | 48,3k → 30,1k (0,64x) | 38,3k → 22,1k (0,53x) |
| De ellos, razonamiento | 0,53x | 0,49x |
| De ellos, respuesta y argumentos de herramientas | 0,76x | 0,64x |
| Proporcion de razonamiento sobre la salida | 67% → 59% | 64% → 59% |
| Tiempo de reloj | 0,87x | 0,47x |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El adaptador LoRA es ligero, pero requiere cargar el modelo base Qwen4-35B-A3B completo.
- GPU recomendadas: no disponibles de forma explicita; la evaluacion se realizo con vLLM 0.34.1rc1 sobre el checkpoint base, lo que implica GPUs de clase servidor (A100, H100 o equivalentes) para servir un modelo de 35B.
- Viabilidad en GPU de consumo: no confirmada en la informacion disponible; depende del tamano efectivo y de la cuantizacion del modelo base, no documentada.
- Opciones de despliegue: vLLM con carga de LoRA en tiempo de ejecucion (configuracion validada: vLLM 0.34.1rc1.dev212, parser de tool calls `qwen3_xml`, parser de razonamiento `qwen3`). Otros motores como llama.cpp, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: la model card reporta tiempos de reloj relativos por tarea resuelta (0,87x en SWE-bench Pro y 0,47x en Terminal-Bench 2.1 frente al base en `xhigh`). No se publican valores absolutos de latencia ni de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-pi-adapted-xhigh-preview | LoRA sobre base 35B-A3B (recuento no disponible) | 256k (config. de evaluacion) | Terminal-Bench 2.1 avg@3 74,6%; SWE-bench Pro hard 51 avg@3 80,4% | apache-2.0 | Hugging Face, preview |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B segun denominacion | 256k (config. de evaluacion) | Terminal-Bench 2.1 avg@3 79,4%; SWE-bench Pro hard 51 avg@3 83,0% | no disponible en la informacion proporcionada | Hugging Face |
| Qwen4-35B-A3B base en esfuerzo `low` | 35B-A3B segun denominacion | 256k (config. de evaluacion) | Terminal-Bench 2.1 avg@2 71,0%; SWE-bench Pro avg@2 77,5% | no disponible en la informacion proporcionada | Hugging Face |

No se dispone de datos de otros adaptadores de agente comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo rinde en esfuerzo `xhigh`: a `high` y `low` puntua por debajo del modelo base (Terminal-Bench 2.1 pass@2 −10,6 [−18,8, −2,4] en `high`; SWE-bench Pro avg@2 −17,6 [−30,4, −4,9] en `low`), con ahorros menores (0,75–0,79x tokens en `high`).
- El modelo base en `low` o `high` usa aproximadamente un 30–35% menos de tokens de salida que el adaptador en las tareas que todos resuelven, y bajo un limite de 32k tokens por tarea resuelve mas tareas de SWE-bench Pro (base `low` 74%, `high` 66%, adaptador 50%). El adaptador puede no ser la opcion mas economica.
- "Sin diferencia estadisticamente significativa" no equivale a "igual": los intervalos de confianza del 95% de la diferencia emparejada incluyen cero, pero no descartan diferencias reales.
- Acoplamiento al harness pi 1.8.0 y a la configuracion de evaluacion (temperatura 1.0, 256k de contexto, 64k de salida por llamada, 100 pasos); el comportamiento fuera de ese entorno no esta documentado.
- Es una version preview con cero descargas y un unico like en el momento de la consulta; no hay evidencia de uso en produccion.
- Idiomas soportados no declarados; riesgo de comportamiento degradado fuera de los idiomas cubiertos por el modelo base.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; heredados del modelo base, que no detalla su dataset de entrenamiento.
- La model card incluye comentarios TODO sin resolver sobre la licencia efectiva del modelo base y sobre los datos y trayectorias de entrenamiento, asi como sobre las comprobaciones de legitimidad y contaminacion.
- Licencia del adaptador apache-2.0, pero el uso comercial depende tambien de la licencia del modelo base, no confirmada en la informacion disponible.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted-xhigh-preview
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de pi: https://github.com/earendil-works/pi
- Dataset Terminal-Bench 2.1: https://huggingface.co/datasets/harborframework/terminal-bench-2.1
