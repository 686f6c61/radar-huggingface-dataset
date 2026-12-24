# jimmy0214/act_nodwell_v4_scratch_72000_bs16x2

## Resumen

`jimmy0214/act_nodwell_v4_scratch_72000_bs16x2` es una política de imitación basada en ACT (Action Chunking with Transformers) entrenada con la librería LeRobot para una tarea de manipulación robótica: un brazo Franka Panda debe recoger tres bloques de juguete (verde, azul y rojo) y colocarlos en una caja de almacenamiento. El modelo se ha entrenado íntegramente en simulación, concretamente en el entorno `HCIS-ToyBlocksCollection-SingleArm-v0` de NVIDIA Isaac Sim 5.1, sobre 809 demostraciones scriptadas del dataset `jimmy0214/toyblocks_nodwell_v4`.

La política tiene 51,6 millones de parámetros y combina un backbone visual ResNet18 preentrenado en ImageNet (compartido entre las dos cámaras) con un transformer encoder-decoder y una CVAE de dimensión latente 32. Recibe dos imágenes RGB de 480×640 (cámara frontal y de muñeca) más un vector de estado de 9 dimensiones, y predice un chunk de 100 pasos de acción de 8 dimensiones (7 articulaciones del brazo más comando de pinza).

Su relevancia es acotada pero clara para quien trabaja en aprendizaje por imitación: es un ejemplo reproducible y documentado de extremo a extremo (dataset, script de entrenamiento, checkpoints cada 6.000 pasos y scripts de evaluación) de un pipeline ACT en LeRobot con evaluación sistemática por escenarios, incluyendo cambios de iluminación, posición inicial y separación entre bloques. No es un modelo de lenguaje: no está condicionado por instrucciones textuales.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers): transformer encoder-decoder con CVAE y backbone visual ResNet18 |
| Parametros totales | 51,6 M (`model.safetensors`, 207 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; ventana de observación de 1 paso, chunk de acción de 100 pasos) |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos en safetensors, sin versiones cuantizadas) |
| Idiomas soportados | No aplica (modelo no condicionado por lenguaje; las dos formulaciones de instrucción del dataset no se usan) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

Detalles adicionales de la arquitectura: `dim_model=512`, 8 cabezas de atención, feed-forward de 3200, 4 capas de encoder, 1 capa de decoder, dropout 0,1. CVAE con `use_vae=true`, dimensión latente 32 y `kl_weight=10` (pérdida = L1 + 10 × KL medio); el latente se fija a cero en inferencia. Entradas: `observation.images.front` y `observation.images.wrist` (RGB 480×640, sin redimensionado ni recorte) y `observation.state` (9 dimensiones). Salida: `action` de 8 dimensiones en un chunk de 100 pasos. Normalización de imágenes, estado y acción con media y desviación del dataset de entrenamiento.

## Arquitectura y entrenamiento

ACT es una política de imitación que predice secuencias de acciones (chunks) en lugar de acciones individuales, lo que reduce el error de acumulación típico de los enfoques paso a paso. En esta implementación el backbone ResNet18 se inicializa con pesos de ImageNet (`ResNet18_Weights.IMAGENET1K_V1`) y se comparte entre las dos cámaras; el resto de la red se inicializa aleatoriamente. La CVAE modela la multimodalidad de las demostraciones durante el entrenamiento, pero en inferencia se usa el latente nulo.

Los datos de entrenamiento son 809 demostraciones scriptadas con 2.309.227 fotogramas a 60 fps en formato LeRobot v3.0 (entre 2.613 y 3.134 fotogramas por episodio). Una máquina de estados elige los bloques en orden verde, azul y rojo, con pausas breves de hover y sin una espera larga antes del agarre. Las posiciones iniciales de los bloques se muestrean con un sampler de cobertura sobre x de 3,21 a 3,60 m e y de 0,64 a 1,05 m en una rejilla de 12×12 (unas 5 episodios por celda y por bloque, 7 en el anillo exterior); los dos bloques más cercanos parten con al menos 6 cm de separación entre sus raíces. La iluminación (luz rectangular) se sortea por episodio con intensidad entre 2.500 y 8.000 y temperatura de color entre 3.000 y 6.500 K. No se aplicó aumento de datos.

El entrenamiento se llevó a cabo en 2 × NVIDIA RTX 3090 (24 GB) con paralelismo de datos mediante `accelerate`, batch de 16 por GPU (efectivo 32), 72.000 pasos (aproximadamente 1 época) durante 7 h 26 min, optimizador AdamW con tasa de aprendizaje constante de 2e-5 (también en el backbone), weight decay 1e-4 y semilla 42. Se guardaron 12 checkpoints cada 6.000 pasos (el último, 072000, también como `last`). La pérdida de entrenamiento (L1 + 10 × KL) bajó de aproximadamente 0,12 tras 5.000 pasos a 0,031 al final. No hay split de validación, por lo que la pérdida no informa del éxito en la tarea.

## Capacidades

- Manipulación robótica de un solo brazo: agarre y colocación secuencial de tres bloques (verde, azul, rojo) en una caja de almacenamiento.
- Control de 7 articulaciones del brazo Franka Panda más comando de pinza (acción de 8 dimensiones).
- Fusión de dos vistas RGB (frontal y de muñeca) de 480×640 píxeles sin preprocesado de imagen.
- Predicción de chunks de 100 pasos de acción, con soporte de ejecución en lazo abierto (`n_action_steps=100`) o con temporal ensembling (`n_action_steps=1`, `temporal_ensemble_coeff=0.01`).
- Robustez parcial a variaciones de iluminación (intensidad 2.500–8.000, temperatura de color 3.000–6.500 K) y a posiciones iniciales dentro de la región de muestreo.
- No está condicionado por lenguaje: no interpreta instrucciones textuales.
- No dispone de tool calling, function calling, razonamiento multi-paso textual ni capacidades multilingües.

## Casos de uso

- Recogida de objetos en línea de producción simulada: el modelo ejecuta la secuencia completa de recogida de tres bloques y su depósito en una caja, lo que permite validar políticas de agarre antes de transferirlas a hardware real.
- Evaluación de robustez a condiciones de iluminación: los escenarios con luz tenue (`ext_dark`) y espacios amplios (`full_space`) permiten medir la degradación de la tasa de éxito al cambiar la intensidad y la temperatura de color.
- Generación de datos sintéticos y aumento de dataset: al ejecutarse en Isaac Sim, se pueden lanzar rollouts masivos en paralelo para recopilar trayectorias adicionales o detectar modos de fallo.
- Benchmark interno de algoritmos de imitación: sirve como línea base reproducible con configuración completa (script de entrenamiento, checkpoints y scripts de evaluación) para comparar variantes de ACT u otros métodos.
- Prototipado de control por chunks en robótica: el modelo ilustra cómo el temporal ensembling (`n_action_steps=1`, coeficiente 0,01) suaviza la ejecución frente a la ejecución en lazo abierto de 100 pasos.
- Docencia e investigación en aprendizaje por imitación: la combinación de CVAE, ResNet18 compartido y transformer encoder-decoder es un caso de estudio cerrado con métricas en 20 y 48 episodios por escenario.

## Benchmarks y rendimiento

La model card documenta evaluaciones propias (no benchmarks estándar como MMLU o HumanEval, que no aplican a este modelo). Todas las evaluaciones usan el checkpoint 072000 con temporal ensembling (`n_action_steps=1`, `temporal_ensemble_coeff=0.01`), semilla 42, y consideran éxito solo si los tres bloques acaban dentro de la caja en 60 s de tiempo simulado.

| Evaluación | Episodios | Resultado |
|---|---|---|
| Evaluación oficial (`eval/toy_blocks_collection_eval.py`) | 20 | 20/20 |
| Escenarios personalizados (`near_6_8`, `wide_pos`, `hard_combo`, `pos_out`, `ext_dark`, `full_space`) | 48 cada uno | No disponible en la información proporcionada (los resultados de `near_6_8` se citan como 19/20 en una primera ejecución y 48/48 en una segunda) |
| Resto de escenarios personalizados | 20 cada uno | No disponible en la información proporcionada |

Nota: la ejecución en lazo abierto del chunk de 100 pasos (`n_action_steps=100`) no fue evaluada. La pérdida de entrenamiento final fue 0,031, pero sin split de validación no es un indicador de éxito.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente en la model card; con 51,6 M de parámetros y dos imágenes de 480×640, la inferencia cabe holgadamente en una GPU consumer. El entrenamiento se realizó en 2 × RTX 3090 de 24 GB.
- GPU recomendadas: RTX 3090 (configuración usada en entrenamiento con batch de 16 por GPU); para inferencia cualquier GPU con al menos unos pocos GB libres debería ser suficiente, aunque no se publican mediciones.
- Cabe en GPU consumer: sí, en principio en tarjetas de gama media con suficiente memoria para las dos imágenes de entrada; sin datos de medición publicados.
- Opciones de despliegue: LeRobot (`lerobot` con `policy.type=act`), integración en el simulador Isaac Sim mediante los scripts de evaluación del repositorio. No se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / chunk | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jimmy0214/act_nodwell_v4_scratch_72000_bs16x2` | 51,6 M | 1 paso de observación, chunk de 100 pasos | 20/20 en evaluación oficial | Apache 2.0 | Hugging Face (LeRobot) |
| ACT original (ALOHA, `tonyzhaozh/act`) | No disponible en la información | No disponible | No disponible | No disponible en la información | GitHub / proyecto ALOHA |
| Otras políticas LeRobot (`act`, `diffusion`, `pi0`) | No disponible en la información | No disponible | No disponible | No disponible | Hugging Face (librería LeRobot) |

No se dispone de datos suficientes en la información proporcionada para una comparativa numérica con alternativas de la misma categoría.

## Limitaciones y advertencias

- Entrenado solo en simulación (Isaac Sim 5.1); no se ha validado la transferencia a un brazo físico.
- No está condicionado por lenguaje: las instrucciones textuales del dataset no se usan, por lo que no puede atender órdenes en texto.
- El resultado de éxito se limita a los escenarios evaluados; la model card advierte de que diferencias de unos pocos episodios están dentro del ruido de muestreo y que la no determinación del simulador puede alterar resultados entre ejecuciones.
- Los resultados de los escenarios personalizados, salvo el dato parcial de `near_6_8`, no se detallan en la información disponible; no debe asumirse un rendimiento uniforme en `wide_pos`, `hard_combo`, `pos_out`, `ext_dark` o `full_space`.
- El `config.json` de todos los checkpoints fue editado tras el entrenamiento para fijar `n_action_steps=1` y `temporal_ensemble_coeff=0.01`, de modo que la carga por defecto ejecuta temporal ensembling aunque el entrenamiento usó `n_action_steps=100`. Los pesos no cambiaron, pero el comportamiento por defecto difiere del entrenamiento.
- La ejecución en lazo abierto de 100 pasos no fue evaluada, por lo que no hay evidencia publicada de su rendimiento.
- No hay split de validación; la pérdida final (0,031) no indica tasa de éxito.
- Sesgos: no disponibles; el modelo no procesa texto ni datos personales, pero hereda sesgos del backbone ResNet18 preentrenado en ImageNet.
- Licencia Apache 2.0, permisiva para uso comercial, sin restricciones adicionales documentadas.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; sí existe riesgo de fallos de manipulación fuera de la distribución de posiciones e iluminación entrenadas (rejilla 12×12, separación mínima de 6 cm).

## Enlaces

- Hugging Face del modelo: https://huggingface.co/jimmy0214/act_nodwell_v4_scratch_72000_bs16x2
- Dataset: https://huggingface.co/datasets/jimmy0214/toyblocks_nodwell_v4
- ACT original (ALOHA): https://tonyzhaozh.github.io/aloha/
- Librería LeRobot: no enlazada en la información proporcionada
- Isaac Sim 5.1: no enlazado en la información proporcionada
