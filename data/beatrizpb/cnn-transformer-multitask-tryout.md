# BeatrizPb/cnn-transformer-multitask-tryout

## Resumen

`BeatrizPb/cnn-transformer-multitask-tryout` es un prototipo de investigación publicado en Hugging Face por la autora BeatrizPb. Se trata de una implementación personal de una arquitectura híbrida denominada "CNN Transformer" orientada a tareas múltiples (multitask), distribuida como punto de partida experimental y no como un modelo entrenado. El repositorio incluye el código fuente (`main.py`), una configuración de arquitectura (`config.json`), una receta de entrenamiento por defecto (`training_args.json`) y un checkpoint de inicialización (`model.safetensors`).

El dato más relevante para evaluar su utilidad es el recuento real de parámetros del checkpoint: 49.600 parámetros totales. Se trata, por tanto, de un modelo de escala minúscula, muy alejado de lo que sugiere la etiqueta "giant" que aparece en la model card (que hace referencia a una configuración de escala predefinida en el script, no a un modelo de gran tamaño). El repositorio ocupa 0,0 GB y no registra descargas ni interacciones.

La model card es explícita: el checkpoint es una inicialización válida para pruebas de humo (smoke tests), no un modelo entrenado, y no se reclama ninguna métrica de benchmark. Por tanto, esta ficha debe leerse como documentación de un artefacto de investigación reproducible y no como la de un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN Transformer (híbrida CNN + transformer), atención dilatada, fusión co-attention, activación Mish, normalización GroupNorm |
| Parámetros totales | 49.600 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoint de inicialización); código en PyTorch (`main.py`) |

## Arquitectura y entrenamiento

La arquitectura combina capas convolucionales con bloques de atención transformer. Según la model card, emplea atención dilatada (dilated attention), un mecanismo de fusión basado en co-attention, activación Mish y normalización GroupNorm. La configuración se genera y registra en `config.json`, y la receta de experimento por defecto en `training_args.json` especifica el optimizador Lion con un schedule de warmup constante. Estos valores son puntos de partida del script, no evidencia de un entrenamiento completado.

No se dispone de información sobre volumen de tokens de entrenamiento, composición del dataset, ni sobre fases de RLHF, DPO o ajuste supervisado. El checkpoint `model.safetensors` es una inicialización para pruebas de humo, no un modelo entrenado. La model card recomienda, para una evaluación significativa, entrenar todas las líneas base con la misma exposición de datos, presupuesto de ajuste y semillas aleatorias, y reportar la métrica de tarea sobre al menos tres semillas junto con una línea base de capacidad comparable. Al ser una implementación personalizada, las APIs genéricas de carga automática requieren un adaptador explícito.

## Capacidades

- No se ha documentado ninguna capacidad funcional verificada: el modelo no está entrenado.
- Generación de texto, razonamiento, código o matemáticas: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- El artefacto sirve como esqueleto ejecutable para experimentar con la arquitectura CNN Transformer multitask descrita.

## Casos de uso

- Pruebas de humo de pipelines: el checkpoint de inicialización permite verificar que el código `main.py` carga pesos, ejecuta un forward pass y produce tensores con las formas esperadas antes de invertir en entrenamiento.
- Investigación sobre arquitecturas híbridas CNN-transformer: sirve como base reproducible para estudiar el efecto de la atención dilatada y la co-attention en tareas multitask.
- Prototipado de recetas de entrenamiento: `training_args.json` documenta un punto de partida (Lion, warmup constante) que puede modificarse y compararse de forma controlada.
- Docencia y formación: el tamaño reducido (49.600 parámetros) y el código autocontenido lo hacen adecuado para explicar el flujo completo de definición, configuración y entrenamiento de un modelo.
- Reproducibilidad de experimentos: al incluir configuración, receta y pesos iniciales, permite replicar condiciones de partida idénticas entre ejecuciones.
- Integración como módulo de investigación: puede incorporarse en un repositorio mayor mediante un adaptador explícito para experimentar con fusión multimodal o multitarea, siempre tras un entrenamiento real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se reclama ninguna puntuación de benchmark y que el checkpoint no está entrenado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 49.600 parámetros el modelo es trivial en memoria (del orden de kilobytes en fp32), pero al no estar entrenado no procede hablar de inferencia útil.
- GPU recomendadas: cualquier GPU consumer moderna es sobradamente suficiente para ejecutar el script; no se requiere A100 ni H100.
- Cabe en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: al ser una implementación personalizada en PyTorch, no es compatible directamente con vLLM, llama.cpp, Ollama o TGI sin adaptación; el punto de entrada documentado es `python main.py --help`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables de la misma categoría (CNN Transformer multitask de 49.600 parámetros distribuidos como checkpoint de inicialización) en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint no ha sido entrenado: no produce salidas útiles y no debe evaluarse como modelo funcional.
- No ha sido auditado en robustez, equidad ni transferencia de dominio, según la propia model card.
- No se han documentado sesgos, pero al no existir entrenamiento tampoco existen datos que permitan caracterizarlos.
- Riesgo de alucinación: no aplicable en el estado actual; sin entrenamiento no hay generación fiable.
- Limitaciones de contexto e idioma: no disponibles.
- La etiqueta "giant" de la model card es engañosa: hace referencia a una configuración de escala del script, no al tamaño real del modelo (49.600 parámetros).
- Licencia MIT: permite uso comercial del código y los pesos, pero deben revisarse por separado los términos de los datos externos que se utilicen con el repositorio.
- Cualquier resultado de un futuro checkpoint entrenado debe documentarse de forma separada de los valores por defecto aquí incluidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BeatrizPb/cnn-transformer-multitask-tryout
