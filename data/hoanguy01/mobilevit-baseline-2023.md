# Hoanguy01/mobilevit-baseline-2023

## Resumen

Mobilevit-baseline-2023 es un repositorio de investigación publicado por el usuario Hoanguy01 en Hugging Face que contiene un prototipo de arquitectura MobileViT orientado a tareas de "matching" (emparejamiento). Se trata de un checkpoint de inicialización, no de un modelo entrenado ni evaluado: la propia model card indica explícitamente que no se reclama ninguna puntuación de benchmark y que los pesos incluidos solo sirven para pruebas de humo (smoke tests).

El modelo emplea una arquitectura MobileViT de escala "small", con atención de tipo multi-query, fusión bilineal, activación GELU y normalización por batch normalization. El recuento de parámetros registrado en el fichero safetensors es de 33.088 parámetros totales, una cifra muy reducida que confirma que se trata de un esqueleto de inicialización y no de un modelo con pesos entrenados a escala real.

Su relevancia es limitada y estrictamente investigadora: sirve como punto de partida reproducible para experimentos de matching con recetas de entrenamiento documentadas (optimizador RMSprop con scheduler polinomial), pero no debe confundirse con un modelo listo para producción. No se dispone de información sobre idiomas, contexto, pipeline ni resultados de evaluación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MobileViT (variante small), atención multi-query, fusión bilineal |
| Parámetros totales | 33.088 (según safetensors) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint de inicialización); implementación en PyTorch (`predict.py`) |

## Arquitectura y entrenamiento

La arquitectura es MobileViT en escala "small", una familia híbrida que combina convoluciones y bloques de atención para visión, aunque en este repositorio se emplea para una tarea de matching. Los detalles declarados incluyen atención multi-query, fusión bilineal de características, activación GELU y batch normalization. El fichero `config.json` recoge los ajustes de arquitectura generados y `training_args.json` documenta la receta de experimento por defecto: optimizador RMSprop con un scheduler polinomial.

No hay evidencia de entrenamiento completado. La model card es explícita: `model.safetensors` es un checkpoint de inicialización válido para pruebas de humo y no se presenta como un checkpoint entrenado ni evaluado. No se documentan número de tokens, composición del dataset, ni fases de RLHF/DPO. El autor recomienda, para una evaluación significativa, entrenar todos los baselines con la misma exposición de datos, presupuesto de ajuste y semillas aleatorias, y reportar la métrica de la tarea sobre un conjunto de validación emparejado con al menos tres semillas.

## Capacidades

- No se declaran capacidades funcionales verificadas; al ser un checkpoint de inicialización sin entrenar, no cabe esperar generación de texto, razonamiento ni código.
- Tarea objetivo declarada: matching (emparejamiento), sin métrica ni resultado publicado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponible; la arquitectura MobileViT es de visión, pero el uso declarado es matching.

## Casos de uso

- Pruebas de humo de pipelines: ejecutar `python predict.py --help` e inspeccionar el bloque `__main__` para validar que la implementación carga y produce salidas con formas correctas antes de integrar código propio.
- Punto de partida para experimentos de matching: usar el esqueleto y la receta por defecto (RMSprop + scheduler polinomial) como baseline reproducible frente al que comparar variantes propias.
- Investigación de arquitecturas híbridas convolución-atención: estudiar cómo se comporta la combinación de MobileViT con fusión bilineal y atención multi-query en tareas de emparejamiento.
- Desarrollo de adaptadores de carga: como la implementación es personalizada, sirve para construir el adaptador explícito necesario antes de usar APIs genéricas de carga automática.
- Reproducibilidad de experimentos: el repositorio incluye `config.json` y `training_args.json`, útiles para fijar configuraciones y semillas en estudios comparativos.
- Docencia y formación: ejemplo mínimo de estructura de repositorio de modelo (script, config, args, checkpoint) para enseñar buenas prácticas de documentación experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica expresamente que no se reclama ninguna puntuación de benchmark en este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 33.088 parámetros el checkpoint es trivial en memoria, pero al ser un esqueleto sin entrenar no procede estimar requisitos de un modelo funcional.
- GPU recomendadas: no disponible; cualquier GPU consumer moderna basta para ejecutar pruebas de humo.
- ¿Cabe en GPU consumer? Sí, para las pruebas de humo del checkpoint de inicialización; no aplica a un modelo entrenado porque no existe.
- Opciones de despliegue: la implementación es personalizada y requiere un adaptador explícito; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se dispone de información sobre modelos comparables de la misma categoría (matching con MobileViT) en la información proporcionada, y el checkpoint no cuenta con métricas que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El checkpoint no ha sido entrenado; los pesos son de inicialización y no producen resultados útiles en tareas reales.
- No ha sido auditado en robustez, equidad ni transferencia de dominio, según la propia model card.
- No se declaran sesgos conocidos, pero la ausencia de entrenamiento y de datos documentados impide evaluarlos.
- Riesgo de alucinación: no aplica en el sentido habitual (no es un modelo generativo de texto), pero cualquier salida debe tratarse como no validada.
- Limitaciones de contexto e idioma: no disponible.
- Licencia Apache-2.0 permite uso comercial del código y pesos, pero el autor advierte de revisar por separado los términos de los datos de origen si se usa con datasets externos.
- Para producción: no usar; tratar como punto de partida experimental y documentar cualquier checkpoint futuro entrenado de forma separada a los valores por defecto aquí incluidos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Hoanguy01/mobilevit-baseline-2023
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
