# jamierytlewski/microduck-hokey-pokey

## Resumen

`microduck-hokey-pokey` es una política de locomoción entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo de bajo coste [microduck](https://github.com/pollen-robotics/microduck), desarrollado por Pollen Robotics. El modelo lo publica el usuario de Hugging Face `jamierytlewski` dentro de su repositorio de retos de entrenamiento `microduck-challenges`, y se distribuye en formato ONNX con una librería propia llamada `microduck` y el pipeline declarado `robotics`.

Técnicamente no es un modelo de lenguaje ni un transformer generativo: es una política de control (policy) que mapea una observación de 61 dimensiones a 14 acciones a una frecuencia de 50 Hz, con un normalizador de observaciones integrado dentro del propio grafo ONNX. La política es "perpetua", es decir, se ejecuta de forma continua hasta que se le indica lo contrario, y se carga en una ranura (slot) del daemon `robotctl` del robot.

Su relevancia es acotada y muy específica: sirve como ejemplo reproducible de un pipeline completo de RL para robótica con simulación masiva (4096 entornos en paralelo, 1500 iteraciones, semilla fija) y como artefacto listo para desplegar en hardware real. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño declarado del repo es 0,0 GB, por lo que la información disponible es mínima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política de control entrenada con RL; el autor no detalla la red neuronal, solo que se exporta a ONNX) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de secuencia de texto; ventana de observación de 61 dimensiones a 50 Hz) |
| Tipos de cuantizacion | No disponible (se distribuye en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | No aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) y manifiesto `manifest.json` (esquema 2 del manifiesto de políticas de microduck) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red neuronal (número de capas, tipo de capas, función de activación ni recuento de parámetros). Lo que sí se documenta es la interfaz: 61 dimensiones de observación como entrada, 14 acciones como salida y una frecuencia de control de 50 Hz. El normalizador de observaciones está embebido en `policy.onnx`, de modo que el consumidor debe alimentar observaciones en bruto (sin preprocesado adicional). El modelo se materializa en el robot cargándolo en una ranura de política mediante `robotctl policy load <slot> jamierytlewski/microduck-hokey-pokey`.

El entrenamiento se realizó con el framework `mjlab` (base `mjlab-microduck 0.1.0 @ 1efd853be`) sobre la tarea `Mjlab-GotATalent-MicroDuck`, definida en el repositorio `microduck-challenges` (rama `main`, commit `f4cc524f9`). Los hiperparámetros conocidos son: 4096 entornos paralelos, 1500 iteraciones máximas de agente, semilla 1, logging con TensorBoard y checkpoint 1499. El inicio del entrenamiento se registra en `2026-12-27T20:13:51Z` y el modelo se publica minutos después. El autor advierte explícitamente de que el entrenamiento con RL sobre GPU no es reproducible bit a bit entre máquinas: con el mismo código, `uv.lock`, comando y semilla se obtiene una política comparable, no los mismos pesos.

## Capacidades

- Locomoción continua ("perpetua") del robot microduck: ejecuta la política indefinidamente hasta que se recibe una orden de parada o cambio de política.
- Control en tiempo real a 50 Hz, adecuado para bucles de control de un cuadrúpedo pequeño.
- Mapeo directo de observación a acción: 61 entradas, 14 salidas, sin necesidad de lógica intermedia.
- Normalización de observaciones integrada en el grafo ONNX, lo que simplifica la integración en el daemon del robot.
- Ejecución en la ranura de política del daemon `robotctl`, con carga mediante un único comando.
- Reproducibilidad del pipeline de entrenamiento (código, entorno y semilla documentados).
- No se documentan capacidades de tool calling, agentes, razonamiento multietapa, multilingüismo, visión, audio ni "thinking mode"; sencillamente no pertenecen al dominio de este modelo.

## Casos de uso

- **Locomoción base en el microduck real**: cargar la política en una ranura con `robotctl policy load <slot> jamierytlewski/microduck-hokey-pokey` para que el robot ejecute una marcha continua a 50 Hz sin intervención, hasta que otra política o una orden de parada la sustituya.
- **Banco de pruebas de políticas alternativas**: usar esta política como referencia ("slot" de control) mientras se entrenan y evalúan otras marchas, comparando estabilidad, deriva y consumo en el mismo hardware.
- **Validación de la cadena de despliegue ONNX**: al incluir el normalizador dentro de `policy.onnx`, sirve para verificar que el pipeline de inferencia del daemon consume observaciones en bruto correctamente y sin preprocesado adicional.
- **Reproducción de experimentos de RL pra robótica**: el repositorio `microduck-challenges` documenta comando, commit y semilla; se puede relanzar `uv run train Mjlab-GotATalent-MicroDuck --env.scene.num-envs 4096 --agent.max-iterations 1500 --agent.seed 1` para obtener una política comparable y comparar el efecto de los hiperparámetros.
- **Evaluación de simulación con paralelismo masivo**: el entrenamiento con 4096 entornos y 1500 iteraciones sirve como caso de referencia para medir tiempos de entrenamiento y coste computacional de RL en un robot de bajo coste mediante `mjlab`.
- **Docencia y experimentación en robótica de bajo coste**: microduck es una plataforma asequible; esta política permite a estudiantes y aficionados partir de una marcha funcional en lugar de entrenar desde cero.
- **Integración en pruebas automáticas del daemon**: el manifiesto `manifest.json` (esquema 2) permite incluir la carga de una política real en tests de integración del daemon `robotctl`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card, la información de Hugging Face y el metadato de pipeline (`robotics`) no incluyen métricas de recompensa, tasa de éxito, velocidad de desplazamiento, distancia recorrida ni comparativas con otras políticas.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible. No se publica el tamaño del grafo ONNX; el repositorio declara 0,0 GB de tamaño, pero la redacción de la model card no detalla la dimensión de las capas, por lo que no se puede estimar con rigor.
- **GPU recomendadas**: no disponible. La carga de la política se describe mediante `robotctl`, lo que sugiere ejecución en el ordenador conectado al robot; no se especifica requisito de aceleración.
- **Cabida en GPU de consumo**: no disponible, aunque el contexto (robot pequeño, política de 61 entradas y 14 salidas a 50 Hz) apunta a un coste de cómputo reducido; no hay dato publicado que lo confirme.
- **Opciones de despliegue**: ONNX Runtime o cualquier runtime compatible con ONNX, a través del daemon `robotctl` del microduck. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- **Latencia y throughput**: no disponibles. el único dato temporal es la frecuencia de control de la política, 50 Hz.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la información proporcionada.

| Modelo | Tipo | Entradas/salidas | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-hokey-pokey | Política RL (ONNX) para microduck | 61 / 14 | 50 Hz | no disponible | Hugging Face (`jamierytlewski/microduck-hokey-pokey`) |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Licencia no disponible**: la model card no indica licencia, por lo que no se puede asumir permiso de uso comercial ni de redistribución.
- **Opacidad de la arquitectura**: no se publican número de parámetros, capas ni tamaño del grafo ONNX; el tamaño declarado del repositorio (0,0 GB) no permite inferir el artefacto real.
- **Sin métricas de calidad**: no hay benchmarks ni recompensas publicadas, por lo que no hay evidencia objetiva del rendimiento de la marcha.
- **Reproducibilidad no exacta**: el propio autor advierte de que el entrenamiento con RL en GPU no es reproducible bit a bit; mismas condiciones producen pesos distintos, aunque comparables.
- **Dominio muy restringido**: la política solo aplica a microduck con la configuración de observación (61) y acción (14) especificada; no es transferible a otros robots ni a otras tareas sin reentrenamiento.
- **Riesgo de sobreajuste a la simulación**: al ser una política entrenada en `mjlab` y transferida a hardware, puede degradarse ante diferencias de fricción, masa o calibración del robot real; no se documenta el proceso de sim-a-real ni validaciones en físico.
- **Sesgos idioma y alucinación**: no aplican, dado que no es un modelo de lenguaje; no genera texto ni contenido factual.
- **Compatibilidad de integración**: requiere la ranura y el esquema de manifiesto (versión 2) del daemon `robotctl`; versiones distintas del daemon podrían rechazar el `manifest.json`.
- **Madurez**: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/jamierytlewski/microduck-hokey-pokey
- Repositorio del robot microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento `microduck-challenges`: https://github.com/jamierytlewski/microduck-challenges (rama `main`, commit `f4cc524f9`)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` dentro del repositorio del daemon (enlace directo no disponible)
- Base de entrenamiento: `mjlab-microduck 0.1.0 @ 1efd853be` (enlace directo no disponible)
- Paper, blog, demo o vídeo: no disponibles.
