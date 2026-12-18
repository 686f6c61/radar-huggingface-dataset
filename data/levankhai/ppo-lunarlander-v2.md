# levankhai/ppo-LunarLander-v2

## Resumen

`levankhai/ppo-LunarLander-v2` es una política de aprendizaje por refuerzo entrenada con el algoritmo PPO (Proximal Policy Optimization) mediante la librería Stable-Baselines3, publicada por el usuario levankhai en Hugging Face. No es un modelo de lenguaje: es un agente que controla el módulo de aterrizaje del entorno LunarLander-v2 de Gymnasium, una tarea clásica de control continuo en dos dimensiones que exige aprender a encender los propulsores para posar la nave suavemente sobre la plataforma.

El checkpoint original procede de otro repositorio del mismo autor (`levankhai/ppo-LunarLander-v3`), con pesos sin modificar tras 1.277.952 pasos de entrenamiento, y se ha evaluado sobre la variante v2 del entorno. El resultado declarado es una recompensa media de 237,03 ± 31,81 en 20 episodios deterministas repartidos en 5 entornos con semilla base 10000.

Su relevancia es fundamentalmente didáctica y de verificación: sirve como ejemplo reproducible de evaluación cruzada entre versiones del entorno y como referencia mínima para pipelines de RL con Stable-Baselines3. El repositorio ocupa 0,0 GB según Hugging Face y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de red neuronal para RL (PPO, Stable-Baselines3); topología exacta no disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (agente de RL sobre observaciones del entorno, no modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | Checkpoint de Stable-Baselines3 (zip); pesos internos en PyTorch, no disponible el detalle |

## Arquitectura y entrenamiento

El agente se entrena con PPO, un algoritmo de gradiente de política con recorte de la ratio de probabilidades (clipped surrogate objective) y optimización de la función de valor, implementado en Stable-Baselines3 2.6.0 sobre PyTorch. La política consume las observaciones de 8 dimensiones de LunarLander-v2 (posición, velocidad, ángulo, velocidad angular y contacto de las patas) y produce acciones discretas (no hacer nada, propulsor izquierdo, propulsor principal, propulsor derecho). La arquitectura concreta de las redes de política y valor (número de capas y unidades) no se detalla en la información disponible.

El entrenamiento original se realizó sobre LunarLander-v3 durante 1.277.952 pasos. El checkpoint publicado para v2 conserva los pesos sin cambios y no ha recibido entrenamiento adicional. La evaluación se ejecutó con 5 entornos, semilla base 10000 y 20 episodios deterministas, y los resultados por episodio junto con sus hashes SHA-256 se incluyen en el fichero `eval.json` del repositorio. No se documenta el uso de técnicas adicionales como recompensas conformadas, currículo o ajuste fino posterior.

## Capacidades

- Control de política discreta en el entorno LunarLander-v2: aterrizaje del módulo sobre la plataforma con recompensa media declarada de 237,03.
- Evaluación reproducible mediante el script `evaluate_v2.py` incluido en el repositorio.
- Compatibilidad con el ecosistema Stable-Baselines3 y Gymnasium 0.29.1 para carga, inspección y reentrenamiento.
- Ejecución determinista bajo semillas fijas, útil para comparativas entre versiones del entorno.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento simbólico.
- No tiene capacidades multilingües, de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Reproducción de experimentos de RL: cargar el checkpoint con Stable-Baselines3 y ejecutar `evaluate_v2.py` para verificar la recompensa media declarada (237,03 ± 31,81) y comparar con resultados propios bajo la misma semilla base 10000.
- Validación de pipelines de evaluación cruzada entre versiones del entorno: el modelo permite comprobar cómo se comporta una política entrenada en LunarLander-v3 al evaluarse en LunarLander-v2, un escenario habitual al migrar versiones de Gymnasium.
- Docencia de PPO: sirve como ejemplo compacto y reproducible de un agente PPO entrenado con Stable-Baselines3, con instrucciones de instalación fijadas a versiones concretas (torch 2.16.0, sb3 2.6.0, gymnasium 0.29.1, Box2D 2.3.10).
- Punto de partida para ajuste fino: los pesos pueden cargarse en un nuevo entrenamiento con PPO sobre LunarLander-v2 o v3 para estudiar el efecto de continuar el entrenamiento desde un checkpoint ya convergido.
- Baseline en estudios de robustez: al ser una política determinista evaluable con semillas fijas, es adecuada como referencia para medir la varianza de recompensa entre episodios (desviación estándar poblacional de 31,81).
- Integración en tutoriales y notebooks de RL: el tamaño reducido del repositorio (0,0 GB) y las dependencias explícitas facilitan su inclusión en materiales formativos o pruebas de integración de entornos de RL.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card:

| Tarea | Entorno | Metrica | Valor | Verificado |
|---|---|---|---|---|
| Reinforcement learning | LunarLander-v2 | Mean reward | 237,030213 ± 31,805460 | No |

La evaluación se realizó con 5 entornos, semilla base 10000 y 20 episodios deterministas. El umbral habitual de resolución de LunarLander-v2 en la literatura es de 200 puntos de recompensa media, por lo que el valor declarado lo supera, aunque la métrica no está verificada de forma independiente. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del checkpoint no se detalla y el repositorio figura con 0,0 GB, lo que sugiere un modelo muy pequeño que probablemente cabe en CPU.
- GPU recomendadas: no se especifican; el procedimiento de reproducción del autor instala PyTorch para CPU (`--index-url https://download.pytorch.org/whl/cpu`), lo que indica que la evaluación está pensada para ejecutarse sin GPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer o incluso solo en CPU, dado el tamaño del entorno y del checkpoint.
- Opciones de despliegue: carga directa con Stable-Baselines3 (`PPO.load`) sobre Gymnasium; no aplican vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles; dependen del entorno Box2D y del número de episodios evaluados, no del modelo en sí.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Recompensa media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| levankhai/ppo-LunarLander-v2 | PPO (Stable-Baselines3) | LunarLander-v2 | 237,03 ± 31,81 | No disponible | Hugging Face |
| levankhai/ppo-LunarLander-v3 | PPO (Stable-Baselines3) | LunarLander-v3 | No disponible en la información | No disponible | Hugging Face |
| Otros checkpoints PPO para LunarLander en Hugging Face | PPO | LunarLander-v2/v3 | No disponible | Variable | Hugging Face |

La única alternativa directamente identificada es el checkpoint de origen `levankhai/ppo-LunarLander-v3`, del que proceden los pesos sin modificar. No se dispone de datos comparativos de recompensa ni de licencia para ese repositorio en la información proporcionada, por lo que la comparativa cuantitativa queda limitada al valor declarado para v2.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al tratarse de un agente de RL sobre un entorno simulado, los sesgos se refieren a la distribución de estados de entrenamiento y no a sesgos sociales o lingüísticos.
- Riesgo de alucinación: no aplica; el modelo no genera texto.
- Limitaciones de contexto o idioma: no aplica; el agente solo opera sobre las observaciones de 8 dimensiones de LunarLander-v2.
- Restricciones de licencia: la licencia no está disponible en la información del repositorio, por lo que no puede confirmarse el uso comercial sin consultar al autor.
- El resultado de recompensa media está marcado como no verificado (`verified: false`) en el model-index.
- La política se entrenó en LunarLander-v3 y se evalúa en LunarLander-v2; las diferencias entre versiones del entorno pueden afectar a la transferencia del rendimiento.
- El repositorio no registra descargas ni likes, y la fecha de creación indicada es 2026-12-18, lo que conviene tener en cuenta al valorar su madurez y soporte.
- Las dependencias de reproducción están fijadas a versiones concretas (torch 2.16.0, stable-baselines3 2.6.0, gymnasium 0.29.1, Box2D 2.3.10, pygame 2.6.1, numpy 1.26.4) y Python 3.12 en Linux; otras combinaciones pueden no reproducir el resultado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/levankhai/ppo-LunarLander-v2
- Checkpoint de origen (ppo-LunarLander-v3): https://huggingface.co/levankhai/ppo-LunarLander-v3/tree/cb07489e117d84f7393b82083186e2e8381b9156
- Stable-Baselines3: https://github.com/DLR-RM/stable-baselines3
- Gymnasium (entorno LunarLander): https://gymnasium.farama.org/environments/box2d/lunar_lander/
