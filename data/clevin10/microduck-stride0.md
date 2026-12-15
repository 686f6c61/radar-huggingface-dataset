# Clevin10/microduck-stride0

## Resumen

`Clevin10/microduck-stride0` es una política de control entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo open source microduck de Pollen Robotics. No es un modelo de lenguaje, sino una política neuronal que genera comandos de locomoción a partir de observaciones del robot, empaquetada en formato ONNX y distribuida a través de la librería `microduck` para cargarse directamente en un slot de política del daemon `robotctl`.

La política se entrenó con la librería `mjlab-microduck` (versión 0.1.0, commit `1efd853be`) sobre la tarea `Mjlab-Sprint2m-MicroDuck`, con 3072 entornos paralelos y 3000 iteraciones de agente, y corresponde al checkpoint 1000 con semilla 1. El identificador "stride0" y la descripción de "perpetual policy" indican que la política ejecuta una marcha continua sin condición de parada explícita: corre hasta que se le indique lo contrario.

Su relevancia es acotada pero concreta: es un ejemplo reproducible de flujo de entrenamiento RL con simulación física (mjlab) hasta despliegue en hardware real, con normalizador de observaciones embebido en el propio ONNX. El repositorio está vacío (0.0 GB), con 0 descargas y 0 likes en el momento de la consulta, y la model card no documenta licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal para control robótico (no se especifica topología interna; se distribuye como grafo ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (formato ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (política de control robótico) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` conforme al esquema 2 del manifiesto de políticas de microduck |

Dimensiones de interfaz documentadas en la model card:

| Interfaz | Valor |
|---|---|
| Dimensión de observación | 61 |
| Dimensión de acción | 14 |
| Frecuencia de control | 50 Hz |
| Normalizador de observaciones | embebido en `policy.onnx` (se alimentan observaciones en bruto) |
| Modo de ejecución | perpetuo, sin condición de terminación |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red (capas, activaciones, tamaño de la política). Lo que sí documenta es el pipeline de entrenamiento: aprendizaje por refuerzo sobre el simulador `mjlab-microduck 0.1.0` (commit `1efd853be`), dentro del repositorio `pollen-robotics/microduck-challenges` (rama `main`, commit `54db1d078`), con la tarea `Mjlab-Sprint2m-MicroDuck`.

Los hiperparámetros registrados son 3072 entornos paralelos (`--env.scene.num-envs 3072`), 3000 iteraciones máximas de agente (`--agent.max-iterations 3000`), semilla 1 y registro en TensorBoard con nombre de ejecución `stride0`. El checkpoint publicado es el 1000, iniciado el 2026-12-15T13:58:55Z. El autor advierte explícitamente de que el entrenamiento no es bit-reproducible entre máquinas: repetir el comando con el mismo código, `uv.lock` y semilla produce una política comparable, no los mismos pesos.

Un detalle técnico relevante para el despliegue es que el normalizador de observaciones está integrado en el grafo ONNX, de modo que el consumidor no necesita aplicar preprocesado adicional: se pasan las 61 observaciones en bruto y se obtienen las 14 acciones a 50 Hz.

## Capacidades

- Generación de una marcha continua ("perpetual") para el robot microduck: la política no tiene condición de parada propia y sigue ejecutándose hasta que el sistema la descarga o la sustituye.
- Control a 50 Hz con 14 salidas de acción y 61 entradas de observación.
- Carga directa en el daemon del robot mediante `robotctl policy load <slot> Clevin10/microduck-stride0`.
- Autocontenida en inferencia: normalización incluida en `policy.onnx`, sin dependencias de preprocesado externo.
- Compatible con el esquema 2 del manifiesto de políticas de microduck (`manifest.json`).
- No dispone de capacidades de lenguaje, visión, tool calling, agentes, razonamiento multi-paso ni multilingüismo: es exclusivamente una política de locomoción.

## Casos de uso

- Despliegue de marcha por defecto en un microduck físico: cargar la política en un slot con `robotctl policy load` y dejar que el robot camine de forma continua mientras el daemon esté activo. Es el uso previsto por el autor y no requiere calibración adicional gracias al normalizador embebido.
- Banco de pruebas de locomoción en simulación: ejecutar la política en `mjlab-microduck` para comparar curvas de recompensa, estabilidad y velocidad frente a otros checkpoints de la misma tarea (`Mjlab-Sprint2m-MicroDuck`).
- Línea base para experimentos de RL: al estar fijados commit, `uv.lock`, semilla y comando de entrenamiento, sirve como referencia reproducible (no bit a bit) para medir el efecto de cambios en recompensa, número de entornos o iteraciones.
- Integración en pipelines de robótica con daemon propio: el formato ONNX y el manifiesto schema 2 permiten cargar la política desde un gestor de slots sin recompilar el firmware del robot.
- Evaluación de robustez de políticas perpetuas: al no tener condición de terminación, es útil para estudiar deriva, fatiga de actuadores y comportamiento ante perturbaciones externas en sesiones largas.
- Docencia y prototipado en robótica open source: el flujo completo (clonar `microduck-challenges`, `uv sync`, `uv run train`) es un ejemplo mínimo de entrenamiento RL con 3072 entornos paralelos y despliegue posterior en hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de recompensa, velocidad de marcha, tasa de caídas ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM para inferencia: no disponible. La política es pequeña (61 entradas, 14 salidas, repo de 0.0 GB), por lo que es razonable esperar que quepa en CPU, pero no hay datos publicados de tamaño de pesos ni de memoria.
- GPU recomendadas: no disponible para inferencia. Para reentrenar, el comando documentado usa 3072 entornos paralelos en simulación, lo que implica una GPU de gama alta (A100/H100 o similar) para reproducir el entrenamiento en tiempos razonables; el autor no especifica el hardware usado.
- Compatibilidad con GPU de consumo: no confirmada. El entrenamiento con 3072 entornos probablemente no cabe en una RTX 4090 sin reducir `--env.scene.num-envs`; la inferencia ONNX debería ejecutarse en CPU o en GPU modesta, pero no está documentado.
- Opciones de despliegue: daemon `robotctl` del proyecto microduck (carga por slot), runtime ONNX estándar y el simulador `mjlab-microduck` para evaluación. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible. El único dato temporal es la frecuencia de control de 50 Hz (20 ms por paso).

## Comparativa con modelos similares

No se dispone de información sobre otras políticas publicadas para microduck ni sobre sus métricas, por lo que no es posible establecer una comparativa cuantitativa. Como referencia estructural del mismo ecosistema:

| Modelo | Tipo | Observación / acción | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clevin10/microduck-stride0 | Política RL (ONNX) | 61 / 14 | 50 Hz | no disponible | Hugging Face (0 descargas) |
| Otras políticas de `microduck-challenges` | Políticas RL | no disponible | no disponible | no disponible | Repositorio GitHub del proyecto |
| Políticas de locomoción cuadrúpeda genéricas (p. ej. familias publicadas para otros robots) | Políticas RL | variables | variables | variables | no comparable sin datos |

## Limitaciones y advertencias

- Licencia no disponible: sin licencia explícita no se puede asumir permiso de uso comercial ni redistribución; conviene contactar con el autor antes de integrarla en un producto.
- Repositorio sin tracción: 0 descargas, 0 likes y tamaño de repo 0.0 GB en la consulta; no hay evidencia de validación por terceros ni de uso en producción.
- Entrenamiento no bit-reproducible: el propio autor advierte de que repetir el comando produce pesos distintos aunque la política sea comparable; no es apta como referencia exacta de regresión.
- Política perpetua sin condición de parada: no decide cuándo detenerse, por lo que el sistema anfitrión debe gestionar la parada, los límites de seguridad y la supervisión.
- Sin métricas publicadas: no hay datos de robustez ante terrenos irregulares, empujones, carga útil o fallos de actuador; el despliegue en hardware real debe hacerse con protecciones.
- Documentación mínima: no se especifica arquitectura interna, número de parámetros, datos de entrenamiento (más allá del simulador y la tarea) ni sesgos; no hay información sobre el dominio de observaciones ni sobre posibles sobreajustes al simulador.
- Sin soporte multilingüe ni de texto: cualquier expectativa de uso como modelo generativo es incorrecta; es exclusivamente una política de control.
- Dependencia de versiones concretas: el manifiesto sigue el esquema 2 y el entrenamiento depende de commits y `uv.lock` específicos; cambios en el daemon o en `mjlab-microduck` pueden romper la compatibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Clevin10/microduck-stride0
- Proyecto microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Commit de entrenamiento: `54db1d078` en `pollen-robotics/microduck-challenges` (rama `main`)
- Base de simulación: `mjlab-microduck 0.1.0` en el commit `1efd853be`
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon de microduck
