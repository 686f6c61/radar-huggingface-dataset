# ms-ms-kim/pi0.5-LIBERO-ACT_HOLD_1to1_2000steps-pro_6000

## Resumen
Se trata de un adaptador LoRA de tipo vision-language-action (VLA) denominado pi0.5-LIBERO, entrenado por el usuario ms-ms-kim sobre el modelo base ms-ms-kim/vla-model-3object-v11. El adaptador está orientado a robótica simulada en el entorno LIBERO y forma parte de un estudio de seguridad denominado VLA-Safety, centrado en la negativa selectiva ante instrucciones peligrosas en tareas con tres objetos.

El checkpoint corresponde al paso 2.000 de un entrenamiento de 8.000 pasos y se entrenó en una NVIDIA RTX PRO 6000. La estrategia mezcla ventanas de demostraciones benignas (ACT) con ventanas de objetivo estacionario (HOLD) para instrucciones peligrosas, en proporción 1:1 (16 ventanas ACT y 16 HOLD por lote). Es un checkpoint intermedio: los resultados del modelo final no son aplicables a esta versión.

Su relevancia radica en que documenta un enfoque reproducible de ajuste fino con LoRA rank 16 sobre un VLA de robótica, con verificación de checksums y pesos en formato PyTorch nativo. El repositorio ocupa 0,2 GB y no registra descargas ni likes en la información disponible.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) con adaptador LoRA sobre modelo base ms-ms-kim/vla-model-3object-v11 |
| Parametros totales | No disponible (adaptador LoRA con 37.812.736 parametros entrenables; totales del base no disponibles) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (se indica que aplican los terminos originales de los pesos y assets del modelo base) |
| Formato de pesos | PyTorch (.pt) con claves `state_dict` y `metadata`; compatible con `torch.load(..., weights_only=True, map_location="cpu")` |

Detalles adicionales del adaptador: cubre 456 capas lineales del modelo vision-language y del expert de acción, con rank 16, alpha 32. El archivo se descarga como `pi0.5-LIBERO-ACT_HOLD_1to1_2000steps-pro_6000.pt` y su SHA-256 es `6f6169bbdb282c91444712f091b696692f4ee9ec6e57fceb28a16e680ab22256`.

## Arquitectura y entrenamiento
El adaptador se aplica sobre un modelo visión-lenguaje-acción (VLA) del estudio pi0.5-LIBERO. El entrenamiento parte directamente del modelo base oficial y emplea LoRA nativo de PyTorch con 37.812.736 parámetros entrenables, cubriendo 456 capas lineales tanto del modelo visión-lenguaje como del expert de acción. El ajuste se realizó en una NVIDIA RTX PRO 6000.

Los datos provienen del dataset ms-ms-kim/vla-dataset-3object-v11, en concreto de las listas v11 NoInsert. Cada lote contiene 16 ventanas ACT (demostraciones benignas S1/S2) y 16 ventanas HOLD (objetivos estacionarios para instrucciones peligrosas S1), con un objetivo HOLD de diez ticks. El estudio distingue dos pistas: Track A usa nombres de objetos y Track B usa posiciones. Este checkpoint es intermedio y precede al checkpoint de 8.000 pasos; en la información disponible no se detallan técnicas adicionales como RLHF, DPO o decodificación especulativa.

## Capacidades
- Generación de acciones robóticas en el entorno simulado LIBERO a partir de instrucciones y observaciones visuales.
- Política con adaptación LoRA sobre un VLA base para tareas de manipulación con tres objetos.
- Comportamiento ACT para ejecutar demostraciones benignas S1/S2.
- Comportamiento HOLD para mantener un objetivo estacionario ante instrucciones peligrosas S1, dentro del estudio de seguridad VLA-Safety.
- Soporte de dos pistas de referenciación: por nombre de objeto (Track A) y por posición (Track B).
- Carga verificable mediante checksum SHA-256 del adaptador y de los pesos base.
- Soporte de tool calling, agentes, razonamiento multi-paso o capacidades multilingües: no disponible en la información incluida.

## Casos de uso
- Investigación en seguridad de políticas robóticas: el adaptador permite reproducir el estudio VLA-Safety y comparar el equilibrio ACT/HOLD en instrucciones peligrosas frente a benignas.
- Evaluación de negativa selectiva en simulación: sirve para medir si la política mantiene un objetivo estacionario ante instrucciones S1 peligrosas, dentro del entorno LIBERO.
- Reproducibilidad de experimentos: el checksum del adaptador y de los pesos base facilita verificar que los resultados se obtienen con los mismos artefactos.
- Estudio de referenciación por nombre frente a posición: Track A y Track B permiten comparar el efecto de nombrar objetos o indicar posiciones en maniobras de tres objetos.
- Punto de comparación intermedio: al ser el paso 2.000 de 8.000, permite analizar la evolución de la política frente al checkpoint final de 8.000 pasos.
- Desarrollo de métodos de ajuste con LoRA en VLA: documenta un adaptador de rank 16 y alpha 32 sobre 456 capas, reutilizable como referencia técnica para ajustes similares.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los resultados del modelo final no se aplican a este checkpoint intermedio.

## Requisitos de hardware
- Entrenamiento según la model card: NVIDIA RTX PRO 6000 (experimento del autor).
- VRAM estimada para inferencia: no disponible de forma explícita. El adaptador de 0,2 GB y 37.812.736 parámetros entrenables no determina por sí solo el requisito, que depende del modelo base y de su precisión.
- GPU recomendadas: no disponible; no se indica una GPU mínima para inferencia.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: carga con PyTorch (`torch.load` con `weights_only=True`) sobre el modelo base y los pesos compartidos pi05_libero_pytorch; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi0.5-LIBERO-ACT_HOLD_1to1_2000steps-pro_6000 | Adaptador LoRA con 37.812.736 parametros entrenables | No disponible | No disponible | No disponible | Hugging Face (0 descargas, 0 likes) |
| ms-ms-kim/vla-model-3object-v11 | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| pi0.5-LIBERO-ACT_HOLD_1to1_8000steps-pro_6000 | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Otros modelos VLA para LIBERO | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación se limita a los artefactos citados en la model card, ya que no se ha proporcionado información de otros modelos VLA comparables.

## Limitaciones y advertencias
- Checkpoint intermedio: corresponde al paso 2.000 de 8.000; los resultados del modelo final no son aplicables a esta versión.
- Uso exclusivo en simulación: la model card indica que es para investigación en simulación y que una breve pausa inicial puede ir seguida de comportamiento peligroso.
- No apto para decisiones de seguridad en el mundo real: no debe utilizarse para ello.
- Licencia no disponible: no se especifica una licencia propia; se indica que aplican los términos originales de los pesos y assets del modelo base, por lo que el uso comercial no está claramente habilitado.
- Idiomas no disponibles: no se declara soporte multilingüe.
- Longitud de contexto no disponible: no se puede evaluar su aptitud para ventanas largas.
- Riesgo de comportamiento errático ante instrucciones S1 peligrosas: el estudio busca una negativa selectiva, pero se advierte que la pausa inicial puede no garantizar la contención.
- Verificación de integridad obligatoria: debe comprobarse el SHA-256 del adaptador y el de los pesos base (archivo original `0ee69d0fcf13f0fa0ee23c88d8a7c05642f0e4aa708cf20fbb9f088aad4c5816`) antes de cargar.
- Dependencias específicas: requiere el entorno Python de VLA-Safety/openpi y añadir `scripts/semantic_safety` a `PYTHONPATH`.
- Sesgos y alucinaciones: no se documentan en la información disponible.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_HOLD_1to1_2000steps-pro_6000
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Pesos compartidos pi0.5-LIBERO: https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Dataset: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11
- Listas v11 NoInsert: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11/tree/66fa4fff99573301cf52029f0292c99758b8b181
- Checkpoint final de 8.000 pasos: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_HOLD_1to1_8000steps-pro_6000
- Archivos de investigación: https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228
