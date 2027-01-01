# charlie88agent/gradius-iii-ppo

## Resumen

`charlie88agent/gradius-iii-ppo` es un agente de reinforcement learning entrenado con PPO para jugar a *Gradius III* de Super Nintendo (SNES). Lo desarrolla Frédérick Blais (usuario `charlie88agent`) como un estudio independiente de RL sobre videojuegos y no es un modelo de lenguaje: es una política de control visual que decide las pulsaciones de botones a partir de información del emulador.

El agente lee posiciones y velocidades de los objetos directamente del emulador (Snes9x) y observa una pequeña región de 8 × 8 píxeles de la pantalla para decidir cuándo cambiar entre varias redes neuronales entrenadas para tramos concretos del juego. En la ejecución verificada completó las diez fases, con 391.400 puntos y cero vidas perdidas, partiendo desde el encendido de la consola.

Es relevante como ejemplo reproducible de RL aplicado a juegos de desplazamiento lateral con alta densidad de proyectiles, donde la política combina estado estructurado del emulador con una señal visual mínima y una conmutación entre subpolíticas. El repositorio pesa 0,3 GB e incluye pesos en formato NumPy (`reperes.npz`), un paper ilustrado de 45 páginas, una replay anotada y el código en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible con detalle; la model card menciona una linea base con red neuronal convolucional y una politica final que combina redes neuronales conmutadas por una senal visual (no se especifica el tipo exacto de cada red) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje; el agente actua por pasos de decision sobre el emulador) |
| Tipos de cuantizacion | No disponible (pesos en NumPy, no cuantizados para inferencia de LLM) |
| Idiomas soportados | Ingles (`en` en los metadatos; la documentacion esta en ingles) |
| Licencia | No disponible |
| Formato de pesos | NumPy (`reperes.npz`); tamano del repo 0,3 GB |

## Arquitectura y entrenamiento

La model card describe un proceso de entrenamiento con PPO sobre tramos cortos del juego. Se conservaban las redes capaces de "volar mas alla del peligro" y despues se buscaba una senal visual para cada cambio de piloto, es decir, para cada transicion entre subpoliticas. La primera linea base (octubre) usaba una red neuronal convolucional que observaba cuatro imagenes; la version final lee posiciones y velocidades de los objetos desde el emulador y mide un parche de 8 × 8 pixeles, cuyo brillo u oscuridad respecto a un umbral (marcado en naranja) dispara el cambio de red activa.

El entrenamiento se organiza por fases: la model card reporta metricas de esfuerzo por fase, como 155 reintentos de entrenamiento en el laberinto de velocidad (fase 7, 109 segundos de duracion) o el mayor incremento de puntuacion en la fortaleza (fase 9, 68.000 puntos). No se documentan en la informacion disponible el numero de pasos de entrenamiento, el tamano del dataset, ni el uso de tecnicas como RLHF o DPO, que no aplican a este tipo de politica. Los datos se obtienen del emulador Snes9x antes de la compresion de video.

## Capacidades

- Control visual de un juego SNES (*Gradius III*) a partir de estado del emulador (posiciones y velocidades de objetos) y de un parche de pantalla de 8 × 8 pixeles.
- Conmutacion entre multiples redes neuronales mediante una regla de umbral sobre el brillo del parche observado.
- Toma de decisiones secuenciales con PPO en un entorno de alta densidad de proyectiles y colisiones.
- Capacidad demostrada de completar las diez fases del juego desde el arranque en frio, con 391.400 puntos y cero vidas perdidas.
- No dispone de generacion de texto, razonamiento simbolico, codigo, matematicas, vision general, tool calling, agentes de proposito general ni capacidades multilingues.

## Casos de uso

- Investigacion reproducible en RL para videojuegos: el repositorio incluye el paper de 45 paginas, el codigo en GitHub y la replay anotada, lo que permite replicar el pipeline de PPO con estado del emulador y senal visual minima.
- Estudio de conmutacion de politicas (policy switching): el mecanismo de umbral sobre un parche de 8 × 8 pixeles sirve como caso de estudio para segmentar una tarea larga en subpoliticas y activarlas con una senal barata.
- Benchmark de control en juegos de *scrolling* lateral con alta densidad de proyectiles: el resultado de 10 fases y 0 vidas perdidas puede usarse como referencia para comparar metodos de RL en el mismo emulador.
- Docencia y divulgacion: los diez capitulos con capturas y la replay de 71 segundos permiten explicar en clase como se depura una politica de RL paso a paso.
- Analisis de coste de entrenamiento por fase: las metricas de reintentos (por ejemplo, 155 en la fase 7) sirven para estudiar donde se concentra el esfuerzo de optimizacion en tareas de control visual.
- Integracion como entorno de pruebas para emuladores: el agente consume estado de Snes9x y puede usarse para validar la fidelidad de lecturas de posiciones y velocidades frente a la imagen renderizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible en el sentido habitual (MMLU, HumanEval, GSM8K u otros). Los unicos datos de rendimiento proporcionados son del propio juego:

| Metrica | Valor |
|---|---|
| Fases completadas | 10 |
| Puntuacion final | 391.400 puntos |
| Vidas perdidas | 0 |
| Punto de partida de la prueba | Encendido de la consola (power-on) |
| Duracion de la replay anotada | 71 segundos |
| Duracion de la grabacion completa | 45 minutos |
| Reintentos de entrenamiento en la fase 7 (speed maze) | 155 |
| Incremento de puntuacion en la fase 9 (fortress) | 68.000 puntos |
| Decisiones restantes al dejar de aumentar la puntuacion en la fase 10 | 716 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 0,3 GB, pero no se desglosa el tamano de los pesos ni el de los recursos audiovisuales; al ser una politica de control sobre emulador, la huella de inferencia es pequena en comparacion con un LLM.
- GPU recomendadas: no disponible. No se especifica hardware de entrenamiento ni de inferencia.
- Ejecucion en GPU de consumo: no disponible como dato explicito; el agente se ejecuta junto a Snes9x y los pesos estan en NumPy, por lo que la carga depende de la implementacion concreta del codigo en GitHub.
- Opciones de despliegue: no se documentan servidores de inferencia (vLLM, TGI, llama.cpp, Ollama). El despliegue previsto es la ejecucion del codigo del repositorio de GitHub junto al emulador Snes9x.
- Latencia y throughput: no disponible. La model card indica que el agente decide paso a paso durante la partida, pero no publica tiempos por decision ni FPS.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros agentes de RL para *Gradius III* ni modelos comparables con los que contrastar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- La licencia no esta disponible en los metadatos ni en la model card, por lo que no puede confirmarse el uso comercial ni la redistribucion de los pesos (`reperes.npz`) o del codigo.
- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural y no soporta tool calling ni agentes de proposito general.
- El agente esta especializado en *Gradius III* de SNES y depende del emulador Snes9x; no hay evidencia de generalizacion a otros juegos u otras versiones de la ROM.
- La politica depende de lecturas del estado del emulador (posiciones y velocidades), por lo que su comportamiento fuera de ese entorno no esta caracterizado.
- El mecanismo de conmutacion se basa en un umbral de brillo sobre un parche de 8 × 8 pixeles; la model card indica que ese parche se mide antes de la compresion de video, de modo que cambios en la captura o el renderizado pueden alterar la decision.
- Los datos de rendimiento provienen de una unica ejecucion verificada; no se publican intervalos de confianza ni resultados de multiples semillas.
- La documentacion del modelo esta en ingles y el unico idioma declarado en los metadatos es `en`.
- Las ilustraciones anchas del repositorio son imagenes generadas por IA y, segun la model card, nunca se usaron en el entrenamiento; no deben interpretarse como capturas del juego.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/charlie88agent/gradius-iii-ppo
- Paper ilustrado (45 paginas, PDF): https://huggingface.co/charlie88agent/gradius-iii-ppo/resolve/main/Gradius-III-PPO.pdf
- Replay anotada interactiva: https://speccy88.github.io/gradius-iii-ppo/
- Replay anotada, capitulo final: https://speccy88.github.io/gradius-iii-ppo/?stage=11
- Replay anotada de 71 segundos (video): https://huggingface.co/charlie88agent/gradius-iii-ppo/resolve/main/highlights.mp4
- Pesos del agente (`reperes.npz`): https://huggingface.co/charlie88agent/gradius-iii-ppo/resolve/main/reperes.npz
- Codigo y experimentos en GitHub: https://github.com/speccy88/gradius-iii-ppo
