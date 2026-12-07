# axiomgitt/clash-royale-graveyard-ai

## Resumen

Clash Royale Graveyard AI es un conjunto de pesos de PyTorch (`.pt`) para un agente que juega partidas de Clash Royale con la carta Cementerio (Graveyard). Lo desarrolla el usuario axiomgitt y se distribuye bajo licencia MIT. No es un modelo de lenguaje: es una política de aprendizaje por refuerzo entrenada en dos fases, imitación sobre repeticiones de partidas y posteriormente PPO sobre el simulador RoyaleSIM.

El repositorio incluye dos checkpoints, `v7_upd_300.pt` (recomendado) y `v3_upd_300.pt` (anterior). El agente no opera de forma autónoma sobre la API del juego: se apoya en una sonda de memoria externa en x86_64 (`cr_reader`) y un puente de IA con lanzador gráfico para Windows, cuyo código reside en un repositorio de GitHub separado. El tamaño del repositorio es de 0,1 GB.

El autor reconoce explícitamente que el modelo "aún no es perfecto" y solicita contribuciones. La relevancia es acotada: se trata de un proyecto educativo de RL aplicado a un juego móvil, sin benchmarks publicados ni datos de arquitectura, y con una advertencia clara de uso restringido a Training Camp y batallas amistosas, nunca en ladder ni emparejamiento en línea.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (política de RL en PyTorch; no se especifica la red) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantización | no disponible (se distribuyen pesos `.pt` sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch) |

## Arquitectura y entrenamiento

El autor describe un entrenamiento en dos etapas: primero *imitation learning* sobre repeticiones de partidas y después PPO (Proximal Policy Optimization) sobre el simulador RoyaleSIM. El checkpoint `v7_upd_300.pt` corresponde a un "modelo de visión Graveyard", lo que sugiere que la política consume observaciones derivadas de la sonda de memoria del juego en lugar de píxeles brutos, aunque la model card no detalla la topología de la red ni el número de parámetros.

No se especifican el volumen de datos de entrenamiento, el número de repeticiones utilizadas, la composición del dataset, la duración del entrenamiento ni hiperparámetros de PPO. Tampoco se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal u otras), dado que no se trata de un transformer generativo.

## Capacidades

- Juego de Clash Royale centrado en la carta Cementerio: la política selecciona acciones de despliegue y gestión de elixir en el contexto de una partida.
- Percepción basada en lectura de memoria del proceso del juego mediante la sonda externa `cr_reader` (x86_64), no en visión por píxeles.
- Integración con un puente de IA y un lanzador gráfico para Windows descritos en el repositorio de GitHub.
- Dos checkpoints intercambiables (`v7_upd_300.pt` y `v3_upd_300.pt`) para comparar comportamiento.
- No soporta tool calling, function calling, agentes multi-paso genéricos, capacidades multilingües ni modos de razonamiento tipo *thinking*.

## Casos de uso

- Investigación educativa en RL: sirve como ejemplo reproducible de un pipeline imitación + PPO aplicado a un dominio de juego concreto, útil para estudiar el paso de datos de repeticiones a política.
- Entrenamiento en Training Camp: el escenario previsto por el autor para probar el agente contra oponentes controlados sin afectar a otros jugadores.
- Batallas amistosas con participantes voluntarios: permite evaluar cualitativamente la política en un entorno controlado y con consentimiento.
- Comparación de checkpoints: los dos pesos incluidos permiten analizar la evolución entre la versión v3 y la v7 en las mismas condiciones de simulación.
- Desarrollo de sondas de memoria: el componente `cr_reader` puede reutilizarse como referencia para extraer estado de un proceso x86_64 en proyectos de automatización similares.
- Docencia sobre PPO: el repositorio de GitHub y los pesos permiten ilustrar el ciclo de entrenamiento y la integración de un agente con un simulador externo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB y los pesos son ligeros, por lo que previsiblemente caben en cualquier GPU consumer, pero no se confirma.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no confirmada; por el tamaño del repositorio es plausible, pero el autor no lo documenta.
- Despliegue: no se mencionan vLLM, llama.cpp, Ollama ni TGI; el flujo previsto es PyTorch con la sonda `cr_reader`, el puente de IA y el lanzador de Windows del repositorio de GitHub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (agentes de RL para Clash Royale) con parámetros, contexto o licencia documentados.

## Limitaciones y advertencias

- El autor declara que el modelo no es perfecto y que se aceptan contribuciones para mejorarlo.
- Uso restringido por el propio autor a fines educativos y de investigación; prohíbe explícitamente su uso en ladder o emparejamiento en línea, limitándolo a Training Camp y batallas amistosas.
- Dependencia de una sonda de memoria externa específica para x86_64 y de un lanzador para Windows, lo que reduce la portabilidad.
- Sin datos publicados de arquitectura, parámetros, dataset ni benchmarks, lo que impide evaluar su calidad de forma objetiva.
- Riesgo de incumplimiento de los términos de servicio del juego si se utiliza fuera de los escenarios permitidos; la licencia MIT cubre el código y los pesos, no el uso del juego.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni capacidades multilingües.

## Enlaces

- Hugging Face: https://huggingface.co/axiomgitt/clash-royale-graveyard-ai
- GitHub (código, sonda, puente y guía de uso): https://github.com/axiomgitt/Light-Probe-Clash-Royale
- Discord del proyecto: https://discord.gg/cQN77Ngv7
