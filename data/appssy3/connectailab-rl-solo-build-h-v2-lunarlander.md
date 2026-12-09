# appssy3/connectailab-rl-solo-build-h-v2-lunarlander

## Resumen

connectailab-rl-solo-build-h-v2-lunarlander es un agente de aprendizaje por refuerzo profundo basado en DQN (Deep Q-Network) entrenado para resolver el entorno LunarLander-v3 de Gymnasium (Box2D). Lo desarrolla el autor identificado como appssy3 en el contexto del programa formativo CONNECT AI LAB × AI CITY BUILDERS, y no es un modelo de lenguaje: es una red neuronal pequeña que mapea un vector de estado de 8 dimensiones a una de 4 acciones discretas de control de un módulo de aterrizaje lunar simulado.

El modelo es relevante como ejemplo didáctico de ingeniería de recompensas (reward engineering) y de ajuste de hiperparámetros en DQN. La versión v2 mantiene una arquitectura mínima (MLP 8 → 128 → 128 → 4, 18.180 pesos) y concentra la mejora en el diseño de una función de recompensa basada en potencial (potential-based reward shaping), en la supresión de oscilaciones y consumo de combustible, y en un calendario de exploración más corto (ε decae al 25 % del entrenamiento). El resultado declarado es una puntuación media de 274,2 en el conjunto de semillas 7000-7004 y de 253,0 en 2000-2009, frente a 233,6 de la v1.

Por su naturaleza, no dispone de contexto de tokens, vocabulario ni capacidades generativas. Su utilidad práctica se limita a la simulación, la docencia y la comparación de técnicas de RL; no es un componente apto para producción en tareas de lenguaje, visión o agentes conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (perceptrón multicapa) usado como aproximador de Q en DQN; capas 8 → 128 → 128 → 4, activación ReLU |
| Parametros totales | 18.180 pesos |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada fija de 8 valores de estado) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante PyTorch estándar; no se documentan variantes) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`model.pt`, `state_dict` cargable con `torch.load`) |
| Entorno | Gymnasium `LunarLander-v3` (Box2D) |
| Entrada | 8 valores: posición x, posición y, velocidad x, velocidad y, ángulo, velocidad angular, contacto pata izquierda, contacto pata derecha |
| Salida | 4 acciones discretas: no hacer nada, motor izquierdo, motor principal, motor derecho |
| Hiperparámetros | 350.000 pasos, lr 0.0005, gamma 0.99, exploración 0.25, target update cada 500 pasos, batch 128, buffer 100.000 |
| Snapshot óptimo | 320.000 pasos (de 350.000 totales) |
| Huella SHA-256 | 89ebc33460 |

## Arquitectura y entrenamiento

La red es un perceptrón de tres capas lineales (8 → 128 → 128 → 4) con activación ReLU, empleado como función Q en un DQN clásico con replay buffer de 100.000 transiciones, actualización de la red objetivo cada 500 pasos y tamaño de lote 128. El entrenamiento se realizó durante 350.000 pasos con tasa de aprendizaje 0.0005 y factor de descuento 0.99. No se emplean mecanismos de atención, estado recurrente ni decodificación especulativa; la innovación está íntegramente en el diseño del entorno de aprendizaje.

La contribución técnica central es la sustitución de penalizaciones absolutas por recompensa basada en potencial: en lugar de restar por la distancia al centro o por la inclinación en cada paso (lo que penaliza la mera supervivencia y provoca descensos bruscos), se recompensa la reducción de esa distancia combinada, `(distancia_previa - distancia_siguiente) × 5.0`. Se añaden términos de supresión de velocidad angular (`-0.1 × |ω|`), de consumo de combustible (`-0.08` por motor principal, `-0.02` por laterales), de descenso excesivo cerca del suelo (`-0.5 × |v_y|` si la altura es inferior a 0.25 y la velocidad vertical menor que -0.25) y un bono de aterrizaje estable (0.5 con ambas patas apoyadas y centrado, más 30.0 al terminar el episodio centrado). El calendario de exploración se acorta al 25 % de los pasos, y se toman snapshots cada 5.000 pasos para capturar el pico de rendimiento antes de la degradación típica del DQN.

## Capacidades

- Control de políticas discretas en el entorno LunarLander-v3: selecciona una de cuatro acciones por paso a partir de un estado de 8 dimensiones.
- Aterrizaje estabilizado: la política aprendida prioriza la reducción de inclinación y velocidad angular frente a la aproximación agresiva al suelo.
- Ahorro de combustible: la función de recompensa penaliza el uso del motor principal, lo que se traduce en trayectorias más económicas.
- Generalización limitada a semillas: obtiene 253,0 de media en 2000-2009 y 251,8 en el holdout 7000-7009.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni planificación simbólica.
- No tiene capacidades multilingües, de visión, audio ni modo de pensamiento.
- Inferencia determinista mediante `argmax` sobre los valores Q; no requiere muestreo estocástico.

## Casos de uso

- Docencia de aprendizaje por refuerzo: sirve como referencia reproducible de un DQN funcional con reward shaping, útil para comparar con implementaciones base en cursos y talleres.
- Estudio de ingeniería de recompensas: el código de la función de recompensa documentado permite analizar cómo las penalizaciones absolutas degradan la política y cómo la recompensa basada en potencial la corrige.
- Baseline en experimentos de RL: punto de partida cuantificado (274,2 / 253,0) contra el que medir variantes como Double DQN, soft target update o decaimiento de la tasa de aprendizaje.
- Simulación de control físico en tiempo real: al ser una MLP de 18.180 pesos, la inferencia es prácticamente instantánea en CPU, lo que permite integrarla en bucles de simulación a alta frecuencia sin GPU.
- Pruebas de pipelines de evaluación en Gymnasium: útil para validar arneses de test con semillas fijas y métricas de recompensa media antes de escalar a entornos más costosos.
- Demostraciones interactivas: junto con el vídeo `replay.mp4`, puede emplearse en visualizaciones educativas del comportamiento de un agente entrenado.
- Referencia para despliegue ligero: ejemplo de exportación de un `state_dict` de PyTorch y carga en CPU con `map_location='cpu'`, aplicable a prototipos de inferencia en dispositivos sin acelerador.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente; `verified: false` en el model-index). La métrica es la recompensa media sin procesar del entorno Gymnasium LunarLander-v3, donde 200 o más se considera éxito.

| Metrica | Semillas | v1 (referencia) | v2 (este modelo) | Delta |
|---|---|---|---|---|
| Recompensa media, reto de aterrizaje (5 episodios) | 7000-7004 | 247,6 | 274,2 | +26,6 |
| Recompensa media, prueba base (10 episodios) | 2000-2009 | 233,6 | 253,0 | +19,4 |
| Recompensa media, holdout ampliado (10 episodios) | 7000-7009 | no disponible | 251,8 | no disponible |

No se han publicado resultados de benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos (18.180 parámetros en float32, aproximadamente 73 KB); el coste real lo determina el runtime de PyTorch, no el modelo.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna ejecuta la inferencia en microsegundos. Una RTX 4090, A100 o H100 no aportan ventaja significativa para un único forward pass.
- Cabe en cualquier GPU consumer, incluida una GTX 1050 o una iGPU, así como en Raspberry Pi y dispositivos embebidos.
- Opciones de despliegue: PyTorch nativo (`torch.load` + `argmax`), exportación a TorchScript u ONNX para inferencia sin dependencia de Python, o integración directa en bucles de Gymnasium.
- Latencia y throughput: no se documentan cifras oficiales; por el tamaño de la red, la latencia por paso es del orden de microsegundos en CPU y el throughput supera holgadamente los miles de pasos por segundo, sin ser un cuello de botella frente a la simulación Box2D.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Entorno | Recompensa media declarada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| connectailab-rl-solo-build-h-v2-lunarlander | DQN (MLP) | 18.180 | LunarLander-v3 | 274,2 (semillas 7000-7004) | no disponible | Hugging Face |
| connectailab-rl-solo-build-h-v1-lunarlander (referencia interna) | DQN (MLP) | no disponible | LunarLander-v3 | 233,6 (semillas 2000-2009) | no disponible | Mencionado en la model card |
| Soluciones DQN estándar de Stable-Baselines3 | DQN (MLP) | configurable | LunarLander-v3 | no disponible en esta información | MIT (biblioteca) | PyPI / GitHub |
| Políticas PPO de referencia en RL Baselines3 Zoo | PPO (MLP) | configurable | LunarLander-v3 | no disponible en esta información | MIT (biblioteca) | GitHub |

La comparación con implementaciones de librerías genéricas no puede cuantificarse porque la información proporcionada no incluye sus puntuaciones en LunarLander-v3. El único contraste numérico fiable es el de la propia v1 del autor.

## Limitaciones y advertencias

- Sesgos conocidos: no aplica en el sentido de sesgos sociales, pero la política está sobreajustada al entorno LunarLander-v3 y a su función de recompensa; no transfiere a otros entornos sin reentrenamiento.
- Riesgo de alucinación: no aplica (no genera texto), pero sí existe riesgo de sobreajuste a las semillas de evaluación; el autor reporta 251,8 en el holdout 7000-7009, cifra algo inferior a la del conjunto de validación.
- Limitaciones de contexto o idioma: no procesa lenguaje; la entrada está restringida a 8 valores numéricos y la salida a 4 acciones.
- Restricciones de licencia: la licencia no está disponible, por lo que no puede asumirse uso comercial; es necesario contactar con el autor antes de cualquier explotación.
- Caveat de producción: los resultados están marcados como no verificados (`verified: false`) y proceden del propio autor; conviene reproducirlos con semillas independientes antes de citarlos.
- Estabilidad del DQN: la model card reconoce el olvido catastrófico característico del DQN y la necesidad de capturar el snapshot óptimo (320.000 de 350.000 pasos), lo que implica fragilidad ante cambios de hiperparámetros.
- Dependencia de Box2D: requiere la instalación de Gymnasium con el extra de Box2D, lo que añade fricción de despliegue frente a entornos puramente numéricos.
- Alcance: no es un modelo de propósito general; no debe presentarse como sustituto de un LLM ni de un agente conversacional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/appssy3/connectailab-rl-solo-build-h-v2-lunarlander
- Hub del desarrollador (SOLO BUILD-H): https://appssy3-art.github.io/solo-build-studio/
- Canal de YouTube (SOLO BUILD): https://www.youtube.com/@solobuild.studio
- CONNECT AI LAB (repositorio de referencia): https://github.com/wonseokjung/connect-tycoon
- AI CITY BUILDERS, curso de RL: https://www.aicitybuilders.com/robot
- Entorno Gymnasium LunarLander-v3: no disponible en la información proporcionada (referencia estándar de Gymnasium/Box2D)
