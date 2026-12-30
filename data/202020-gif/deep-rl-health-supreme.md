# 202020-gif/deep-rl-health-supreme

## Resumen
`deep-rl-health-supreme` es un agente de reinforcement learning entrenado por el usuario 202020-gif con Sample Factory 2.1.1 sobre el entorno ViZDoom 1.2.4 `doom_health_gathering_supreme`. El objetivo del entorno es navegar por una escena 3D de Doom recogiendo botiquines para mantenerse con vida, una tarea de control continuo con observaciones visuales y recompensa densa.

El entrenamiento terminó a los 16.007.168 frames y el autor reporta una recompensa media de 10,1257 ± 4,8965 (`true_objective`, sin recompensas auxiliares de entrenamiento) evaluada durante 60 episodios con `--no_render` y semilla 657. El repositorio ocupa 0,0 GB y no incluye información sobre arquitectura, tamaño ni licencia, por lo que su interés práctico se limita a la reproducibilidad experimental del pipeline de Sample Factory y ViZDoom.

Es relevante para desarrolladores e investigadores que quieran reproducir baselines de RL visual en entornos gymnasium-style con Sample Factory; no es un modelo de lenguaje ni tiene capacidades de generación de texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (agente de RL entrenado con Sample Factory 2.1.1 sobre ViZDoom 1.2.4) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | checkpoint de Sample Factory (`config.json` y `checkpoint_p0`) |

## Arquitectura y entrenamiento
No se detalla la arquitectura de la red ni el número de parámetros en la model card. El entrenamiento se realizó con Sample Factory 2.1.1 sobre el entorno ViZDoom 1.2.4 `doom_health_gathering_supreme` y finalizó a los 16.007.168 frames. La recompensa reportada corresponde a `true_objective`, excluyendo recompensas auxiliares de entrenamiento.

No se indica en la información disponible qué algoritmo concreto de RL se empleó (PPO u otro), qué hiperparámetros se usaron, si hubo currículo, aumentación de datos o mecanismos de decodificación/atención especiales. Para reproducir la evaluación se indica colocar `config.json` y `checkpoint_p0` en `train_dir/health252` y ejecutar `python -m sf_examples.vizdoom.enjoy_vizdoom --env=doom_health_gathering_supreme --experiment=health252 --num_workers=1 --no_render --max_num_episodes=60 --max_num_frames=200000 --seed=657`.

## Capacidades
- Control visual en el entorno `doom_health_gathering_supreme`: el agente toma observaciones del juego y produce acciones para recoger ítems de salud.
- Ejecución de políticas entrenadas mediante el script `sf_examples.vizdoom.enjoy_vizdoom`.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni razonamiento simbólico.
- No tiene capacidades multilingües ni de generación de texto, código o matemáticas.
- No se documentan capacidades especiales (vision-language, audio, modo de razonamiento, etc.) más allá de la percepción visual inherente al entorno ViZDoom.

## Casos de uso
- Reproducción de baselines de RL visual: cargar `config.json` y `checkpoint_p0` en `train_dir/health252` y lanzar el comando de evaluación proporcionado para validar la recompensa media reportada (10,13 ± 4,90) sobre 60 episodios.
- Comparación de algoritmos de Sample Factory: usar este checkpoint como referencia de un run concreto (16.007.168 frames, semilla 657) frente a otras semillas o configuraciones en el mismo entorno.
- Benchmarking de entornos ViZDoom: emplear `doom_health_gathering_supreme` como tarea de control para medir la sensibilidad de distintos pipelines de entrenamiento a la recompensa densa de recogida de salud.
- Docencia en RL con observaciones visuales: ilustrar el ciclo entrenamiento-evaluación con `--no_render` y métricas agregadas (media y desviación poblacional) sobre una lista de retornos registrados.
- Depuración de pipelines de reproducción: comprobar que el checkpoint se carga correctamente en Sample Factory 2.1.1 y que las versiones de ViZDoom 1.2.4 son compatibles.
- Analítica de estabilidad: usar el CSV de retornos (`returns.csv`) y la desviación estándar reportada para estudiar la varianza de la política en una tarea de supervivencia de recompensa positiva pero ruidosa.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`):

| Tarea | Dataset/entorno | Métrica | Valor |
|---|---|---|---|
| Reinforcement learning | doom_health_gathering_supreme | Mean reward | 10,12566667 ± 4,89646007 |

El autor indica que la media de 60 episodios es 10,125667 con desviación estándar poblacional 4,896460; restando la desviación se obtiene 5,229207. Estas mediciones son autodeclaradas y las observaciones brutas están en `returns.csv`. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware
- No se especifica VRAM ni tamaño del modelo; el repositorio ocupa 0,0 GB y el checkpoint no declara número de parámetros.
- No se especifican GPU recomendadas (A100, H100, RTX 4090 u otras) en la documentación disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue indicadas: Sample Factory 2.1.1 con ViZDoom 1.2.4, mediante el comando `python -m sf_examples.vizdoom.enjoy_vizdoom`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un agente de RL).
- Latencia y throughput estimados: no disponibles; el comando de evaluación contempla un límite de 60 episodios y 200.000 frames.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Parámetros | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `202020-gif/deep-rl-health-supreme` | Agente de RL (Sample Factory) | doom_health_gathering_supreme | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| Otros checkpoints de Sample Factory en ViZDoom | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado modelos comparables concretos en la información proporcionada.

## Limitaciones y advertencias
- Los resultados son autodeclarados y no verificados (`verified: false`); la media y desviación provienen de 60 episodios registrados localmente.
- No se especifica la arquitectura, el tamaño del modelo ni la licencia, por lo que no se puede evaluar su uso comercial ni su integración.
- No hay información sobre sesgos, idiomas ni dominios más allá del entorno ViZDoom concreto.
- La reproducibilidad depende de las versiones exactas de Sample Factory 2.1.1, ViZDoom 1.2.4 y de la semilla 657.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por terceros.
- No es apto para tareas de lenguaje, visión general, tool calling ni agentes multi-paso; su uso está restringido al entorno de evaluación indicado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/202020-gif/deep-rl-health-supreme
- Sample Factory: no disponible
- ViZDoom: no disponible
- Paper del entorno/pipeline: no disponible
- Demo o repositorio adicional: no disponible
