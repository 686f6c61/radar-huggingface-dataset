# appssy3/connectailab-rl-solo-build_H-roadster-ppo-v2

## Resumen

`connectailab-rl-solo-build_H-roadster-ppo-v2` es un agente de aprendizaje por refuerzo entrenado con PPO (Proximal Policy Optimization) para resolver una tarea de control continuo: aterrizar un vehículo tipo roadster que cae invertido, controlando la intensidad de un propulsor principal y un propulsor de rotación. Lo desarrolla el usuario `appssy3` en el marco del curso de IA de refuerzo "AI City Builders" de CONNECT AI LAB, y se publica como artefacto didáctico de un proyecto personal (SOLO BUILD-H).

No es un modelo de lenguaje: es una política neuronal (pesos PyTorch) que mapea un estado de 7 dimensiones a una acción continua de 2 dimensiones. Su relevancia es acotada y práctica: sirve como referencia reproducible de un pipeline PPO completo (entorno Gymnasium, recompensa con penalización de combustible, evaluación sobre episodios aleatorios no vistos) y como comparativa de tres etapas de entrenamiento (10 000, 500 000 y 1 000 000 de pasos).

El repositorio es de tamaño 0.0 GB, lo que sugiere pesos muy ligeros o que el artefacto no está subido en su totalidad; la model card no documenta la arquitectura de la red (capas, unidades) ni el tamaño exacto del checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política neuronal para PPO; capas y unidades no documentadas) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje; estado de 7 dimensiones por paso) |
| Tipos de cuantizacion | No disponible (pesos PyTorch en coma flotante; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | No aplica (no procesa texto) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (library_name: pytorch); no se especifica si es `.pt`, `.pth` o `safetensors` |
| Dimension del estado | 7 (posicion x, y; velocidad x, y; inclinacion sin, cos; velocidad angular) |
| Dimension de la accion | 2 continuas: propulsor principal [0, 1] y propulsor de rotacion [-1, 1] |
| Entorno | "Inverted Roadster (continuous)", Gymnasium |
| Algoritmo | PPO con clipping 0.1, 10 epochs de actualizacion, learning rate 3e-4, entropia 0.01, 10 entornos paralelos, rollout 256 |
| Pasos de entrenamiento | 1 000 000 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la topologia de la red neuronal (numero de capas ocultas, activaciones ni inicializacion). Lo que si se documenta es el procedimiento de entrenamiento: PPO sobre un entorno de control continuo con 10 entornos ejecutados en paralelo, longitud de rollout de 256 pasos, clipping de la razon de probabilidad en 0.1, learning rate 3e-4, coeficiente de entropia 0.01 y 10 epochs de actualizacion por iteracion. El entrenamiento completo de 1 000 000 de pasos se ejecuto en 109 segundos, lo que indica un entorno y una red ligeros.

La funcion de recompensa combina tres terminos: +100 por aterrizaje exitoso, una bonificacion por alineacion central y vertical, y una penalizacion por consumo de combustible. La model card describe tres hitos de aprendizaje: la linea base de 100 000 pasos obtiene -90.9 de recompensa media con 0 % de aterrizajes; la v1 de 500 000 pasos alcanza +94.2 con 100 % de exito pero con consumo excesivo; la v2 de 1 000 000 de pasos llega a +105.2 mejorando la eficiencia de combustible. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa, que no aplican a este dominio.

## Capacidades

- Control continuo de un vehiculo aereo en caida invertida: gestiona dos acciones simultaneas (empuje principal y par de rotacion) en cada paso.
- Aterrizaje autonomo: orienta el vehiculo para que las ruedas toquen primero y se posa en el centro de la plataforma.
- Eficiencia energetica: la version v2 aprende a minimizar el empuje innecesario, priorizando la inversion de empuje solo en los momentos criticos.
- Generalizacion a condiciones iniciales no vistas: la evaluacion reportada se realiza sobre 50 episodios aleatorios nuevos.
- Politica estocastica entrenada con PPO: puede muestrear acciones o usar la media de la distribucion para inferencia determinista.
- No dispone de tool calling, function calling, capacidades de agente multi-paso, vision, audio ni procesamiento de lenguaje natural.

## Casos de uso

- Benchmark de referencia para PPO: sirve como linea base reproducible para comparar variantes del algoritmo (clipping, GAE, numero de entornos paralelos) en un entorno de control continuo con recompensa compuesta.
- Docencia de aprendizaje por refuerzo: el repositorio documenta tres etapas de entrenamiento con metricas y curva de aprendizaje, lo que lo hace util para explicar el efecto de la recompensa y la exploracion en un curso introductorio.
- Pruebas de robustez de politicas: al evaluarse sobre 50 episodios aleatorios, permite medir la varianza del exito ante perturbaciones en el estado inicial.
- Simulacion de aterrizaje en videojuegos o entornos fisicos 2D: la politica puede integrarse en un motor de simulacion compatible con Gymnasium para generar comportamientos de aterrizaje controlado.
- Estudio de recompensas con penalizacion energetica: el contraste entre v1 (+94.2) y v2 (+105.2) es un caso concreto para analizar como un termino de coste modifica la politica aprendida sin perder la tasa de exito.
- Punto de partida para fine-tuning con otros algoritmos (SAC, TD3): los pesos y el entorno permiten reutilizar el escenario para comparar algoritmos off-policy frente a on-policy.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados de forma independiente):

| Metrica | Baseline (100k pasos) | v1 (500k pasos) | v2 (1M pasos) |
|---|---|---|---|
| Recompensa media | -90.9 | +94.2 | +105.2 |
| Tasa de aterrizaje | 0.0 % | 100.0 % | 90.0 % - 100.0 % |
| Tiempo de entrenamiento | 13 s | 52 s | 109 s |

El model-index solo declara formalmente los valores de v2: `mean_reward` = 105.2 y `landing_rate` = "90.0%", ambos con `verified: false`. No se han publicado resultados de benchmarks en la informacion disponible mas alla de estos datos del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; al no documentarse el tamano de la red, no puede darse una cifra exacta, pero una politica para un estado de 7 dimensiones y accion de 2 es del orden de kilobytes a pocos megabytes.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente (RTX 3060, RTX 4090, A100, H100); tambien es viable en CPU para inferencia.
- Cabe en GPU de consumo: si, con margen amplio; incluso en iGPU o CPU.
- Opciones de despliegue: PyTorch nativo, exportacion a TorchScript u ONNX, o integracion directa en un bucle de Gymnasium. No aplican vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles. El entrenamiento de 1M de pasos en 109 segundos sugiere una simulacion muy rapida, pero no se reportan metricas de inferencia por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| connectailab-rl-solo-build_H-roadster-ppo-v2 | No disponible | No aplica | +105.2 recompensa media, 90-100 % aterrizaje | No disponible | Hugging Face (0 descargas) |
| connectailab-rl-solo-build_H-roadster-ppo-v1 | No disponible | No aplica | +94.2 recompensa media, 100 % aterrizaje | No disponible | Hugging Face (enlazado en la model card) |
| Politicas PPO de referencia (Stable-Baselines3, LunarLanderContinuous) | Del orden de decenas de miles | No aplica | Depende del entrenamiento | MIT (codigo) | PyPI / GitHub |

No se dispone de comparaciones con otros agentes publicados sobre el mismo entorno "Inverted Roadster", por lo que la comparativa con alternativas externas es limitada.

## Limitaciones y advertencias

- Entorno muy especifico: la politica solo es valida para el escenario "Inverted Roadster" con la misma parametrizacion fisica y de recompensa; no es transferible a otros dominios sin reentrenamiento.
- Licencia no disponible: no puede asumirse uso comercial; es necesario contactar con el autor antes de cualquier despliegue productivo.
- Metricas no verificadas: tanto la recompensa media como la tasa de aterrizaje estan marcadas como `verified: false` y provienen unicamente del autor.
- Tasa de exito variable: la v2 reporta un rango de 90 % a 100 %, inferior al 100 % de la v1; la mejora en eficiencia energetica introduce cierta perdida de robustez.
- Artefacto incompleto: el tamano del repositorio es 0.0 GB, por lo que conviene comprobar que los pesos estan efectivamente subidos antes de intentar cargarlos.
- Sin documentacion de la arquitectura de red: dificulta la reproducibilidad exacta y la exportacion a otros formatos.
- Sin informacion sobre sesgos: al no tratar datos humanos, no aplican sesgos sociales, pero tampoco se documenta el rango de condiciones iniciales usado en la evaluacion.
- Riesgo de sobreajuste al simulador: el agente puede fallar ante cambios en la fisica, el ruido de sensores o la frecuencia de control no contemplados en el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/appssy3/connectailab-rl-solo-build_H-roadster-ppo-v2
- Version anterior (v1): https://huggingface.co/appssy3/connectailab-rl-solo-build_H-roadster-ppo-v1
- Hub del desarrollador (SOLO BUILD-H): https://appssy3-art.github.io/solo-build-studio/
- Canal de YouTube (SOLO BUILD): https://www.youtube.com/@solobuild.studio
