# anatolicvs/qwen2.5-0.5b-grid-agent-rl

## Resumen

`anatolicvs/qwen2.5-0.5b-grid-agent-rl` es un repositorio de ajuste fino por refuerzo (RL) sobre `Qwen/Qwen2.5-0.5B-Instruct` que contiene dos políticas entrenadas para una tarea concreta: desplazar un robot por una rejilla de 5 x 5 emitiendo una palabra por turno, con recompensa 1 únicamente al alcanzar la meta. El autor, anatolicvs, publica ambas variantes en carpetas separadas (`ppo/` y `grpo/`), fruto de la lección `reinforcement_learning/llm_agent_rl` del repositorio `intelligentmachinevision`.

El interés no está en la capacidad general del modelo base, sino en la demostración reproducible de RL multi-turno sobre un LLM pequeño: PPO con crítico aprendido y GRPO con línea base de grupo y sin crítico, 100 actualizaciones de 256 episodios (25.600 episodios) con semilla fija 0. Con decodificación voraz, GRPO resuelve 519 de 520 pares origen-meta (99,8 %) frente a 508/520 de PPO (97,7 %) y 38/520 del modelo base (7,3 %), lo que convierte al repositorio en un caso de estudio útil para quien quiera montar pipelines de agentes con RL.

El tamaño es reducido (0,5B parámetros, pesos en bfloat16 de 1,98 GB) y la licencia Apache-2.0, por lo que es fácil de ejecutar en una sola GPU e incluso en hardware de consumo. La contrapartida es que el modelo solo es fiable dentro del formato de prompt de entrenamiento y de la tarea de rejilla: no hay evidencia de generalización a otras tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2.5), ajuste fino por RL sobre el modelo instruct |
| Parametros totales | 0,5B (heredados de Qwen2.5-0.5B-Instruct; no se detalla desglose en la model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card (heredada de Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | No se publican cuantizaciones; los pesos se distribuyen en bfloat16 y pueden convertirse a otros formatos con herramientas estándar |
| Idiomas soportados | No disponible (el prompt de entrenamiento es en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16), más tokenizer y `generation_config.json` con decodificación voraz |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B-Instruct` (revisión `7ae5576`) y se ajusta mediante aprendizaje por refuerzo en un entorno de texto: `grid_task.py` define una rejilla de 5 x 5 con origen y meta separados al menos 2 pasos y un presupuesto de pasos igual a la ruta más corta más 2. Cada episodio consiste en un diálogo multi-turno en el que el modelo emite una palabra por turno y el entorno devuelve la nueva posición; la única señal de recompensa es 1 al alcanzar la meta. Se entrenaron dos políticas: PPO con crítico aprendido (clip 0,2, peso KL 0,01) y GRPO con línea base de grupo de 8 episodios y sin crítico.

El entrenamiento se ejecutó en NVIDIA A100-SXM4-80GB con dos ejecuciones por GPU, AdamW, tasa de aprendizaje de política 2e-6, temperatura 1 durante el entrenamiento y 100 actualizaciones de 256 episodios (25.600 episodios) con semilla 0 fijada antes del entrenamiento. Durante el entrenamiento se usaron pesos en float32 y pasadas en bfloat16; los ficheros publicados contienen la política final en bfloat16. El entorno se documenta con CPython 3.12, PyTorch 2.9.1 y transformers 4.57.3, y el repositorio incluye `manifest.json` y `SHA256SUMS` para verificar la reproducibilidad exacta de los pesos.

## Capacidades

- Generación de texto autoregresiva en el formato de chat del prompt de entrenamiento, con respuestas limitadas a 8 tokens nuevos por turno.
- Navegación de agentes en entornos de rejilla 5 x 5: el modelo decide el siguiente movimiento a partir del historial de posiciones.
- Razonamiento multi-turno corto: los episodios duran en media 3,91 turnos (GRPO) y 4,74 turnos (PPO).
- Seguimiento de instrucciones dentro del prompt específico de la tarea; fuera de ese formato el comportamiento no está garantizado.
- No se documenta soporte de tool calling, function calling, visión, audio ni modo de razonamiento extendido (etiquetas think).
- Capacidades multilingües: no disponibles; la model card no reporta evaluaciones en otros idiomas.

## Casos de uso

- Investigación y docencia en RL para LLM: el repositorio sirve como ejemplo reproducible de PPO y GRPO multi-turno sobre un modelo de 0,5B, con código, manifiestos de hashes y resultados por semilla para comparar métodos.
- Prototipado de agentes de navegación en rejilla: se puede usar `grid_agent.py play` para inspeccionar trayectorias paso a paso y validar el bucle de interacción agente-entorno antes de escalar a tareas mayores.
- Evaluación comparativa de algoritmos de RL: las métricas publicadas (éxito en 520 tareas, intervalos de Wilson, turnos medios, respuestas inválidas) permiten contrastar PPO frente a GRPO y frente al modelo base en un entorno controlado.
- Banco de pruebas de reproducibilidad en GPU: el repositorio documenta cómo fijar kernels deterministas (`--deterministic`) y cuantifica el coste (13 % en PPO, 8 % en GRPO), útil para diseñar pipelines de entrenamiento auditables.
- Generación de datos sintéticos de trayectorias: las políticas entrenadas pueden rodar episodios y producir secuencias de acciones y estados para alimentar otros entrenamientos o análisis de cobertura.
- Despliegue ligero en hardware modesto: al ocupar 1,98 GB en bfloat16, cabe en GPUs de consumo y en CPU con float32, lo que facilita demos locales de agentes conversacionales de juguete.

## Benchmarks y rendimiento

Resultados publicados en la model card (decodificación voraz, evaluación en bfloat16 sobre una NVIDIA A100-PCIE-40GB):

| Modelo | Tareas totales (520) | Éxito (%) | Tareas fijas (200) | Éxito (%) | IC 95 % (%) | Turnos medios | Respuestas inválidas |
|---|---:|---:|---:|---:|---|---:|---:|
| Modelo base | 38 de 520 | 7,3 | 15 de 200 | 7,5 | [4,6; 12,0] | 5,59 | 0 |
| PPO | 508 de 520 | 97,7 | 197 de 200 | 98,5 | [95,7; 99,5] | 4,74 | 0 |
| GRPO | 519 de 520 | 99,8 | 198 de 200 | 99,0 | [96,4; 99,7] | 3,91 | 0 |

Comparativa por semillas (12 semillas por método, intervalos bootstrap del 95 %):

| Método | Semillas | Éxito final en tareas fijas, ejecuciones nuevas (%) | Semillas | README de la lección (%) |
|---|---:|---|---:|---|
| PPO | 12 | 99,1 [98,4; 99,8] | 12 | 96,4 [89,5; 100,0] |
| GRPO | 12 | 99,6 [99,3; 99,9] | 12 | 99,2 [98,0; 100,0] |

Los intervalos de PPO y GRPO se solapan tanto en las ejecuciones nuevas como en el README de la lección, por lo que una sola semilla por método no permite ordenar los algoritmos. En float32 sobre la misma A100, PPO resolvió 506 y GRPO 519 de las 520 tareas; de 720 episodios por modelo, 3 (PPO) y 0 (GRPO) terminaron de forma distinta que en bfloat16.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1,98 GB de pesos en bfloat16, más overhead de activaciones y caché KV; cabe holgadamente en GPUs de 4 GB o superiores.
- GPU recomendadas: NVIDIA A100 (usada en la evaluación), H100, y cualquier GPU con unidades bfloat16 (Ampere en adelante). En GPUs sin bfloat16, como la T4, el código ejecuta en float32.
- GPU de consumo: compatible con RTX 3090, RTX 4090 y tarjetas similares; también es viable en CPU en float32 para pruebas puntuales.
- Opciones de despliegue: la model card documenta `transformers` con `grid_agent.py`; al ser un checkpoint estándar de transformers, es susceptible de servirse con vLLM, TGI o llama.cpp tras conversión, aunque no se publican recetas específicas.
- Latencia y throughput: no disponibles. La evaluación usa decodificación voraz con un máximo de 8 tokens nuevos por turno, lo que limita el coste por paso.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `anatolicvs/qwen2.5-0.5b-grid-agent-rl` (PPO) | 0,5B | No disponible | 97,7 % en 520 tareas | Apache-2.0 | Hugging Face |
| `anatolicvs/qwen2.5-0.5b-grid-agent-rl` (GRPO) | 0,5B | No disponible | 99,8 % en 520 tareas | Apache-2.0 | Hugging Face |
| `Qwen/Qwen2.5-0.5B-Instruct` (base) | 0,5B | Heredada del base | 7,3 % en 520 tareas | Apache-2.0 | Hugging Face |

No se dispone de comparativas con otros modelos de agentes de rejilla en la información proporcionada; la única referencia es el modelo base dentro del mismo repositorio.

## Limitaciones y advertencias

- La tarea es un juego de texto sobre una rejilla 5 x 5; no se ha probado en robots reales ni en otras tareas.
- El modelo solo ha visto el formato de prompt de entrenamiento; otras formulaciones pueden romper su comportamiento.
- Se entrenó una única semilla por método, por lo que no es posible ordenar PPO y GRPO a partir de estos dos checkpoints.
- La evaluación es exacta solo para un tipo de GPU, un formato numérico y un conjunto de versiones de paquetes; otro hardware, float32 en lugar de bfloat16 u otras versiones pueden alterar decisiones ajustadas entre dos palabras.
- Riesgo de alucinación no evaluado fuera del entorno de rejilla; no hay datos sobre sesgos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero no se documentan evaluaciones de seguridad ni de robustez en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anatolicvs/qwen2.5-0.5b-grid-agent-rl
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio de código y lección: https://github.com/anatolicvs/intelligentmachinevision (carpeta `reinforcement_learning/llm_agent_rl`)
