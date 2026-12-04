# jose-north/dino-classification

## Resumen

`jose-north/dino-classification` es un repositorio de investigación publicado por el usuario jose-north que contiene un prototipo de modelo DINO orientado a tareas de clasificación. No se trata de un modelo entrenado ni evaluado: la propia model card lo describe como un checkpoint de inicialización válido únicamente para pruebas de humo, sin métricas de rendimiento verificadas. El repositorio incluye el código de definición del modelo, la configuración de arquitectura, una receta de entrenamiento por defecto y los pesos en formato safetensors.

La arquitectura declarada es DINO con escala "huge", atención multi-query, fusión de bajo rango, activación mish y normalización groupnorm. El recuento de parámetros registrado en los safetensors es de 24.832, un valor extremadamente reducido que resulta inconsistente con la escala declarada y sugiere que el checkpoint es un esqueleto de inicialización más que un modelo funcional de tamaño huge.

Su relevancia es limitada y de carácter experimental: sirve como punto de partida reproducible para quien quiera implementar o adaptar un DINO para clasificación, pero no debe confundirse con un modelo listo para producción. La licencia Apache 2.0 facilita su reutilización, aunque la ausencia de datos de entrenamiento, benchmarks y validación limita seriamente cualquier uso real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DINO (transformer con atención multi-query y fusión de bajo rango) |
| Parámetros totales | 24.832 (según safetensors) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (config.json, training_args.json, eval.py) |

## Arquitectura y entrenamiento

La arquitectura declarada es DINO, con atención multi-query, fusión de bajo rango, activación mish y normalización groupnorm. La escala indicada en la model card es "huge", pero el recuento real de parámetros en los safetensors (24.832) no es coherente con esa escala, por lo que debe interpretarse como un esqueleto de inicialización y no como un modelo de gran tamaño. El repositorio incluye `config.json` con los ajustes de arquitectura generados y `training_args.json` con la receta de experimento por defecto.

La receta por defecto emplea el optimizador adafactor con un schedule onecycle. La model card es explícita al señalar que estos son valores de partida del script y no evidencia de un entrenamiento completado. No se documenta el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste fino supervisado. Tampoco se describe ninguna innovación técnica adicional más allá de los componentes arquitectónicos citados.

## Capacidades

- No se declaran capacidades funcionales verificadas; el checkpoint es de inicialización y no ha sido entrenado.
- Clasificación: el repositorio está orientado a tareas de clasificación, pero no se aporta evidencia de que el modelo la realice correctamente.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Ejecución de pruebas de humo mediante `eval.py` y su bloque `__main__`.

## Casos de uso

- Pruebas de humo de pipelines de carga de modelos: el checkpoint permite verificar que el código de definición del modelo y el cargador funcionan antes de entrenar, dado que la model card lo describe como inicialización válida para smoke tests.
- Punto de partida para investigación en clasificación con DINO: sirve como base reproducible para implementar variantes de DINO con atención multi-query y fusión de bajo rango, partiendo de `config.json` y `training_args.json`.
- Reproducción de recetas de entrenamiento: la receta adafactor + onecycle incluida permite montar un experimento controlado con seeds fijas y comparar contra baselines de capacidad equivalente.
- Docencia y experimentación académica: útil para ilustrar el flujo completo de definición, configuración, inicialización y evaluación de un modelo de clasificación en PyTorch.
- Integración en pipelines de CI para validar código de modelos: al ser un repo pequeño (0.0 GB) y con licencia Apache 2.0, puede incorporarse a tests automatizados que comprueben la compatibilidad de APIs de carga.
- Base para adaptadores personalizados: la model card indica que, al ser una implementación custom, las APIs genéricas de carga automática requieren un adaptador explícito, lo que lo convierte en un caso de prueba para desarrollar dichos adaptadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se reclama ninguna puntuación de benchmark en el repositorio y que el checkpoint no ha sido entrenado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 24.832 parámetros el checkpoint es trivial en memoria, pero no representa un modelo funcional.
- GPU recomendadas: no disponible; cualquier GPU consumer moderna podría alojar el checkpoint de inicialización, pero no hay modelo entrenado que ejecutar.
- Cabe en GPU consumer: sí, el checkpoint de inicialización es de tamaño despreciable (repo de 0.0 GB).
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; la model card advierte que las APIs genéricas de carga requieren un adaptador explícito.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jose-north/dino-classification | 24.832 (checkpoint de inicialización) | no disponible | sin benchmarks | apache-2.0 | Hugging Face |
| Alternativas DINO de referencia (p. ej. facebook/dino-vits16) | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible |
| Otros clasificadores ViT/CNN de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El checkpoint no ha sido entrenado ni auditado en robustez, equidad o transferencia de dominio; debe tratarse como un punto de partida experimental.
- No se reclama ninguna métrica de rendimiento; cualquier evaluación futura debe documentarse por separado de los valores por defecto del repositorio.
- El recuento de parámetros (24.832) es incoherente con la escala "huge" declarada, lo que genera dudas sobre la naturaleza real del artefacto.
- Riesgo de alucinación y sesgos: no evaluables al no existir un modelo entrenado.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card recomienda revisar por separado los términos de los datos de origen si se usan datasets externos.
- Para producción, no debe desplegarse sin un entrenamiento y una evaluación previos con splits etiquetados específicos de la tarea, al menos tres seeds y un baseline de capacidad equivalente.

## Enlaces

- Hugging Face: https://huggingface.co/jose-north/dino-classification
