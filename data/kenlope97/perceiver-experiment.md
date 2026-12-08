# kenlope97/perceiver-experiment

## Resumen

`kenlope97/perceiver-experiment` es un repositorio experimental publicado por el usuario kenlope97 en Hugging Face que contiene una implementación compacta y personalizada en PyTorch de la arquitectura Perceiver orientada a tareas de clasificación. No se trata de un modelo preentrenado listo para producción, sino de un artefacto de código con un checkpoint de inicialización válido para pruebas de humo (smoke tests) y revisión de código. El autor lo declara explícitamente como un punto de partida experimental.

El modelo emplea la arquitectura Perceiver, un transformer con cuello de botella latente que proyecta entradas de longitud arbitraria a un espacio latente de tamaño fijo mediante atención cruzada, lo que permite procesar secuencias muy largas con coste computacional desacoplado de la longitud de entrada. La configuración publicada es de escala "base", con atención dispersa, fusión tipo Tucker, activación swish y normalización por grupos.

La relevancia de esta ficha es limitada en términos de evaluación de capacidades: el checkpoint incluido no ha sido entrenado ni auditado, el repositorio no reporta resultados de benchmarks y el número de parámetros registrado en safetensors (24.832) corresponde a un modelo de juguete, no a un modelo de lenguaje funcional. Se documenta aquí como referencia técnica de una implementación de Perceiver para clasificación, no como modelo desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceiver (transformer con cuello de botella latente, atención dispersa, fusión Tucker) |
| Parametros totales | 24.832 (según safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en safetensors, sin variantes GGUF) |
| Idiomas soportados | no disponible (tarea de clasificación, no generativa) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors (checkpoint de inicialización) |
| Activación | swish |
| Normalización | groupnorm |
| Escala | base |
| Tarea | clasificación |

## Arquitectura y entrenamiento

La arquitectura es un Perceiver: un transformer que aplica atención cruzada desde un conjunto de latentes de tamaño fijo hacia la entrada, seguida de auto-atención entre latentes y atención cruzada de vuelta a la entrada. Esta disposición desacopla el coste computacional de la longitud de la secuencia de entrada, lo que en teoría permite procesar entradas multimodales o de longitud arbitraria con un presupuesto de cómputo constante. La implementación concreta usa atención dispersa, fusión Tucker para combinar modalidades o features, activación swish y normalización por grupos.

No se ha publicado información sobre el entrenamiento: no hay datos sobre volumen de tokens, composición del dataset, ni si se aplicó RLHF o DPO. La receta por defecto incluida en `training_args.json` usa el optimizador Lion con un schedule de tipo "step", pero el propio autor advierte que son valores de partida del script y no evidencia de un entrenamiento completado. El checkpoint `model.safetensors` es una inicialización válida para pruebas de humo, no un modelo entrenado. No se reporta ninguna innovación técnica adicional más allá de la propia arquitectura Perceiver.

## Capacidades

- Clasificación de entradas: el modelo está diseñado para tareas de clasificación, no para generación de texto.
- Procesamiento de entradas de longitud variable mediante el cuello de botella latente del Perceiver.
- Fusión multimodales o de features mediante el mecanismo Tucker.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües documentadas.
- No dispone de modo de razonamiento (thinking mode), visión ni audio.
- El checkpoint publicado no está entrenado, por lo que no exhibe capacidades predictivas útiles sin entrenamiento previo.

## Casos de uso

- Revisión de código y auditoría de implementaciones: el repositorio sirve como referencia legible de una implementación Perceiver en PyTorch para que investigadores comparen detalles de atención cruzada, fusión Tucker y normalización.
- Pruebas de humo en pipelines de CI: el checkpoint de inicialización permite verificar que el cargador de safetensors, el script `model.py` y las dependencias funcionan antes de invertir en entrenamiento.
- Prototipado de clasificadores con entradas largas: el cuello de botella latente permite experimentar con clasificación de secuencias largas sin que el coste crezca linealmente con la entrada.
- Base para experimentos controlados de arquitectura: el autor sugiere entrenar con la misma exposición de datos, presupuesto de tuning y semillas que las baselines para obtener comparaciones justas.
- Docencia y formación: implementación compacta adecuada para explicar el funcionamiento del Perceiver en cursos o talleres.
- Investigación de fusión multimodal: el mecanismo Tucker incluido permite explorar combinación de features de distintas fuentes en tareas de clasificación.
- Punto de partida para fine-tuning: sirve como inicialización sobre la que construir un clasificador específico de dominio, siempre que se entrene y evalúe adecuadamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explícitamente que no se reclama ninguna puntuación de benchmark en el repositorio y que el checkpoint no ha sido entrenado.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el checkpoint tiene 24.832 parámetros, por lo que cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no aplica para un modelo de este tamaño; cualquier GPU moderna (RTX 3060 o superior) es sobrada. Para entrenamiento a mayor escala habría que reevaluar según la configuración final.
- Cabe en GPU consumer: sí, en cualquier GPU consumer y en CPU.
- Opciones de despliegue: el autor indica que, al ser una implementación personalizada, las APIs genéricas de carga automática requieren un adaptador explícito. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables publicados con esta configuración exacta (Perceiver de escala base con checkpoint de inicialización de 24.832 parámetros). La comparación con Perceiver IO de DeepMind u otras implementaciones de referencia requeriría datos de entrenamiento y evaluación que este repositorio no proporciona.

## Limitaciones y advertencias

- El checkpoint no ha sido entrenado ni auditado para robustez, equidad o transferencia de dominio; no debe usarse para inferencia en producción.
- Riesgo de alucinación no aplica directamente al ser un clasificador, pero cualquier predicción sin entrenamiento previo es esencialmente aleatoria.
- No hay información sobre sesgos, composición de datos ni cobertura idiomática.
- La licencia BSD-3-Clause permite uso comercial, pero el autor advierte de revisar por separado los términos de los datos de origen si se usa con datasets externos.
- Las APIs genéricas de carga automática no funcionan sin un adaptador explícito, lo que complica la integración en pipelines estándar.
- Cualquier resultado de un futuro checkpoint entrenado debe documentarse por separado de los valores por defecto aquí incluidos.
- El repositorio no incluye evaluación con semillas múltiples ni baseline de capacidad equivalente, por lo que no hay evidencia de rendimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kenlope97/perceiver-experiment
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
