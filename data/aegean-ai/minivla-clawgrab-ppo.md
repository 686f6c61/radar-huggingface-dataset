# aegean-ai/minivla-clawgrab-ppo

## Resumen

`aegean-ai/minivla-clawgrab-ppo` es un checkpoint de política para robótica manipulativa publicado por el usuario aegean-ai en Hugging Face. Según la model card, se trata de un ajuste fino mediante PPO (Proximal Policy Optimization) de un modelo denominado PicoVLA-D, entrenado durante 100 iteraciones contra una recompensa dispersa de entrega ("sparse delivery reward") y partiendo de una política previamente obtenida por clonación de comportamiento (behavioral cloning). El sufijo "clawgrab" del identificador sugiere una tarea de agarre con pinza, aunque la model card no lo detalla.

El repositorio es muy pequeño: el Hub reporta 915.853 parámetros totales en los metadatos de pesos y un tamaño de repo de 0,0 GB, lo que sitúa al modelo en la categoría de políticas ligeras tipo VLA (vision-language-action) para control de robots, no en la de modelos de lenguaje generativos. La información pública disponible es mínima: no hay pipeline declarado, no se especifican idiomas, no se incluye arquitectura, ni datos de entrenamiento, ni resultados de benchmarks más allá de una tabla con un campo `history` descrito como "list of 11 values".

Su relevancia es acotada pero concreta: sirve como ejemplo reproducible de un pipeline de RL (PPO) sobre una política de imitación para una tarea de manipulación, y su licencia Apache 2.0 facilita su reutilización y estudio. No obstante, la ausencia de documentación técnica detallada limita seriamente su evaluación rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre "VLA" sugiere vision-language-action, sin confirmar) |
| Parametros totales | 915.853 (según metadatos de pesos del Hub) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card indica únicamente que el modelo es un ajuste fino de "PicoVLA-D" mediante PPO contra una recompensa dispersa de entrega, durante 100 iteraciones, partiendo de una política de clonación de comportamiento. No se especifica la arquitectura interna (transformer, encoder visual, cabeza de acción, etc.), ni el número de tokens o episodios de entrenamiento, ni la composición del dataset, ni si hubo fases adicionales de RLHF o DPO.

El único dato cuantitativo de entrenamiento es la tabla con `history` descrita como "list of 11 values", presumiblemente la curva de recompensa o de retorno a lo largo del entrenamiento, pero los valores concretos no están publicados en la información disponible. Tampoco se documenta ninguna innovación técnica (decodificación especulativa, atención lineal, etc.). El tamaño de 915.853 parámetros es coherente con una política pequeña de control, no con un modelo de lenguaje.

## Capacidades

- Control de política para una tarea de manipulación robótica ("delivery" / "clawgrab" según el identificador), sin especificar el entorno ni el espacio de acciones.
- Ajuste por refuerzo con PPO sobre una política de imitación, lo que indica capacidad de mejorar una política base mediante recompensa dispersa.
- No se documenta generación de texto, razonamiento, código, matemáticas ni visión explícita, aunque el prefijo "VLA" podría implicar entrada visual no confirmada.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (no aplica a una política de control).
- No se documenta modo de razonamiento ("thinking mode"), audio ni otras capacidades especiales.

## Casos de uso

- Investigación en aprendizaje por refuerzo robótico: el checkpoint sirve como punto de partida o referencia para reproducir un ajuste PPO de 100 iteraciones sobre una política de clonación de comportamiento en una tarea de entrega.
- Estudio de recompensas dispersas: al haberse entrenado contra una recompensa dispersa de entrega, es útil para analizar cómo PPO converge (o no) cuando la señal de recompensa es escasa.
- Comparación de políticas base frente a políticas ajustadas por RL: permite contrastar el rendimiento de la política de clonación de comportamiento original con la versión tras PPO.
- Prototipado de control en simulación: con menos de un millón de parámetros, el modelo es ligero y adecuado para experimentos rápidos en entornos simulados de manipulación.
- Docencia y formación: ejemplo compacto de un pipeline BC → PPO con licencia Apache 2.0, reutilizable en cursos de RL aplicado a robótica.
- Integración en pipelines de evaluación de políticas: al estar en safetensors, puede cargarse con bibliotecas estándar para medir retorno en episodios de entrega.
- Base para fine-tuning adicional: su licencia permisiva permite adaptarlo a tareas de agarre ("clawgrab") relacionadas, siempre que se disponga del entorno y de la política de clonación de comportamiento original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye una tabla con el campo `history` descrito como "list of 11 values", sin valores numéricos ni métricas de evaluación (tasa de éxito, retorno medio, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 915.853 parámetros en safetensors, el peso en precisión completa ocupa del orden de unos pocos megabytes (aproximadamente 3,7 MB en float32 y 1,8 MB en float16, calculado a partir del número de parámetros).
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada, e incluso CPU es viable para inferencia de la política.
- Cabe en GPU consumer: sí, con margen amplio; el cuello de botella real será el entorno de simulación o el robot, no el modelo.
- Opciones de despliegue: no documentadas; al estar en safetensors, es cargable con PyTorch y bibliotecas estándar. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI (ninguna de ellas está orientada a políticas de control).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas de la misma categoría (políticas VLA ligeras para manipulación). Los datos públicos del repositorio no incluyen arquitectura, entorno de evaluación ni métricas, por lo que cualquier comparación numérica sería especulativa.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aegean-ai/minivla-clawgrab-ppo | 915.853 | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Alternativas VLA ligeras | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Documentación mínima: la model card no describe arquitectura, observaciones, espacio de acciones, entorno de entrenamiento ni métricas, lo que impide evaluar su comportamiento real.
- Sesgos conocidos: no disponibles; al ser una política de control entrenada en un entorno concreto, heredará los sesgos y limitaciones de ese entorno y de la política de clonación de comportamiento original.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de generalización deficiente fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no aplica; no es un modelo de lenguaje.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no hay restricciones adicionales documentadas.
- Caveats para producción: con solo 100 iteraciones de PPO y una recompensa dispersa, la política puede no haber convergido; no hay evidencia publicada de robustez, seguridad ni estabilidad en despliegue real. El tamaño de repo de 0,0 GB y las 39 descargas indican un artefacto de investigación, no un modelo listo para producción.
- El identificador sugiere una tarea de agarre con pinza ("clawgrab") que no está confirmada ni documentada en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/minivla-clawgrab-ppo
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
