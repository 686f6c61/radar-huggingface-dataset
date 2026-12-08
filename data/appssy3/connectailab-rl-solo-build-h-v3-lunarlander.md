# appssy3/connectailab-rl-solo-build-h-v3-lunarlander

## Resumen

connectailab-rl-solo-build-h-v3-lunarlander es un agente de refuerzo profundo desarrollado por el usuario appssy3 en el marco del programa CONNECT AI LAB x AI CITY BUILDERS. No es un modelo de lenguaje: es una red Q profunda (DQN) entrenada para resolver el entorno LunarLander-v3 de Gymnasium, en el que un módulo de aterrizaje debe posarse de forma estable sobre una plataforma entre dos banderas. La política se representa mediante un perceptrón de tres capas (8 -> 128 -> 128 -> 4) con activación ReLU y 18.180 pesos, que mapea el vector de estado de 8 dimensiones a los valores Q de cuatro acciones discretas.

La relevancia de esta ficha es acotada y muy específica: el autor documenta de forma exhaustiva la evolución de tres versiones (v1, v2, v3) y cómo la incorporación de Double DQN, retornos de 3 pasos, actualización suave del objetivo (tau = 0,005) y decaimiento del learning rate con coseno elevan la puntuación media de 10 episodios de 233,6 a 274,4 (el umbral de éxito en LunarLander-v3 es 200). Es, por tanto, un caso didáctico de ingeniería de algoritmos de RL más que un componente reutilizable para producción general.

El modelo se publica como un único archivo `model.pt` de PyTorch, sin licencia declarada ni idiomas aplicables, y con 28 descargas en el momento de la consulta. Su interés práctico se limita a la experimentación con DQN en entornos de control continuo-discreto y a la reproducción de la receta de entrenamiento descrita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red Q profunda (MLP) 8 -> 128 -> 128 -> 4 con activación ReLU; agente DQN con Double DQN, retornos de 3 pasos y soft target update |
| Parametros totales | 18.180 pesos |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de estado de 8 dimensiones por paso |
| Tipos de cuantizacion | no disponible (pesos PyTorch en coma flotante) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`model.pt`) |
| Entorno | Gymnasium LunarLander-v3 |
| Espacio de acciones | 4 acciones discretas (no hacer nada, motor izquierdo, motor principal, motor derecho) |
| Pasos de entrenamiento | 400.000 (mejor snapshot en 382.500) |
| Libreria | pytorch |

## Arquitectura y entrenamiento

La arquitectura es un perceptrón multicapa totalmente conectado que aproxima la función de valor-acción Q(s, a) para el vector de observación de 8 dimensiones de LunarLander-v3. No hay capas convolucionales, atención ni recurrencia: la política se deriva tomando el argmax sobre las cuatro salidas Q. El entrenamiento sigue el esquema de aprendizaje por refuerzo off-policy con replay buffer propio de DQN, con 400.000 pasos de interacción con el entorno.

Sobre esa base, la versión v3 incorpora cuatro modificaciones respecto a v1 y v2: Double DQN, donde la selección de la acción siguiente la hace la red online y su evaluación la red objetivo, lo que reduce la sobreestimación de Q; retornos de 3 pasos combinados con un factor de descuento gamma de 0,995 para propagar antes la señal de recompensa; actualización suave del objetivo con tau = 0,005 en cada paso en lugar de copia dura cada 500 pasos; y decaimiento del learning rate con coseno de 5e-4 a 5e-5. Además, la recompensa se moldea con un término de potencial basado en el cambio de estado con peso 3,0, reducido respecto al 5,0 de v2 para alinearse mejor con la recompensa original del entorno. El recorte de norma de gradiente se fija en 10,0.

## Capacidades

- Control de política en LunarLander-v3: selecciona una de cuatro acciones discretas a partir de la observación de 8 valores (posición, velocidad, ángulo, velocidad angular, contacto con el suelo en cada pierna).
- Aterrizaje estable: la política entrenada logra puntuaciones medias por encima del umbral de éxito de 200 en todos los conjuntos de semillas evaluados.
- Generalización entre semillas: mantiene puntuaciones de 268,9 a 274,4 en tres conjuntos de evaluación distintos (semillas 2000-2009, 7000-7009 y 7000-7004).
- No soporta tool calling ni function calling: no es un modelo de lenguaje.
- No soporta agentes multi-paso en el sentido de razonamiento simbólico; su "razonamiento" es la propagación de valores Q en el bucle de control del entorno.
- No tiene capacidades multilingües, de visión, audio ni modo de pensamiento.
- Inferencia determinista: la acción se obtiene con argmax sobre las salidas Q, sin muestreo estocástico.

## Casos de uso

- Reproducción didáctica de DQN: sirve como referencia completa de una receta DQN con Double DQN, retornos de n pasos y soft target update, útil para cursos y talleres de aprendizaje por refuerzo.
- Comparación de variantes algorítmicas: el autor publica v1, v2 y v3 con las mismas semillas de evaluación, lo que permite aislar el efecto de cada técnica sobre la puntuación media.
- Línea base en experimentos de RL: al ser un agente pequeño (18.180 pesos) y rápido de ejecutar en CPU, funciona como baseline contra el que medir algoritmos más complejos en LunarLander-v3.
- Pruebas de infraestructura de evaluación: su naturaleza determinista y su reducido tamaño lo hacen adecuado para validar pipelines de evaluación con semillas fijas y métricas de recompensa media.
- Docencia sobre moldeado de recompensas: la comparación entre v1 (sin moldeado), v2 (moldeado agresivo con peso 5,0) y v3 (peso 3,0) ilustra el impacto del potential shaping en el comportamiento aprendido.
- Integración en demos interactivas: el archivo `replay.mp4` y la inferencia ligera permiten montar visualizaciones del agente aterrizando sin requerir GPU.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Metrica | Semillas | Valor |
|---|---|---|
| Puntuación media en 10 episodios nuevos (umbral de éxito: 200) | 2000-2009 | 274,4 |
| Puntuación media en 10 semillas holdout | 7000-7009 | 270,2 (máximo 272,9) |
| Puntuación media en 5 semillas de reto de aterrizaje | 7000-7004 | 268,9 (máximo 273,6) |
| Media agregada de las tres métricas | — | 271,2 |

Comparación entre versiones según la model card:

| Version | Media 10 episodios (2000-2009) | Holdout 10 (7000-7009) | Reto 5 (7000-7004) |
|---|---|---|---|
| v1 | 233,6 | no disponible | 247,6 (borrador) |
| v2 | 253,0 | 251,8 | 274,2 |
| v3 | 274,4 | 270,2 | 268,9 |

## Requisitos de hardware

- VRAM: prácticamente nula; el modelo ocupa unos pocos kilobytes (18.180 pesos en coma flotante de 32 bits, menos de 100 KB).
- GPU recomendadas: no requiere GPU; funciona en CPU sin problema. Cualquier GPU (RTX 4090, A100, H100) es sobredimensionada para este modelo.
- Cabe en cualquier GPU de consumo e incluso en dispositivos embebidos.
- Opciones de despliegue: PyTorch nativo con `torch.load` y `hf_hub_download`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles de forma oficial; por el tamaño de la red, la inferencia por paso es del orden de microsegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Entorno | Puntuacion media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| connectailab-rl-solo-build-h-v3-lunarlander | 18.180 | LunarLander-v3 | 274,4 (semillas 2000-2009) | no disponible | Hugging Face |
| connectailab-rl-solo-build-h-v2-lunarlander | 18.180 | LunarLander-v3 | 253,0 (semillas 2000-2009) | no disponible | Hugging Face |
| connectailab-rl-solo-build-h-v1-lunarlander | 18.180 | LunarLander-v3 | 233,6 (semillas 2000-2009) | no disponible | Hugging Face |

No se dispone de información sobre otros agentes DQN comparables en la información proporcionada.

## Limitaciones y advertencias

- Ámbito muy restringido: el modelo solo es válido para LunarLander-v3; no generaliza a otros entornos ni tareas.
- Licencia no declarada: no se especifican condiciones de uso comercial, por lo que su reutilización en producción queda sujeta a la ausencia de garantías legales.
- Resultados no verificados: las métricas del model-index tienen `verified: false` y proceden únicamente del autor.
- Sin idiomas ni texto: no es un modelo de lenguaje, por lo que no aplican evaluaciones de sesgo lingüístico ni de alucinación en el sentido habitual.
- Dependencia de semillas: aunque la varianza es baja, las puntuaciones oscilan entre 268,9 y 274,4 según el conjunto de semillas; no hay garantía fuera de los rangos evaluados.
- Sin documentación de robustez: no se reportan pruebas ante perturbaciones del entorno, cambios de dinámica o distribuciones de estado fuera de las semillas de evaluación.
- Repositorio de tamaño 0,0 GB: conviene verificar la integridad de los archivos descargados antes de usarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/appssy3/connectailab-rl-solo-build-h-v3-lunarlander
- Versión v1: https://huggingface.co/appssy3/connectailab-rl-solo-build-h-v1-lunarlander
- Versión v2: https://huggingface.co/appssy3/connectailab-rl-solo-build-h-v2-lunarlander
- Entorno Gymnasium LunarLander-v3: https://gymnasium.farama.org/environments/box2d/lunar_lander/
