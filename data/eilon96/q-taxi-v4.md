# Eilon96/q-Taxi-v4

## Resumen

q-Taxi-v4 es un agente de aprendizaje por refuerzo entrenado mediante Q-Learning tabular para resolver el entorno Taxi-v3 de Gymnasium. Lo publica el usuario Eilon96 en Hugging Face y no se trata de un modelo de lenguaje ni de una red neuronal profunda: es una tabla Q serializada en formato pickle que asigna valores de accion a pares estado-accion del entorno Taxi-v3.

El entorno Taxi-v3 es un clasico de control discreto con 500 estados posibles y 6 acciones (moverse en cuatro direcciones, recoger pasajero y dejarlo). El agente debe recoger a un pasajero en una de cuatro ubicaciones y dejarlo en su destino, con una recompensa de -1 por paso, +20 por entrega correcta y -10 por recogida o entrega ilegal. La tabla Q aprende una politica que maximiza la recompensa acumulada descontada.

Su relevancia es fundamentalmente didactica y de referencia: sirve como linea base reproducible para comparar algoritmos de RL tabular (Q-Learning, SARSA, Double Q-Learning) en un entorno pequeno y facil de inspeccionar. No es util para tareas de generacion de texto, codigo ni vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-Learning tabular (tabla Q estado-accion, sin red neuronal) |
| Parametros totales | no disponible (tabla de 500 estados x 6 acciones como maximo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de un solo paso con estado discreto) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | pickle (`q-learning.pkl`) |

## Arquitectura y entrenamiento

La arquitectura es Q-Learning tabular clasico: se mantiene una tabla Q indexada por estado y accion, inicializada a cero o a valores arbitrarios, y se actualiza con la regla de Bellman `Q(s,a) <- Q(s,a) + alpha * (r + gamma * max_a' Q(s',a') - Q(s,a))`. El entorno Taxi-v3 es un MDP finito con 500 estados discretos (25 posiciones del taxi x 5 posiciones de pasajero x 4 destinos) y 6 acciones.

No se dispone de informacion sobre hiperparametros (tasa de aprendizaje alpha, factor de descuento gamma, politica de exploracion epsilon, numero de episodios), composicion del dataset ni si se aplico alguna variante como Double Q-Learning o SARSA. La model card solo indica que se trata de un agente Q-Learning entrenado y que los pesos se cargan desde el hub mediante `load_from_hub`.

## Capacidades

- Resolucion del entorno Taxi-v3 de Gymnasium mediante politica greedy sobre la tabla Q.
- Control discreto en un espacio de estados finito con recompensas conocidas.
- No soporta tool calling ni function calling.
- No soporta agentes multi-paso fuera del bucle episodico del entorno.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision ni audio.
- Capacidad unica: seleccionar la accion optima dado un estado entero del entorno Taxi-v3.

## Casos de uso

- Docencia de aprendizaje por refuerzo: usar el agente como ejemplo funcional de Q-Learning tabular para ilustrar la actualizacion de Bellman y la exploracion epsilon-greedy en un entorno de 500 estados.
- Linea base reproducible: comparar el rendimiento de algoritmos tabulares (SARSA, Double Q-Learning, Expected SARSA) contra este agente en Taxi-v3 con la misma semilla y configuracion.
- Validacion de pipelines de RL: comprobar que un entorno de entrenamiento, un wrapper de Gymnasium o un sistema de evaluacion funciona correctamente antes de escalar a entornos mas complejos.
- Pruebas de integracion de `stable-baselines3` o librerias similares: verificar el ciclo cargar modelo, crear entorno, ejecutar episodios y calcular recompensa media.
- Demostracion de despliegue de agentes en Hugging Face Hub: ejemplo minimo de publicacion y carga de un agente RL mediante `load_from_hub`.
- Investigacion de robustez: analizar como se comporta una politica tabular cuando se modifica el entorno (por ejemplo, activando `is_slippery=True`) para estudiar la sensibilidad de la politica aprendida.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados):

| Metrica | Dataset | Valor |
|---|---|---|
| mean_reward | Taxi-v3 | 7.56 +/- 2.71 |

No se han publicado otros resultados de benchmarks en la informacion disponible. El valor de recompensa media es positivo, lo que indica que la politica supera la linea base aleatoria en Taxi-v3, aunque el intervalo de desviacion tipica (2.71) sugiere una varianza considerable entre episodios.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB (tabla Q en memoria RAM, del orden de kilobytes).
- GPU recomendadas: no aplica; el agente se ejecuta en CPU.
- Cabe en cualquier GPU consumer y en cualquier CPU moderna; no requiere aceleracion.
- Opciones de despliegue: Python con `gymnasium` y `pickle`/`huggingface_hub`; no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el coste por paso es una consulta a un diccionario o array, del orden de microsegundos.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| q-Taxi-v4 (Eilon96) | Q-Learning tabular | Taxi-v3 | tabla 500x6 | no aplica | no disponible | Hugging Face |
| Agentes Q-Learning de referencia (stable-baselines3) | Q-Learning tabular | Taxi-v3 | tabla 500x6 | no aplica | MIT (libreria) | PyPI / GitHub |
| Agentes DQN (p. ej. CleanRL) | Deep Q-Network | Taxi-v3 / Atari | red pequena | no aplica | MIT (codigo) | GitHub |

La comparacion directa con modelos de lenguaje no procede: q-Taxi-v4 no comparte categoria ni tarea con ellos. Frente a implementaciones de referencia como las de stable-baselines3, la diferencia principal es la trazabilidad del entrenamiento y la licencia, que en este caso no esta declarada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni responde a instrucciones en lenguaje natural.
- El agente esta especializado exclusivamente en Taxi-v3; no generaliza a otros entornos ni a variantes con distinta dinamica.
- La recompensa media declarada (7.56 +/- 2.71) no esta verificada (`verified: false`) y presenta alta varianza.
- La model card no documenta hiperparametros, semillas ni numero de episodios de entrenamiento, lo que dificulta la reproducibilidad.
- La licencia no esta disponible, por lo que el uso comercial queda sin marco legal claro.
- El ejemplo de la model card referencia `Eilon96/q-Taxi-v3` en lugar de `q-Taxi-v4`, lo que puede provocar errores al cargar el modelo.
- Riesgo de sobreajuste a la dinamica determinista del entorno; con `is_slippery=True` el rendimiento puede degradarse.
- No apto para produccion en tareas de NLP, vision, agentes conversacionales ni automatizacion de codigo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Eilon96/q-Taxi-v4
- Entorno Taxi-v3 (Gymnasium): https://gymnasium.farama.org/environments/toy_text/taxi/
- Documentacion de Hugging Face Hub para RL: https://huggingface.co/docs/hub/en/models-the-hub
- stable-baselines3 (implementaciones de referencia): https://github.com/DLR-RM/stable-baselines3
- CleanRL (implementaciones de referencia): https://github.com/vwxyzjn/cleanrl
