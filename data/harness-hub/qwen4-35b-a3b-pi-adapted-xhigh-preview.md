# harness-hub/Qwen4-35B-A3B-pi-adapted-xhigh-preview

## Resumen

`harness-hub/Qwen4-35B-A3B-pi-adapted-xhigh-preview` es un adaptador LoRA sobre el modelo base `Qwen/Qwen4-35B-A3B`, entrenado mediante aprendizaje por refuerzo (GRPO asíncrono con TRL) para funcionar como el modelo que opera el agente de código `pi` de Earendil Works en el nivel de esfuerzo de razonamiento `xhigh`. El adaptador no cambia la arquitectura del modelo base: se carga en tiempo de ejecución sobre el checkpoint original y modifica el comportamiento del agente, no el conocimiento del modelo.

Su relevancia práctica es la eficiencia en tareas de agentes de software: según la model card, sobre las tareas que ambos resuelven, el adaptador genera entre un 36 % (SWE-bench Pro) y un 47 % (Terminal-Bench 2.1) menos tokens de salida y realiza entre un 27 % y un 29 % menos llamadas a herramientas, con una precisión sin diferencia estadísticamente significativa respecto al modelo base en `xhigh`. En Terminal-Bench 2.1 resuelve esas tareas en aproximadamente la mitad del tiempo de pared.

El autor lo publica como *preview* (versión preliminar) y recomienda explícitamente probar antes el modelo base en esfuerzo `low` o `high`, que consume menos tokens con una precisión similar. El adaptador tiene sentido cuando ya se ejecuta `pi` en `xhigh` de forma habitual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el transformer `Qwen/Qwen4-35B-A3B` (arquitectura del base no detallada en la información disponible) |
| Parametros totales | No disponible (el modelo base se denomina 35B-A3B; el número de parámetros del adaptador no se indica) |
| Parametros activos | No disponible (el nombre del base sugiere 3B activos, no confirmado en la información proporcionada) |
| Longitud de contexto | 256 000 tokens en la configuración de evaluación; contexto nativo del base no disponible |
| Tipos de cuantizacion | No disponible (el adaptador se carga como LoRA en tiempo de ejecución; la cuantización aplica al modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); el modelo base se distribuye por separado |

## Arquitectura y entrenamiento

El repositorio contiene un adaptador LoRA entrenado con TRL usando GRPO y GRPO asíncrono (`async-grpo`), una variante de aprendizaje por refuerzo con recompensas verificables orientada a agentes. El adaptador se aplica sobre el checkpoint base `Qwen/Qwen4-35B-A3B` (revisión `849378c8` en la evaluación) y se sirve como LoRA en tiempo de ejecución con vLLM, usando el parser de llamadas a herramientas `qwen3_xml` y el parser de razonamiento `qwen3`.

El entrenamiento está especializado en el *harness* `pi` (versión 1.8.0 en la evaluación) y en el nivel de esfuerzo `xhigh` con modo de pensamiento activado. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni las trayectorias utilizadas; el propio autor deja un TODO indicando que la licencia del modelo base y los datos de entrenamiento están pendientes de documentar. El adaptador está optimizado para reducir el trabajo por tarea (tokens de razonamiento, tokens de respuesta y llamadas a herramientas) sin degradar la tasa de resolución.

## Capacidades

- Generación de texto orientada a agentes de software: resolución de tareas de ingeniería (parches sobre repositorios, operaciones en terminal) dentro del *harness* `pi`.
- Llamada a herramientas (*tool calling*) y uso de herramientas de terminal y edición de ficheros, con el parser `qwen3_xml`.
- Razonamiento multi-paso con modo de pensamiento (etiquetas think) en nivel de esfuerzo `xhigh`.
- Ejecución de agentes con hasta 100 pasos por intento y hasta 64 000 tokens de salida por llamada al modelo en la configuración evaluada.
- Capacidad multilingüe: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles; el pipeline declarado es `text-generation`.

## Casos de uso

- Agentes de resolución de incidencias en repositorios: el adaptador está entrenado para SWE-bench Pro, por lo que encaja en pipelines que reciben un *issue* y deben producir un parche verificable, con un 36 % menos de tokens de salida que el base en `xhigh`.
- Automatización de tareas de terminal: sobre Terminal-Bench 2.1 el adaptador reduce el tiempo de pared a aproximadamente la mitad (0,47×) en las tareas que ambos modelos resuelven, lo que lo hace adecuado para entornos de ejecución con límites de tiempo por intento (4 h por intento en la evaluación).
- Reducción de coste en despliegues existentes de `pi` en `xhigh`: si la organización ya opera el agente en ese nivel de esfuerzo, sustituir el base por el adaptador recorta llamadas a herramientas (0,73× en SWE-bench Pro, 0,71× en Terminal-Bench 2.1) y tokens por tarea resuelta sin pérdida estadísticamente significativa de precisión.
- Integración en pipelines de CI/CD con presupuesto de tokens: al bajar la cuota de razonamiento (del 67 % al 59 % del total de salida en SWE-bench Pro), el adaptador deja más margen dentro de límites estrictos de contexto y salida por llamada.
- Servido con vLLM como LoRA en tiempo de ejecución: permite mantener un único checkpoint base en memoria y aplicar el adaptador por petición, útil en plataformas multi-tenant que sirven varias configuraciones del mismo modelo.
- Evaluación comparativa de adaptadores de agentes: el repositorio documenta un protocolo reproducible (pi 1.8.0, temperatura 1.0, contexto de 256k, 3 intentos por tarea, bootstrap emparejado) que sirve como referencia para medir otros adaptadores sobre el mismo base.

## Benchmarks y rendimiento

Resultados publicados en la model card (pi 1.8.0, esfuerzo `xhigh`, temperatura 1.0, contexto de 256k tokens, hasta 64k tokens de salida por llamada, 100 pasos, 3 intentos por tarea):

| Benchmark | Qwen4-35B-A3B | Adaptador | Diferencia (puntos) [IC 95 %] |
|---|---|---|---|
| SWE-bench Pro (hard 51), avg@3 | 83,0 % | 80,4 % | −2,6 [−13,1, +7,8] |
| SWE-bench Pro (hard 51), pass@3 | 94,1 % | 94,1 % | 0,0 [−9,8, +9,8] |
| Terminal-Bench 2.1, avg@3 | 79,4 % | 74,6 % | −4,8 [−12,9, +3,6] |
| Terminal-Bench 2.1, pass@3 | 88,1 % | 86,5 % | −1,6 [−8,3, +5,6] |

Trabajo por tarea resuelta (media por tarea sobre las tareas que ambos modelos resuelven, base → adaptador):

| Métrica | SWE-bench Pro | Terminal-Bench 2.1 |
|---|---|---|
| Tareas que ambos resuelven | 45 | 70 |
| Llamadas a herramientas | 87,1 → 66,4 (0,73×) | 43,6 → 30,3 (0,71×) |
| Tokens de salida | 48,3k → 30,1k (0,64×) | 38,3k → 22,1k (0,53×) |
| De ellos, razonamiento | 0,53× | 0,49× |
| De ellos, respuesta y argumentos de herramientas | 0,76× | 0,64× |
| Proporción de razonamiento sobre la salida | 67 % → 59 % | 64 % → 59 % |
| Tiempo de pared | 0,87× | 0,47× |

Comparación con el modelo base en otros niveles de esfuerzo (2 intentos por tarea, avg@2):

| Configuración | Terminal-Bench 2.1: avg@2 / tokens de salida por intento | SWE-bench Pro: avg@2 / tokens de salida por intento |
|---|---|---|
| Base, `low` | 71,0 % / 17,4k | 77,5 % / 20,3k |
| Base, `high` | 75,3 % / 18,0k | 72,5 % / 22,4k |
| Base, `xhigh` | 81,5 % / 42,1k | 82,4 % / 49,5k |
| Adaptador, `xhigh` | 75,3 % / 24,4k | 79,4 % / 30,5k |

En esfuerzos distintos de `xhigh` el adaptador rinde por debajo del base: −10,6 puntos en Terminal-Bench 2.1 pass@2 en `high` [−18,8, −2,4] y −17,6 puntos en SWE-bench Pro avg@2 en `low` [−30,4, −4,9]. Con un límite de 32k tokens por tarea, el base en `low` resuelve más tareas de SWE-bench Pro (74 %) que el adaptador (50 %).

## Requisitos de hardware

- VRAM para inferencia: no disponible en la información proporcionada. El adaptador se carga sobre el modelo base de 35B (denominación 35B-A3B), por lo que el requisito dominante es el del checkpoint base más la sobrecarga del LoRA.
- GPU recomendadas: no disponibles. La evaluación se ejecutó con vLLM 0.34.1rc1 (build nocturna `46e324e5827bcdabe84275a6caef070ba1be84ad`) sirviendo el base con el adaptador como LoRA en tiempo de ejecución; el hardware concreto no se indica.
- Compatibilidad con GPU de consumo: no disponible; depende del tamaño y la cuantización del modelo base, no documentados aquí.
- Opciones de despliegue: vLLM con LoRA en tiempo de ejecución y parsers `qwen3_xml` (herramientas) y `qwen3` (razonamiento). Otros motores (llama.cpp, Ollama, TGI) no se mencionan en la información disponible.
- Latencia y throughput: no se publican cifras absolutas. Sí se publican ratios de tiempo de pared por tarea resuelta frente al base: 0,87× en SWE-bench Pro y 0,47× en Terminal-Bench 2.1.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-pi-adapted-xhigh-preview | LoRA sobre Qwen4-35B-A3B | 256k en evaluación | SWE-bench Pro hard 51 avg@3: 80,4 %; Terminal-Bench 2.1 avg@3: 74,6 % | Apache 2.0 | Hugging Face (641 descargas, 19 likes) |
| Qwen4-35B-A3B (base) en `xhigh` | Modelo base | 256k en evaluación | SWE-bench Pro hard 51 avg@3: 83,0 %; Terminal-Bench 2.1 avg@3: 79,4 % | Licencia del base no documentada en la model card | Hugging Face |
| Qwen4-35B-A3B (base) en `low` | Modelo base | 256k en evaluación | SWE-bench Pro avg@2: 77,5 %; Terminal-Bench 2.1 avg@2: 71,0 % | Licencia del base no documentada en la model card | Hugging Face |
| Otros adaptadores o modelos de agentes de código | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación relevante es interna a la familia: el adaptador se sitúa en precisión cerca del base en `low` y `high` (sin diferencia estadísticamente significativa) y por debajo del base en `xhigh`, a cambio de un consumo de tokens y tiempo de pared notablemente menor.

## Limitaciones y advertencias

- Es una versión *preview*; el autor apunta a una versión posterior (`harness-hub/Qwen4-35B-A3B-pi-adapted`) y no garantiza estabilidad de comportamiento.
- El adaptador solo está entrenado para el nivel de esfuerzo `xhigh` bajo el *harness* `pi`; en `high` y `low` rinde por debajo del modelo base.
- La precisión en `xhigh` es inferior a la del base en `xhigh` en las métricas publicadas (SWE-bench Pro avg@3 −2,6 puntos; Terminal-Bench 2.1 avg@3 −4,8 puntos), aunque las diferencias no son estadísticamente significativas con los intervalos calculados.
- "Sin cambio estadísticamente significativo" no equivale a "igual": los intervalos de confianza son amplios (hasta ±13 puntos en algunas métricas).
- El autor recomienda probar antes el modelo base en `low` o `high`, que consume entre un 30 % y un 35 % menos de tokens de salida que el adaptador en las tareas que ambos resuelven, y resuelve más tareas con límite de 32k tokens por tarea.
- La model card deja pendiente documentar la licencia del modelo base y los datos o trayectorias de entrenamiento; la licencia Apache 2.0 declarada en el repositorio puede no cubrir el uso del checkpoint base.
- No hay datos sobre sesgos, idiomas soportados ni riesgo de alucinación específicos del adaptador.
- Los resultados se obtuvieron con versiones concretas (pi 1.8.0, vLLM 0.34.1rc1 build nocturna, revisión `849378c8` del base); cambios de versión pueden alterar el comportamiento.
- Los intentos con fallos de infraestructura (sandbox o errores antes de la tercera llamada al modelo) se excluyeron y repitieron, lo que puede introducir sesgo en las tasas publicadas.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted-xhigh-preview
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Nueva versión anunciada: https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted
- Harness pi: https://github.com/earendil-works/pi
- Dataset Terminal-Bench 2.1: https://huggingface.co/datasets/harborframework/terminal-bench-2.1
