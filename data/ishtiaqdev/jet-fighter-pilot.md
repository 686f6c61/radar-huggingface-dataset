# Ishtiaqdev/Jet-Fighter-Pilot

## Resumen

Jet Fighter Pilot es una política de aprendizaje por refuerzo entrenada con PPO (Proximal Policy Optimization) mediante la librería stable-baselines3, que controla un caza F-16 en el simulador de vuelo open source JSBSim dentro de un escenario de dogfight (combate aéreo) simulado. El autor, Ishtiaq Ahmed (Ishtiaqdev), entrenó el agente a lo largo de una currícula de 29 millones de pasos que progresa desde navegación por waypoints hasta persecución y combate aéreo contra otro caza.

El modelo no es un LLM ni una red neuronal generativa: es una red de política de dos capas de 256 neuronas que emite comandos de control (alabeo, cabeceo y acelerador en el rango [-1, 1]). Su relevancia radica en que demuestra un pipeline completo de RL aplicado a simulación física realista (JSBSim) con currículo de entrenamiento, y se publica con dos checkpoints (`final.zip` y `tail_specialist.zip`) más una capa de reglas y seguridad que el autor documenta junto con los resultados del sistema completo.

El repositorio es de tamaño 0.0 GB, sin descargas ni likes en el momento de la consulta, y se distribuye bajo licencia MIT. Es un artefacto de investigación y experimentación en game AI y simulación, no un modelo listo para producción en entornos críticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de política MLP (dos capas de 256 neuronas), entrenada con PPO (stable-baselines3) |
| Parametros totales | No disponible (no se indica el número exacto de parámetros; la arquitectura es de dos capas de 256) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje; observación de estado del simulador) |
| Tipos de cuantizacion | No disponible (pesos en formato nativo de stable-baselines3, no cuantizable como GGUF) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | Archivos `.zip` de stable-baselines3 (`final.zip`, `tail_specialist.zip`) con ajustes serializados con pickle de Python |

## Arquitectura y entrenamiento

La política es una red neuronal de tipo perceptrón multicapa (MLP) con dos capas ocultas de 256 unidades, entrenada con el algoritmo PPO de stable-baselines3 sobre el entorno de simulación JSBSim, que modela la dinámica de vuelo de un F-16. El agente recibe observaciones del estado del simulador y produce tres comandos continuos en [-1, 1]: alabeo (roll), cabeceo (pull) y acelerador (throttle).

El entrenamiento se estructuró como una currícula de 29 millones de pasos que avanza desde tareas de navegación por waypoints, pasando por persecución, hasta combate aéreo (dogfight) contra otro caza. El autor publica dos checkpoints: `final.zip`, la política principal, y `tail_specialist.zip`, una política especializada que se activa mediante una capa de reglas cuando el oponente queda detrás del avión. Los resultados reportados corresponden al sistema completo (política + capas de reglas + capa de seguridad), no a la política aislada.

## Capacidades

- Control de vuelo en simulación: genera comandos continuos de alabeo, cabeceo y acelerador para un F-16 modelado en JSBSim.
- Navegación por waypoints: capacidad aprendida durante la primera fase de la currícula.
- Persecución y combate aéreo (dogfight) contra otro caza simulado.
- Aterrizaje automático: el sistema completo reporta un 99,7 % de éxito en autoland con aire en calma.
- Evitación de colisiones con el suelo: 0,0 % de caídas a tierra en 1.800 combates frescos con el sistema completo.
- Especialización defensiva: el checkpoint `tail_specialist.zip` se usa con una capa de reglas cuando el oponente está detrás.
- No dispone de generación de texto, razonamiento simbólico, visión, tool calling, agentes multi-paso ni capacidades multilingües.

## Casos de uso

- Investigación en aprendizaje por refuerzo aplicado a simulación física: el modelo sirve como referencia reproducible de un pipeline PPO con currícula sobre JSBSim, útil para estudiar cómo progresa el aprendizaje desde navegación hasta combate.
- Desarrollo de agentes para videojuegos de simulación aérea: la política puede integrarse como controlador de IA en juegos o entornos que usen JSBSim como motor de física.
- Evaluación de capas de reglas y seguridad sobre políticas aprendidas: el autor documenta que la política aislada rinde peor que el sistema completo, por lo que el artefacto es útil para estudiar el papel de overlays y capas de seguridad en sistemas híbridos.
- Generación de datos sintéticos de vuelo: ejecutando la política contra oponentes scriptados se pueden generar trayectorias de combate etiquetadas para entrenar o validar otros modelos.
- Benchmark de robustez frente a ruido sensorial: el autor reporta que un ruido de 0,1 en los sensores reduce la puntuación a ~0,6, lo que convierte al modelo en un caso de estudio de degradación bajo incertidumbre.
- Prototipado de sistemas de autoland y evitación de terreno en simulación: el sistema completo reporta 99,7 % de autoland en calma y 0,0 % de caídas, útil como línea base en simuladores antes de pasar a entornos más realistas.
- Docencia en RL: por su tamaño reducido (MLP de dos capas de 256) y su formato estándar de stable-baselines3, es adecuado para prácticas de carga de políticas, evaluación determinista y análisis de resultados.

## Benchmarks y rendimiento

Los únicos datos publicados corresponden al sistema completo (política + capas de reglas + capa de seguridad), no a la política aislada:

| Prueba | Resultado |
|---|---|
| 1.800 combates frescos contra seis oponentes scriptados | Puntuación 0,876 [0,865; 0,886], los seis oponentes derrotados |
| Caídas contra el suelo | 0,0 % [0,0; 0,2] |
| Autoland con aire en calma | 99,7 % |

El autor advierte explícitamente de que la política sin overlays ni capa de seguridad obtiene puntuaciones inferiores. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima. La política es una MLP de dos capas de 256 neuronas; el cuello de botella es la simulación JSBSim, no la red. El ejemplo del autor carga el modelo con `device="cpu"`.
- GPU recomendadas: no se requiere GPU; cualquier CPU moderna es suficiente para la inferencia de la política. La simulación JSBSim puede ejecutarse en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo o incluso sin GPU.
- Opciones de despliegue: carga directa con stable-baselines3 (`PPO.load("final.zip", device="cpu")`) y ejecución con `model.predict(obs, deterministic=True)`. No aplica vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependen del paso de simulación de JSBSim y del bucle de control.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia de categoría, cabría comparar con otras políticas de RL para simulación aérea o videojuegos entrenadas con PPO, pero no se dispone de cifras verificables de alternativas concretas en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jet Fighter Pilot (Ishtiaqdev) | MLP de dos capas de 256 (número exacto no disponible) | No aplica | 0,876 en 1.800 combates (sistema completo) | MIT | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Simulación a nivel de juego: el "arma" es la regla de puntuación pública de AlphaDogfight-Trials; no se modela ningún armamento real.
- Dos pilotos aprendidos tienden mayoritariamente al empate: 199 de 200 combates acabaron en tablas.
- Sensibilidad al ruido: un ruido sensorial de 0,1 reduce la puntuación a aproximadamente 0,6.
- Los resultados publicados corresponden al sistema completo con overlays y capa de seguridad; la política aislada rinde peor y no debe evaluarse con esas cifras.
- Los archivos `.zip` de stable-baselines3 contienen ajustes serializados con pickle de Python; el propio autor advierte de cargarlos solo si se confía en la fuente.
- No es un modelo de lenguaje: no tiene capacidades de texto, visión, tool calling ni multilingüismo.
- Sin datos de sesgos, alucinación o limitaciones de idioma aplicables, al no tratarse de un modelo generativo de texto.
- Licencia MIT: permite uso comercial y modificación con atribución, pero el artefacto es de investigación y no está validado para entornos críticos o aeronáutica real.

## Enlaces

- Hugging Face: https://huggingface.co/Ishtiaqdev/Jet-Fighter-Pilot
- GitHub del autor: https://github.com/ishtiaq-ahmed-dev
