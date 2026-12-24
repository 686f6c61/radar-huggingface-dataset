# BravoRobots/go2-policy-bench

## Resumen

`BravoRobots/go2-policy-bench` no es un modelo de lenguaje, sino un banco de políticas de aprendizaje por refuerzo (RL) para el cuadrúpedo Unitree Go2, publicado por BravoRobots. El repositorio reunie los pesos de las políticas entrenadas, escenarios de simulación en MuJoCo e Isaac Lab, herramientas de evaluación y documentación de protocolos para reproducir experimentos de locomoción, inspección y transporte de carga.

El caso de uso central es comparar controladores de marcha y medir la respuesta del Go2 ante perturbaciones concretas: caídas, cargas de entre 250 g y 4 kg, pérdida de señal o fallo parcial de una pata (modo trípode con nueve motores activos). La documentación reporta resultados de simulación acumulados en MuJoCo, como 30 de 30 entregas sin caídas en el escenario Casa 27, 96 de 96 entregas con cargas de 250 g a 2 kg, o 277 de 288 misiones completadas tras un vuelco con pérdida parcial de par.

Es relevante porque combina políticas entrenadas en Isaac Sim/Isaac Lab con validación en MuJoCo y escenarios editables (incluido un `.blend` de Blender), lo que permite reproducir y auditar el comportamiento antes de transferirlo a hardware real. El repositorio ocupa 0,9 GB y no incluye, en la información disponible, especificaciones de arquitectura de red ni números de parámetros de las políticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Políticas de aprendizaje por refuerzo para control de locomoción (detalles de red no disponibles; entrenamiento en Isaac Sim / Isaac Lab) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: es una política de control, no un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio contiene pesos, escenarios de MuJoCo y herramientas; el formato concreto de los ficheros no se detalla) |
| Pipeline | reinforcement-learning |
| Tamano del repositorio | 0,9 GB |
| Plataforma objetivo | Unitree Go2 |
| Entornos de simulacion | MuJoCo, Isaac Lab (Isaac Sim), escena editable en Blender |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La información disponible indica que se trata de un conjunto de políticas de RL entrenadas con Isaac Sim / Isaac Lab y evaluadas en MuJoCo, orientadas al robot Unitree Go2. El repositorio agrupa varias políticas especializadas por tarea: marcha estable, transporte de carga sensible, frenado activo con carga suspendida, locomoción adaptativa continua, recuperación con una pata sin par, recuperación con cualquiera de las cuatro patas debilitada y recate tras vuelco con pérdida parcial de par.

Las políticas parecen organizarse en versiones sucesivas con comparativas explícitas (se cita una "versión 1.8" como referencia frente a la cual se miden mejoras), y la documentación describe un "regulador supervisado" para control continuo y una "planificación calculada tras el vuelco" como alternativas a la marcha fija. No se detalla en la información disponible el algoritmo de RL empleado (PPO, SAC u otro), el número de pasos de entorno, la composición de los datos de entrenamiento, ni si se aplicó algún tipo de ajuste posterior con RLHF/DPO (no aplicable en el sentido habitual a políticas de control). Tampoco se describen innovaciones como decodificación especulativa ni atención lineal, por no tratarse de un modelo generativo de texto.

## Capacidades

- Locomoción cuadrúpeda sobre el Unitree Go2 en simulación (MuJoCo e Isaac Lab).
- Marcha estable con transporte de carga de hasta 3 kg, con una política específica de "transporte estable".
- Transporte ágil con parada de precisión con cargas de hasta 3,5 kg.
- Transporte de hasta 4 kg con reducción del pico de balanceo al frenar.
- Frenado activo con carga suspendida entre 250 g y 2 kg (96/96 entregas completadas en MuJoCo).
- Recuperación con una pata sin par (modo trípode, nueve motores activos) en cuatro recorridos entrenados.
- Recuperación con cualquiera de las cuatro patas debilitada (277/288 misiones completadas tras vuelco con pérdida parcial de par).
- Navegación con visión y LiDAR (documento `VISION.md`, con pruebas emparejadas en CSV).
- Entrega a domicilio con maniobra de agachado y apertura del cierre ventral junto al suelo.
- Evaluación en escenarios 3D de barrio con dos entregas y regreso al vehículo.
- Comparativa entre políticas mediante laboratorios interactivos locales (puertos 8751 en las rutas `vision`, `barrio`, `casa`, `paquete`, `agil`, `estable`, `frenado`, `carga`, `continua`, `tripode`, `cuatro`, `rescate`).
- Entrenamiento y evaluación reproducible con escenarios de MuJoCo y herramientas de Isaac Lab.

## Casos de uso

- Validación de políticas de locomoción antes de despliegue en hardware: el banco permite ejecutar las políticas en MuJoCo y comparar métricas (caídas, balanceo, tiempos de estabilización) frente a versiones anteriores (por ejemplo, la versión 1.8) antes de llevar el controlador al Go2 real.
- Reparto de paquetes de hasta 4 kg en entorno residencial simulado: el escenario "Casa 27" y el escenario de barrio reproducen recorridos de entrega con maniobras de agachado y apertura del cierre ventral, útiles para dimensionar la cinemática de entrega y el consumo de par.
- Transporte de carga sensible: la política de frenado activo con carga suspendida reduce el pico medio de oscilación al frenar de 16,46° a 10,52° con 2 kg, lo que sirve para diseñar protocolos de transporte de mercancía frágil o instrumental.
- Recuperación tras vuelco o fallo parcial de motor: los escenarios de rescate y de pata debilitada permiten evaluar estrategias de reincorporación con nueve motores activos, relevantes para robots que operan en entornos donde una caída o un fallo de motor es probable.
- Navegación con percepción multimodal (visión y LiDAR): el banco incluye pruebas emparejadas y escenarios con obstáculos (por ejemplo, rodear una papelera), útiles para comparar políticas de evitación con y sin información LiDAR.
- Inspección en entornos interiores con obstáculos y desniveles: los recorridos de barrio y casa incluyen terrazas, porches y accesos, lo que permite evaluar la robustez de la marcha ante cambios de superficie.
- Benchmarking reproducible para investigación en RL robótico: al incluir escenarios de MuJoCo, herramientas de ISAAC Lab y ficheros CSV de resultados, el repositorio sirve como base para comparar algoritmos de RL de terceros sobre las mismas condiciones de evaluación.
- Desarrollo de control continuo con regulador supervisado: las pruebas de empuje y de caída de referencia permiten ajustar el regulador antes de integrarlo en un bucle de control de tiempo real.

## Benchmarks y rendimiento

| Prueba (MuJoCo) | Resultado reportado |
|---|---|
| Entrega Casa 27 (sin carga) | 30 de 30 entregas sin caídas |
| Frenado activo con carga suspendida (250 g a 2 kg) | 96 de 96 entregas |
| Pico medio de oscilación al frenar con 2 kg | 10,52° (frente a 16,46° del controlador de la versión 1.8) |
| Transporte ágil (hasta 3,5 kg) | 168 entregas completadas con menor pico de balanceo; parada estable adelantada 0,75 s de media |
| Transporte estable (hasta 3 kg) | 144 entregas nuevas completadas; 24 aumentos de balanceo corregidos |
| Transporte de carga sensible | 36 entregas simuladas con reducción del pico medio de balanceo del 43,2 %; frenado iniciado 0,61 s más tarde |
| Reparto con hasta 4 kg | 42 retrasos y 22 errores históricos corregidos; 12 entregas nuevas completadas con 4 kg |
| Recuperación con una pata sin par (trípode) | Cuatro recorridos entrenados completados con nueve motores activos; la marcha fija falló en las 48 variantes nuevas |
| Recuperación con una pata debilitada tras caída | 277 de 288 misiones completadas tras vuelco con pérdida parcial de par |
| Locomoción adaptativa continua | 24 pruebas de empuje completadas sobre la caída de referencia; tres de cuatro al cambiar la caída en la última repetición |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible, por tratarse de un banco de políticas de control robótico y no de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al tratarse de políticas de control para un robot cuadrúpedo, la inferencia típica se ejecuta en GPU de escritorio o en el propio ordenador de control; el repositorio indica explícitamente ejecución "en Linux con CPU" para la instalación y pruebas.
- GPU recomendadas: no disponibles de forma explícita. El entrenamiento se realiza en Isaac Sim / Isaac Lab, lo que habitualmente requiere GPU NVIDIA con soporte RTX; la evaluación en MuJoCo puede ejecutarse en CPU.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: instalación local en Linux (CPU), evaluación en MuJoCo, entrenamiento en Isaac Lab, escenas editables en Blender y laboratorios interactivos servidos en local (por ejemplo, `http://127.0.0.1:8751/...`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo / banco | Plataforma | Enfoque | Contexto / tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BravoRobots/go2-policy-bench | Unitree Go2 | Políticas RL de locomoción, inspección y transporte con evaluación en MuJoCo e Isaac Lab | Múltiples escenarios: entrega, carga, frenado, recuperación, visión + LiDAR | no disponible | Hugging Face (0 descargas, 0 likes) |
| Alternativas de políticas RL para cuadrúpedos (por ejemplo, controladores de locomoción de terceros) | Varias plataformas | Políticas de marcha entrenadas en simulación | No disponible en la información proporcionada | no disponible | no disponible |

No se dispone de información suficiente en la búsqueda para comparar este banco con alternativas concretas de la misma categoría; los datos de otros controladores de Unitree Go2 o de bancos de evaluación comparables no están disponibles.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial, la redistribución o la modificación de los pesos están permitidos; conviene contactar con el autor antes de usarlo en producción.
- Todos los resultados reportados son de simulación (MuJoCo e Isaac Lab); no se han documentado pruebas en el robot Unitree Go2 físico en la información disponible.
- Los datos de arquitectura de las políticas (número de parámetros, capas, observaciones y acciones) no están disponibles, lo que limita la reproducibilidad externa sin consultar el código del repositorio.
- Las políticas están entrenadas específicamente para el Unitree Go2; no se indica transferibilidad a otros cuadrúpedos.
- Algunos resultados son comparativas internas frente a versiones anteriores (por ejemplo, la versión 1.8), no frente a líneas base externas.
- Los escenarios y pruebas se centran en cargas de hasta 4 kg y perturbaciones definidas (empujes, caída de referencia, pérdida parcial de par); el comportamiento fuera de ese rango no está documentado.
- El repositorio se publicó el 24 de diciembre de 2026 y no tiene descargas ni likes, por lo que la validación por parte de la comunidad es inexistente en el momento de redactar esta ficha.
- Los laboratorios interactivos apuntan a direcciones locales (`127.0.0.1:8751`), lo que implica ejecución local y no un servicio público.
- No se especifica el idioma de la documentación técnica más allá de la etiqueta `es`; la mayoría de los documentos enlazados están en castellano.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BravoRobots/go2-policy-bench
- Documentación de protocolo: `PROTOCOLO.md` (en el repositorio)
- Documentación de entrenamiento: `ENTRENAMIENTO.md` (en el repositorio)
- Navegación con visión y LiDAR: `VISION.md` (en el repositorio); vídeo en `resultados/vision/doble.mp4`; pruebas en `resultados/vision/prueba.csv`
- Barrio 3D y reparto: `BARRIO.md`; vídeo en `resultados/barrio/recorrido.mp4`; escena Blender en `resultados/barrio/Residencial.blend`; conducción en `gimnasio_barrio.py`
- Casa 27 y precisión de entrega: `PRECISION_CINTA.md`, `FORMATOS.md`, `CINTA.md`, `FRONTAL.md`, `DORSAL.md`, `CASA.md` (en el repositorio)
- Reparto de paquetes hasta 4 kg: `REPARTO.md`
- Transporte ágil hasta 3,5 kg: `AGIL.md`
- Transporte estable hasta 3 kg: `ESTABLE.md`
- Frenado activo con carga suspendida: `FRENADO.md`
- Transporte de carga sensible: `CARGA.md`
- Locomoción adaptativa continua: `CONTINUA.md`
- Recuperación con una pata sin par: `TRIPODE.md`
- Recuperación con cualquiera de las cuatro patas debilitada: `CUATRO_PATAS.md`
- Recuperación tras caída con una pata debilitada: `RESCATE.md`

No se han encontrado en la información proporcionada enlaces a papers, blogs externos ni demos públicas adicionales.
