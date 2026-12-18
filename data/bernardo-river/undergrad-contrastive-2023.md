# bernardo-river/undergrad-contrastive-2023

## Resumen

`undergrad-contrastive-2023` es un repositorio experimental de código que implementa un codificador basado en la arquitectura Perceiver con un pipeline de aprendizaje contrastivo, publicado por el usuario bernardo-river en Hugging Face. No es un modelo entrenado ni un checkpoint listo para producción: el propio autor lo describe como un punto de partida para inspeccionar cambios de arquitectura antes de lanzar un entrenamiento completo.

El repositorio contiene una implementación en Python (`pipeline.py`), una configuración de arquitectura (`config.json`), una receta de entrenamiento por defecto (`training_args.json`) y un checkpoint de inicialización en `model.safetensors` destinado únicamente a pruebas de humo (smoke tests). Los metadatos del Hub indican 49.600 parámetros en los pesos, lo que confirma que se trata de un modelo de juguete o de escala mínima, no de un modelo de lenguaje o visión de propósito general.

Su relevancia es metodológica más que práctica: sirve como plantilla reproducible para experimentos de representación contrastiva con Perceiver, con una configuración explícita de atención dilatada, fusión por concatenación con MLP, activación swish y normalización scalenorm. El autor advierte que no se reclama ninguna puntuación de benchmark y que el checkpoint no ha sido entrenado ni auditado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceiver (transformer con latentes y atención dilatada) |
| Parametros totales | 49.600 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) |

Otros detalles de arquitectura declarados en la model card: escala "huge" (etiqueta nominal del experimento, no implica tamaño real), atención dilatada, fusión concat + MLP, activación swish y normalización scalenorm.

## Arquitectura y entrenamiento

La arquitectura es un Perceiver, un transformer con un conjunto reducido de vectores latentes que atienden a entradas de longitud arbitraria mediante cross-attention, lo que permite procesar entradas multimodales o de tamaño variable con un coste de atención independiente de la longitud de la secuencia. En esta implementación concreta la atención es dilatada, la fusión entre ramas se realiza concatenando representaciones y pasándolas por un MLP, la activación es swish y la normalización es scalenorm.

El objetivo de entrenamiento previsto es contrastivo (aprendizaje de representaciones por comparación de pares positivos y negativos), aunque el repositorio no contiene evidencia de un entrenamiento completado. La receta por defecto en `training_args.json` usa el optimizador rmsprop con un scheduler de warmup lineal. El autor indica explícitamente que estos valores son puntos de partida del script y no resultados de una ejecución real, y recomienda entrenar todos los baselines con la misma exposición de datos, presupuesto de ajuste y semillas aleatorias para que cualquier comparación sea significativa. No se especifican número de tokens, composición del dataset ni fases de RLHF o DPO.

## Capacidades

- No es un modelo de lenguaje: no genera texto ni mantiene conversaciones.
- No se declaran capacidades de razonamiento, código, matemáticas, visión ni audio.
- No hay soporte documentado de tool calling ni function calling.
- No hay soporte documentado de agentes ni razonamiento multi-paso.
- No se declaran capacidades multilingües (idiomas: no disponibles).
- El único uso previsto es servir como base de código ejecutable para experimentos de representación contrastiva con Perceiver.
- El checkpoint `model.safetensors` es una inicialización válida para pruebas de humo, no un modelo entrenado.
- La carga mediante APIs automáticas genéricas requiere un adaptador explícito, según la propia model card.

## Casos de uso

- Prototipado de arquitecturas Perceiver: usar `pipeline.py` como esqueleto para probar variantes de atención dilatada, fusión concat-MLP o normalización scalenorm antes de invertir cómputo en un entrenamiento a gran escala.
- Pruebas de humo de infraestructura: validar que un pipeline de entrenamiento distribuido, el formato safetensors y el script de carga funcionan de extremo a extremo con un modelo de 49.600 parámetros antes de escalar a un modelo real.
- Reproducibilidad de experimentos contrastivos: emplear `training_args.json` como referencia documentada de hiperparámetros (rmsprop, warmup lineal) para comparar contra baselines con la misma exposición de datos y semillas.
- Docencia e investigación en aprendizaje contrastivo: el repositorio expone de forma legible la configuración completa de un codificador contrastivo, útil para ilustrar cómo se estructura un pipeline de este tipo.
- Diseño de evaluaciones controladas: la model card propone un protocolo concreto (conjunto held-out específico de la tarea, métrica reportada en al menos tres semillas y baseline de capacidad equivalente), aplicable como plantilla de evaluación.
- Integración como componente de un sistema mayor: si en el futuro se entrena, el codificador resultante podría alimentar tareas de recuperación o similitud, aunque hoy no existe ningún checkpoint entrenado que lo permita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara explícitamente que no se reclama ninguna puntuación de benchmark y que el checkpoint incluido no está entrenado.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB en fp32 para 49.600 parámetros; cabe en cualquier GPU, CPU o incluso en memoria de un dispositivo móvil.
- GPU recomendadas: cualquiera; no hay requisito de hardware específico documentado.
- Cabe en GPU de consumo: sí, en cualquier modelo, incluidos iGPU y CPU.
- Opciones de despliegue: no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI. El autor indica que, al ser una implementación personalizada, las APIs de carga automática requieren un adaptador explícito. La ejecución prevista es mediante `python pipeline.py --help` y el bloque `__main__` del script.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han encontrado modelos comparables en la información proporcionada; el repositorio es un experimento aislado sin benchmarks ni checkpoints entrenados con los que establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El checkpoint no ha sido entrenado: es una inicialización para pruebas de humo, por lo que sus salidas carecen de valor semántico.
- No ha sido auditado para robustez, equidad ni transferencia de dominio, según el propio autor.
- No se declaran sesgos conocidos, pero tampoco se ha realizado ninguna evaluación al respecto.
- No hay información sobre idiomas soportados ni sobre límites de contexto.
- La licencia apache-2.0 permite uso comercial del código y de los pesos, pero el autor advierte de que deben revisarse por separado los términos de los datos de origen si se usa con datasets externos.
- La etiqueta de escala "huge" es nominal y no refleja el tamaño real del modelo (49.600 parámetros).
- No es apto para producción: no genera texto, no tiene pipeline declarado y no cuenta con métricas de rendimiento.
- Cualquier resultado obtenido con un checkpoint futuro entrenado debe documentarse por separado de los valores por defecto incluidos en este repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bernardo-river/undergrad-contrastive-2023
- Archivos incluidos en el repositorio: `pipeline.py`, `README.md`, `config.json`, `training_args.json`, `model.safetensors`
