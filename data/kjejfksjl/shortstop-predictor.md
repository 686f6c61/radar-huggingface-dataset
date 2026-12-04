# kjejfksjl/shortstop-predictor

## Resumen

Shortstop predictor es una familia de dos modelos LightGBM (árboles de decisión con boosting por gradientes) desarrollados por Deepika Palagani, Vedanti Kshirsagar y Rishiraj Nagarajan dentro del proyecto shortstop. No son modelos de lenguaje, sino predictores auxiliares que leen la traza de ejecución de un agente de programación (paso a paso) y estiman dos cantidades: la probabilidad de que la ejecución termine resolviendo la tarea y el número de tokens que aún se consumirán. El proyecto los utiliza para truncar evaluaciones de agentes de forma aleatoria y reponderar los resultados ("ruleta rusa" o truncamiento aleatorizado), de modo que la puntuación final siga siendo insesgada y el intervalo de error válido independientemente de la calidad del predictor.

La relevancia es práctica: evaluar agentes como mini-swe-agent u OpenHands sobre SWE-bench Verified consume una enorme cantidad de cómputo. Con estos modelos, el coste de obtener un intervalo de confianza de la misma anchura se reduce a aproximadamente la mitad en el caso de mini-swe-agent (47,7 % del cómputo completo con cobertura del 95 %) y a entre el 88 % y el 90 % en el caso de OpenHands sobre tareas de SWE-rebench.

Cada carpeta del repositorio contiene dos modelos LightGBM (`success.txt` para la probabilidad de éxito y `cost.txt` para log(1 + tokens restantes) junto con un `meta.json` con las listas de características, los parámetros κ y floor de la regla de parada y las tablas de parches gold. El modelo `runtime/all` se entrenó con 18.500 ejecuciones de 37 envíos de mini-swe-agent sobre SWE-bench Verified, mientras que `runtime/openhands` se entrenó con 55.953 ejecuciones de OpenHands con Qwen3-Coder-480B sobre tareas de SWE-rebench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LightGBM (gradient boosted decision trees) |
| Parametros totales | no disponible (modelos de árboles; el número de hojas y árboles no se detalla en la información disponible) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no procesa texto libre; consume características extraídas de la traza del agente) |
| Tipos de cuantizacion | no disponible (formato nativo de LightGBM) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT (copyright 2026 Deepika Palagani, Vedanti Kshirsagar y Rishiraj Nagarajan) |
| Formato de pesos | ficheros de texto de LightGBM (`success.txt`, `cost.txt`) y metadatos en `meta.json` |

## Arquitectura y entrenamiento

Se trata de dos modelos LightGBM independientes por carpeta de runtime. El primero modela P(la ejecución termina resuelta | pasos observados hasta el momento); el segundo modela log(1 + tokens que aún se gastarán). Ambos consumen características derivadas de la traza del agente (pasos, estado intermedio, tablas de parches gold) cuyas listas exactas se especifican en el `meta.json` de cada carpeta. La regla de parada utiliza los parámetros κ y floor incluidos en esos metadatos.

Los datos de entrenamiento difieren por carpeta. `runtime/all` se entrenó con las trayectorias de SWE-bench Verified de 37 envíos públicos de mini-swe-agent (18.500 ejecuciones), tomadas del bucket público de envíos de SWE-bench. `runtime/openhands` se entrenó con el conjunto nebius/SWE-rebench-openhands-trajectories (55.953 ejecuciones, licencia CC-BY-4.0), con tareas separadas por repositorio para evitar fuga de información. Las tablas de parches gold y tests provienen de princeton-nlp/SWE-bench_Verified y nebius/SWE-rebench. La innovación técnica no está en la arquitectura del modelo sino en el procedimiento de evaluación: el truncamiento aleatorizado con reponderación mantiene la estimación insesgada y el intervalo de confianza válido con independencia de la precisión del predictor; mejores predictores solo abaratan la evaluación.

## Capacidades

- Predicción de la probabilidad de que una ejecución de agente de programación termine resuelta, a partir de los pasos observados hasta el momento.
- Predicción del coste restante en tokens (modelado como log(1 + tokens)).
- Truncamiento temprano de evaluaciones de agentes con estimación insesgada y cobertura del intervalo de confianza mantenida.
- Soporte de dos runtimes de agente: mini-swe-agent sobre SWE-bench Verified (`runtime/all`) y OpenHands sobre SWE-rebench (`runtime/openhands`).
- Integración mediante el adaptador de plug-in del proyecto shortstop, con opción `predictor_tokens="estimated"` para contar tokens como caracteres / 4.
- No es un modelo generativo: no produce texto, código ni razonamiento; su función es exclusivamente meta-evaluación.

## Casos de uso

- Evaluación de agentes de programación con presupuesto limitado: en lugar de ejecutar cada tarea hasta el final, el sistema trunca aleatoriamente las ejecuciones y repondera los resultados, reduciendo el cómputo a cerca de la mitad (47,7 % con `runtime/all` sobre SWE-bench Verified) manteniendo la cobertura del 95 %.
- Comparación de envíos en un leaderboard tipo SWE-bench: con `runtime/all` se pueden clasificar 37 agentes distintos con intervalos de confianza válidos gastando menos de la mitad del cómputo de una evaluación completa.
- Monitorización en vivo de ejecuciones de OpenHands: el plug-in con `predictor_tokens="estimated"` permite decidir si continuar o detener una ejecución según la probabilidad de éxito estimada.
- Investigación en metodología de evaluación: el marco de truncamiento aleatorizado con reponderación sirve como base para estudiar estimadores insesgados en benchmarks costosos.
- Ajuste de presupuestos de experimentación: el modelo de coste `cost.txt` permite planificar cuántos tokens adicionales requiere una ejecución antes de lanzarla.
- Detección temprana de ejecuciones condenadas al fracaso: si la probabilidad de éxito cae por debajo del floor configurado, el sistema puede detener la ejecución y ahorrar recursos.

## Benchmarks y rendimiento

Los resultados provienen de la reproducción de ejecuciones registradas ("replay"). "Cómputo" es la fracción del cómputo de una ejecución completa necesaria para un intervalo de error de la misma anchura (menor es mejor).

| Modelo | Conjunto de evaluación | Cómputo relativo | Cobertura |
|---|---|---|---|
| `runtime/all` (diseño standard, 37 agentes held-out) | SWE-bench Verified | 47,7 % | 95 % |
| `runtime/openhands` (lote 1, 500 tareas held-out) | SWE-rebench (Nebius) | 88 % | 96 % |
| `runtime/openhands` (lote 2, 500 tareas held-out) | SWE-rebench (Nebius) | 90 % | 96 % |
| `runtime/all` (referencia en las mismas tareas) | SWE-rebench (Nebius) | 126 % y 115 % | no disponible |
| `runtime/all` (evaluación en vivo, OpenHands + Qwen3-Coder-30B, 100 tareas) | SWE-bench Verified | 44–50 % | no disponible |
| `runtime/openhands` (evaluación en vivo, OpenHands + Qwen3-Coder-30B, 100 tareas) | SWE-bench Verified | 73–82 % | no disponible |

El ahorro modesto de `runtime/openhands` se explica porque en esas ejecuciones el 90 % de la información sobre el resultado llega en el último paso.

## Requisitos de hardware

- Inferencia en CPU: los modelos LightGBM son ligeros y no requieren GPU; pueden ejecutarse en el mismo proceso que orquesta la evaluación del agente.
- VRAM estimada: no disponible; al ser modelos de árboles, el consumo de memoria es de kilobytes a unos pocos megabytes, muy inferior al de cualquier LLM.
- GPU recomendadas: no aplica; no se requiere GPU para estos predictores (la GPU se destina al agente evaluado, no al predictor).
- Cabe en cualquier máquina capaz de ejecutar el proyecto shortstop en Python.
- Despliegue: carga mediante `Runtime.load("data/predictor/runtime/openhands")` en `predictor/runtime.py` o mediante el adaptador `predictor/plugin_adapter.py`; los ficheros se obtienen con `python predictor/fetch_models.py`.
- Latencia y throughput: no disponibles en la información proporcionada; por la naturaleza del modelo (LightGBM sobre pocas características) se espera una latencia despreciable frente al coste de un paso del agente.

## Comparativa con modelos similares

| Modelo | Tipo | Datos de entrenamiento | Ahorro de cómputo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shortstop predictor (`runtime/all`) | LightGBM, 2 modelos | 18.500 ejecuciones, 37 agentes mini-swe-agent | 47,7 % (cobertura 95 %) | MIT | Hugging Face |
| shortstop predictor (`runtime/openhands`) | LightGBM, 2 modelos | 55.953 ejecuciones OpenHands + Qwen3-Coder-480B | 88–90 % (cobertura 96 %) | MIT | Hugging Face |
| Alternativas de predicción temprana para agentes | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros predictores de parada temprana comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Solo se han validado en una evaluación en vivo: OpenHands con Qwen3-Coder-30B sobre 100 tareas de SWE-bench Verified; el resto de cifras proceden de reproducir ejecuciones registradas.
- `runtime/openhands` se entrenó con un único modelo (Qwen3-Coder-480B) sobre OpenHands 0.54 y nunca ha visto repositorios de SWE-bench Verified, por lo que su generalización a otros agentes o versiones es incierta.
- Los datos de entrenamiento de `runtime/openhands` no registran tokens reales, así que el modelo cuenta tokens como caracteres / 4; hay que alimentarlo con la misma estimación (`predictor_tokens="estimated"`).
- Las tablas de parches gold no se incluyen en el repositorio; deben construirse con `fetch_models.py` a partir de sus fuentes públicas.
- La licencia MIT cubre los ficheros del modelo, pero los datos de entrenamiento conservan sus propios términos: nebius/SWE-rebench-openhands-trajectories es CC-BY-4.0 y las trayectorias de envíos de SWE-bench no tienen licencia declarada, lo que puede afectar a usos comerciales o a la redistribución de derivados.
- No es un modelo de lenguaje: no genera texto, no razona y no debe emplearse fuera del contexto de meta-evaluación de agentes.
- No se han documentado sesgos, riesgos de alucinación ni limitaciones idiomáticas porque el modelo no procesa lenguaje natural; la calidad de sus predicciones depende de la distribución de agentes y tareas con las que se entrenó.
- El ahorro de cómputo es sensible al runtime: `runtime/all` sobre tareas de SWE-rebench cuesta más que una ejecución completa (126 % y 115 %), por lo que usar el predictor equivocado puede aumentar el coste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kjejfksjl/shortstop-predictor
- Repositorio del proyecto shortstop: https://github.com/vedanti02/shortstop
- Dataset SWE-bench Verified: https://huggingface.co/datasets/princeton-nlp/SWE-bench_Verified
- Dataset SWE-rebench: https://huggingface.co/datasets/nebius/SWE-rebench
- Trayectorias OpenHands de Nebius: https://huggingface.co/datasets/nebius/SWE-rebench-openhands-trajectories
