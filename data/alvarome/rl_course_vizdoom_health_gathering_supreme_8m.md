# Alvarome/rl_course_vizdoom_health_gathering_supreme_8M

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino una política de aprendizaje por refuerzo profundo entrenada con el algoritmo APPO (Asynchronous Proximal Policy Optimization) sobre el entorno `doom_health_gathering_supreme` de ViZDoom. Lo publica el usuario Alvarome en el marco de un curso de aprendizaje por refuerzo, utilizando la librería Sample-Factory 2.0 como framework de entrenamiento. El objetivo del agente es navegar por un escenario de Doom recogiendo botiquines para mantener la salud por encima de cero el mayor tiempo posible.

El modelo se distribuye como un checkpoint de Sample-Factory (pesos de una red neuronal convolucional y recurrente, junto con el estado del optimizador y la configuración del experimento), no como pesos en formato safetensors o GGUF. El sufijo `8M` del nombre hace referencia al número de pasos de entorno empleados durante el entrenamiento (aproximadamente 8 millones), un régimen corto que explica el rendimiento moderado reportado.

Su relevancia es fundamentalmente didáctica: sirve como ejemplo reproducible de un pipeline completo de RL (entrenamiento, evaluación, publicación en el Hub y reanudación del entrenamiento) para quienes estudian aprendizaje por refuerzo con entornos de vídeo. No es un modelo de propósito general ni compite con los LLM en ninguna tarea de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional + recurrente (LSTM) para política y crítica, entrenada con APPO (variante asíncrona de PPO) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (agente de RL sobre observaciones de imagen) |
| Tipos de cuantizacion | no disponible (checkpoint de entrenamiento, no pensado para cuantización) |
| Idiomas soportados | no disponibles (no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | Checkpoint de Sample-Factory (estado de política, crítica y optimizador; no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El agente sigue el esquema estándar de Sample-Factory para entradas visuales: un codificador convolucional que procesa los fotogramas del entorno, seguido de una capa recurrente (LSTM) que mantiene memoria temporal, y cabezas separadas para la política (distribución de acciones) y la función de valor. El entrenamiento emplea APPO, que combina la estabilidad de PPO con ejecución asíncrona de múltiples workers de entorno, lo que permite escalar la recolección de experiencia.

El entorno `doom_health_gathering_supreme` es una tarea de ViZDoom en la que el agente debe recoger objetos de salud mientras sobrevive; la recompensa media reportada es de 13,12 ± 5,87, lo que indica una política funcional pero con alta varianza entre episodios. El entrenamiento se realizó durante aproximadamente 8 millones de pasos de entorno, un presupuesto reducido para esta tarea (los resultados de referencia en Sample-Factory suelen requerir decenas de millones de pasos para converger a puntuaciones más altas). No se documentan detalles sobre hiperparámetros, composición de datos ni técnicas adicionales de optimización en la información disponible.

## Capacidades

- Control de un agente en el entorno ViZDoom `doom_health_gathering_supreme` a partir de observaciones visuales.
- Toma de decisiones secuenciales con memoria temporal gracias a la capa recurrente.
- Recogida de objetos de salud y navegación básica en el escenario de Doom.
- Reanudación del entrenamiento desde el checkpoint publicado (compatible con `--restart_behavior=resume`).
- Evaluación mediante el script `enjoy` de Sample-Factory.
- Publicación y recarga del modelo a través del Hub de Hugging Face con las utilidades de Sample-Factory.
- No soporta tool calling, function calling, agentes multi-paso basados en lenguaje, ni capacidades multilingües.
- No dispone de modo de razonamiento explícito, visión general, audio ni otras capacidades multimodales más allá de la percepción del entorno de juego.

## Casos de uso

- Docencia en cursos de aprendizaje por refuerzo: el checkpoint sirve como ejemplo reproducible para que los alumnos carguen, evalúen y continúen entrenando una política APPO real.
- Reproducción de experimentos: permite verificar el pipeline de Sample-Factory 2.0 de extremo a extremo (descarga desde el Hub, evaluación y reanudación).
- Punto de partida para fine-tuning: se puede reanudar el entrenamiento con más pasos de entorno para intentar mejorar la recompensa media de 13,12.
- Comparación de algoritmos: útil como línea base APPO frente a otras variantes (PPO, SAC) en la misma tarea de ViZDoom.
- Estudio de estabilidad y varianza: la desviación de ± 5,87 en la recompensa permite analizar la variabilidad de la política entre episodios.
- Integración en pipelines de investigación: sirve como componente de un agente en entornos de vídeo para experimentos de RL visual con memoria recurrente.
- Demostración de publicación de modelos en el Hub: ejemplo práctico de cómo subir y versionar checkpoints de Sample-Factory.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados):

| Algoritmo | Entorno | Métrica | Valor |
|---|---|---|---|
| APPO | doom_health_gathering_supreme | mean_reward | 13,12 ± 5,87 |

No se han publicado en la información disponible resultados comparativos con otros modelos o configuraciones en esta misma tarea.

## Requisitos de hardware

- El checkpoint ocupa aproximadamente 0,1 GB, por lo que cabe holgadamente en cualquier GPU de consumo.
- Para evaluación (`enjoy`), una GPU con 4-8 GB de VRAM es suficiente; también puede ejecutarse en CPU, aunque con menor rendimiento.
- Para reanudar el entrenamiento se recomienda una GPU dedicada (por ejemplo, RTX 3060/4090, A100 o H100) según el número de workers de entorno que se configuren.
- Despliegue mediante Sample-Factory 2.0; no es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Pasos de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alvarome/rl_course_vizdoom_health_gathering_supreme_8M | APPO | doom_health_gathering_supreme | ~8 M | no disponible | Hugging Face |
| Políticas de referencia de Sample-Factory para ViZDoom | APPO | doom_health_gathering_supreme | decenas de millones (típicamente) | MIT (Sample-Factory) | Repositorio de Sample-Factory |
| Otros checkpoints de RL visual en el Hub | variable | variable | variable | variable | Hugging Face |

No se dispone de datos de rendimiento de las alternativas en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- La recompensa media de 13,12 con desviación de 5,87 indica una política con alta variabilidad y margen de mejora; no debe considerarse un agente robusto.
- El entrenamiento de ~8 millones de pasos es corto para esta tarea, lo que limita la calidad de la política.
- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural ni soporta tool calling.
- La licencia no está especificada, lo que impide confirmar si se permite el uso comercial; conviene contactar con el autor antes de cualquier uso productivo.
- Al ser un checkpoint de investigación didáctica, no se han documentado procesos de evaluación independientes ni verificación de los resultados.
- El rendimiento está ligado al entorno y a la versión de Sample-Factory; cambios en la configuración pueden alterar los resultados.
- No se documentan sesgos ni riesgos de alucinación en el sentido habitual, pero sí existe riesgo de sobreajuste al escenario concreto de Doom.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Alvarome/rl_course_vizdoom_health_gathering_supreme_8M
- Repositorio de Sample-Factory: https://github.com/alex-petrenko/sample-factory
- Documentación de Sample-Factory: https://www.samplefactory.dev/
- Guía de integración con Hugging Face: https://www.samplefactory.dev/10-huggingface/huggingface/
- Entorno ViZDoom: https://vizdoom.cs.put.edu.pl/
