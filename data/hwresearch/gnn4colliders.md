# HWresearch/GNN4Colliders

## Resumen

GNN4Colliders es un modelo fundacional para clasificación de eventos en física de altas energías, desarrollado por Joshua Ho, Ryan Roberts, Shuo Han y Haichen Wang (Department of Physics, University of California, Berkeley, y Physics Division, Lawrence Berkeley National Laboratory). Se trata de una red neuronal de grafos (GNN) entrenada sobre 120 millones de eventos simulados de colisiones protón-protón que cubren 12 procesos físicos distintos, con el objetivo de aprender una representación general y robusta de los datos de colisión.

El modelo aborda un problema estructural en física de partículas: el paradigma habitual de entrenar un modelo desde cero para cada aplicación concreta exige experiencia especializada, recursos de cómputo considerables y volúmenes de datos que a menudo son limitados. GNN4Colliders propone el enfoque de modelo fundacional: preentrenar con tareas de clasificación multiclase y multietiqueta exigentes y después ajustar finamente para tareas específicas, lo que reduce el coste computacional y mejora el rendimiento, especialmente cuando hay pocos datos de entrenamiento.

La relevancia del trabajo radica en su evaluación sobre siete tareas de clasificación de eventos, incluyendo procesos de nueva física no vistos durante el preentrenamiento y datos abiertos de ATLAS, lo que demuestra generalización entre distintos marcos de simulación (simulación rápida Delphes frente a simulación completa del detector ATLAS). Además, el análisis mediante Centered Kernel Alignment revela que el ajuste fino preserva los codificadores de propósito general mientras diverge sustancialmente en las capas intermedias de procesamiento del grafo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de grafos (GNN) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a datos de eventos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | no disponible (librería gnn4colliders, PyTorch) |

## Arquitectura y entrenamiento

El modelo se construye sobre una arquitectura de red neuronal de grafos implementada en PyTorch, con representación de los eventos de colisión como grafos. El preentrenamiento se realizó sobre 120 millones de eventos simulados de colisiones protón-protón generados con el simulador rápido Delphes, abarcando 12 procesos físicos distintos, mediante tareas de clasificación multiclase y multietiqueta diseñadas para forzar el aprendizaje de representaciones generales y robustas.

El trabajo incluye un análisis de similitud de representaciones basado en Centered Kernel Alignment (CKA) para investigar los mecanismos subyacentes a las mejoras de rendimiento. Este análisis muestra que, tras el ajuste fino, las representaciones de la etapa de codificador permanecen similares a las del modelo base, mientras que las capas intermedias de procesamiento del grafo divergen de forma sustancial: el ajuste fino conserva los codificadores de propósito general pero desarrolla rutas de paso de mensajes fundamentalmente distintas para alcanzar un rendimiento superior en la tarea. No se especifican en la información disponible el número de tokens de entrenamiento (no aplica), la composición detallada del dataset más allá de los 12 procesos, ni si se emplearon técnicas de RLHF o DPO (no procede en este dominio).

## Capacidades

- Clasificación de eventos de colisiones protón-protón como tarea principal, tanto multiclase como multietiqueta.
- Representación general de datos de colisión aprendida por preentrenamiento, reutilizable mediante ajuste fino.
- Generalización a procesos de nueva física no vistos durante el preentrenamiento.
- Generalización entre marcos de simulación: de simulación rápida Delphes a simulación completa del detector ATLAS.
- Rendimiento mejorado en escenarios de pocos datos de entrenamiento tras el ajuste fino.
- Eficiencia computacional en el ajuste fino frente a entrenamiento desde cero.
- No dispone de tool calling, capacidades de agente, multilingües ni modos de razonamiento tipo thinking: no es un modelo de lenguaje.

## Casos de uso

- Clasificación de señales de nueva física: ajuste fino del modelo preentrenado sobre búsquedas concretas para separar señal de fondo cuando los datos simulados disponibles son escasos, aprovechando la representación aprendida con 120 millones de eventos.
- Análisis sobre datos abiertos de ATLAS: aplicación del modelo a datos reales de ATLAS para validar su transferibilidad desde simulación rápida Delphes a simulación completa del detector.
- Filtrado y triggering offline: uso de la clasificación de eventos como etapa de selección en análisis de física, reduciendo el volumen de eventos a procesar en etapas posteriores.
- Estudios de etiquetado multietiqueta: clasificación simultánea de eventos con múltiples procesos presentes, útil en finales con topologías solapadas.
- Reducción de coste computacional en grupos de investigación: sustitución del entrenamiento desde cero por ajuste fino, con el consiguiente ahorro de recursos de cómputo y de estudios de validación.
- Investigación metodológica sobre modelos fundacionales en HEP: base para estudios de similitud de representaciones (CKA) y para comparar estrategias de preentrenamiento a nivel de evento frente a enfoques a nivel de jet.
- Prototipado rápido en nuevas búsquedas: evaluación de un modelo preentrenado como línea base antes de invertir en arquitecturas específicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información disponible. La model card indica que el rendimiento se evalúa sobre siete tareas de clasificación de eventos (incluyendo procesos de nueva física y datos abiertos de ATLAS) y que el ajuste fino mejora la precisión y la eficiencia computacional frente al entrenamiento desde cero, pero no se proporcionan cifras concretas en el material disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del repositorio es de 0,2 GB, lo que sugiere un modelo de pequeña huella, pero no se confirma el número de parámetros).
- GPU recomendadas: no disponible; al ser un modelo PyTorch de GNN, se puede ejecutar en GPU convencionales, pero no se especifican modelos concretos (A100, H100, RTX 4090).
- Compatibilidad con GPU de consumo: probable dada la huella del repositorio, si bien no está confirmada en la información disponible.
- Opciones de despliegue: librería propia gnn4colliders sobre PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de grafos).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Enfoque | Nivel de datos | Preentrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GNN4Colliders | GNN, clasificación de eventos | Evento completo | 120 M eventos, 12 procesos | MIT | Hugging Face |
| MPM (Leigh et al. 2024) | Masked modeling | A nivel de jet | No disponible | no disponible | no disponible |
| OmniJet-α (Birk et al. 2024) | Generación autorregresiva | A nivel de jet | No disponible | no disponible | no disponible |
| OmniLearn (Mikuni y Nachman 2024) | Generalización cruzada entre detectores y tareas | A nivel de jet | No disponible | no disponible | no disponible |

La diferencia principal frente a estos trabajos es que GNN4Colliders opera a nivel de evento completo, mientras que la mayoría de los modelos fundacionales previos en HEP se centran en jets individuales. No se dispone de cifras comparativas de rendimiento en la información proporcionada.

## Limitaciones y advertencias

- El modelo se entrena con eventos simulados (Delphes); su transferencia a datos reales se demuestra parcialmente con ATLAS Open Data, pero requiere validación específica por tarea.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni capacidades multilingües.
- No se dispone de información sobre sesgos del dataset ni sobre el riesgo de alucinación en el sentido habitual; el riesgo análogo es la clasificación errónea de eventos con topologías fuera de la distribución de entrenamiento.
- La información sobre el número de parámetros, contexto y cuantización no está disponible, lo que dificulta planificar el despliegue en producción.
- Aunque la licencia es MIT, conviene verificar las condiciones de uso de los datos de ATLAS Open Data y de Delphes en aplicaciones derivadas.
- El análisis de rendimiento publicado se limita a las siete tareas descritas; no hay garantías de generalización a otros experimentos o procesos no evaluados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la comunidad de validación es aún muy reducida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HWresearch/GNN4Colliders
- Dataset Delphes: https://huggingface.co/datasets/HWresearch/Delphes
- Paper de referencia principal (arXiv:2410.22421): https://arxiv.org/abs/2410.22421
- Referencias citadas en la model card: arXiv:1607.06450, arXiv:1806.01261, arXiv:1810.04805, arXiv:2401.13537, arXiv:2403.07066, arXiv:2402.10239, arXiv:2412.05333, arXiv:1905.00414, arXiv:2409.12589, arXiv:2404.16091, arXiv:2303.08774, arXiv:1912.01703, arXiv:2307.01952, arXiv:2112.10752, arXiv:2401.13536, arXiv:1909.01315, arXiv:2412.07867, arXiv:1411.1792, arXiv:2404.08001
