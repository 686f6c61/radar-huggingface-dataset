# Myungkyu/rldx_robotwin_vanilla_b128_60k

## Resumen

rldx_robotwin_vanilla_b128_60k es un ajuste fino (fine-tuning) del modelo base RLWRLD/RLDX-1-PT, un modelo de visión-lenguaje-acción (VLA) orientado a robótica manipulativa. Lo publica el usuario Myungkyu como baseline "vanilla" para el leaderboard del benchmark RoboTwin 2.0, empleando el conjunto de datos TianxingChen/RoboTwin2.0 en su configuración de co-entrenamiento (50 tareas x 50 episodios demo_clean, robot Aloha-AgileX, exportación oficial de LeRobot).

El modelo recibe como entrada tres vistas de cámara (cabeza y muñecas izquierda y derecha), un vector de estado articular de 14 dimensiones y la instrucción de la tarea en lenguaje natural, y produce como salida 14 objetivos articulares absolutos. Con 6.912.896.320 parámetros (unos 6,9 mil millones) y un repositorio de 13,8 GB en formato safetensors, se trata de un VLA de tamano medio disenado para control robótico de extremo a extremo.

Su relevancia es acotada pero clara: sirve como referencia reproducible para comparar variantes sobre el mismo backbone RLDX-1-PT en RoboTwin 2.0. No es un modelo de propósito general ni un asistente conversacional; es un checkpoint de investigación para evaluar políticas de manipulación. La licencia no está declarada en la información disponible, lo que limita su uso comercial sin aclaración previa del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RLDX-1-PT (VLA, visión-lenguaje-acción); video length 4 / stride 2, tres vistas de cámara, horizonte de acción 50 |
| Parametros totales | 6.912.896.320 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin variantes GGUF/INT8 declaradas) |
| Idiomas soportados | no disponible (las instrucciones de tarea se proporcionan en lenguaje natural, idioma no declarado) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | RLWRLD/RLDX-1-PT |
| Dataset de ajuste | TianxingChen/RoboTwin2.0 |
| Entradas | imágenes cabeza + muñeca izquierda + muñeca derecha, estado articular 14-d, instrucción de tarea |
| Salidas | 14 objetivos articulares absolutos |
| Checkpoint | paso 60000, batch 128 (sin estado del optimizador) |
| Repositorio | 13,8 GB |

## Arquitectura y entrenamiento

El modelo parte del backbone RLDX-1-PT, un VLA que procesa secuencias de vídeo cortas (longitud 4 con stride 2) junto con tres flujos de imagen de cámaras (cabeza y ambas muñecas), el estado articular y la instrucción textual de la tarea. La cabeza de acción predice un horizonte de 50 pasos de 14 dimensiones absolutas, lo que permite ejecutar políticas con planificación temporal relativamente larga frente a enfoques paso a paso.

El ajuste fino se realizó sobre RoboTwin 2.0 en configuración de co-entrenamiento: 50 tareas con 50 episodios demo_clean cada una, robot Aloha-AgileX y exportación oficial de LeRobot. El entrenamiento usó batch 128 durante 60000 pasos con el código RLWRLD/RLDX en la revisión myungkyu/jitter-patch 21f674b4. Se aplicaron dos técnicas destacadas: enmascaramiento de ruido por dimensión de relleno (action_noise_mask_dim=14) y dropout de estado con probabilidad 0,5, orientadas a robustecer la política frente a dimensiones no informativas y a evitar dependencia excesiva del estado observado. No se documentan en la información disponible detalles sobre número de tokens de entrenamiento del backbone, composición completa del dataset ni etapas de RLHF/DPO.

## Capacidades

- Control robótico manipulativo de extremo a extremo: genera 14 objetivos articulares absolutos a partir de imágenes y estado.
- Percepción multi-cámara: integra vista de cabeza y dos vistas de muñeca para razonamiento espacial cercano al efector.
- Condicionamiento por instrucción en lenguaje natural: la política se guía por la descripción textual de la tarea.
- Planificación de horizonte de acción de 50 pasos, útil para secuencias de manipulación con varias fases.
- Ejecución sobre robot Aloha-AgileX según la configuración de RoboTwin 2.0.
- Robustez entrenada mediante dropout de estado (0,5) y enmascaramiento de ruido por dimensión.
- Tool calling / function calling: no disponible.
- Soporte de agentes multi-paso en sentido conversacional: no disponible (el modelo no es un LLM de propósito general).
- Capacidades multilingües: no disponibles.
- Modo thinking, visión general, audio: no disponibles.

## Casos de uso

- Baseline de referencia en RoboTwin 2.0: se usa para fijar el punto de partida contra el que medir variantes de ajuste fino sobre RLDX-1-PT, gracias a su configuración estandarizada (50 tareas, 50 episodios, Aloha-AgileX).
- Investigación en políticas VLA: permite estudiar el efecto del dropout de estado y del enmascaramiento de ruido por dimensión comparando checkpoints del mismo backbone.
- Manipulación bimanual en simulación: el horizonte de acción de 50 y las tres cámaras lo hacen adecuado para tareas que requieren coordinación de ambos brazos con realimentación visual.
- Replicación de experimentos: al referenciar backbone y tokenizer por hub id y documentar el commit del código, facilita la reproducción de resultados en entornos de investigación.
- Evaluación de robustez ante estado parcial: el dropout de estado 0,5 permite analizar el comportamiento cuando la observación propioceptiva es incompleta o ruidosa.
- Transferencia a entornos reales como paso posterior: sirve de punto de partida para ajustes con datos reales sobre el mismo backbone antes de desplegar en un Aloha-AgileX físico.
- Docencia y prototipado en robótica: su tamano (6,9 mil millones de parámetros) y formato safetensors permiten montar pipelines de evaluación en laboratorio con recursos moderados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa por tamano (6,9 mil millones de parámetros), en FP16/BF16 se requerirían del orden de 14 GB solo para pesos, más memoria para activaciones y las tres vistas de imagen; en cuantizaciones de 8 bits bajaría a unos 7-8 GB, pero no se publican variantes cuantizadas.
- GPU recomendadas: no disponible. Por tamano, GPU de datacenter como A100 o H100 son adecuadas; una RTX 4090 (24 GB) podría alojar los pesos en precisión media, aunque el margen para activaciones y procesamiento multi-cámara es ajustado.
- Cabe en GPU de consumo: probablemente en RTX 4090 y modelos con 24 GB o más, sin confirmación oficial.
- Opciones de despliegue: no se documentan en la información disponible; el repositorio solo incluye pesos safetensors. No hay variantes GGUF ni integraciones declaradas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rldx_robotwin_vanilla_b128_60k | 6,9 mil M | no disponible | VLA para RoboTwin 2.0 (baseline) | no disponible | Hugging Face, safetensors |
| RLWRLD/RLDX-1-PT | no disponible | no disponible | VLA base (preentrenado) | no disponible | Hugging Face |
| Alternativas VLA de la misma categoría (p. ej. OpenVLA, RT-2) | no disponible en la información proporcionada | no disponible | Manipulación robótica | varía | varía |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Licencia no declarada: no puede asumirse uso comercial sin confirmación del autor.
- Modelo de investigación acotado a RoboTwin 2.0: no es un asistente general ni un LLM conversacional; su uso fuera de manipulación robótica no está soportado.
- Sesgos: no documentados, pero el entrenamiento con 50 tareas y 50 episodios por tarea limita la diversidad de escenarios y puede inducir sobreajuste a las condiciones de simulación.
- Riesgo de alucinación de acciones: como política generativa, puede producir trayectorias no válidas ante estados o instrucciones fuera de distribución.
- Idiomas: no se declara qué idioma aceptan las instrucciones de tarea; conviene validar el idioma de los datos de entrenamiento antes de usarlo en producción.
- Checkpoint sin estado del optimizador: no es reanudable para continuar el entrenamiento tal cual; solo sirve para inferencia o como inicialización.
- Dependencia de la configuración de robot: las salidas de 14 dimensiones asumen el robot Aloha-AgileX; otro hardware requeriría reajuste.
- Sin variantes cuantizadas ni pipelines de despliegue documentados: la integración en producción exige trabajo adicional de ingeniería.
- Repositorio de 13,8 GB: requiere almacenamiento y ancho de banda considerables para descarga y evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/Myungkyu/rldx_robotwin_vanilla_b128_60k
- Modelo base: https://huggingface.co/RLWRLD/RLDX-1-PT
- Dataset RoboTwin 2.0: https://huggingface.co/datasets/TianxingChen/RoboTwin2.0
- Código RLWRLD/RLDX (referenciado en la model card): no disponible como enlace directo en la información proporcionada
- Paper, blog o demo oficiales: no disponibles en la información proporcionada
