# levankhai/doom_health_gathering_supreme

## Resumen

`levankhai/doom_health_gathering_supreme` es un checkpoint de aprendizaje por refuerzo (RL) entrenado con Sample Factory 2.1.1 sobre el escenario `doom_health_gathering_supreme` de ViZDoom, un entorno de combate en primera persona donde el agente debe recoger botiquines para mantener la salud mientras esquiva ataques. Lo publica el usuario `levankhai` en Hugging Face como artefacto reproducible de un experimento de RL, no como modelo de lenguaje.

El modelo se distribuye como checkpoint de política (no como pesos de red neuronal generativa) y se evalua cargando `config.json` y `checkpoint_p0` bajo `train_dir/levankhai_doom11` y ejecutando `python doom.py eval best`. El autor reporta una recompensa media de 7,414 ± 2,376 tras 3.022.848 pasos de entorno, medido sobre diez episodios.

Su relevancia es acotada: sirve como referencia reproducible para experimentos de RL en ViZDoom con Sample Factory y como ejemplo de integración del campo `model-index` en model cards de RL. No aporta capacidades de lenguaje, visión general ni tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo (Sample Factory 2.1.1, ViZDoom 1.2.4); detalles de red no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entorno de RL, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | checkpoint de Sample Factory (`checkpoint_p0`) junto con `config.json` |

## Arquitectura y entrenamiento

Se trata de un agente de RL entrenado con Sample Factory 2.1.1 sobre Python 3.11, PyTorch 2.6.0 y ViZDoom 1.2.4. La política se optimiza mediante un algoritmo de gradiente de política (el framework Sample Factory implementa habitualmente PPO) sobre observaciones del entorno `doom_health_gathering_supreme`, un escenario de ViZDoom en el que el agente debe recoger objetos de salud mientras recibe daño. La model card no detalla la arquitectura concreta de la red (capas, canales, tamaño de embedding), ni hiperparámetros como tasa de aprendizaje, tamaño de lote o número de entornos paralelos.

El entrenamiento alcanzó 3.022.848 pasos de entorno. La evaluación reportada corresponde a diez episodios, con recompensa media de 7,414 y desviación estándar poblacional de 2,376. El autor indica que los retornos individuales están en `eval.json`. No se documentan detalles sobre composición del dataset (no aplica en RL), currículum de entrenamiento ni técnicas de regularización.

## Capacidades

- Control de agente en el entorno ViZDoom `doom_health_gathering_supreme`: selección de acciones discretas a partir de observaciones del juego.
- Aprendizaje de una política de recogida de salud y supervivencia en un escenario de combate en primera persona.
- Reproducción de la evaluación mediante el script `doom.py` de Sample Factory con el comando `eval best`.
- No soporta generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes multi-paso fuera del bucle de interacción propio del entorno de RL.
- No tiene capacidades multilingües ni de visión general; la percepción se limita a las observaciones que proporcione ViZDoom.
- No dispone de modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Reproducción de experimentos de RL en ViZDoom: cargar `config.json` y `checkpoint_p0` en `train_dir/levankhai_doom11` y ejecutar `python doom.py eval best` para verificar la recompensa media reportada de 7,414 ± 2,376 sobre diez episodios.
- Línea base para comparar algoritmos de RL: usar este checkpoint como referencia de Sample Factory 2.1.1 en `doom_health_gathering_supreme` frente a otras políticas entrenadas con PPO, A2C o implementaciones propias.
- Estudio de sensibilidad a hiperparámetros: partir de la configuración del autor y variar el número de pasos de entorno (3.022.848 como referencia) para medir el efecto sobre la recompensa media y su varianza.
- Docencia de RL aplicado a videojuegos: emplear el entorno ViZDoom y este checkpoint como ejemplo práctico de entrenamiento y evaluación de políticas con Sample Factory.
- Integración en pipelines de investigación: incorporar el checkpoint como artefacto versionado en experimentos que necesiten un agente preentrenado para el escenario concreto.
- Validación de infraestructura de RL: comprobar que la pila Python 3.11, PyTorch 2.6.0 y ViZDoom 1.2.4 reproduce los resultados del autor antes de lanzar entrenamientos nuevos.

## Benchmarks y rendimiento

| Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| reinforcement-learning | doom_health_gathering_supreme | Mean reward | 7,414000 ± 2,375657 | No |

Datos declarados por el autor en el `model-index` de la model card. La evaluación corresponde a diez episodios y a un checkpoint de 3.022.848 pasos de entorno. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y no se detalla el tamaño del checkpoint.
- GPU recomendadas: no disponible; no se especifica hardware de entrenamiento ni de inferencia.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: Sample Factory 2.1.1 con Python 3.11, PyTorch 2.6.0 y ViZDoom 1.2.4; el autor indica ejecutar `python doom.py eval best` tras colocar `config.json` y `checkpoint_p0` en `train_dir/levankhai_doom11`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (agentes de RL para `doom_health_gathering_supreme` con Sample Factory) ni datos de parámetros, contexto, rendimiento o licencia de alternativas.

## Limitaciones y advertencias

- Licencia no disponible: no se especifican términos de uso comercial ni restricciones, por lo que no se puede asumir uso libre en producción.
- Sesgos conocidos: no documentados; en RL, la política puede sobreajustarse a las particularidades del escenario y de la configuración de ViZDoom 1.2.4.
- Riesgo de alucinación: no aplica como modelo generativo, pero la política puede ejecutar acciones subóptimas fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto ni lenguaje natural.
- Restricciones de licencia para uso comercial: no disponibles.
- Caveats para producción: el checkpoint está ligado a versiones concretas (Sample Factory 2.1.1, Python 3.11, PyTorch 2.6.0, ViZDoom 1.2.4) y a una ruta de directorio específica (`train_dir/levankhai_doom11`); cambios de versión o de ruta pueden romper la reproducción.
- La métrica reportada (7,414 ± 2,376 sobre diez episodios) tiene una varianza alta en relación con la media y no está verificada (`verified: false`).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/levankhai/doom_health_gathering_supreme
- Sample Factory (framework de entrenamiento): no se proporciona enlace en la información disponible.
- ViZDoom (entorno): no se proporciona enlace en la información disponible.
- Paper o blog del autor: no disponible.
