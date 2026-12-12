# humanoid-benchmark/act

## Resumen

ACT (Action Chunking Transformer) es una política de imitación para control robótico de robots humanoides, publicada por el proyecto Humanoid Benchmark bajo el identificador `humanoid-benchmark/act`. El modelo implementa la arquitectura ACT original con un backbone visual ResNet18 y un componente CVAE, entrenado sobre demostraciones teleoperadas de tareas domésticas concretas (abrir nevera, cerrar armario, empujar un carro, verter agua, desenroscar un tapón, entre otras) para los robots Unitree G1 y H2.

El repositorio no contiene un único modelo, sino una colección de checkpoints organizados por tarea y por carpeta de época (`epoch-XXX`), cada uno autocontenido con pesos, configuración, estadísticas de normalización y `protocol.json`. Además, se publican runs más recientes con recetas de entrenamiento revisadas (batch 512, 4.000 pasos, EMA con decay 0.9999, autocast bf16) bajo el formato `hb_baselines/1`.

Es relevante ahora porque constituye una referencia reproducible de imitación visual-motora (visuomotor imitation learning) sobre robots humanoides de bajo coste relativo, con protocolos de aumento de datos estandarizados (Humanoid Benchmark augmentation v2, 15 efectos fotométricos/geométricos/sensoriales/iluminación) y adaptadores de inferencia incluidos en el propio repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Action Chunking Transformer (ACT) con backbone ResNet18 y CVAE |
| Parametros totales | no disponible (repo de 26,0 GB con múltiples checkpoints) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política visuomotora, no modelo de lenguaje); horizonte de acción de 16 pasos por chunk |
| Tipos de cuantizacion | no disponible (pesos en `model.pt` / safetensors según release; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (formato `hb_baselines/1`) y safetensors para releases `epoch-XXX` con loader Psi0 ACT |
| Entradas (G1) | estado 44-D (29 ángulos articulares + 6 + 6 valores medidos de manos + 3 gravedad proyectada); imágenes `ego_view` y `chest` a 168 x 224 |
| Entradas (H2) | estado 78-D (75 ángulos articulares + 3 gravedad proyectada); imágenes `head` y `chest` (A14 añade `wrist`) |
| Salidas | 16 acciones de dimensión 76 (64 tokens de movimiento SONIC + 6 valores medidos por mano INSPIRE) en el checkpoint A20 b512 |
| Demostraciones por tarea | 100 |
| Batch global | 696 (receta anterior) / 512 (recetas nuevas) |
| Pasos de entrenamiento | 4.000 (recetas nuevas) |

## Arquitectura y entrenamiento

ACT sigue el diseño original de Action Chunking Transformer: un transformer que predice chunks de acciones (16 pasos por defecto) condicionado en observaciones visuales y propioceptivas, con una cabeza CVAE que modela la variabilidad de las demostraciones humanas. El backbone visual es una ResNet18 inicializada con pesos ImageNet y afinada durante el entrenamiento. Cada cámara se introduce como una entrada de imagen independiente (excepto en Delta Flow y DiT4DiT, que concatenan vistas).

El entrenamiento utiliza 100 demostraciones por tarea. La receta nueva (A20 y B6, noviembre de 2026) emplea batch 512, 4.000 pasos de optimizador, AdamW con lr 1e-4, warm-up lineal de 200 pasos y decaimiento coseno, seed 0, EMA con decay 0.9999 y autocast bf16. Se aplica la especificación de aumento de datos Humanoid Benchmark v2 (15 efectos fotométricos, geométricos, sensoriales y de iluminación, uno de ellos amplificado a 1,5x por muestra) con el aumento de imagen propio del modelo desactivado, además de sesgo y ruido sobre la propiocepción (la receta anterior también aplicaba retardo y descarte de filas del historial de acciones). Los checkpoints nuevos excluyen estado de optimizador, scheduler, RNG y DeepSpeed; se incluyen registros de entrenamiento para reproducibilidad.

## Capacidades

- Control visuomotor de robots humanoides Unitree G1 (manos Inspire) y H2 (manos Sharpa).
- Ejecución de tareas domésticas específicas: abrir nevera, cerrar armario, empujar carro, transferir cesta, verter agua, desenroscar tapón, recoger y depositar objetos en pedalera, colgar/descolgar ropa.
- Predicción de chunks de 16 acciones con horizonte corto, adecuada para control reactivo a ~10-30 Hz según el bucle de control.
- Fusión de múltiples cámaras (ego + pecho, cabeza + pecho, con variante que añade muñeca).
- Integración de estado propioceptivo con gravedad proyectada y valores medidos de manos.
- Inferencia offline verificable (carga estricta en CPU, verificación SHA-256 de pesos).
- No soporta tool calling, agentes, razonamiento multi-paso, ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Investigación en imitación visuomotora: servir de baseline reproducible para comparar nuevas políticas (Diffusion Policy, GR00T, Psi0) sobre las mismas tareas y datos del Humanoid Benchmark.
- Manipulación doméstica en laboratorio: desplegar el checkpoint `a3-fridge-open` en un Unitree G1 para abrir una nevera como primitiva dentro de una cadena de tareas de servicio.
- Benchmarking de aumentos de datos: comparar la receta v2 (15 efectos) frente a la receta anterior con retardo/descarte, usando los checkpoints `epoch-010` y `epoch-020` como referencia.
- Evaluación de hardware humanoide: medir latencia y éxito cerrado en G1 y H2 con los mismos pesos para aislar el efecto del robot y de las manos (Inspire vs Sharpa).
- Docencia y formación: usar el adaptador `baselines.runtime.BaselinePolicy` y los `protocol.json` para que estudiantes reproduzcan la inferencia en CPU sin necesidad de GPU.
- Prototipado de tareas de manipulación fina: el checkpoint `a17-unscrew-bottle` (H2, manos Sharpa) permite estudiar agarres y rotaciones finas con dos cámaras.
- Verificación de pipelines de despliegue: los `SHA256SUMS` y la carga estricta en CPU permiten integrar los checkpoints en sistemas de CI que validen integridad antes de enviar a robot real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que las métricas offline de `config.json` se calculan sobre fotogramas de entrenamiento y no son tasas de éxito en bucle cerrado ni sobre conjuntos held-out.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del backbone (ResNet18 + transformer ACT) es esperable que quepa en GPUs consumer de 8-12 GB en fp16/bf16, aunque no se documenta.
- GPU recomendadas: no disponibles; el repositorio valida carga estricta en CPU, por lo que la inferencia es viable sin GPU.
- Cabe en GPU consumer: probablemente sí (RTX 3060/4060 en adelante), sin dato oficial.
- Opciones de despliegue: adaptador propio `code/hb_baselines_v1/baselines/runtime.py` (`BaselinePolicy`) para los checkpoints `hb_baselines/1`; loader Psi0 ACT para los `epoch-XXX`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplica a políticas robóticas).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / horizonte | Datos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ACT (este repo) | Transformer + CVAE, ResNet18 | no disponible | chunk de 16 acciones | 100 demos/tarea | no disponible | Hugging Face `humanoid-benchmark/act` |
| Diffusion Policy | Política de difusión | no disponible | horizonte de acción configurable | mismas tareas del benchmark | no disponible | referenciado en el benchmark |
| GR00T (NVIDIA) | Modelo fundacional robótico | no disponible | no disponible | datos B6 v5t7 | no disponible | checkpoints `b6-pedal-bin/b256` citados |
| Psi0 | Política de imitación | no disponible | no disponible | mismas tareas | no disponible | checkpoints `b6-pedal-bin/b512` citados |

La model card menciona explícitamente que los checkpoints GR00T y Psi0 se entrenaron sobre los mismos datos B6 v5t7, lo que permite comparación directa, pero no se aportan métricas numéricas en la información disponible.

## Limitaciones y advertencias

- Especialización por tarea: cada checkpoint está entrenado para una única tarea; no hay generalización zero-shot a tareas nuevas.
- Solo 100 demostraciones por tarea: cobertura limitada de variaciones de escena, iluminación y posiciones iniciales.
- Métricas offline no equivalen a éxito cerrado: `config.json` reporta error sobre fotogramas de entrenamiento, no tasas de éxito en bucle cerrado.
- Dependencia de la cámara y del robot exactos: G1 con manos Inspire y H2 con manos Sharpa; cambiar de robot o de montaje de cámara invalida los pesos.
- Sin información de licencia: no se puede asumir uso comercial; verificar antes de desplegar en producción.
- Riesgo de sobreajuste al operador y a la distribución de demostraciones; sesgos derivados de la receta de teleoperación no documentados.
- Estado de optimizador y RNG excluidos: no es posible reanudar entrenamiento exactamente desde los checkpoints nuevos.
- Repositorio de 26 GB: la descarga completa es costosa; conviene descargar solo la carpeta de la tarea de interés.
- No apto para tareas de lenguaje, razonamiento simbólico ni tool calling.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/humanoid-benchmark/act
- Checkpoint A20 b512: https://huggingface.co/humanoid-benchmark/act/tree/main/a20-basket-transfer/b512-trimv2/step-004000
- Checkpoint B6 b512: https://huggingface.co/humanoid-benchmark/act/tree/main/b6-pedal-bin/b512/step-004000
- Dataset A20 pre-reach trim v2: https://huggingface.co/datasets/humanoid-benchmark/a20-basket-transfer-pre-reach-trim-expert-v2
- Código de inferencia incluido: `code/hb_baselines_v1/` dentro del repositorio
- Paper original de ACT: no disponible en la información proporcionada
- Blog o demo oficial: no disponible en la información proporcionada
