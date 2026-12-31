# jerryxu08/doom_health_gathering_supreme

## Resumen

`jerryxu08/doom_health_gathering_supreme` es un agente de aprendizaje por refuerzo entrenado con PPO/APPO mediante Sample Factory 2.1.1 sobre el entorno `doom_health_gathering_supreme` de ViZDoom 1.2.4. Se trata de un artefacto formativo: el autor lo publica como resultado local de la Unidad 8, Parte 2 del curso de Deep RL de Hugging Face, no como un modelo generativo.

El entrenamiento se realizó durante 4 millones de pasos de entorno usando 4 workers y 4 entornos por worker en una GPU gestionada por Slurm. La evaluación local a lo largo de 10 episodios reporta una recompensa media de 23,15 con una desviación estándar estimada de 8,37, lo que arroja una puntuación de curso (media menos desviación estándar) de aproximadamente 14,79, por encima del umbral de 5 fijado por el ejercicio.

Su relevancia es acotada y puramente pedagógica: es un ejemplo reproducible de un pipeline completo de RL con Sample Factory sobre ViZDoom.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de RL (PPO/APPO) en formato Sample Factory |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entorno de RL, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`checkpoint_best.pth`) con `config.json` |

## Arquitectura y entrenamiento

El agente sigue el algoritmo PPO/APPO implementado en Sample Factory 2.1.1, una librería asíncrona de aprendizaje por refuerzo orientada a alto throughput. La política se entrena directamente sobre observaciones del entorno ViZDoom `doom_health_gathering_supreme` (ViZDoom 1.2.4). No hay información disponible sobre el número exacto de parámetros, la arquitectura interna de la red (capas convolucionales, capa recurrente, etc.) ni la composición del dataset, porque en RL no existe un dataset de entrenamiento en el sentido habitual.

El entrenamiento acumuló 4 millones de pasos de entorno con 4 workers y 4 entornos por worker, ejecutado en una GPU de un clúster Slurm. La evaluación local se realizó sobre 10 episodios, obteniendo una recompensa media de 23,15 y una desviación estándar estimada de 8,37; la métrica de curso media menos desviación estándar (≈14,79) supera el umbral de aprobado (5). No se reportan innovaciones técnicas adicionales ni técnicas de decodificación especulativa.

## Capacidades

- Política de control entrenada específicamente para ViZDoom `doom_health_gathering_supreme`.
- Ejecución de acciones discretas del entorno según las observaciones visuales del mismo.
- No tiene capacidades de generación de texto, código, matemáticas, visión general ni tool calling.
- No soporta function calling ni agentes de propósito general.
- No dispone de modo «thinking» ni capacidades multilingües (no es un modelo de lenguaje).
- Requiere cargarse con el cargador de checkpoints de Sample Factory junto con el `config.json`.

## Casos de uso

- Reproducibilidad del curso HF Deep RL: sirve como referencia para verificar que un agente PPO/APPO entrenado localmente con Sample Factory alcanza el umbral de la Unidad 8, Parte 2.
- Investigación educativa sobre Sample Factory: permite inspeccionar el `config.json` y el checkpoint para estudiar hiperparámetros de PPO asíncrono en entornos ViZDoom.
- Comparación de políticas en ViZDoom: puede usarse como línea base frente a otros algoritmos (DQN, A2C) en el mismo escenario.
- Análisis de recompensas y varianza en RL: la media y la desviación estándar reportadas permiten estudiar la estabilidad del entrenamiento en episodios cortos.
- Estudio de infraestructura de entrenamiento: ejemplo de configuración con Slurm y 4 workers × 4 entornos por worker para reproducir el escalado.
- Demostración de integración con Hugging Face Hub: muestra cómo publicar un checkpoint de RL no basado en transformers desde un repositorio personal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos numéricos son los de evaluación local:

| Metrica | Valor |
|---|---|
| Recompensa media (10 episodios) | 23,15 |
| Desviación estándar estimada | 8,37 |
| Puntuación de curso (media - std) | ~14,79 |
| Umbral de aprobado | 5 |
| Pasos de entorno de entrenamiento | 4.000.000 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repo ocupa 0.0 GB y no se reporta tamaño del checkpoint).
- GPU de entrenamiento: GPU en clúster Slurm (modelo no especificado).
- No se han publicado recomendaciones de GPU concretas (A100, H100, RTX 4090, etc.).
- Al tratarse de un agente ViZDoom, la inferencia cabe prácticamente en cualquier GPU de consumo siempre que ViZDoom pueda ejecutarse; sin embargo, no hay datos oficiales que lo confirmen.
- Opciones de despliegue: carga con el cargador de checkpoints de Sample Factory 2.1.1.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No hay modelos comparables identificados en la información proporcionada. Se podría comparar con otros agentes ViZDoom publicados en Hugging Face, pero no hay datos de búsqueda para elaborar una tabla comparativa fiable.

## Limitaciones y advertencias

- Es un agente específico para un único entorno (`doom_health_gathering_supreme`), no un modelo generalizable.
- La licencia no está especificada en el repositorio; su uso comercial no está autorizado de forma explícita.
- El repositorio no declara idioma ni pipeline, y tiene 0 descargas y 0 likes; su mantenimiento y soporte no están garantizados.
- La puntuación de curso (≈14,79) supera el umbral de 5, pero la desviación estándar estimada (8,37) indica una varianza considerable entre episodios.
- El checkpoint está en formato Sample Factory, no en safetensors ni GGUF; no es equivalente a un modelo de lenguaje y no es interoperable con vLLM, llama.cpp, Ollama o TGI.
- No se detalla la arquitectura interna de la red, por lo que reproducir exactamente el rendimiento requiere consultar el `config.json` del repo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jerryxu08/doom_health_gathering_supreme
- Sample Factory: https://github.com/alex-petrenko/sample-factory
- ViZDoom: https://github.com/Farama-Foundation/ViZDoom
- Curso HF Deep RL: https://huggingface.co/deep-rl-course/unit8/hands-on
