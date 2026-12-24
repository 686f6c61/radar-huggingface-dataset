# anatolicvs/qwen2.5-0.5b-grid-agent-rl

## Resumen

`anatolicvs/qwen2.5-0.5b-grid-agent-rl` es un repositorio de ajuste fino por refuerzo (RL) sobre `Qwen/Qwen2.5-0.5B-Instruct` que contiene dos politicas entrenadas, una con PPO y otra con GRPO, para resolver una tarea de agente multi-turno: mover un robot por una cuadricula de 5 x 5 emitiendo una sola palabra por turno hasta alcanzar el objetivo. El autor es anatolicvs y el trabajo forma parte de la leccion `reinforcement_learning/llm_agent_rl` del repositorio divulgativo intelligentmachinevision.

El interes no esta en el tamano (0,5 mil millones de parametros, contexto de 32.768 tokens heredado del modelo base) sino en la metodologia: demostrar que RL con recompensa binaria (1 al llegar al objetivo) y sin datos supervisados adicionales convierte un modelo instruct de 0,5B con un 7,3 % de exito en un agente que resuelve el 97,7 % (PPO) y el 99,8 % (GRPO) de las 520 tareas posibles. Todo el pipeline es reproducible: pesos con SHA-256, codigo de entrenamiento publico, entorno fijado con `uv.lock` y analisis de la variabilidad entre semillas.

Es relevante ahora porque RNA/GRPO se han consolidado como tecnicas estandar para entrenar agentes LLM con tool use, y este repositorio es un caso de estudio barato, auditable y ejecutable en una sola GPU consumer, util para entender los detalles practicos de PPO con critico frente a GRPO con linea base de grupo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), fine-tuning por RL con PPO y GRPO |
| Parametros totales | Aproximadamente 0,5B (0,49B en el modelo base Qwen2.5-0.5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredado de Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | Los ficheros publicados son `model.safetensors` en bfloat16; no se distribuyen variantes GGUF, AWQ ni GPTQ |
| Idiomas soportados | No disponible en la model card; el modelo base Qwen2.5 soporta multiples idiomas, pero el ajuste RL solo se ha evaluado con prompts en ingles del formato fijo |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16), dos subcarpetas `ppo/` y `grpo/` con tokenizer y `generation_config.json` en decodificacion greedy |
| Modelo base | `Qwen/Qwen2.5-0.5B-Instruct`, revision `7ae5576` |
| Tamano en disco | 1,98 GB de pesos (2,0 GB de repositorio) |

## Arquitectura y entrenamiento

El modelo es un Qwen2.5-0.5B-Instruct sin cambios estructurales. El RL se aplica en dos variantes: PPO con critico aprendido (`ppo/`) y GRPO con linea base de grupo y sin critico (`grpo/`). Se entrenaron 100 actualizaciones de 256 episodios (25.600 episodios por metodo) con semilla 0 fijada antes del entrenamiento. Compuerta del problema: cuadricula de 5 x 5, inicio y meta a distancia Manhattan de al menos 2, presupuesto de pasos igual a la ruta mas corta mas 2. La recompensa es 1 al alcanzar la meta y 0 en el resto.

Hiperparametros: AdamW, learning rate de la politica 2e-6, clip de PPO 0,2, peso KL 0,01, grupos de 8 episodios, temperatura 1 durante el entrenamiento. Entorno: CPython 3.12, PyTorch 2.9.1, transformers 4.57.3, sobre NVIDIA A100-SXM4-80GB con dos ejecuciones por GPU. El entrenamiento usa pesos en float32 y forward en bfloat16; los ficheros publicados guardan la politica final en bfloat16. La flag `--deterministic` de `agent_rl.py` fija kernels deterministas y el workspace de cuBLAS, con un sobrecoste medido del 13 % (PPO) y del 8 % (GRPO) por actualizacion.

## Capacidades

- Generacion de texto autoregresiva en formato de chat (heredado de Qwen2.5-0.5B-Instruct).
- Politica de agente multi-turno: emite una palabra por turno en respuesta al prompt fijo de `grid_task.py`; `grid_agent.py` limita la generacion a 8 tokens nuevos por turno.
- Planificacion de trayectoria a corto plazo en un entorno discreto 5 x 5 (coordenadas de inicio y meta en el prompt).
- Decodificacion determinista (greedy) activada por defecto en `generation_config.json`.
- Razonamiento multi-paso: los episodios resueltos requieren entre 3,91 y 4,74 turnos de media.
- No hay soporte documentado de tool calling general, function calling, capacidades de vision, audio ni modo "thinking".

## Casos de uso

- Investigacion en RL para LLMs: comparar PPO con critico frente a GRPO con linea base de grupo sobre un problema verificable con recompensa exacta y reproducible, sin necesidad de infraestructura grande.
- Docencia y cursos sobre agentes LLM: el repositorio incluye `grid_agent.py play` y `evaluate` para visualizar paso a paso como un modelo de 0,5B aprende a navegar; la evaluacion de las 520 tareas tarda minutos en una A100 40GB.
- Evaluacion de la estabilidad del entrenamiento: la model card reporta intervalos bootstrap sobre 12 semillas por metodo (PPO 99,1 % [98,4-99,8] y GRPO 99,6 % [99,3-99,9] en runs deterministas), util para disenar protocolos de evaluacion con varianza controlada.
- Validacion de entornos de RL: sirve como banco de pruebas para pipelines de RLHF/RLAIF antes de escalar a modelos de 7B o 70B, gracias a que el codigo de trainer (`agent_rl.py`) y el entorno (`grid_task.py`) son reutilizables.
- Base para agentes con memoria de estado: el formato de prompt y el bucle de turnos del ejemplo se pueden adaptar a tareas de navegacion en grafos, puzzles o juegos por turnos con recompensa binaria.
- Despliegue en entornos con GPU limitada para demostraciones interactivas: 0,5B en bfloat16 cabe en cualquier GPU con 2 GB de VRAM y puede servirse con `transformers` sin cuantizacion adicional.

## Benchmarks y rendimiento

Resultados publicados en la model card. Evaluacion en bfloat16 sobre una NVIDIA A100-PCIE-40GB con decodificacion greedy. "Todos los pares" son las 520 celdas de la cuadricula a distancia Manhattan >= 2; "fijos" son los 200 pares del log de entrenamiento con intervalo de Wilson al 95 %.

| Modelo | Exito en 520 tareas | % | Exito en 200 fijas | % | IC 95 % | Turnos medios | Respuestas invalidas |
|---|---:|---:|---:|---:|---|---:|---:|
| Base (Qwen2.5-0.5B-Instruct) | 38 de 520 | 7,3 | 15 de 200 | 7,5 | [4,6; 12,0] | 5,59 | 0 |
| PPO | 508 de 520 | 97,7 | 197 de 200 | 98,5 | [95,7; 99,5] | 4,74 | 0 |
| GRPO | 519 de 520 | 99,8 | 198 de 200 | 99,0 | [96,4; 99,7] | 3,91 | 0 |

En float32 sobre la misma GPU (caso de GPUs sin unidades bfloat16, como la T4), PPO resuelve 506/520 y GRPO 519/520; en 720 episodios por modelo, PPO cambio su trayectoria en 3 casos y GRPO en ninguno.

Variabilidad entre semillas (12 semillas por metodo, runs nuevos con `--deterministic`):

| Metodo | Semillas | Exito final en tareas fijas (%) | Semillas (README de la leccion) | Exito (%) |
|---|---:|---|---:|---:|
| PPO | 12 | 99,1 [98,4; 99,8] | 12 | 96,4 [89,5; 100,0] |
| GRPO | 12 | 99,6 [99,3; 99,9] | 12 | 99,2 [98,0; 100,0] |

Los intervalos de PPO y GRPO se solapan en ambos conjuntos, por lo que un unico seed (como el 0 publicado) no permite ordenar los dos metodos.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1 GB en bfloat16 (pesos 0,99 GB cada politica) y ~2 GB en float32; margen practico de 2-4 GB incluyendo cache KV para prompts cortos del juego.
- GPUs recomendadas: cualquier GPU con unidades bfloat16 (A100, H100, L40S, RTX 30/40/50, Apple Silicon via MPS) para reproducir los numeros exactos publicados; en GPUs sin bfloat16 (T4, V100) se ejecuta en float32 con ligeras diferencias en tareas de frontera.
- Cabe en GPU consumer: si, en cualquier GPU con 4 GB o mas (GTX 1650 4GB, RTX 3050 6GB, RTX 4060, RTX 4090, portatiles con 8 GB).
- Opciones de despliegue: `transformers` (API estandar), el script propio `grid_agent.py`; servible tambien con vLLM, TGI, Ollama o llama.cpp tras conversion a GGUF, aunque el repositorio solo distribuye safetensors y no hay ficheros GGUF oficiales.
- Latencia y throughput: no disponibles de forma explicita; en el log se reporta que 520 episodios se resuelven en pocos minutos en A100-PCIE-40GB con bfloat16 y decodificacion greedy (8 tokens maximos por turno), lo que implica una velocidad de varios episodios por segundo en una sola GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en esta tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `anatolicvs/qwen2.5-0.5b-grid-agent-rl` (GRPO) | ~0,5B | 32.768 | 519/520 | Apache 2.0 | Hugging Face (repo propio) |
| `anatolicvs/qwen2.5-0.5b-grid-agent-rl` (PPO) | ~0,5B | 32.768 | 508/520 | Apache 2.0 | Hugging Face (repo propio) |
| `Qwen/Qwen2.5-0.5B-Instruct` | ~0,5B | 32.768 | 38/520 | Apache 2.0 | Hugging Face (oficial) |
| `Qwen/Qwen2.5-1.5B-Instruct` | ~1,5B | 32.768 | No evaluado en la model card | Apache 2.0 | Hugging Face (oficial) |
| `Qwen/Qwen2.5-0.5B` (base) | ~0,5B | 32.768 | No aplicable (no instruct) | Apache 2.0 | Hugging Face (oficial) |

No se han publicado comparaciones con otros agentes RL de 0,5B en la informacion disponible; el benchmark de la model card solo contrasta con el modelo base del que parte.

## Limitaciones y advertencias

- Dominio especifico: la tarea es un juego de texto en una cuadricula 5 x 5. Nadie ha probado los modelos en un robot real ni en otras tareas.
- Dependencia del prompt: los modelos solo han visto el formato de prompt de `grid_task.py`; otra redaccion puede degradar el comportamiento.
- Evaluacion con un unico seed publicado: la model card advierte que un seed por metodo no permite ordenar PPO y GRPO; las conclusiones sobre cual es mejor necesitan usar los 12 seeds de la leccion.
- Reproducibilidad numerica limitada: la decodificacion greedy hace las evaluaciones deterministas solo para un mismo tipo de GPU, numero de precisión y versiones de paquetes; cambiar a float32 o a otra GPU puede alterar decisiones ajustadas entre tokens.
- Sesgos del modelo base: al heredar Qwen2.5-0.5B-Instruct conserva sus sesgos y tendencia a la alucinacion, aunque la politica RL reduce drasticamente la generacion libre al restringir la salida a una palabra por turno.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los modelos solo tienen sentido para la tarea del juego, no como chatbot general.
- Caveat de produccion: es una demo educativa, no un agente listo para produccion; no hay evaluacion de robustez frente a entradas adversariales ni de seguridad.
- Falta de datos: no se documentan idiomas soportados tras el ajuste, ni latencias medidas, ni variantes cuantizadas oficiales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anatolicvs/qwen2.5-0.5b-grid-agent-rl
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Codigo de entrenamiento y leccion: https://github.com/anatolicvs/intelligentmachinevision (carpeta `reinforcement_learning/llm_agent_rl`)
- Scripts incluidos en el repo: `grid_agent.py` (juego y evaluacion) y `grid_task.py` (formato de prompt y reglas)
