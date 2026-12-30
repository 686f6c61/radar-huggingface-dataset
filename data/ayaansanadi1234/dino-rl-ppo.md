# AyaanSanadi1234/dino-rl-ppo

## Resumen

`dino-rl-ppo` es un agente de aprendizaje por refuerzo entrenado con PPO (Proximal Policy Optimization) mediante la librería Stable-Baselines3 para jugar al juego Chrome Dino. Lo mantiene el usuario AyaanSanadi1234 como registro automatizado de MLOps del proyecto open source dino-rl, que proporciona un motor headless en C++17 del juego para ejecutar y entrenar episodios sin interfaz gráfica.

El modelo no es un LLM: es una política neuronal Actor-Critic de dimensiones reducidas (24 entradas, dos capas ocultas de 64 neuronas y salidas de 3 acciones para el actor y 1 valor para el crítico). El repositorio publica checkpoints serializados de SB3, los pesos ligeros en formato NumPy y metadatos de cada generación entrenada.

Su relevancia es práctica: muestra un flujo completo de entrenamiento continuo con promoción automática de checkpoints, donde la generación 17 lidera con una puntuación media de 54510,0 y una desviación típica de 333,0 tras 300 000 pasos de entrenamiento. Es útil como referencia de un pipeline de RL reproducible más que como modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Actor-Critic MLP (24 → 64 → 64 → 3 actor; 24 → 64 → 64 → 1 crítico) |
| Parámetros totales | no disponible (arquitectura completamente conectada de dimensiones reducidas) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (agente RL sin ventana de contexto) |
| Tipos de cuantización | no disponible (no se publican versiones cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.zip` (checkpoint nativo de Stable-Baselines3) y `.npz` (pesos NumPy para inferencia ligera) |

## Arquitectura y entrenamiento

El agente sigue el patrón PPO Actor-Critic de Stable-Baselines3. La política Actor recibe un vector de estado de 24 dimensiones y produce 3 salidas de acción discretas a través de dos capas ocultas de 64 neuronas; la red Critic comparte la misma topología de entrada y ocultas pero emite un único valor escalar de estimación del valor. El entorno es el motor C++17 headless del repositorio dino-rl, que permite entrenar sin depender del navegador.

El entrenamiento se ejecuta en ciclos denominados generaciones: cada generación consume exactamente 300 000 pasos de entorno y varía hiperparámetros como el learning rate (0,0001 o 0,0003), el coeficiente de entropía (0,005 o 0,015) y la semilla. El repositorio incluye 17 generaciones registradas entre el 24 y el 29 de diciembre de 2026, con un mecanismo de promoción automática que solo reemplaza al campeón si mejora la puntuación media. Las generaciones 1 a 4 escalan rápidamente (de 140,0 a 650,0), mientras que de la 5 a la 17 la puntuación se estanca en 54510,0 con desviación de 333,0. El proyecto no publica detalles sobre tamaño de lote, número de épocas por actualización, clipping de PPO, normalización de observaciones ni recompensa configurada.

## Capacidades

- Control de políticas discretas en entornos de simulación: selecciona una de 3 acciones a partir de un vector de estado de 24 dimensiones.
- Inferencia con pesos NumPy: el archivo `champion.npz` permite desplegar el agente sin dependencias de SB3 ni PyTorch.
- Compatibilidad con el ecosistema Stable-Baselines3: el checkpoint `.zip` puede recargarse con `PPO.load()` para evaluar o continuar el entrenamiento.
- Proceso de MLOps reproducible: cada generación queda documentada con semilla, hiperparámetros, número de pasos, puntuación media, desviación típica y marca temporal de promoción.
- No soporta tool calling, agentes multi-paso, visión, audio, generación de texto, multilingüismo ni razonamiento simbólico: es un agente de RL específico del dominio Chrome Dino.

## Casos de uso

- Reproducción de pipelines de RL: reentrenar el agente con las semillas e hiperparámetros documentados en `history.json` para validar la reproducibilidad de la puntuación media de 54510,0.
- Integración en entornos de benchmarking: usar el motor C++17 headless y el agente PPO como referencia de un agente bien entrenado frente a políticas aleatorias o redes de menor tamaño.
- Aprendizaje y docencia de PPO: el tamaño reducido de la red (dos capas de 64 neuronas, 24 entradas) facilita inspeccionar pesos y activaciones en un laboratorio de RL.
- Servicio de inferencia ligero: desplegar `champion.npz` en un bucle de control que consuma observaciones de 24 dimensiones sin requerir GPU ni framework de deep learning.
- Registro de experimentos MLOps: incorporar el formato de `metadata.json` y `history.json` como plantilla para trackear generaciones con promoción condicional de checkpoints.
- Comparación de hiperparámetros: analizar las 17 generaciones publicadas para estudiar cómo las variaciones de learning rate (0,0001 frente a 0,0003) y del coeficiente de entropía (0,005 frente a 0,015) afectan a la convergencia del agente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es la puntuación del entorno Dino reportada por el autor en el registro de generaciones:

| Generación | Puntuación media | Desviación típica | Pasos | LR | Coef. entropía | Semilla |
|---|---|---|---|---|---|---|
| Gen 17 (campeón) | 54510,0 | 333,0 | 300 000 | 0,0003 | 0,015 | 1701 |
| Gen 16 | 54510,0 | 333,0 | 300 000 | 0,0001 | 0,015 | 1603 |
| Gen 5 | 54510,0 | 333,0 | 300 000 | 0,0003 | 0,005 | 502 |
| Gen 4 | 650,0 | 458,8 | 300 000 | 0,0003 | 0,015 | 401 |
| Gen 3 | 350,0 | 335,4 | 300 000 | 0,0003 | 0,005 | 302 |
| Gen 2 | 180,0 | 60,0 | 300 000 | 0,0001 | 0,005 | 204 |
| Gen 1 | 140,0 | 156,2 | 300 000 | 0,0003 | 0,015 | 101 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; para una red MLP de dos capas de 64 neuronas la inferencia cabe holgadamente en unos pocos MB de memoria de sistema o GPU.
- GPU recomendadas: no se publican; el entrenamiento con 300 000 pasos por generación es viable en CPU, y cualquier GPU consumer (RTX 3060 o superior) acelerará el muestreo de entorno si el motor C++17 lo admite.
- Viabilidad en GPU consumer: sí, con margen muy amplio, al ser una política de dimensiones mínimas.
- Opciones de despliegue: carga directa del checkpoint `.zip` con `stable_baselines3.PPO.load()`, o inferencia con el `.npz` mediante NumPy; no se documentan servidores como vLLM, TGI o llama.cpp, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han identificado modelos directamente comparables en la información disponible; el proyecto dino-rl publica únicamente sus propias generaciones (de la 1 a la 17) como referencia interna.

| Modelo | Arquitectura | Salida | Puntuación en su entorno | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dino-rl-ppo Gen 17 | Actor-Critic MLP 24→64→64→3/1 | 3 acciones discretas | 54510,0 (Dino) | MIT | Hugging Face, `.zip` y `.npz` |
| dino-rl-ppo Gen 4 | Actor-Critic MLP idéntico | 3 acciones discretas | 650,0 (Dino) | MIT | Mismo repositorio |
| dino-rl-ppo Gen 1 | Actor-Critic MLP idéntico | 3 acciones discretas | 140,0 (Dino) | MIT | Mismo repositorio |
| Otras alternativas de la categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el agente solo consume el vector de estado del entorno Dino y no procesa texto ni imágenes, por lo que los sesgos lingüísticos o visuales no son aplicables.
- Riesgo de sobreajuste al entorno: las puntuaciones de las generaciones 5 a 17 son idénticas (54510,0 con desviación 333,0) para hiperparámetros y semillas distintas, lo que sugiere una meseta o un límite del entorno y aconseja cautela antes de interpretar las mejoras.
- Alcance restringido: el modelo no generaliza fuera del entorno Chrome Dino; no es multilingüe, no es conversacional y no dispone de ventana de contexto.
- Restricciones de licencia: MIT permite uso comercial y modificación con atribución; no se mencionan restricciones adicionales en la información disponible.
- Caveats para producción: el sistema depende del motor C++17 de dino-rl para generar observaciones; sin ese entorno, los pesos no son utilizables. La única referencia de rendimiento procede del propio autor y no hay evaluación independiente ni suites de benchmark públicas.
- Detalles de entrenamiento incompletos: no se publican tamaños de lote, épocas, clipping de PPO, normalización de observaciones ni configuración de recompensa, lo que dificulta la reproducción exacta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AyaanSanadi1234/dino-rl-ppo
- Repositorio del proyecto dino-rl en GitHub: https://github.com/AyaanSanadi123/dino-rl
- Artículos, demos o documentación adicional: no disponible en la información proporcionada.
