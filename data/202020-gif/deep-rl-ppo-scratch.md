# 202020-gif/deep-rl-ppo-scratch

## Resumen

`deep-rl-ppo-scratch` es un agente de reinforcement learning entrenado con el algoritmo PPO (Proximal Policy Optimization) con recorte (clipped) desde cero en PyTorch para el entorno LunarLander-v2 de Gymnasium (con extensión Box2D). Lo publica el usuario de Hugging Face `202020-gif` como parte de un curso de deep RL, con el objetivo de servir como artefacto reproducible de un entrenamiento completo de PPO y no como modelo de lenguajes.

El repositorio contiene únicamente el checkpoint del actor (`lunar_long.pt`) más los datos de evaluación en `returns.csv`, con un tamaño de repo de 0,0 GB. El autor documenta el entrenamiento sobre 360.448 transiciones y reporta una recompensa media de 256,01826979 ± 39,18455368 sobre 50 episodios registrados, cálculo que se apoya en las observaciones crudas recogidas en el CSV. No se especifica la arquitectura completa de la red, el número de parámetros ni la licencia.

Su relevancia es didáctica y metodológica: constituye un ejemplo horizontal de cómo divulgar un entrenamiento PPO junto con instrucciones de carga en PyTorch y métricas autocontenidas, aunque carece de documentación suficiente para un uso fuera del entorno de evaluación del curso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de actor (no se especifica si MLP u otra; `network(4)` sugiere entrada de 4 dimensiones o 4 salidas de acción) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entorno de estado continuo) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch `.pt` en precisión nativa) |
| Idiomas soportados | no disponibles (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`lunar_long.pt`), cargable con `torch.load(..., weights_only=True)` |
| Entorno | LunarLander-v2 (Gymnasium 0.29.1 + Box2D) |
| Algoritmo | PPO con recorte (clipped), entrenado desde cero |
| Transiciones de entrenamiento | 360.448 |

## Arquitectura y entrenamiento

Según la model card, el modelo es un actor entrenado mediante PPO con recorte sobre LunarLander-v2, partiendo de inicialización aleatoria ("trained from scratch"). La carga se realiza importando `network` y definiendo `actor = network(4)`, tras lo cual se carga el estado con `torch.load("lunar_long.pt", weights_only=True)` y se invoca `evaluate(actor, 50, 82000)`. La acción greedy es el índice del logit de mayor valor. No se describe el número de capas, la dimensión de las capas ocultas, el tamaño del buffer de rollouts, los hiperparámetros de PPO (gamma, lambda, epsilon de recorte, coeficientes de entropía y valor) ni si hubo otros componentes como critic, red target o normalización de observaciones.

La única cifra de entrenamiento documentada es el volumen total de 360.448 transiciones. La evaluación se realiza sobre 50 episodios registrados, cuyos retornos individuales se almacenan en `returns.csv`. El autor indica explícitamente que las mediciones son autoinformadas y que, sustrayendo la desviación estándar de la media, el suelo estimado de recompensa se sitúa en 216,833716. No se documenta uso de RLHF, DPO, decodificación especulativa, atención lineal ni ninguna otra innovación técnica.

## Capacidades

- Control de un agente en el entorno LunarLander-v2 de Gymnasium, seleccionando acciones discretas a partir de las observaciones del entorno (acción greedy como argmax de los logits del actor).
- Inferencia determinista del actor mediante carga directa del checkpoint PyTorch; no hay componente de generación de texto ni de decisión multi-turno.
- Reproducción del entrenamiento completo de PPO en el marco de un curso de deep reinforcement learning, con artefactos de métricas (CSV y `model-index`).
- No dispone de tool calling, function calling, orquestación de agentes, capacidades multilingües ni modo de razonamiento extendido.
- No soporta visión, audio ni multimodalidad; las entradas son observaciones numéricas del entorno.

## Casos de uso

- Ubicación didáctica y reproducción de PPO: el checkpoint permite clonar el repositorio, cargar `lunar_long.pt` con `weights_only=True` y ejecutar `evaluate(actor, 50, 82000)` para comprobar que se obtiene una media cercana a 256 sobre el entorno LunarLander-v2, lo que valida la implementación propia de PPO en PyTorch.
- Material de clase para un curso de deep RL: el repositorio expone las transiciones de entrenamiento (360.448), la media y la desviación estándar de los 50 retornos y el fichero `returns.csv`, lo que permite discutir en clase varianza de política, estabilidad de PPO y cálculo de intervalos.
- Línea base (baseline) de referencia para proyectos de RL: al tratarse de un actor pequeño, puede utilizarse como punto de partida para comparar implementaciones propias de PPO en LunarLander-v2 y verificar que las métricas se sitúan en el orden de magnitud del umbral típico de 200 de recompensa.
- Ejemplo de exportación y compartición de artefactos de RL en Hugging Face: el `model-index` del repositorio sirve como plantilla para registrar métricas de RL de forma estructurada (tipo de tarea, dataset, métrica y valor con incertidumbre).
- Test de integración de un entorno Gymnasium con Box2D: la combinación documentada de Gymnasium 0.29.1 y cámara de incidencias habituales con `torch.load` (pesos en formato legacy, carga con `weights_only=True`) permite construir pruebas de humo en un pipeline de entrenamiento o de CI.
- Demostración de evaluación determinista de una política: al definirse la acción greedy como el argmax de logits, se puede comparar directamente la política en modo explotación frente a muestras estocásticas, una práctica común al analizar PPO.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`):

| Modelo | Tarea | Dataset | Metrica | Valor |
|---|---|---|---|---|
| deep-rl-ppo-scratch | Reinforcement learning | LunarLander-v2 | Mean reward | 256,01826979 ± 39,18455368 (50 episodios, media ± desviación estándar poblacional; suelo estimado 216,833716) |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta. Dado que el repositorio ocupa 0,0 GB y que la red es un actor pequeño, cabe razonablemente en CPU y en cualquier GPU consumer con varios gigabytes libres; el tamaño concreto del checkpoint no se informa.
- GPU recomendadas: no disponible; el entorno LunarLander-v2 con Box2D y una red ligada al entorno no requiere aceleración GPU.
- GPU consumer: cabe con toda probabilidad en cualquier GPU consumer de la última década (por ejemplo, RTX 3060, RTX 4090, GTX 1650), aunque no consta un requisito mínimo.
- Opciones de despliegue: ejecución directa con PyTorch y Gymnasium 0.29.1; no se han publicado integraciones con vLLM, llama.cpp, Ollama ni TGI (el formato `.pt` no es un formato de servidor de inferencia de LLM).
- Latencia y throughput estimados: no disponibles. El `evaluate(actor, 50, 82000)` invocado en la model card se refiere a 50 episodios y a una semilla de entorno en el rango indicado; no se aportan tiempos.

## Comparativa con modelos similares

| Modelo | Entorno | Algoritmo | Parametros | Media recompensa | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| deep-rl-ppo-scratch (`202020-gif`) | LunarLander-v2 | PPO clipped desde cero | no disponible | 256,02 ± 39,18 (50 episodios, autoinformado) | no disponible | Hugging Face |
| Implementaciones de PPO en Stable-Baselines3 para LunarLander-v2 | LunarLander-v2 | PPO | no disponible en esta busqueda | no disponible en esta busqueda | MIT (biblioteca SB3) | PyPI / GitHub |
| Politicas RLHF para LunarLander-v2 en los repositorios del curso | LunarLander-v2 | PPO / DQN | no disponible | no disponible en esta busqueda | habitualmente MIT | Hugging Face |

Los datos de alternativas no provienen de la información disponible en esta búsqueda y se indican como "no disponible" en las métricas; solo se comparan categoría y disponibilidad generales.

## Limitaciones y advertencias

- Licencia no disponible: no se declara licencia explícita en la model card ni en los metadatos, por lo que no puede asumirse uso comercial ni redistribución sin consultar al autor.
- Autométricas sin verificación: el `mean_reward` declarado tiene `verified: false` y su cálculo depende de `returns.csv`; conviene reproducirlo antes de citarlo como referencia.
- Información de arquitectura incompleta: no se describen capas, dimensiones, hiperparámetros de PPO ni detalles del critic, lo que impide reproducir el entrenamiento con fidelidad.
- Dependencia del entorno: el activo está entrenado específicamente para LunarLander-v2 gestionado por Gymnasium 0.29.1 con Box2D; su comportamiento fuera de ese entorno, con versiones distintas o con cambios en la recompensa o la física, no está garantizado.
- Sesgo de autoinforme en la evaluación: la media de 256,018 se extrae de 50 episodios, con desviación estándar de 39,18; el umbral de "resuelto" (200) se supera por 2,8 puntos mediados, por lo que la varianza entre semillas (fijada en 82.000) puede afectar a la reproducibilidad.
- Riesgo de alucinación: no aplica en sentido estricto (no es un modelo de lenguaje), pero sí existe el riesgo de sobreinterpretar el checkpoint como una arquitectura específica sin documentación adicional.
- Advertencia de carga: el uso en Python exige `weights_only=True` por defecto en `torch.load`; versiones antiguas o configuraciones distintas pueden cambiar el formato y romper la carga.
- Sin soporte multilingüe ni multimodal: no hay idiomas, contexto textual ni capacidades de visión que explotar.

## Enlaces

- Hugging Face: https://huggingface.co/202020-gif/deep-rl-ppo-scratch
- Repositorio del curso relacionado (referencia de contexto, no disponible como URL concreta en la información proporcionada)
- Datos de evaluación: `returns.csv` dentro del repositorio
- No se han encontrado papers, blogs, repos ni demos adicionales en la búsqueda web disponible.
