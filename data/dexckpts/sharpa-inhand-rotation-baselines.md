# dexckpts/sharpa-inhand-rotation-baselines

## Resumen

`dexckpts/sharpa-inhand-rotation-baselines` es un conjunto de 16 políticas de aprendizaje por refuerzo (PPO) para la rotación de objetos en la mano (*in-hand rotation*) con la mano diestra derecha Sharpa Wave 1.1, entrenadas en simulación con MuJoCo. No es un modelo de lenguaje, sino un paquete de *checkpoints* de política que reproducen exactamente las comparativas de la ronda 2 del作者: 3 objetos (juguete Kong, cilindro `cyl58` y cubo) × 4 configuraciones de mano, más 4 *checkpoints* adicionales entrenados sin el retardo de actuador (5,92 ms).

El objetivo es servir de línea base reproducible para evaluar política de control diestro y transferencia sim-a-real. La receta común es PPO con `clip_actions = 1.0`, `entropy_coef = 0`, política a 30 Hz y 25.000 actualizaciones por ejecución, con física a 120 Hz (decimación 4) para la mano del fabricante y 240 Hz (decimación 8) para la mano identificada del sistema.

La relevancia de esta publicación radica en que expone, con *checkpoints*, semillas, tasas físicas y retardo de actuador explícitos, cómo cambian las métricas de retención (256 inicios compartidos, semilla 7, 10 s por episodio) al sustituir el modelo de mano del fabricante por uno identificado, al ajustar las ganancias y al eliminar el retardo del actuador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política PPO para control continuo (red neuronal de política/valor; detalle de capas no disponible) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (política de control; horizonte de episodio 10 s = 300 pasos de control) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No aplica |
| Licencia | `other` (términos no detallados en la información disponible) |
| Formato de pesos | `torch` checkpoints `.pt` (`model_*.pt`) + `config.json` y `manifest.json` |
| Tarea | Reinforcement learning / robótica: rotación en mano con Sharpa Wave 1.1 |
| Frecuencia de política | 30 Hz |
| Frecuencia de física | 120 Hz (decimación 4) y 240 Hz (decimación 8) |
| Entorno de simulación | MuJoCo |
| Retardo de actuador (ID) | 5,92 ms en la mano identificada (ID-C / IDC-C) |
| Entrenamiento | 25.000 actualizaciones PPO por ejecución (dos *checkpoints* de cubo tomados antes) |
| Hiperparámetros compartidos | `clip_actions = 1.0`, `entropy_coef = 0`, *stock spawn*, DR conservador (`-C`) |
| Tamaño del repositorio | 0,3 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La política se entrena con PPO sobre observaciones de estado y acciones de control articular, a 30 Hz, con decimación 4 (120 Hz de física) o 8 (240 Hz). Los cuatro ajustes de mano son `OG-Stock-C` (modelo de mano del fabricante con sus ganancias originales), `OG-C` (modelo del fabricante con ganancias propias), `ID-C` (mano identificada del sistema con ganancias propias) e `IDC-C` (identificación actual más modelo de contacto identificado). Todos usan *domain randomization* conservador.

La razón técnica del cambio de tasa física está documentada: la mano identificada tiene un retardo de actuador de 5,92 ms, inferior a un paso de 120 Hz, lo que desestabiliza el entrenamiento a 120 Hz; en cambio, la mano del fabricante no tiene retardo y entrena peor a 240 Hz. El lote de seguimiento de 2026-12-16 elimina el retardo (`delay = 0`), usa `entropy_coef = 0.005` constante y semilla 1, y alcanza meseta en torno a 1.000 actualizaciones en las ejecuciones de Kong. El episodio dura 10 s (300 pasos de control) y el retorno se mide como media de las 100 actualizaciones previas al *checkpoint*.

## Capacidades

- Rotación en mano (*in-hand rotation*) de tres objetos: juguete Kong (rotación en vertical), cilindro `cyl58` y cubo.
- Control de la mano diestra Sharpa Wave 1.1 en cuatro configuraciones de modelo y ganancias.
- Ejecución determinista para evaluación de retención (256 inicios compartidos, semilla 7, 10 s).
- Entrenamiento y despliegue en MuJoCo a 120 Hz y 240 Hz.
- Soporte de ejecución con retardo de actuador eliminado (`"nodelay": true` en `config.json`, gestionado por `rollout.py`).
- Reutilización como línea base en el repositorio FAR-hands/craft, rama `rss-sim-to-real`, commit `41586350` o posterior.
- Sin capacidades de lenguaje, visión, audio, *tool calling* ni razonamiento multi-paso: no son modelos fundacionales.

## Casos de uso

- Evaluación de líneas base de manipulación diestra: replicar la comparativa de 3 objetos × 4 configuraciones y medir retención con `rollout.py` y `config.json`, que incluye índice de inicio de vídeo y SHA-256 del *checkpoint*.
- Validación de identificación de sistema: comparar `OG-C` frente a `ID-C`/`IDC-C` para cuantificar cuánto aporta la identificación de parámetros y contacto (por ejemplo, Kong `OG-C` 254/256 frente a `ID-C` 249/256 y `IDC-C` 255/256).
- Estudio del efecto del retardo de actuador: usar los cuatro *checkpoints* sin retardo (`kong/our_hand_id_240hz_nodelay/model_3250.pt` y equivalentes) para aislar el impacto del retardo de 5,92 ms en la estabilidad del entrenamiento.
- Ajuste de ganancias del controlador: comparar `OG-Stock-C` frente a `OG-C` en el mismo modelo de mano (Kong: 224/256 y retorno 675 frente a 254/256 y retorno 3.844).
- Integración en *pipelines* de investigación reproducibles: `manifest.json`, `config.json` con semilla, iteración, tasa física y SHA-256 permiten fijar versiones exactas en experimentos y en CI de entrenamiento.
- Transferencia sim-a-real: bracket de referencia antes de desplegar en la mano física, verificando previamente el retardo de comando real, ya que las políticas `nodelay` asumen cero retardo.
- Entrenamiento y ajuste fino en MuJoCo: usar los pesos y la receta (PPO, `clip_actions = 1.0`, 25.000 actualizaciones) como punto de partida para nuevas tareas con la Sharpa Wave 1.1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no se trata de un modelo de lenguaje). Sí se publican métricas de entrenamiento y retención:

| Objeto | Configuración | Física | Semilla | Checkpoint | Retorno de entrenamiento | Retenciones |
|---|---|---|---|---|---|---|
| Kong | OG hand + OG gains | 120 Hz | 1 | `kong/og_hand_og_gains_120hz/model_24999.pt` | 675 (68 % vertical) | 224/256 |
| Kong | OG hand + our gains | 120 Hz | 1 | `kong/og_hand_our_gains_120hz/model_24999.pt` | 3.844 (98 % vertical) | 254/256 |
| Kong | our hand (ID-C) | 240 Hz | 4 | `kong/our_hand_id_240hz/model_24999.pt` | 3.634 | 249/256 |
| Kong | our hand + contact (IDC-C) | 240 Hz | 1 | `kong/our_hand_id_contact_240hz/model_24999.pt` | 3.911 (99 % vertical) | 255/256 |
| cyl58 | OG hand + OG gains | 120 Hz | 1 | `cyl58/og_hand_og_gains_120hz/model_24999.pt` | 2.577 | 248/256 |
| cyl58 | OG hand + our gains | 120 Hz | 1 | `cyl58/og_hand_our_gains_120hz/model_24999.pt` | 3.684 | 255/256 |
| cyl58 | our hand (ID-C) | 240 Hz | 1 | `cyl58/our_hand_id_240hz/model_24999.pt` | 2.259 | 218/256 |
| cyl58 | our hand + contact (IDC-C) | 240 Hz | 1 | `cyl58/our_hand_id_contact_240hz/model_24999.pt` | 3.131 | 245/256 |
| cube | OG hand + OG gains | 120 Hz | 1 | `cube/og_hand_og_gains_120hz/model_24999.pt` | 2.195 | 231/256 |
| cube | OG hand + our gains | 120 Hz | 1 | `cube/og_hand_our_gains_120hz/model_24999.pt` | 3.211 | 242/256 |
| cube | our hand (ID-C) | 240 Hz | 4 | `cube/our_hand_id_240hz/model_20250.pt` (iteración 20.250) | 1.426 | 176/256 |
| cube | our hand + contact (IDC-C) | 240 Hz | 4 | `cube/our_hand_id_contact_240hz/model_21250.pt` (iteración 21.250) | 2.582 | 249/256 |

Lote sin retardo (2026-12-17, en progreso):

| Objeto | Configuración | Física | Semilla | Checkpoint | Retorno de entrenamiento | Retenciones |
|---|---|---|---|---|---|---|
| Kong | our hand (ID-C), sin retardo | 240 Hz | 1 | `kong/our_hand_id_240hz_nodelay/model_3250.pt` (iteración 3.250) | 3.244 (95 % vertical) | 249/256 |
| Kong | our hand + contact (IDC-C), sin retardo | 240 Hz | 1 | `kong/our_hand_id_contact_240hz_nodelay/model_3094.pt` (iteración 3.094) | 3.428 (97 % vertical) | 249/256 |
| cyl58 | our hand (ID-C), sin retardo | 240 Hz | 1 | `cyl58/our_hand_id_240hz_nodelay/model_15250.pt` (iteración 15.250) | 2.893 | 237/256 |
| cyl58 | our hand + contact (IDC-C), sin retardo | 240 Hz | 1 | `cyl58/our_hand_id_contact_240hz_nodelay/model_14500.pt` (iteración 14.500) | 3.425 | 253/256 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Son políticas pequeñas de control continuo, pero el tamaño real de los pesos no se detalla en la información proporcionada.
- GPU recomendadas: no disponible. La carga principal es la simulación MuJoCo a 120 o 240 Hz, no la inferencia de la red.
- Ejecución en GPU de consumo: no disponible como dato explícito; al tratarse de redes de política de PPO para control, es esperable que quepan en GPU de consumo, pero no hay cifras publicadas en la información disponible.
- Opciones de despliegue: MuJoCo con `rollout.py` (rama `rss-sim-to-real`, commit `41586350` o posterior) y `uv sync --all-packages`; no se documentan vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: política a 30 Hz sobre física a 120 Hz (decimación 4) o 240 Hz (decimación 8); no hay cifras de latencia ni throughput publicadas.
- Almacenamiento: 0,3 GB para el repositorio completo.

## Comparativa con modelos similares

No se han publicado comparativas con otros conjuntos de *checkpoints* en la información disponible. La propia publicación incluye una comparativa interna entre configuraciones de mano y ganancias:

| Criterio | OG-Stock-C | OG-C | ID-C | IDC-C |
|---|---|---|---|---|
| Modelo de mano | Fabricante | Fabricante | Identificada (ID actual) | Identificada + contacto identificado |
| Ganancias | De fábrica | Propias | Propias | Propias |
| Física de entrenamiento | 120 Hz | 120 Hz | 240 Hz | 240 Hz |
| Retardo de actuador | 0 | 0 | 5,92 ms | 5,92 ms |
| Retenciones Kong | 224/256 | 254/256 | 249/256 | 255/256 |
| Retenciones cyl58 | 248/256 | 255/256 | 218/256 | 245/256 |
| Retenciones cube | 231/256 | 242/256 | 176/256 | 249/256 |

## Limitaciones y advertencias

- Cuatro *checkpoints* (lote sin retardo, 2026-12-17) no son finales: siguen entrenando hacia 25.000 actualizaciones y pueden ser sustituidos.
- Los *checkpoints* sin retardo asumen `delay = 0`; si se ejecutan sin `"nodelay": true` en `config.json`, o si la mano real tiene retardo de comando, la política opera en dinámicas para las que no fue entrenada. Hay que verificar el retardo real antes de desplegar.
- Los retornos de los *checkpoints* sin retardo se recogieron con ruido de acción grande (desviación estándar de acción ≈ 5 en Kong y ≈ 58 en cyl58) por el bono de entropía constante de 0,005, por lo que no son directamente comparables con los de `entropy_coef = 0`.
- Los dos *checkpoints* de cubo con mano identificada corresponden a la iteración de renderizado del vídeo (20.250 y 21.250, no 24.999); sus versiones finales (retorno ~1.420 para ID-C y ~2.610 para IDC-C en las últimas 100 actualizaciones) no están en esta release.
- Las métricas de retención son simuladas (256 inicios compartidos, semilla 7, 10 s); no hay validación en la mano física en la información disponible.
- Licencia `other` sin términos detallados: es necesario consultar el archivo de licencia antes de cualquier uso comercial o redistribución.
- No hay datos de sesgos, alucinación ni cobertura idiomática porque no es un modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dexckpts/sharpa-inhand-rotation-baselines
- Repositorio de código: FAR-hands/craft, rama `rss-sim-to-real`, commit `41586350` o posterior (URL exacta no disponible en la información proporcionada)
- Vídeos de comparativa de la ronda 2: referenciados en la model card, URL no disponible en la información proporcionada
- No se han encontrado papers, blogs ni demos adicionales en la búsqueda web.
