# Neeraj-889/laya-cartpole-recovery

## Resumen

`laya-cartpole-recovery` es un conjunto de pesos parciales derivado de Laya, un modelo de decisión de 421,3 millones de parámetros desarrollado por convaiinnovations, publicados por el usuario Neeraj-889 en Hugging Face. No se trata de un modelo independiente: contiene únicamente 75.278.337 parámetros (las últimas 4 capas del encoder, la normalización final, la cabeza de decisión y el scorer) y debe cargarse sobre la revisión `ed6524f5ce8961e6b8dbd25004fa9b8ac8e80ec5` del modelo base.

El ajuste se ha orientado a una tarea concreta de control: equilibrar el péndulo invertido de CartPole y recuperarse desde posiciones iniciales inclinadas (entre 8 y 20 grados), algo que no forma parte de la configuración estándar del entorno. El entrenamiento se realizó por imitación de una pequeña red PPO, no por optimización directa de recompensa, en seis rondas de 375 pasos cada una sobre estados generados por el propio Laya.

Su relevancia es acotada pero ilustrativa: muestra cómo un modelo de decisión de propósito general puede adaptarse mediante pesos parciales e imitación a una tarea de control clásica, con un coste de entrenamiento muy bajo. El repo ocupa 0,3 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de tipo transformer con cabeza de decisión y scorer; no se especifica más detalle de la arquitectura de Laya |
| Parametros totales | 421.293.830 en el modelo base; 75.278.337 en este conjunto de pesos parcial |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (según la instrucción de carga con `safetensors`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Laya (`convaiinnovations/laya`), de la que este repo solo aporta un subconjunto de pesos: las cuatro últimas capas del encoder, la normalización final, la cabeza de decisión y el scorer. El modelo base tiene 421.293.830 parámetros totales. No se dispone de información detallada sobre el número de capas totales, la dimensión del hidden state, la ventana de contexto ni la composición del dataset original de Laya.

El ajuste se realizó por imitación de una red PPO pequeña, no mediante aprendizaje por refuerzo con recompensa. Primero se entrenó sobre CartPole en su configuración normal y después durante seis rondas de 375 pasos sobre inicios inclinados, utilizando las posiciones alcanzadas por el propio Laya y copias espejadas. En CartPole inclinado se elimina el corte estándar de 12 grados, por lo que el entorno de evaluación no coincide con el CartPole canónico.

## Capacidades

- Control de CartPole en configuración estándar: equilibrio del péndulo invertido desde posiciones iniciales normales.
- Recuperación desde inicios inclinados de entre 8 y 20 grados en ambos sentidos.
- Toma de decisiones paso a paso mediante la cabeza de decisión y el scorer incluidos en los pesos parciales.
- No se documentan capacidades de generación de texto, código, matemáticas, visión, tool calling, agentes ni multilingüismo; el modelo está orientado exclusivamente a la tarea de control descrita.

## Casos de uso

- Evaluación de imitación en entornos de control: usar `play.py` para reproducir partidas de CartPole con el modelo cargado sobre Laya y medir la tasa de equilibrio en inicios normales e inclinados.
- Investigación sobre pesos parciales: estudiar cómo un subconjunto de capas (4 capas de encoder más cabezas) puede adaptar un modelo de decisión grande a una tarea nueva sin reentrenar el backbone completo.
- Banco de pruebas de robustez ante perturbaciones: emplear los inicios inclinados de 8 a 20 grados como test de recuperación frente a condiciones iniciales fuera de distribución.
- Prototipado de agentes de control con modelos de decisión: integrar la cabeza de decisión en un bucle de entorno tipo Gym para comparar políticas imitadas frente a políticas PPO.
- Docencia y demostraciones de imitación frente a RL: ilustrar las diferencias entre copiar una política PPO y optimizar recompensa, con un caso reproducible y de coste reducido.
- Línea base para experimentos de currículo: las seis rondas de 375 pasos sobre inicios inclinados sirven como referencia para diseñar currículos de entrenamiento incremental en tareas de control.

## Benchmarks y rendimiento

| Evaluación | Resultado |
|---|---|
| Juegos de comprobación tras la ronda 6 | 16 de 16 equilibrados (10 inicios inclinados de 8 a 20 grados y 6 normales) |
| Distancia media al centro al finalizar | 0,04 m |
| Inicios inclinados adicionales (8, 12, 15, 18 y 20 grados en ambos sentidos) | 9 de 10 equilibrados; fallo a -20 grados tras 80 movimientos, aunque supera -20,3 grados |
| Prueba final larga | No completada: sin ensayos con inicio en movimiento ni puntuación sobre 100 juegos normales |

Advertencia del autor: los 16 juegos de comprobación se usaron también para seleccionar qué ronda conservar, por lo que el resultado debe considerarse prometedor pero no probado. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 0,3 GB en disco y el modelo base completo tiene 421,3 millones de parámetros, lo que en fp32 supone aproximadamente 1,7 GB de pesos y en fp16 unos 0,85 GB.
- GPU recomendadas: no disponible; por tamaño, el modelo base completo cabe en cualquier GPU consumer con al menos 4 GB de VRAM en fp16.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060 o superiores, aunque el autor no lo confirma.
- Opciones de despliegue: el autor proporciona `play.py` con dependencias `laya`, `torch`, `safetensors`, `huggingface_hub` y `numpy`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| laya-cartpole-recovery | 75.278.337 (pesos parciales sobre 421.293.830 del base) | no disponible | 16/16 en comprobación; 9/10 en inicios inclinados adicionales | Apache 2.0 | Hugging Face |
| convaiinnovations/laya (base) | 421.293.830 | no disponible | no disponible para CartPole | Apache 2.0 | Hugging Face |
| Red PPO pequeña usada como profesor | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con otras alternativas de la misma categoría.

## Limitaciones y advertencias

- Los pesos son parciales y no cargan por sí solos: requieren el modelo base Laya en la revisión `ed6524f5ce8961e6b8dbd25004fa9b8ac8e80ec5`.
- Los 16 juegos de comprobación se emplearon para seleccionar la ronda final, por lo que la métrica está sesgada y no es una evaluación independiente.
- La prueba larga (100 juegos normales e inicios en movimiento) no se completó; el rendimiento en condiciones estándar de CartPole no está demostrado.
- El entorno de inicios inclinados elimina el corte de 12 grados del CartPole canónico, de modo que los resultados no son directamente comparables con benchmarks estándar del entorno.
- Se observa un fallo a -20 grados tras 80 movimientos, pese a superar -20,3 grados, lo que indica comportamiento no monótono cerca del límite.
- No hay información sobre sesgos, riesgo de alucinación ni comportamiento fuera de la tarea de control.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y este conjunto de pesos deben cumplir conjuntamente dicha licencia.
- El repositorio tiene 0 descargas y 0 likes, sin validación externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/Neeraj-889/laya-cartpole-recovery
- Modelo base Laya: https://huggingface.co/convaiinnovations/laya
- Revisión del modelo base: `ed6524f5ce8961e6b8dbd25004fa9b8ac8e80ec5`
