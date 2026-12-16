# humanoid-benchmark/fm-dit

## Resumen

FM-DiT es una familia de checkpoints de política robótica basados en un Diffusion Transformer con flow matching, publicados en el repositorio de Hugging Face `humanoid-benchmark/fm-dit`. El modelo se entrena para imitación (imitation learning) sobre tareas del Humanoid Benchmark con el robot humanoide Unitree G1, tomando como entrada el estado de 44 dimensiones del robot junto con dos vistas RGB (`ego_view` y `chest`) y produciendo secuencias de 16 acciones de dimensión 76 (64 valores de tokens de movimiento SONIC y 6 valores medidos por cada mano INSPIRE).

La arquitectura combina un codificador visual ResNet18 inicializado con pesos de ImageNet y un backbone de acciones DiT con AdaLN (dimensión oculta 384, 4 capas, 8 cabezas de atención) que genera acciones mediante muestreo de punto medio con 10 pasos. El repositorio ocupa 14,9 GB e incluye checkpoints para varias tareas (A17, A18, A20 y B7), con estados de reanudación, configuraciones, estadísticas de normalización y snapshots del código de inferencia.

Su relevancia es acotada pero técnica: sirve como referencia reproducible de un baseline de flow-matching para control de humanoides, con resultados cerrados publicados (por ejemplo, 0/50 en la tarea B7 frente a 2/50 de ACT en el mismo protocolo). No es un modelo de lenguaje ni un modelo multimodal general: es un policy checkpoint específico de robótica.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet18 (encoder visual) + AdaLN DiT (backbone de acciones), flow matching |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de horizonte fijo: 16 acciones por inferencia) |
| Tipos de cuantizacion | no disponible (pesos en `model.pt`, bf16 en entrenamiento) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`model.pt`), con `config.json` y `protocol.json` por checkpoint |

## Arquitectura y entrenamiento

El modelo sigue un esquema de política visuomotora: un ResNet18 preentrenado en ImageNet procesa las imágenes `ego_view` y `chest` redimensionadas a 168 x 224, y un Diffusion Transformer con modulación AdaLN (hidden 384, 4 capas, 8 cabezas) genera la acción condicionada por el estado del robot (44 dimensiones) y la instrucción de tarea. La generación usa flow matching con 10 pasos de muestreo de punto medio. La salida son 16 acciones de dimensión 76.

El entrenamiento se realiza con el script `evaluation/baselines/train.py --policy fm_dit` del Humanoid Benchmark (commit `028df1bb`), con aumento de datos `hb-aug-v2-20261109`, AdamW (lr 1e-4, betas 0.95/0.999, weight decay 1e-6), warm-up lineal de 500 pasos y decaimiento coseno hasta 4.000 pasos, autocast bf16 y pesos EMA. El ResNet18 se ajusta fino a 0,1x la tasa de aprendizaje con BatchNorm congelado. En el caso B7 se entrenó sobre 107 episodios (83.660 frames, ~24,5 épocas) en una RTX 4090D con batch 512, semilla 0 y sin episodios de validación. La pérdida final de flow matching fue 0,108 y el MSE offline normalizado sobre 256 frames de entrenamiento bajó de 0,0712 (paso 500) a 0,0240 (paso 4.000).

## Capacidades

- Generación de acciones robóticas de 16 pasos y dimensión 76 para el robot Unitree G1.
- Control visuomotor a partir de dos vistas RGB (`ego_view`, `chest`) y estado proprioceptivo de 44 dimensiones.
- Ejecución de tareas de manipulación específicas: transferencia de cesta (A20), verter agua (A18), desenroscar botella (A17) y recoger ropa negra hacia el cesto (B7).
- Política entrenada por imitación (behavior cloning con flow matching), no por refuerzo.
- Soporte de reanudación de entrenamiento mediante `train_state.pt` (pesos crudos, AdamW, scheduler, EMA, paso y configuración).
- Verificación de integridad mediante `SHA256SUMS` y `protocol.json` por checkpoint.
- No dispone de tool calling, razonamiento multi-paso simbólico, capacidades multilingües ni modo de pensamiento.

## Casos de uso

- Evaluación reproducible de baselines de imitación en humanoides: los checkpoints permiten comparar flow-matching DiT frente a ACT u otras políticas bajo el mismo protocolo (`b7_black_v1`, 50 arranques no vistos, semillas 700000-700049), lo que facilita estudios comparativos en robótica.
- Investigación en flow matching aplicado a control: el código y las configuraciones permiten analizar el efecto del número de pasos de muestreo (10 en la configuración publicada) y de la modulación AdaLN sobre la calidad de la acción.
- Reentrenamiento y ajuste fino sobre nuevas tareas: el formato `hb_baselines/1` y el estado de reanudación permiten continuar el entrenamiento desde el paso 4.000 con nuevos datos o hiperparámetros.
- Desarrollo de pipelines de inferencia para el robot Unitree G1: la clase `BaselinePolicy` con `policy='fm_dit'` y `robot='g1'` carga el checkpoint y devuelve acciones listas para el controlador, con normalización embebida en los pesos.
- Auditoría de integridad de modelos: los ficheros `SHA256SUMS` y `protocol.json` permiten verificar que los pesos desplegados coinciden con los publicados antes de ejecutarlos en un robot real.
- Análisis de fallos en manipulación de ropa: los resultados cerrados publicados (0/50 en B7, con el robot deteniéndose a ~0,9 m del perchero) sirven como caso de estudio de limitaciones de políticas visuomotoras en tareas de largo horizonte.
- Integración en entornos de simulación Newton: el protocolo de evaluación `debug/newton/b7_policy_eval.py` permite reproducir los resultados cerrados en el simulador antes de transferir a hardware.

## Benchmarks y rendimiento

| Tarea | Checkpoint | Métrica | Resultado |
|---|---|---|---|
| B7 black clothes to hamper | `b7-black-clothes-hamper/b512/step-004000` | Éxito cerrado (50 arranques, 45 s) | 0/50 |
| B7 black clothes to hamper | ACT (batch 256, 8.000 pasos) | Éxito cerrado (mismo protocolo) | 2/50 |
| B7 black clothes to hamper | FM-DiT | Pérdida flow matching final | 0,108 |
| B7 black clothes to hamper | FM-DiT | MSE offline normalizado (paso 500 / 2.000 / 4.000) | 0,0712 / 0,0267 / 0,0240 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; no aplican a un modelo de robótica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El checkpoint se carga en CPU según el ejemplo de la model card (`device='cpu'`), lo que sugiere que la inferencia cabe en memoria de sistema sin GPU dedicada.
- GPU recomendadas: el entrenamiento se realizó en una RTX 4090D con batch 512; no se especifican requisitos mínimos de GPU para inferencia.
- Cabe en GPU de consumo: sí, el entrenamiento completo cupo en una RTX 4090D; la inferencia con ResNet18 + DiT de 4 capas y hidden 384 es ligera.
- Opciones de despliegue: carga mediante `BaselinePolicy` del paquete `code/hb_baselines_v1` (PyTorch); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un policy checkpoint).
- Latencia y throughput: no disponibles. La inferencia usa 10 pasos de muestreo de punto medio por cada bloque de 16 acciones.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Rendimiento (B7) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FM-DiT (este) | ResNet18 + AdaLN DiT, flow matching | no disponible | no disponible | 0/50 | no disponible | Hugging Face (`humanoid-benchmark/fm-dit`) |
| ACT (baseline) | Transformer de imitación (Action Chunking) | no disponible | no disponible | 2/50 | no disponible | Código del Humanoid Benchmark |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento cerrado bajo en la tarea B7: 0/50 en 50 arranques no vistos; el robot se detiene a ~0,9 m del perchero y no toca la prenda.
- Las métricas offline de `config.json` se calculan sobre frames de entrenamiento, no sobre datos retenidos ni sobre éxito cerrado; no deben interpretarse como tasas de éxito.
- El entrenamiento de B7 no usó episodios de validación (no held-out), lo que limita la estimación de generalización.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución de los pesos.
- Modelo específico del robot Unitree G1 con manos INSPIRE y del contrato `g1_sonic_dfx6`; no es transferible directamente a otras plataformas sin reentrenamiento.
- La reanudación desde el layout publicado no fue probada según la propia model card.
- Sin capacidades lingüísticas, de razonamiento simbólico ni de tool calling; el alcance es exclusivamente control visuomotor por imitación.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/humanoid-benchmark/fm-dit
- Checkpoint B7: https://huggingface.co/humanoid-benchmark/fm-dit/tree/main/b7-black-clothes-hamper/b512
- Checkpoint A20: https://huggingface.co/humanoid-benchmark/fm-dit/tree/main/a20-basket-transfer/b512-trimv2/step-004000
- Checkpoint A18: https://huggingface.co/humanoid-benchmark/fm-dit/tree/main/a18-pour-water/b512/step-004000
- Checkpoint A17: https://huggingface.co/humanoid-benchmark/fm-dit/tree/main/a17-unscrew-bottle/b512/step-004000
- Dataset B7: https://huggingface.co/datasets/humanoid-benchmark/b7-black-clothes-hamper
- Dataset A20: https://huggingface.co/datasets/humanoid-benchmark/a20-basket-transfer-pre-reach-trim-expert-v2
- Dataset A18: https://huggingface.co/datasets/humanoid-benchmark/a18-pour-water-expert-v1
- Dataset A17: https://huggingface.co/datasets/humanoid-benchmark/a17-unscrew-bottle-expert-v1
