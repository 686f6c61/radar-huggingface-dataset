# mark-0207/dinofilm-moe-10k

## Resumen

DinoFiLM-MoE 10K es un agente de aprendizaje por refuerzo (PPO) entrenado para jugar al juego Chrome Dino a partir de 10 variables de estado en bruto, sin temporizacion de salto codificada a mano. Lo desarrolla el usuario de Hugging Face mark-0207 y se publica bajo licencia MIT con el identificador `mark-0207/dinofilm-moe-10k`.

El modelo combina una condicion FiLM basada en la velocidad del juego con una capa de mezcla de expertos (Top-2, 3 expertos) y cabezas separadas de actor y critico. Con solo 9.243 parametros entrenables en FP32 (aproximadamente 39 KB), es un ejemplo de politica compacta para entornos de simulacion con fisica replicada en NumPy (gravedad, caida rapida, rampa de velocidad de 7,5 a 18 y 5 tipos de obstaculos con colisiones AABB).

Su relevancia es practica y demostrativa: sirve como referencia minima de un agente PPO con MoE y FiLM, es exportable a un reproductor HTML y se puede ejecutar en el navegador, lo que facilita estudiar el bucle entrenamiento-evaluacion-despliegue con un coste computacional muy bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP con condicion FiLM por velocidad y capa MoE Top-2 (3 expertos) |
| Parametros totales | 9.243 (FP32, ~39 KB) |
| Parametros activos | 2 de 3 expertos por inferencia (MoE Top-2) |
| Longitud de contexto | No aplica (estado de 10 variables por paso) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32) |
| Idiomas soportados | Ingles (etiqueta `en`; el modelo no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | State dict de PyTorch (`checkpoints/best.pt`) |

## Arquitectura y entrenamiento

La red contiene un codificador `Linear 10 -> 40` seguido de LayerNorm y activacion SiLU. Sobre el estado oculto se aplica una modulacion FiLM (γ, β) generada a partir de la velocidad en bruto `obs[:,4:5]`. Despues hay una capa MoE con enrutamiento Top-2 sobre 3 expertos de dimension oculta 32 y una perdida de balanceo de carga. La salida se divide en una cabeza de actor con tres acciones (RUN, JUMP, DUCK+caida rapida) y una cabeza de critico.

El entrenamiento se realiza con PPO en un entorno vectorizado de Chrome Dino implementado en NumPy puro (`src/dino_env.py`), que reproduce la fisica del juego original: gravedad, caida rapida, rampa de velocidad de 7,5 a 18, cinco tipos de obstaculos (dos cactus y tres altitudes de pterodactilo) y colisiones AABB. La observacion es un vector de 10 variables sin normalizar y sin informacion temporal: `[y, vy, on_ground, ducking, speed_norm, dx1, w1, h1, y_bot1, dx2]`. El checkpoint publicado (`checkpoints/best.pt`, actualizacion 310) corresponde a un estado intermedio del entrenamiento.

## Capacidades

- Control de politica para el juego Chrome Dino: decide entre correr, saltar y agacharse con caida rapida.
- Aprendizaje por refuerzo con PPO y valor critico para estimacion de retorno.
- Condicionamiento FiLM por velocidad del juego, sin codificacion manual de tiempos de salto.
- Enrutamiento MoE Top-2 con 3 expertos y perdida de balanceo de carga.
- Exportacion de repeticiones a HTML (`outputs/dino_replay.html`) para reproducirlas en el navegador.
- Grabacion de video en bucle del agente jugando (`outputs/ai_playing.mp4`).
- No soporta tool calling, function calling, agentes multi-paso, vision, audio ni generacion de texto.

## Casos de uso

- Investigacion de politicas compactas para RL: sirve para estudiar como FiLM y MoE afectan al rendimiento de un agente PPO con menos de 10.000 parametros, sin necesidad de GPUs de gran capacidad.
- Demostracion educativa de PPO end-to-end: el repositorio incluye entorno vectorizado, entrenador y evaluador, lo que permite reproducir el bucle completo desde cero.
- Despliegue web de agentes: la exportacion a HTML y la demo en Hugging Face Spaces permiten mostrar una politica entrenada ejecutandose en el navegador del usuario sin backend.
- Pruebas de ablacion de arquitectura: la separacion entre codificador, FiLM y MoE facilita comparar variantes (sin FiLM, sin MoE, Top-1 frente a Top-2) con el mismo entorno.
- Benchmark de entornos propios: el entorno `src/dino_env.py` replicado en NumPy se puede usar como banco de pruebas rapido para nuevos algoritmos de RL.
- Generacion de material audiovisual para articulos tecnicos: el script `src/record.py` produce videos en bucle del agente jugando, utiles en blogs y presentaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Datos de rendimiento del entrenamiento y evaluacion indicados en la model card:

| Metrica | Valor |
|---|---|
| Checkpoint | `checkpoints/best.pt` (actualizacion 310) |
| Mejor puntuacion media muestreada (entrenamiento) | ~939 |
| Rollouts voraces | Superan segmentos de prueba de 1.800 pasos en 7 de 8 semillas (500-504, 506-507), ~30 obstaculos superados por segmento |
| Demo en navegador | Juego sin fin con pesos en vivo y reinicio automatico |

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 MB; el modelo ocupa aproximadamente 39 KB en FP32.
- GPU recomendadas: ninguna en concreto; funciona en CPU y en cualquier GPU consumer o profesional (A100, H100, RTX 4090, etc.).
- Cabe en cualquier GPU consumer por su tamano insignificante, y tambien en entornos sin GPU.
- Opciones de despliegue: script propio de evaluacion (`src/play.py`), exportacion a HTML (`web/game.html`), demo en Hugging Face Spaces y ejecucion en navegador. No se documenta soporte para vLLM, TGI, Ollama ni llama.cpp.
- Latencia y throughput: no disponibles de forma explicita; el coste computacional por paso es minimo al tratarse de una red MLP con menos de 10.000 parametros.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DinoFiLM-MoE 10K | 9.243 | No aplica (estado de 10 variables) | ~939 de puntuacion media muestreada; 7 de 8 semillas superan segmentos de 1.800 pasos | MIT | Hugging Face + Space jugable |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre otros agentes de RL publicados para Chrome Dino en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint es de mitad de entrenamiento (actualizacion 310); los resultados pueden variar en semillas distintas a las reportadas.
- No es un modelo de lenguaje: no genera texto, no comprende instrucciones y no soporta multilingualidad; la etiqueta `en` se refiere al contexto del autor.
- Depende del entorno simulado `src/dino_env.py` y de la correspondencia entre sus 10 variables de observacion y el juego; no se garantiza transferencia al Chrome Dino real.
- El rendimiento voraz falla en 1 de las 8 semillas de prueba (500-504, 506-507), por lo que existe variabilidad entre ejecuciones.
- No documenta sesgos, riesgos de alucinacion, ni latencia/throughput; cualquier uso en produccion requeriria medir estos extremos.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion y aviso de licencia; no se especifican restricciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/mark-0207/dinofilm-moe-10k
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/mark-0207/dinofilm-moe
- Video de juego (90 s): https://huggingface.co/mark-0207/dinofilm-moe-10k/resolve/main/outputs/ai_playing.mp4
- Poster: https://huggingface.co/mark-0207/dinofilm-moe-10k/resolve/main/outputs/poster.png
