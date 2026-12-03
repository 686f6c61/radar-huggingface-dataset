# kenaa/minetrce-foundation-v1

## Resumen

minetrce-foundation-v1 es una política de IA encarnada (embodied AI policy) desarrollada por el usuario kenaa para el videojuego Minecraft. No es un modelo de lenguaje generativo al uso, sino un modelo de decisión secuencial entrenado mediante aprendizaje por refuerzo que traduce observaciones del entorno (bloques, ítems, estado del mundo) en acciones de control dentro del juego. Su arquitectura es un transformer con mezcla de expertos (MoE) específicamente diseñado para habilidades (Skill-MoE), con 56,77 millones de parámetros totales, dimensión de modelo 512, 8 cabezas de atención, 6 capas temporales y 3 capas MoE, operando sobre secuencias de longitud 32.

El modelo destaca por su enfoque de generalización semántica entre versiones de Minecraft: utiliza vectores semánticos de bloques (16 dimensiones) e ítems (12 dimensiones) con un dropout del 15% durante el entrenamiento, lo que le permite manejar bloques no vistos en versiones futuras con una consistencia de direccionamiento declarada de 1.0. Además, incorpora un mecanismo de conocimiento y cadena de pensamiento nativo sin LLM (zero-LLM), con precisión reportada de 1.0 en modo think y 0,9969 en cadena de pensamiento.

Es relevante ahora porque demuestra que es posible ejecutar una política MoE de forma local y en tiempo real (30,61 ms por paso, aproximadamente 32,7 Hz) en una GPU de portátil con 6 GB de VRAM (RTX 4050) usando BF16, lo que abre la puerta a agentes autónomos en entornos abiertos sin depender de infraestructura en la nube. El repositorio ocupa 1,6 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (Skill-MoE), 6 capas temporales y 3 capas MoE |
| Parametros totales | 56,77 millones |
| Parametros activos | 4 expertos activos con enrutamiento top-2 (activity_survival, building, mechanics_farm, redstone); número exacto de parámetros activos no disponible |
| Longitud de contexto | 32 pasos (seq_len=32) |
| Tipos de cuantizacion | BF16 (usado en entrenamiento e inferencia); otras cuantizaciones no disponibles |
| Idiomas soportados | No aplica (modelo de política para Minecraft); no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (repo de 1,6 GB); safetensors/GGUF no disponibles |

## Arquitectura y entrenamiento

La arquitectura es un transformer con atención multi-cabeza (d_model=512, n_heads=8) compuesto por 6 capas temporales que procesan secuencias de 32 pasos y 3 capas de mezcla de expertos con enrutamiento top-2 sobre 4 expertos especializados por habilidad: supervivencia/actividad, construcción, mecánica de granjas y redstone. La entrada combina vectores semánticos de bloques (16 dimensiones) e ítems (12 dimensiones) concatenados, con un dropout de identidad semántica del 15% (semantic_id_dropout=0.15) que fuerza al modelo a generalizar a bloques no vistos. El entrenamiento se realizó en una RTX 4050 Laptop (BF16, 15 épocas, batch_size=4 con acumulación de gradiente 8) durante 3.675,81 segundos.

El conjunto de entrenamiento consta de 23.326 pasos de trayectoria distribuidos en cuatro datasets: open_world_v1 (12.252), novice_v3 (5.653), veteran_v1 (3.555) y master_v1 (1.866), cubriendo terreno procedural de mundo abierto y habilidades de novato, veterano y maestro. El modelo se preentrenó conjuntamente con conocimiento de Minecraft entre versiones y cadena de pensamiento sin LLM. La mejor pérdida de validación de trayectoria fue 0,9772. Como innovación destacable, el modelo integra un mecanismo nativo de razonamiento (modo think y cadena de pensamiento) que no depende de un modelo de lenguaje externo, y demuestra generalización semántica entre versiones con consistencia de dirección y enrutamiento de 1.0 para bloques desconocidos.

## Capacidades

- Generación de acciones de control en Minecraft (movimiento, colocación de bloques, uso de ítems) a partir de observaciones del entorno.
- Generalización semántica entre versiones de Minecraft: maneja bloques no vistos (por ejemplo, de la versión 26.1 en adelante) con consistencia de direccionamiento y enrutamiento de 1.0.
- Enrutamiento de habilidades mediante MoE top-2 sobre cuatro expertos: activity_survival, building, mechanics_farm y redstone.
- Conocimiento nativo de Minecraft sin LLM: precisión de 1.0 en modo think, 0,9969 en cadena de pensamiento, 0,9703 en dirección de minerales, 0,992 en nivel de herramienta y 1.0 en prerrequisitos de ítems.
- Estimación de coordenadas Y de minerales con error absoluto medio de 6,14 bloques (diamante en 1.21.1 en Y=-49,3 frente a Y=+41,6 en 1.16.5).
- Inferencia local en tiempo real en bucle cerrado (30,61 ms por paso, aproximadamente 32,7 Hz) en una GPU de 6 GB.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes multi-paso: sí, mediante cadenas de pensamiento y planificación de prerrequisitos.
- Capacidades multilingües: no aplica.
- Capacidades especiales: modo think, cadena de pensamiento y conocimiento de mecánicas del juego.

## Casos de uso

- Agente autónomo de supervivencia en Minecraft: el experto activity_survival (enrutamiento 0,984 en combate con cristal del End) permite gestionar huida, combate y supervivencia en tiempo real a 32,7 Hz en hardware de consumo.
- Construcción automatizada de estructuras: el experto building (enrutamiento 0,988) puede colocar planos y muros en entornos controlados, útil para prototipos de construcción asistida por IA.
- Automatización de granjas de recursos: el experto mechanics_farm (enrutamiento 0,915, 3,33 bloques de piedra colocados de media sobre 5) sirve para generar granjas de piedra y mob farms en servidores técnicos.
- Diseño y montaje de circuitos de redstone: el experto redstone (enrutamiento 0,874 en circuitos y 0,818 en puertas con pistón, 2,67 componentes de media sobre 4) permite asistir en la construcción de puertas lógicas y circuitos.
- Investigación en IA encarnada: sirve como banco de pruebas reproducible para estudiar generalización semántica entre versiones y enrutamiento MoE en entornos abiertos, con inferencia local en una RTX 4050.
- Evaluación de políticas en bucle cerrado: el script eval_master.py y el entorno headless Fabric 1.21.1 permiten medir latencia, tasa de supervivencia y precisión de enrutamiento de forma automatizada.
- Educación y demos: al ejecutarse en 6 GB de VRAM y con licencia MIT, es adecuado para talleres y demostraciones de agentes autónomos sin infraestructura en la nube.

## Benchmarks y rendimiento

| Benchmark / métrica | Resultado |
|---|---|
| Latencia media (RTX 4050, BF16) | 30,61 ms (~32,7 Hz) |
| Pérdida de validación de trayectoria (mejor) | 0,9772 |
| Precisión modo think | 1,0 |
| Precisión cadena de pensamiento | 0,9969 |
| Precisión dirección de minerales | 0,9703 |
| Precisión nivel de herramienta | 0,992 |
| Precisión prerrequisito de ítem | 1,0 |
| Error absoluto medio Y de minerales | 6,14 bloques |
| Consistencia dirección bloques desconocidos | 1,0 |
| Consistencia enrutamiento bloques desconocidos | 1,0 |
| redstone_piston_gate (componentes colocados, media) | 2,67 (máx. 4), enrutamiento redstone 0,818 |
| redstone_circuit (componentes colocados, media) | 1,0, enrutamiento redstone 0,874 |
| mob_farm_retention (bloques de piedra colocados, media) | 3,33 (máx. 5), enrutamiento mechanics_farm 0,915 |
| end_crystal_combat (tasa de supervivencia) | 0,667, enrutamiento activity_survival 0,984 |
| house_wall_retention | enrutamiento building 0,988, media de tablones colocados 0,0 en sonda de arena fija |

No se han publicado resultados de benchmarks estándar de NLP (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6 GB en BF16, según la configuración reportada en una RTX 4050 Laptop.
- GPU recomendadas: RTX 4050 Laptop (6 GB) como mínimo validado; GPUs con 6 GB o más de VRAM en BF16.
- Cabe en GPU de consumo: sí, validado en RTX 4050 Laptop de 6 GB.
- Opciones de despliegue: PyTorch con BF16; integración con entorno headless Fabric 1.21.1 para bucle cerrado; vLLM, llama.cpp, Ollama o TGI no disponibles (no aplican a una política de RL).
- Latencia y throughput: 30,61 ms por paso (aproximadamente 32,7 Hz) en RTX 4050 Laptop con BF16.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de política encarnada para Minecraft en la documentación proporcionada. Los datos de comparación con alternativas de la misma categoría (mismo tamaño o misma tarea) no están disponibles.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| minetrce-foundation-v1 | 56,77 M | 32 pasos | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo específico de Minecraft: no es un modelo de lenguaje general y no puede usarse para generación de texto, código o tareas fuera del juego.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido de NLP, pero el modelo puede producir acciones incorrectas o no óptimas en estados del mundo no representados en el entrenamiento.
- Limitaciones de contexto: ventana de solo 32 pasos, lo que limita la planificación a largo plazo y la memoria de eventos pasados.
- Limitaciones de idioma: no aplica; el modelo no procesa lenguaje natural.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificación con atribución; no se indican restricciones adicionales.
- Caveat para producción: el rendimiento se ha validado en una sola GPU (RTX 4050) y en un entorno concreto (Fabric 1.21.1); la generalización a otras versiones o servidores no está garantizada más allá de las métricas declaradas.
- El resultado de house_wall_retention muestra 0,0 tablones colocados de media en la sonda de arena fija, lo que sugiere una limitación en la ejecución de construcción en ese escenario concreto pese al alto enrutamiento.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validación por parte de la comunidad es mínima.

## Enlaces

- Hugging Face: https://huggingface.co/kenaa/minetrce-foundation-v1
