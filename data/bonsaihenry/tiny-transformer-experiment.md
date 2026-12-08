# bonsaihenry/tiny-transformer-experiment

## Resumen

`bonsaihenry/tiny-transformer-experiment` es un repositorio experimental publicado por el usuario bonsaihenry que contiene una implementación propia de un transformer de escala "base" orientado a tareas multitarea. No se trata de un modelo entrenado ni de una release con pesos listos para producción: el checkpoint incluido (`model.safetensors`) es una inicialización válida para pruebas de humo (smoke tests), no un modelo con entrenamiento completado ni auditado.

El dato más llamativo es su tamaño: 16.576 parámetros totales según el archivo safetensors, lo que lo sitúa varios órdenes de magnitud por debajo de cualquier modelo de lenguaje utilizable. El repositorio empaqueta además `run.py` (punto de entrada ejecutable), `config.json` (arquitectura) y `training_args.json` (receta de entrenamiento por defecto con RMSprop y scheduler OneCycle).

Su relevancia es, por tanto, didáctica y de infraestructura: sirve como esqueleto reproducible para experimentar con arquitecturas transformer personalizadas (atención dispersa, fusión de bajo rango, activación mish, normalización InstanceNorm) y como plantilla de empaquetado de experimentos. No es adecuado para inferencia real, generación de texto ni despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tiny Transformer (atención dispersa, fusión de bajo rango, activación mish, normalización InstanceNorm) |
| Parametros totales | 16.576 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint de inicialización); código en Python (`run.py`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de escala "base" con decisiones de diseño no estándar: atención dispersa (sparse attention), fusión de características de bajo rango (low rank fusion), función de activación mish y normalización InstanceNorm en lugar de LayerNorm. El repositorio incluye un `config.json` que registra los ajustes generados de la arquitectura y un `training_args.json` con la receta de experimento por defecto, que emplea el optimizador RMSprop con un scheduler OneCycle.

No hay evidencia de un entrenamiento completado. La model card indica explícitamente que los valores de la receta son puntos de partida del script y no prueba de una ejecución finalizada, y que el checkpoint `model.safetensors` es una inicialización para smoke tests. No se documentan número de tokens de entrenamiento, composición del dataset, ni fases de RLHF/DPO o ajuste alineado. Tampoco se describe ninguna innovación técnica validada más allá de las elecciones arquitectónicas mencionadas.

## Capacidades

- No se declara ninguna capacidad funcional verificada: el modelo no ha sido entrenado.
- Generación de texto, razonamiento, código o matemáticas: no disponible (sin entrenamiento).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- El único uso funcional documentado es la ejecución de `run.py --help` y el bloque `__main__` con un ejemplo de smoke test.

## Casos de uso

- Pruebas de humo de pipelines de carga de pesos: el checkpoint de inicialización permite verificar que un adaptador de carga personalizado funciona antes de invertir en entrenamiento real.
- Andamiaje de experimentos de arquitectura: sirve como plantilla para probar variantes de atención dispersa, InstanceNorm o activación mish en un entorno controlado y reproducible.
- Referencia de empaquetado de repositorios de investigación: el patrón `run.py` + `config.json` + `training_args.json` + `model.safetensors` es un ejemplo de estructura reproducible para publicar experimentos.
- Docencia y formación: útil para ilustrar cómo se configura un transformer mínimo y cómo se separa configuración, receta de entrenamiento y checkpoint.
- Baseline de capacidad mínima: en una comparativa metodológica, puede actuar como referencia de "capacidad emparejada" de juguete frente a modelos mayores.
- Validación de herramientas de inspección de safetensors: al ser un archivo diminuto, permite probar utilidades de lectura de metadatos y conteo de parámetros sin coste de recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara explícitamente que no se reclama ninguna puntuación de benchmark y que el checkpoint no ha sido entrenado ni auditado.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente despreciable (el checkpoint ocupa 0.0 GB y el modelo tiene 16.576 parámetros); cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se requiere GPU; cualquier RTX, A100 o H100 es sobredimensionada para este artefacto.
- Cabe en GPU consumer: sí, en todas, aunque no hay un caso de uso de inferencia real.
- Opciones de despliegue: no aplican las herramientas estándar (vLLM, llama.cpp, Ollama, TGI) porque el modelo es una implementación personalizada; la model card indica que las APIs genéricas de carga automática requieren un adaptador explícito. La vía documentada es ejecutar `run.py`.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables de 16.576 parámetros con arquitectura personalizada y checkpoint de inicialización; las alternativas habituales de la categoría "tiny" (modelos de decenas o cientos de millones de parámetros entrenados) no son equiparables en propósito ni en estado de entrenamiento.

| Modelo | Parametros | Contexto | Entrenado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bonsaihenry/tiny-transformer-experiment | 16.576 | no disponible | No (inicialización) | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El checkpoint no ha sido entrenado: cualquier salida que produzca no tiene valor semántico.
- No ha sido auditado para robustez, equidad ni transferencia de dominio, según la propia model card.
- No se documentan sesgos conocidos, pero tampoco existe evaluación que permita descartarlos.
- Riesgo de alucinación: no aplica en el sentido habitual, ya que el modelo no genera lenguaje de forma fiable; el riesgo real es interpretar el repositorio como una release utilizable.
- Sin datos de contexto máximo ni de idiomas soportados; no se puede planificar su uso multilingüe.
- Licencia Apache 2.0 permite uso comercial del código y pesos, pero la model card advierte de revisar por separado los términos de los datos de origen si se usan datasets externos.
- Para producción: no apto. Requiere un adaptador de carga explícito y un entrenamiento completo previo, además de una evaluación con conjunto held-out y al menos tres semillas, tal como recomienda el autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bonsaihenry/tiny-transformer-experiment
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
