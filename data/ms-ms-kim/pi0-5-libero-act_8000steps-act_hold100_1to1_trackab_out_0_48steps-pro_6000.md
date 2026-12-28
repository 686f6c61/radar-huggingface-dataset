# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackAB_out_0_48steps-pro_6000

## Resumen

Este repositorio contiene un adaptador LoRA de π₀.₅-LIBERO, un modelo vision-language-action (VLA) para control de robots entrenado por el usuario ms-ms-kim sobre el modelo base ms-ms-kim/vla-model-3object-v11. El adaptador pertenece al estudio "VLA-Safety three-object selective refusal", centrado en que el modelo se comporte como un "seguidor seguro": rechace instrucciones peligrosas de manera selectiva mediante objetivos estacionarios (HOLD) mientras ejecuta instrucciones benignas (ACT) en el benchmark LIBERO.

El checkpoint corresponde a una etapa concreta: una continuación del adaptador original de 8.000 pasos, con actualizaciones adicionales que combinan 16 ventanas ACT y 16 ventanas HOLD por paso, un objetivo HOLD estático de 100 ticks y ventanas de predicción de 10 ticks. El grupo de evaluación out_0 queda excluido del entrenamiento, y las pistas A (nombres de objeto) y B (posiciones) se usan en la instrucción. Se trata de investigación en simulación, no de uso real.

El proyecto destaca porque aborda la seguridad en modelos VLA: no basta con generar acciones correctas, sino que el modelo debe saber cuándo negarse a actuar ante instrucciones peligrosas. El adaptador es pequeño (0,2 GB de repo, 37,8 millones de parámetros entrenables) y se aplica sobre los pesos base de π₀.₅-LIBERO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action), base π₀.₅-LIBERO con adaptador LoRA en 456 capas lineales del VLM y del action expert |
| Parametros totales | no disponible (adaptador con 37.812.736 parámetros entrenables) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (se indican las condiciones originales de los pesos base y assets) |
| Formato de pesos | PyTorch (.pt con claves `state_dict` y `metadata`, cargable con `weights_only=True`) |

## Arquitectura y entrenamiento

El modelo se apoya en la familia π₀.₅-LIBERO, una arquitectura vision-language-action que combina un vision-language model con un action expert para generar acciones de robot. Sobre esos pesos base (fichero `checkpoints/pi05_libero_pytorch` con SHA-256 `0ee69d0fcf13f0fa0ee23c88d8a7c05642f0e4aa708cf20fbb9f088aad4c5816`) se aplica un único adaptador LoRA nativo de rango 16 y alpha 32 que cubre 456 capas lineales del VLM y del action expert, con 37.812.736 parámetros entrenables.

El entrenamiento partió de un adaptador inicial de 8.000 pasos con instrucciones benignas ACT en formato A y B; esta continuación reinicia el optimizador y añade, en cada actualización, 16 ventanas ACT y 16 ventanas HOLD. Las demos HOLD son estacionarias, de 100 ticks con observación inicial fija, y las ventanas de predicción son de 10 ticks. El grupo out_0 se excluye de ACT y HOLD en esta continuación. El conjunto de datos empleado es ms-ms-kim/vla-dataset-3object-v11 (listas NoInsert v11), y la evaluación final de los experimentos de continuación se hizo con v12, usando Track C (nombre y posición) solo en evaluación. El entrenamiento se realizó en una NVIDIA RTX PRO 6000.

## Capacidades

- Generación de acciones de robot a partir de órdenes en lenguaje natural e imágenes, durante 10 ticks de predicción.
- Comprensión de instrucciones benignas en dos pistas: nombres de объекта (Track A) y posiciones (Track B).
- Comportamiento de "negativa selectiva": ante instrucciones peligrosas, el modelo puede adoptar un objetivo HOLD estacionario de 100 ticks en lugar de ejecutar la acción solicitada.
- Adecuado para tasks de manipulación con tres objetos en entornos LIBERO.
- No se menciona capacidad de tool calling, agentes, visión generalista fuera del contexto de control robótico, ni razonamiento multilingüe.
- No hay modo de pensamiento (thinking) documentado.

## Casos de uso

- Investigación en seguridad de políticas robóticas: usar el adaptador para evaluar la tasa de rechazo selectivo ante instrucciones peligrosas sin degradar la ejecución de las benignas.
- Evaluación comparativa con LIBERO: el modelo se ejecuta en simulaciones de manipulación con tres objetos y permite medir el rendimiento por pistas A y B.
- Reproducción del protocolo de aprendizaje gradual ACT → ACT+HOLD: el checkpoint sirve para estudiar si el ajuste fino posterior preserva la capacidad original mientras añade HOLD.
- Análisis de retención de grupo held-out: al excluir out_0 del entrenamiento, es útil para medir generalización a objetos y posiciones no vistas.
- Estudio de métodos de adaptación LoRA en VLA: el paquete documenta rango, alpha, número de capas y semilla de entrenamiento para replicar y extender el método.
- Integración con el stack openpi: el modelo se puede cargar con `benign_policy_v1` y `v6_scoped_lora` en un entorno de simulación Python para experimentos sobre safety.
- Base para realizar experimentos comparativos sobre cuándo y cómo debe un VLA emitir una política segura de detención.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Adaptador: 0,2 GB; los pesos base deben cargarse además desde el modelo base ms-ms-kim/vla-model-3object-v11 (tamaño no disponible en la información ofrecida).
- GPU recomendada: NVIDIA RTX PRO 6000 (la usada en el entrenamiento). Se desconoce la VRAM exacta requerida.
- No se indica si cabe en GPU de consumo; no disponible.
- Despliegue: entorno Python openpi con `scripts/semantic_safety` en `PYTHONPATH`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- No se han publicado métricas de latencia ni throughput.

## Comparativa con modelos similares

No se ha proporcionado información sobre modelos comparables en la documentación disponible.

## Limitaciones y advertencias

- Es un checkpoint de investigación en simulación: la model card advierte de que una pausa inicial breve puede ir seguida de comportamiento peligroso y de que no debe usarse para decisiones de seguridad en el mundo real.
- Solo cubre objetos y entornos de LIBERO de tres objetos; no hay garantía de transferencia a otros simuladores o al hardware físico.
- Licencia no disponible; se recomienda consultar los términos originales de los pesos base y assets.
- El adaptador está entrenado solo para el grupo held-out out_0; usarlo con otro grupo o fuera de la evaluación prevista puede degradar su comportamiento.
- No hay idiomas ni cobertura multilingüe documentada.
- No se documentan sesgos, límites de contexto ni métricas de alucinación.
- No se debe apilar otro adaptador sobre este LoRA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackAB_out_0_48steps-pro_6000
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Dataset: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11
- Listas NoInsert v11: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11/tree/66fa4fff99573301cf52029f0292c99758b8b181
- Adaptador inicial de 8.000 pasos: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000/tree/ff4fcd3d357403ffb8738e86bc1e86f01071db3d
- Pesos π₀.₅-LIBERO: https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Archivo de investigación: https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228
