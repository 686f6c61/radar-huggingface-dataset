# muaibinrah/rl_course_vizdoom_health_gathering_supreme

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino una política de aprendizaje por refuerzo profundo entrenada con el algoritmo APPO (Asynchronous Proximal Policy Optimization) sobre el entorno `doom_health_gathering_supreme` de ViZDoom. Lo publica el usuario muaibinrah en Hugging Face como artefacto de un curso de reinforcement learning, empaquetado con Sample-Factory 2.0, la librería de referencia de Aleksei Petrenko para entrenamiento distribuido de agentes.

El modelo resuelve una tarea concreta de control visual: un agente debe navegar un escenario 3D en primera persona de Doom, recoger frascos de salud y sobrevivir el máximo tiempo posible mientras esquiva o combate enemigos. La observación es puramente visual (píxeles RGB), y la acción se emite en tiempo real, lo que lo convierte en un banco de pruebas clásico para algoritmos de RL con observaciones de alta dimensionalidad.

Su relevancia es formativa y experimental, no de producción: sirve como referencia reproducible para comparar implementaciones de APPO, validar pipelines de Sample-Factory y estudiar el comportamiento de políticas entrenadas con recompensas escasas en entornos con componente visual. El repo ocupa 0,3 GB y no declara licencia, idiomas ni especificaciones de arquitectura de red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | red neuronal convolucional + política/crítica (APPO, Sample-Factory 2.0); topología exacta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; el agente opera por pasos de entorno) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (agente visual sobre ViZDoom) |
| Licencia | no disponible |
| Formato de pesos | checkpoint de Sample-Factory (no safetensors ni GGUF); tamaño del repo 0,3 GB |

## Arquitectura y entrenamiento

La política se entrena con APPO, una variante asíncrona de PPO que desacopla la recolección de experiencia (workers de entorno) del cálculo de gradientes (learner), lo que permite escalar el entrenamiento a muchos entornos en paralelo. En Sample-Factory, el encoder por defecto para observaciones visuales es una pila de capas convolucionales que procesa frames RGB apilados, seguida de una cabeza de política (distribución categórica sobre el espacio de acciones) y una cabeza de valor. La configuración exacta de capas, canales y tamaño del frame no se detalla en la model card.

El entorno `doom_health_gathering_supreme` es la variante más difícil del escenario de recogida de salud de ViZDoom: el agente debe recolectar objetos de salud mientras sobrevive a enemigos, con recompensa escasa y horizonte episódico corto. No se especifican en la información disponible el número de pasos de entorno, la composición del dataset (generado por interacción, no supervisado), ni si hubo ajuste fino posterior. Tampoco se documentan innovaciones técnicas adicionales más allá del propio esquema APPO.

## Capacidades

- Control visual en primera persona: procesa observaciones de píxeles de ViZDoom y emite acciones discretas (movimiento, giro, disparo) en tiempo real.
- Navegación y recolección de objetivos: la política aprende a localizar y recoger frascos de salud en el escenario.
- Supervivencia con recompensa escasa: comportamiento entrenado para maximizar el tiempo de supervivencia bajo presión de enemigos.
- Entrenamiento reanudable: el checkpoint permite continuar el entrenamiento desde el punto guardado con `--restart_behavior=resume`.
- No dispone de tool calling, function calling, razonamiento multi-paso simbólico, capacidades multilingües ni modo de pensamiento; no es un modelo generativo de texto.
- Evaluación reproducible: puede ejecutarse con el script `enjoy` de Sample-Factory para medir recompensa media.

## Casos de uso

- Docencia en reinforcement learning: usar el checkpoint como referencia para que estudiantes comparen sus propias políticas APPO sobre el mismo entorno y detecten desviaciones de rendimiento.
- Reproducción de experimentos: descargar el modelo con `load_from_hub` y ejecutar `enjoy` para verificar que la recompensa media reportada (12,69 ± 5,48) es reproducible en la misma configuración de hardware y semilla.
- Ajuste fino continuado: reanudar el entrenamiento con `--restart_behavior=resume` para estudiar curvas de aprendizaje adicionales o probar variaciones de hiperparámetros sobre una base ya entrenada.
- Investigación en recompensa escasa: analizar cómo una política CNN resuelve un entorno con señal de recompensa dispersa y comparar con variantes de PPO síncrono.
- Benchmarking de infraestructura de entrenamiento: medir throughput y escalado de Sample-Factory con este entorno como carga de trabajo visual representativa.
- Pruebas de robustez visual: evaluar la degradación de la política ante perturbaciones de textura, iluminación o resolución del frame, útil para estudiar generalización en agentes visuales.
- Base para transferencia a otros escenarios ViZDoom: partir de esta política como inicialización en entornos relacionados (defend_the_center, deadly_corridor) y medir la transferencia.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Algoritmo | Entorno | Métrica | Valor |
|---|---|---|---|
| APPO | doom_health_gathering_supreme | mean_reward | 12,69 ± 5,48 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia: el checkpoint ocupa 0,3 GB en disco; la VRAM necesaria para ejecutar la política es reducida (una GPU consumer moderna es suficiente), aunque el tamaño exacto no está documentado.
- GPU recomendadas: cualquier GPU con soporte CUDA, incluidas RTX 3060, RTX 4090, A100 o H100; para inferencia basta una GPU de gama media.
- Cabe en GPU consumer: sí, con amplia holgura, dado el tamaño del repo y la naturaleza del modelo.
- Despliegue: Sample-Factory (scripts `enjoy` y `train`), con soporte de descarga vía `sample_factory.huggingface.load_from_hub`. No aplica vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del número de entornos paralelos y de la GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Recompensa media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (APPO) | Política RL visual | doom_health_gathering_supreme | 12,69 ± 5,48 | no disponible | Hugging Face |
| Políticas APPO de referencia de Sample-Factory | Política RL visual | ViZDoom (varios) | no disponible | MIT (Sample-Factory) | GitHub / Hugging Face |
| Políticas PPO síncronas (implementaciones académicas) | Política RL visual | ViZDoom | no disponible | variable | Repos académicos |

No se dispone de cifras comparativas verificadas para los modelos alternativos en la información proporcionada; la comparación cuantitativa queda pendiente.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un agente entrenado en un escenario sintético, su comportamiento está acoplado a la distribución visual de ViZDoom y no generaliza fuera de ella.
- Riesgo de alucinación: no aplica en el sentido de los modelos de lenguaje, pero la política puede exhibir comportamientos erráticos o degenerados fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no aplica; el agente no procesa lenguaje ni texto.
- Restricciones de licencia: la licencia no está declarada, lo que impide asumir permisos de uso comercial; conviene contactar con el autor antes de reutilizarlo en productos.
- Caveat para producción: es un artefacto de curso, con métrica no verificada (`verified: false`), 0 descargas y 0 likes; no debe tratarse como referencia de rendimiento consolidada.
- Dependencia de versión: requiere Sample-Factory 2.0 y la configuración exacta del entorno para reproducir los resultados; cambios de versión pueden invalidar la recompensa reportada.
- Tamaño de muestra: la desviación típica de ±5,48 sobre una media de 12,69 indica alta varianza entre episodios, por lo que una única ejecución no es representativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muaibinrah/rl_course_vizdoom_health_gathering_supreme
- Sample-Factory (repositorio): https://github.com/alex-petrenko/sample-factory
- Documentación de Sample-Factory: https://www.samplefactory.dev/
- Guía de integración con Hugging Face: https://www.samplefactory.dev/10-huggingface/huggingface/
- Entorno ViZDoom: https://github.com/mwydmuch/ViZDoom
