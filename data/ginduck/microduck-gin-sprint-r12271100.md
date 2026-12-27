# GinDuck/microduck-gin-sprint-r12271100

## Resumen

`GinDuck/microduck-gin-sprint-r12271100` es una política de control por refuerzo para el robot bípedo microduck de Pollen Robotics, empaquetada como modelo ONNX con la librería `microduck` y publicada bajo el nombre interno "QuackPack Sprint r27b". El autor del repositorio es GinDuck; la model card indica que la política recombina ejecuciones públicas de los entrenamientos de dafrost22 y jrubiosainz semilla a semilla, y que se ha generado en simulación.

El modelo resuelve el problema de generar una marcha perpetua para un robot con 61 dimensiones de observación y 14 acciones a 50 Hz: la política se ejecuta de forma continua hasta que se detiene explícitamente, cargándose en una ranura de política del demonio `robotctl`. No es un modelo de lenguaje ni de visión: es un controlador de robótica, lo que explica que el repositorio ocupe 0.0 GB en la información disponible y que no tenga descargas ni likes en el momento de la consulta.

Su relevancia es acotada pero concreta: permite desplegar en un microduck físico una marcha entrenada por aprendizaje por refuerzo mediante un único comando, con el normalizador de observaciones incluido dentro de `policy.onnx` y un `manifest.json` conforme al esquema 2 del manifiesto de políticas. La información pública disponible es mínima (no hay licencia, idiomas ni datos de benchmarks), por lo que la ficha se limita a lo declarado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo exportada a ONNX; arquitectura de red no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no aplica (política de control: 61-D de observación, 14 acciones, 50 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` (esquema 2 del manifiesto de políticas de microduck) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura de la red: solo indica que se exporta como `policy.onnx`, que consume observaciones de 61 dimensiones y produce 14 acciones a 50 Hz, y que el normalizador de observaciones está embebido en el propio grafo ONNX, de modo que se alimentan observaciones en bruto. El manifiesto `manifest.json` sigue el esquema 2 del manifiesto de políticas del demonio de microduck (`docs/policy-manifest.md`).

El entrenamiento se realizó, según el autor, en el repositorio `pollen-robotics/microduck_rl`, rama `talent-3`, commit `debcfcae0`, y el modelo se exportó desde un checkout con cambios sin confirmar. La política es el resultado de recombinar ejecuciones públicas de dafrost22 y jrubiosainz semilla por semilla, y está declarada explícitamente como "simulation only" (solo simulación). No se aportan datos sobre número de pasos de entrenamiento, algoritmo concreto, función de recompensa ni dominios aleatorizados.

## Capacidades

- Generación de una marcha perpetua para el robot microduck: la política se ejecuta de forma continua hasta recibir orden de parada.
- Control de locomoción a 50 Hz con 61 dimensiones de observación y 14 acciones.
- Integración directa con el demonio de microduck mediante `robotctl policy load <slot> GinDuck/microduck-gin-sprint-r12271100`.
- Normalización de observaciones embebida en `policy.onnx`, sin necesidad de preprocesado externo.
- Compatibilidad con el esquema 2 del manifiesto de políticas (`manifest.json`), lo que permite cargarla en una ranura de política.
- No dispone de generación de texto, razonamiento, código, visión, tool calling, capacidades de agente, soporte multilingüe ni modo de pensamiento, porque no es un modelo de lenguaje.

## Casos de uso

- Marcha continua en el microduck físico: cargando la política en una ranura con `robotctl policy load`, el robot mantiene un patrón de locomoción perpetuo a 50 Hz sin lógica de control adicional, gracias al normalizador embebido.
- Comparación de marchas en el banco de pruebas: al estar empaquetada como política ONNX intercambiable, sirve como candidata en una ranura junto a otras políticas para elegir la marcha más estable o rápida.
- Experimentos de recombinación de políticas: al proceder de la recombinación semilla a semilla de ejecuciones de dafrost22 y jrubiosainz, es un punto de partida para estudiar el efecto de combinar políticas entrenadas.
- Validación en simulación: la declaración "simulation only" la hace adecuada como política de referencia en simulación antes de trasladar resultados al robot real.
- Seguimiento de competiciones: el autor enlaza la aplicación QuackPack para seguir carreras y copas de Arena, por lo que la política puede asociarse a ese escenario de evaluación comparativa entre políticas.
- Integración en el flujo de trabajo de microduck_rl: al provenir de la rama `talent-3` del repositorio de entrenamiento, encaja en el ciclo de exportación y carga de políticas del proyecto Pollen Robotics.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de recompensa, velocidad de desplazamiento, estabilidad, tasa de caídas ni comparaciones numéricas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al ser una política de control de 61 entradas y 14 salidas en ONNX, la huella de memoria es muy pequeña, pero no se publican cifras de parámetros ni de tamaño del grafo; el tamaño del repositorio referenciado es 0.0 GB.
- GPU recomendadas: no disponible; no se especifica requisito de GPU.
- Ejecución en GPU de consumo: no disponible.
- Opciones de despliegue: carga directa en el demonio de microduck con `robotctl policy load <slot> GinDuck/microduck-gin-sprint-r12271100`; inferencia ONNX con los runtimes habituales (no indicados en la información). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles; el bucle de control nominal se cita a 50 Hz.

## Comparativa con modelos similares

| Modelo | Tipo | Observación/entradas | Licencia | Disponibilidad |
|---|---|---|---|---|
| GinDuck/microduck-gin-sprint-r12271100 (QuackPack Sprint r27b) | Política RL para microduck (ONNX) | 61-D, 14 acciones, 50 Hz | no disponible | Repo HF, 0 descargas, 0 likes |
| Ejecuciones públicas de dafrost22 | Políticas microduck (fuente de la recombinación) | No disponible | no disponible | No disponible en la información |
| Ejecuciones públicas de jrubiosainz | Políticas microduck (fuente de la recombinación) | No disponible | no disponible | No disponible en la información |

No hay en la información disponible parámetros, contexto ni rendimiento cuantificado que permitan comparar estos modelos objetivamente; las dos alternativas citadas son las fuentes declaradas de la recombinación, no comparadores evaluados.

## Limitaciones y advertencias

- La model card declara explícitamente "Simulation only": no hay evidencia publicada de funcionamiento en el robot físico.
- Licencia no disponible: no puede confirmarse si se permite el uso comercial, la redistribución o la modificación.
- El modelo se exportó desde un checkout de `pollen-robotics/microduck_rl` con cambios sin confirmar, por lo que no es completamente reproducible desde el commit `debcfcae0`.
- Es el resultado de recombinar ejecuciones de terceros (dafrost22 y jrubiosainz) semilla a semilla; la model card no detalla condiciones de atribución o permisos de esas ejecuciones.
- No se publican datos de entrenamiento (pasos, recompensa, distribución de dominios), por lo que no puede evaluarse su robustez ante perturbaciones o cambios del entorno.
- Sin idiomas ni capacidades de lenguaje: cualquier uso como modelo de chat, código, visión o agente es inviable.
- Riesgo de sobreajuste o fragilidad no cuantificable: el repositorio no tiene descargas ni likes en el momento de la consulta, lo que reduce la validación externa disponible.
- Cualquier uso en producción debe ir precedido de pruebas en simulación y en banco antes de cargarla en un robot real.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-gin-sprint-r12271100
- Proyecto microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Aplicación QuackPack (seguimiento de carreras y copas de Arena): https://www.imundo.ch/quackpack/
- Repositorio de entrenamiento citado: `pollen-robotics/microduck_rl`, rama `talent-3`, commit `debcfcae0` (no se proporciona URL directa en la información disponible)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` del repositorio del demonio de microduck (no se proporciona URL directa en la información disponible)
