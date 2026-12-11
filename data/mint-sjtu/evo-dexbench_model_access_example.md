# MINT-SJTU/Evo-DexBench_model_access_example

## Resumen

Evo-DexBench es un banco de pruebas para manipulación diestra con manos robóticas, desarrollado por MINT-SJTU, que combina simulación física a 120 Hz con políticas de difusión y modelos de visión-lenguaje-acción (VLA). Este repositorio concreto, `Evo-DexBench_model_access_example`, no contiene un modelo generativo de propósito general, sino ocho checkpoints de inferencia que sirven como ejemplo de integración para conectar un servidor de políticas al simulador del benchmark mediante WebSocket.

Los checkpoints cubren cuatro políticas (DP-T, DP-C, KineDex y π0.5) en configuraciones de un brazo (Single2) y dos brazos (Double3 o Double2). Las tres primeras son políticas de difusión nativas del workspace de Evo-DexBench; π0.5 es un adaptador sobre OpenPI en JAX/Orbax que añade instrucciones de tarea en lenguaje natural y trozos de 50 acciones. El conjunto ocupa aproximadamente 30,68 GB, de los cuales 24,88 GB corresponden a los dos checkpoints de π0.5.

El interés actual del repositorio reside en que proporciona un contrato de observación y acción reproducible (cámaras RGB a 224×224, estado del robot, entradas táctiles opcionales) y una separación limpia entre el entorno del modelo y el del simulador, lo que facilita evaluar políticas de manipulación diestra sin reentrenar ni reconstruir el pipeline de simulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Políticas de difusión (DP-T transformer, DP-C U-Net convolucional, KineDex) y VLA π0.5 sobre OpenPI JAX |
| Parametros totales | No disponible (no se publica recuento por checkpoint) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica como contexto de texto; π0.5 limita el prompt a 200 tokens (Single2) y 384 tokens (Double2) |
| Tipos de cuantizacion | No disponible; pesos exportados en float32 (EMA) para π0.5 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 (el subdirectorio π0.5 incluye LICENSE_GEMMA.txt y NOTICE) |
| Formato de pesos | `.ckpt` nativo para DP-T, DP-C y KineDex; directorios JAX/Orbax con `params/` y `assets/` para π0.5 |

## Arquitectura y entrenamiento

DP-T emplea un transformer de difusión; DP-C una U-Net convolucional; ambas usan el esquema DDPM original con 100 pasos de inferencia y predicen acciones de movimiento (30 dimensiones en Single2, 60 en Double3) a partir de dos fotogramas de observación. KineDex extiende la familia de difusión con entradas táctiles: cinco arrays por mano, cada uno con padding a 29×1, y salidas que combinan movimiento y fuerza (30+5 en Single2, 60+10 en Double3), convertidas por el cliente en residuos acotados de control articular. KineDex usa DDIM según la configuración de su checkpoint.

π0.5 es un adaptador VLA sobre OpenPI en JAX que recibe RGB, estado del robot e instrucción de tarea, y emite un trozo de 50 acciones del que se ejecutan diez por petición. El estado y la acción se rellenan a 32 y 64 dimensiones respectivamente para ajustarse al modelo. La model card no detalla el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO; únicamente referencia el dataset `MINT-SJTU/Evo-DexBench-dataset` y el artículo arXiv 2610.21180. Los checkpoints son solo de inferencia: conservan pesos EMA, normalizadores, configuración y metadatos, pero omiten optimizador y estado de entrenamiento.

## Capacidades

- Control de manipulación diestra a 30 Hz con simulación a 120 Hz, en configuraciones de un brazo y bimanual.
- Políticas de difusión para generación de trayectorias de acción multimodales (DDPM en DP-T y DP-C, DDIM en KineDex).
- Percepción visual multi-cámara: tres vistas RGB por grupo (contexto, interacción, muñeca derecha en Single2; interacción, muñeca izquierda y derecha en Double3).
- Percepción táctil en KineDex, con predicción de fuerzas por dedo y conversión a residuos de control articular.
- Condicionamiento por instrucción en lenguaje natural en π0.5, con límite de 200 o 384 tokens según el grupo.
- Ejecución de trozos de acción: ocho acciones por petición en DP-T, DP-C y KineDex; diez de un trozo de 50 en π0.5.
- Integración cliente-servidor mediante WebSocket, con protocolo propio de OpenPI para π0.5.
- Tareas soportadas: FaucetHandle, MouseWheel, CoffeeKnob y KettleLidTab (single2-core); LaptopClosing, StaplerPaperMark, ScissorsOpening y BoxLidOpening (double3-core); PenCapping, CupSleeveFit, BottleFunnelInsertion y PlugInsertion (double2-core de π0.5).

## Casos de uso

- Reproducción de resultados del benchmark: cargar los ocho checkpoints y ejecutar las doce tareas con el simulador de Evo-DexBench para verificar cifras publicadas antes de comparar políticas propias.
- Desarrollo de clientes de política: usar el contrato de observación y acción documentado (vistas RGB, dimensiones de estado y acción, frecuencia de control) como referencia para implementar adaptadores de nuevas políticas.
- Evaluación de manipulación bimanual: los checkpoints Double3 de DP-T, DP-C y KineDex permiten probar tareas que requieren coordinación de dos manos, como cerrar un portátil o abrir unas tijeras, con estado de 62 dimensiones.
- Investigación en percepción táctil: KineDex sirve como base para estudiar cómo las señales de fuerza por dedo mejoran el agarre en tareas como girar un pomo o abrir la tapa de una tetera.
- Comparación de arquitecturas de difusión: DP-T (transformer) frente a DP-C (U-Net) sobre las mismas tareas y contrato de observación, útil para analizar el coste y el rendimiento de cada diseño.
- Evaluación de VLA con instrucciones: π0.5 permite medir el efecto del condicionamiento por lenguaje en tareas de inserción precisa (PenCapping, PlugInsertion) con prompts de hasta 384 tokens.
- Integración en pipelines de simulación a gran escala: la separación por WebSocket entre servidor de política y simulador facilita desplegar el modelo en una GPU y el simulador en otra máquina, escalando la evaluación por tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente describe tamaños de checkpoint, contratos de observación y tareas soportadas, sin métricas de éxito ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como orientación por tamaño de pesos en float32, π0.5 ronda los 12,4 GB por checkpoint, DP-C y KineDex entre 1,2 y 1,6 GB, y DP-T unos 0,17 GB; el pico real depende del runtime JAX o PyTorch y del tamaño de lote.
- GPU recomendadas: no especificadas por el autor. Por volumen de pesos, π0.5 requiere una GPU con al menos 16 GB (A100, H100, L40S o RTX 4090); DP-T, DP-C y KineDex caben en GPUs de consumo con 4-8 GB.
- Cabe en GPU de consumo: sí para DP-T, DP-C y KineDex; π0.5 en float32 exige una RTX 4090 o superior.
- Opciones de despliegue: servidor de políticas propio de Evo-DexBench sobre WebSocket; π0.5 mediante el protocolo WebSocket de OpenPI con runtime JAX/Orbax. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La model card solo fija la frecuencia de control (30 Hz) y el número de acciones ejecutadas por petición.

## Comparativa con modelos similares

| Modelo | Tipo | Entradas | Salidas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Evo-DexBench (este repo) | Difusión + VLA | RGB, estado, táctil (KineDex), instrucción (π0.5) | Acciones de movimiento y fuerza | Apache 2.0 | Hugging Face, 8 checkpoints |
| DP-T / DP-C | Difusión | RGB, estado | Movimiento | Apache 2.0 (dentro del repo) | Incluidos en este repo |
| KineDex | Difusión con táctil | RGB, estado, táctil | Movimiento y fuerza | Apache 2.0 (dentro del repo) | Incluido en este repo |
| π0.5 (OpenPI JAX) | VLA | RGB, estado, instrucción | Trozo de 50 acciones | Apache 2.0 con LICENSE_GEMMA | Incluido en este repo |

No se dispone de datos de rendimiento ni de especificaciones de parámetros de modelos externos comparables en la información proporcionada, por lo que la comparación se limita a modalidad de entrada, tipo de salida y licencia.

## Limitaciones y advertencias

- Los checkpoints son exclusivamente de inferencia: no incluyen optimizador ni estado de entrenamiento, por lo que no permiten reanudar los entrenamientos originales.
- El ámbito es cerrado: doce tareas concretas de manipulación diestra en simulación; no se documenta transferencia a robots reales.
- Solo se admiten instrucciones en inglés y no se declaran capacidades multilingües.
- No se usan entradas de profundidad; la percepción depende de tres vistas RGB a 224×224, lo que puede limitar la generalización a escenas con oclusiones.
- KineDex exige observaciones táctiles completas (cinco arrays por mano con padding a 29×1); sin ellas no puede operar.
- El adaptador π0.5 incluye LICENSE_GEMMA.txt y NOTICE, con posibles condiciones adicionales sobre el uso comercial que deben revisarse antes de desplegarlo en producción.
- La descarga de assets requiere aceptar los términos de PartNet-Mobility, lo que añade una dependencia externa al flujo de evaluación.
- No se publican métricas de éxito, sesgos ni tasas de alucinación; al tratarse de un modelo de acciones y no de texto, el riesgo relevante es la ejecución de trayectorias incorrectas en el simulador.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, por lo que no existe validación comunitaria independiente documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MINT-SJTU/Evo-DexBench_model_access_example
- Artículo arXiv: https://arxiv.org/abs/2610.21180
- Código en GitHub: https://github.com/MINT-SJTU/Evo-DexBench
- Página del proyecto: https://mint-sjtu.github.io/Evo-DexBench.io
- Dataset: https://huggingface.co/datasets/MINT-SJTU/Evo-DexBench-dataset
- Assets: https://huggingface.co/datasets/MINT-SJTU/Evo-DexBench_Assets
- PartNet-Mobility: https://huggingface.co/datasets/sapien-sim/PartNetMobility
