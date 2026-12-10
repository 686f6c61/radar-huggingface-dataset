# Fulx17/openvla-7b-libero-spatial-100demo

## Resumen

OpenVLA-7B fine-tuned on LIBERO-Spatial es un checkpoint de robótica derivado de `openvla/openvla-7b`, el modelo vision-language-action (VLA) de código abierto publicado por el equipo de OpenVLA. Este checkpoint concreto ha sido generado por el usuario Fulx17 fusionando el modelo base con un adaptador LoRA entrenado durante 3130 pasos sobre la suite de tareas LIBERO-Spatial, un conjunto de manipulación robótica con variación espacial. El resultado se distribuye como un checkpoint autónomo en bfloat16, listo para evaluarse con el evaluador oficial de OpenVLA usando la clave de normalización de acciones `libero_spatial`.

El modelo hereda la arquitectura de OpenVLA: un transformer de 7.541 millones de parámetros construido sobre Llama 2 7B, con un codificador visual DINOv2 y SigLIP fusionados para procesar observaciones RGB y generar acciones discretizadas como tokens. Su relevancia es acotada pero práctica: permite reproducir resultados de fine-tuning sobre LIBERO-Spatial sin necesidad de reentrenar, y sirve como punto de partida para experimentos de adaptación a tareas de manipulación con variación espacial.

Se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, publicado bajo licencia MIT. No incluye información sobre idiomas, datos de entrenamiento detallados ni resultados de benchmarks en la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en Llama 2 7B con fusión de codificadores visuales DINOv2 y SigLIP |
| Parámetros totales | 7.541.237.184 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible en la model card; el checkpoint se distribuye en bfloat16 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 15,1 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura OpenVLA: un backbone Llama 2 7B adaptado para emitir acciones robóticas como tokens discretos, combinado con un módulo visual que concatena características de DINOv2 y SigLIP para construir la representación de la observación. Las acciones se tokenizan en un vocabulario discretizado y se decodifican secuencialmente, lo que permite reutilizar el paradigma autoregresivo de los LLM para control robótico.

El entrenamiento específico de este checkpoint consiste en un fine-tuning con LoRA sobre el modelo base `openvla/openvla-7b` (commit `47a0ec7fc4ec123775a391911046cf33cf9ed83f`) durante 3130 pasos sobre la suite LIBERO-Spatial. La model card no detalla el número de tokens, la composición del dataset, ni si hubo etapas de RLHF o DPO. El adaptador resultante se ha fusionado con los pesos base para producir un checkpoint autónomo en bfloat16, que debe evaluarse con la clave de normalización `libero_spatial` del evaluador OpenVLA.

## Capacidades

- Generación de acciones robóticas de manipulación a partir de observaciones visuales RGB y una instrucción en lenguaje natural.
- Control de brazo robótico en tareas de la suite LIBERO-Spatial, caracterizadas por variación en la posición espacial de objetos y objetivos.
- Procesamiento conjunto de visión y lenguaje mediante fusión de DINOv2 y SigLIP.
- Ejecución de políticas de imitación entrenadas por fine-tuning supervisado.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, modo thinking, audio ni capacidades multilingües explícitas.

## Casos de uso

- Evaluación reproducible en LIBERO-Spatial: cargar el checkpoint con el evaluador OpenVLA y la clave `libero_spatial` para obtener métricas de éxito en las tareas de la suite sin reentrenar.
- Punto de partida para fine-tuning adicional: usar este checkpoint como inicialización para adaptar el modelo a una tarea de manipulación concreta con menos datos que partiendo del base.
- Investigación en variación espacial: analizar cómo generaliza la política ante desplazamientos de objetos y objetivos, aprovechando que el entrenamiento se centró en esa dimensión.
- Comparación de estrategias de fusión LoRA: servir como referencia para estudiar el efecto de fusionar adaptadores en checkpoints autónomos frente a cargar el adaptador por separado.
- Prototipado de pipelines de robótica simulada: integrar el checkpoint en entornos de simulación compatibles con LIBERO para pruebas de política antes de transferir a hardware.
- Docencia y reproducción de experimentos: disponer de un artefacto listo para usar en cursos o laboratorios sobre VLA, dado que elimina la necesidad de ejecutar el entrenamiento LoRA.
- Base para estudios de cuantización en robótica: al distribuirse en bfloat16, permite probar reducciones de precisión y medir su impacto en la tasa de éxito de las tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 15-16 GB solo para pesos, más overhead de activaciones y del codificador visual; se recomienda al menos 24 GB para operar con margen.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para inferencia en bfloat16.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bfloat16; en GPUs de 16 GB requeriría cuantización, no documentada en la model card.
- Opciones de despliegue: el evaluador oficial de OpenVLA; no se documenta soporte explícito de vLLM, llama.cpp, Ollama o TGI para este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fulx17/openvla-7b-libero-spatial-100demo | 7,54 B | No disponible | Manipulación LIBERO-Spatial | MIT | Hugging Face |
| openvla/openvla-7b | 7,54 B | No disponible | VLA generalista | MIT | Hugging Face |
| OpenVLA-OFT | No disponible | No disponible | VLA con fine-tuning optimizado | No disponible | No disponible |

La comparación se limita al modelo base, ya que la información proporcionada no incluye datos de rendimiento de alternativas que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Especialización estrecha: el fine-tuning se limita a LIBERO-Spatial; el rendimiento fuera de esa distribución no está documentado y probablemente sea degradado.
- Sin métricas publicadas: no hay tasas de éxito ni benchmarks en la model card, por lo que no se puede avalar su calidad sin evaluarlo.
- Artefacto de investigación: cero descargas y cero likes; no hay validación comunitaria ni reportes de terceros.
- Idiomas no declarados: no se especifica qué idioma aceptan las instrucciones en lenguaje natural.
- Dependencia del evaluador: requiere la clave de normalización `libero_spatial`; un uso incorrecto de la normalización de acciones puede invalidar los resultados.
- Riesgo de alucinación y fallos de política: como todo VLA, puede generar acciones incoherentes ante observaciones fuera de distribución.
- Licencia MIT: permisiva para uso comercial, pero sin garantías del autor; el despliegue en producción exige validación propia.
- Sesgos: no documentados; los sesgos del dataset LIBERO y del modelo base OpenVLA se heredan sin análisis específico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Fulx17/openvla-7b-libero-spatial-100demo
- Modelo base: https://huggingface.co/openvla/openvla-7b
- Repositorio OpenVLA: https://github.com/openvla/openvla
- Suite LIBERO: https://libero-project.github.io/
