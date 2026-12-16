# humanoid-benchmark/flash

## Resumen

FLASH es un conjunto de checkpoints de políticas robóticas de imitación entrenadas sobre las tareas del benchmark Humanoid Benchmark. El autor del repositorio es `humanoid-benchmark` y el modelo base es la política upstream FLASH-Policy (`NTUMARS/FLASH-Policy` @f47e490), integrada en el entrenador de líneas base de Humanoid_benchmark mediante la interfaz `evaluation/baselines/train.py --policy flash --contract g1_sonic_dfx6`. Los pesos se publican en el formato propio `hb_baselines/1`.

Cada fila del repositorio corresponde a una ejecución de entrenamiento independiente para una tarea concreta (B7, B6, A10, A9, A17, A18, B5, B8, A3, A7, C6, A14, B1, B4, A29, A21, A20, etc.) sobre robots Unitree G1 con manos Inspire o Unitree H2 con manos Sharpa. Las entradas del modelo son dos cámaras (`ego_view`/`head` y `chest`) y el entrenamiento se realiza por imitación supervisada con lotes globales de 512 y entre 12.000 y 16.000 pasos según la tarea.

El interés de este repositorio es que proporciona líneas base reproducibles y versionadas (con hashes de dataset y checkpoints intermedios) para evaluar políticas de imitación en tareas humanoides de manipulación y locomoción, lo que facilita la comparación entre métodos en un entorno común.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | política de imitación FLASH-Policy (arquitectura interna no disponible en la información proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de política robótica, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `hb_baselines/1` (formato propio del benchmark) |
| Entradas | dos cámaras: `ego_view` o `head`, y `chest` |
| Robots soportados | Unitree G1 (manos Inspire) y Unitree H2 (manos Sharpa) |
| Tamaño del repositorio | 10,2 GB |
| Pipeline declarado | robotics |

## Arquitectura y entrenamiento

La política sigue el modelo upstream FLASH-Policy (`NTUMARS/FLASH-Policy` @f47e490), conectado al entrenador de líneas base de Humanoid_benchmark con el contrato `g1_sonic_dfx6`. No se detalla en la información disponible la arquitectura interna (tipo de red, número de parámetros, mecanismo de atención o representación de acciones), por lo que estos datos deben considerarse no disponibles.

El entrenamiento es de imitación supervisada sobre datasets de demostraciones expertas por tarea. Todas las ejecuciones emplean un lote global de 512. Las tareas B7 y B6 se entrenan durante 16.000 pasos; el resto, 12.000 pasos. El volumen de datos varía entre 22.763 frames (A9 pedal open) y 326.907 frames (B7 green clothes hamper v2). El checkpoint evaluado es, por defecto, el publicado con el menor error cuadrático medio de acción (action MSE) durante el entrenamiento, salvo indicación contraria en la sección de la tarea; B6 publica tres checkpoints (`step-012000`, `step-014000`, `step-016000`) y evalúa con `step-012000`.

## Capacidades

- Generación de acciones motoras para robots humanoides Unitree G1 y Unitree H2 a partir de observaciones visuales de dos cámaras.
- Ejecución de tareas de manipulación: descolgar ropa y depositarla en un cesto, abrir y cerrar puertas y cajones, abrir el frigorífico, desenroscar botellas y bombillas, verter agua, empujar sillas y carros, limpiar mesas, transferir cestas.
- Ejecución de tareas de locomoción y navegación: caminar alrededor de una mesa lateral, desplazarse hasta una papelera con pedal, transportar objetos entre habitaciones.
- Tareas largas de múltiples etapas: C6 bathroom door fetch (221.805 frames de entrenamiento) y B6 pedal bin (recoger, caminar, pisar el pedal y soltar).
- Interfaz de planificador para A14 screw bulb (cropped v3, planner interface).
- No dispone de capacidades de lenguaje, tool calling, agentes conversacionales ni procesamiento de audio, al no ser un modelo de lenguaje.

## Casos de uso

- Evaluación reproducible de políticas de imitación en robótica humanoide: usar los checkpoints publicados como línea base contra la que comparar nuevos métodos de aprendizaje por imitación en las mismas tareas y con los mismos contratos de entrenamiento.
- Manipulación doméstica con Unitree G1: desplegar la política de B7 (ropa) o B4 (cojín de cama a sofá) para tareas de recogida y colocación en entornos domésticos simulados o reales con las cámaras `ego_view` y `chest`.
- Tareas de apertura y cierre de mobiliario: emplear los checkpoints A3 (frigorífico), A7 (armario) y A29 (cajón) para validar control de contacto y precisión en manipulación articulada.
- Manipulación fina con Unitree H2 y manos Sharpa: usar A17 (desenroscar botella), A18 (verter agua) y A14 (enroscar bombilla) para tareas que requieren destreza de dedos y control de fuerza.
- Transporte y logística en interiores: aplicar B6 (papelera con pedal), A10 (empujar carro) y C6 (fetch con puerta de baño) como base para navegación con carga y tareas de varias etapas.
- Limpieza y orden: desplegar B8 (limpiar mesa), A20 y A21 (transferencia de cestas) en escenarios de servicio doméstico o de laboratorio.
- Investigación en currículos y ajuste fino: reutilizar los datasets versionados (con hashes como @619f3427, @4d2c613c, @ad2f5bf0) y los checkpoints intermedios para estudiar el efecto del número de pasos y del volumen de datos en el error de acción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card describe la configuración de entrenamiento (pasos, lotes, frames, checkpoints evaluados) pero no incluye métricas de éxito ni comparativas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 10,2 GB, pero incluye múltiples checkpoints de numerosas tareas, por lo que el tamaño de un checkpoint individual no se puede deducir directamente.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el formato de pesos es `hb_baselines/1` y la integración se realiza a través de `evaluation/baselines/train.py --policy flash --contract g1_sonic_dfx6` en Humanoid_benchmark. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia interna del propio repositorio, las distintas políticas FLASH por tarea (por ejemplo B7 black frente a B7 green, o A17 cropped v2 frente a A17 cropped v4) comparten arquitectura y contrato de entrenamiento pero difieren en dataset, número de pasos y checkpoint evaluado.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FLASH (humanoid-benchmark) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se especifica licencia, lo que impide determinar si el uso comercial está permitido; debe consultarse al autor antes de cualquier despliegue productivo.
- Cada checkpoint está especializado en una única tarea y un único robot (G1 o H2); no hay evidencia en la información disponible de generalización entre tareas o entre robots.
- El entrenamiento es por imitación sobre demostraciones expertas, por lo que la política puede fallar fuera de la distribución de los datos de entrenamiento y no se documenta ningún mecanismo de recuperación de errores.
- El checkpoint evaluado se selecciona por el menor action MSE de entrenamiento, no por tasa de éxito en evaluación; el MSE no es una medida directa de éxito de la tarea.
- Las entradas dependen de dos cámaras concretas (`ego_view`/`head` y `chest`); cambios en la configuración de cámaras o en la iluminación pueden degradar el rendimiento.
- No hay información sobre sesgos, alucinación (no aplica a un modelo de política) ni sobre el número de parámetros o requisitos de cómputo.
- El formato de pesos `hb_baselines/1` es propio del benchmark y requiere el código de Humanoid_benchmark para su carga; no es directamente compatible con herramientas estándar de inferencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/humanoid-benchmark/flash
- Política upstream FLASH-Policy: https://huggingface.co/NTUMARS/FLASH-Policy
- Humanoid_benchmark (referenciado en la model card, sin URL en la información disponible)
