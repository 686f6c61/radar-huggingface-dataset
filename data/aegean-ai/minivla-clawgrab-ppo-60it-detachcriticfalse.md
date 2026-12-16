# aegean-ai/minivla-clawgrab-ppo-60it-detachcriticfalse

## Resumen

`aegean-ai/minivla-clawgrab-ppo-60it-detachcriticfalse` es un checkpoint de política de visión-lenguaje-acción (VLA) desarrollado por `aegean-ai`, obtenido mediante ajuste fino con PPO sobre una recompensa dispersa de entrega en un entorno de tipo "claw grab" (pinza/agarre). El modelo parte de una política entrenada por clonación de comportamiento (behavioral cloning) y corresponde a una variante concreta del experimento: gradiente del crítico propagado al tronco (*critic gradient into the trunk*), frente a la variante con crítico separado.

El checkpoint se publica en el Hub de Hugging Face con licencia Apache 2.0, formato de pesos `safetensors` y un total de 915.853 parámetros según los metadatos del repositorio, lo que lo sitúa en la categoría de modelos muy pequeños, propios de investigación y experimentación con entornos simulados, no de despliegue generalista de lenguaje.

Su relevancia es experimental: documenta una ablación concreta (60 iteraciones de PPO, crítico no separado) dentro de una familia de políticas VLA destinadas a tareas de manipulación. La información pública disponible es muy limitada: no hay pipeline declarado, no se especifican idiomas y la model card apenas contiene una tabla con una métrica de historial de 7 valores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (visión-lenguaje-acción) basada en PicoVLA-D, ajustada con PPO; detalles internos no disponibles |
| Parametros totales | 915.853 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card indica que se trata de un ajuste fino con PPO de "PicoVLA-D" frente a una recompensa dispersa de entrega (*sparse delivery reward*). El entrenamiento parte de una política de clonación de comportamiento (*behavioral cloning policy*), es decir, primero se aprende una política supervisada a partir de demostraciones y después se refina con refuerzo por política proximal (PPO) durante 60 iteraciones.

La variante identificada en el nombre del repositorio (`detachcriticfalse`) corresponde al caso en que el gradiente del crítico no se separa del tronco compartido, de modo que la señal del crítico influye en la representación común de la política. Se trata, por tanto, de una ablación arquitectónica y de entrenamiento, no de un modelo de propósito general. No se dispone de información sobre el número de tokens o trayectorias de entrenamiento, la composición del dataset, el entorno simulado exacto ni hiperparámetros de PPO.

## Capacidades

- Política de visión-lenguaje-acción orientada a una tarea de agarre/entrega en un entorno concreto ("claw grab").
- Entrada multimodal (observación visual y, presumiblemente, instrucción en lenguaje), aunque la model card no detalla la interfaz exacta.
- Salida de acciones para control de un agente en el entorno de entrenamiento.
- No consta soporte de tool calling ni de function calling.
- No consta soporte de agentes multi-paso fuera del bucle de control del entorno.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, audio, etc.): no disponibles.

## Casos de uso

- Investigación en aprendizaje por refuerzo para manipulación robótica: el checkpoint sirve como punto de comparación entre propagar o separar el gradiente del crítico en el tronco compartido, dentro de un estudio de ablaciones con PPO y recompensa dispersa.
- Reproducción de experimentos de VLA en simulación: al publicarse con pesos `safetensors` y licencia Apache 2.0, permite reproducir la curva de aprendizaje de 60 iteraciones de PPO a partir de la política de clonación de comportamiento.
- Análisis de estabilidad del entrenamiento con crítico acoplado: útil para estudiar si compartir el tronco entre actor y crítico mejora o degrada la convergencia en tareas de entrega con recompensa escasa.
- Docencia y prototipado de PPO en entornos de control: con menos de un millón de parámetros, el modelo puede cargarse en CPU o en GPU de gama baja para ilustrar el flujo completo de un pipeline VLA + RL.
- Evaluación de currículos de recompensa dispersa: el checkpoint permite medir cuántas iteraciones de PPO son necesarias para mejorar la tasa de entrega respecto a la política base de behavioral cloning.
- Base para ajuste posterior en tareas de agarre relacionadas: al ser un checkpoint pequeño y con licencia permisiva, puede servir como inicialización para experimentos de transferencia dentro del mismo dominio de manipulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente incluye una tabla con una métrica denominada `history`, descrita como "list of 7 values", sin valores numéricos ni contexto sobre qué mide ni frente a qué línea base.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 915.853 parámetros, el peso en `float32` ocupa aproximadamente 3,7 MB, y en `float16`/`bfloat16` alrededor de 1,8 MB. La VRAM real vendrá dominada por el codificador visual y el búfer de observaciones, no por los parámetros.
- GPU recomendadas: cualquier GPU moderna es sobrada; el modelo es ejecutable en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual e incluso en iGPU y CPU.
- Opciones de despliegue: carga directa con `safetensors` y PyTorch; no consta integración con vLLM, TGI, llama.cpp ni Ollama, que no son adecuados para un checkpoint de política VLA de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas de la misma categoría. Como referencia estructural, se compara con la familia de la que deriva y con políticas VLA de investigación de escala similar, marcando los datos no disponibles.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aegean-ai/minivla-clawgrab-ppo-60it-detachcriticfalse | 915.853 | no disponible | Política VLA para agarre/entrega (PPO, crítico acoplado) | Apache 2.0 | Hugging Face |
| PicoVLA-D (política base de behavioral cloning) | no disponible | no disponible | Política VLA de partida | no disponible | no disponible |
| Variante con crítico separado (`detachcritictrue`) | no disponible | no disponible | Ablación equivalente con crítico separado | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo altamente especializado: entrenado para una tarea y un entorno concretos; no es un modelo de lenguaje generalista ni debe usarse como tal.
- Sesgos conocidos: no disponibles; al estar entrenado en un entorno simulado concreto, hereda los sesgos de distribución de ese simulador.
- Riesgo de alucinación: no aplica en el sentido habitual de generación de texto, pero sí existe riesgo de acciones fuera de distribución ante observaciones no vistas durante el entrenamiento.
- Limitaciones de contexto o idioma: no disponibles; no se declaran idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación con atribución y aviso de cambios; no obstante, la ausencia de documentación sobre el dataset de entrenamiento impide verificar la procedencia de los datos.
- Caveat para producción: el repositorio no declara pipeline, no incluye código de inferencia ni instrucciones de uso, y la model card es mínima (una tabla con una métrica sin valores). No se recomienda su uso en producción sin una validación exhaustiva propia.
- El tamaño del repo figura como 0.0 GB y las descargas son 37, lo que sugiere un artefacto de investigación de baja visibilidad y sin mantenimiento documentado.

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/minivla-clawgrab-ppo-60it-detachcriticfalse
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
