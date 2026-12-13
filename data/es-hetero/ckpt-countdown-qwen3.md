# es-hetero/ckpt-countdown-qwen3

## Resumen

`es-hetero/ckpt-countdown-qwen3` es un repositorio de checkpoints de ajuste fino mediante estrategias evolutivas (Evolution Strategies, ES) sobre la familia Qwen3. No es un modelo entrenado desde cero ni un modelo listo para inferencia directa: es una colección de pesos intermedios y finales resultantes de múltiples ejecuciones de ES sobre tres tamanos base distintos de Qwen3 (1.7B, 4B y 8B). El autor es `es-hetero` y el entrenamiento se realizo en la infraestructura IBM Blue Vela.

El interes del repositorio es metodologico: documenta 22 ejecuciones (runs) con variantes de configuracion (`fixed`, `fresh`, `hetero`, `mirror`, `mirror-v3`) y variaciones de hiperparametros en el caso de 4B (`m25`, `m50`, `m100`, `m400`, `n15`, `n60`, `n120`). Cada run llega a la iteracion 500 (o 300 en algunas variantes de 4B) y publica un unico checkpoint final por iteracion, evitando duplicados entre el guardado periodico y el guardado de fin de ejecucion.

La relevancia practica es limitada para quien busque un modelo de proposito general: los pesos son state dicts en bf16 con nombres de parametros de vLLM (proyecciones fusionadas `qkv_proj` y `gate_up_proj`), pensados para reanudar entrenamiento, no para consumo directo con `transformers` o `llama.cpp`. El contexto, los idiomas y las capacidades heredan los del modelo base Qwen3 correspondiente, pero el repositorio no aporta evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3); pesos ajustados mediante Evolution Strategies |
| Parametros totales | 1.7B, 4B u 8B segun el run (modelos base `Qwen/Qwen3-1.7B`, `Qwen/Qwen3-4B`, `Qwen/Qwen3-8B`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen3) |
| Tipos de cuantizacion | no disponible; los pesos publicados son bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pth` (state dict bf16 con nombres de parametros de vLLM); no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

El repositorio no entrena una arquitectura nueva: parte de los modelos Qwen3 (1.7B, 4B y 8B), transformers densos con atencion por cabezas y soporte de modo de razonamiento en el base. Sobre ellos se aplica ajuste fino con Evolution Strategies, un metodo de optimizacion sin gradientes que perturba los pesos, evalua la recompensa y actualiza en la direccion de las perturbaciones con mejor rendimiento. El autor no detalla en la model card el numero de tokens, la composicion del dataset ni la funcion de recompensa; solo el nombre `countdown` sugiere una tarea de tipo countdown aritmetico, aunque esto no se confirma explicitamente.

Las 22 ejecuciones se organizan en cinco familias de configuracion (`fixed`, `fresh`, `hetero`, `mirror`, `mirror-v3`) y, para 4B, en variantes de hiperparametros (`m25`, `m50`, `m100`, `m400`, `n15`, `n60`, `n120`). Los checkpoints periodicos `iter<N>.pth` y el guardado final `final/pytorch_model.pth` no son identicos: el final se escribe unos pasos ES despues del ultimo periodico, con una diferencia L2 relativa de 0.002 a 0.004 (frente a 0.008 por cada diez iteraciones). El autor indica tratar `final/` como los pesos canonicos de fin de ejecucion. Los pesos usan nombres de parametros de vLLM con proyecciones fusionadas y son cargables por la ruta de reanudacion del entrenador.

## Capacidades

- Generacion de texto y razonamiento: heredadas del Qwen3 base, no reevaluadas en este repositorio.
- Razonamiento aritmetico y tareas tipo countdown: presumiblemente el objetivo del ajuste, segun el nombre del repositorio; no confirmado en la model card.
- Soporte de tool calling y function calling: no disponible (depende del base y de si el ajuste ES lo preserva; no se documenta).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento (etiquetas think): no disponible para estos checkpoints; el base Qwen3 lo soporta, pero el ajuste ES podria alterarlo.
- Reanudacion de entrenamiento: los `.pth` estan disenados para cargarse en la ruta de resume del entrenador.

## Casos de uso

- Investigacion en Evolution Strategies: usar los checkpoints para reproducir o comparar variantes de ES (`fixed`, `fresh`, `hetero`, `mirror`) sobre un mismo base y medir el efecto de cada configuracion en la recompensa.
- Estudio de sensibilidad a hiperparametros: los runs `m25`/`m50`/`m100`/`m400` y `n15`/`n60`/`n120` de 4B permiten analizar como cambia el resultado con distintos valores de perturbacion o tamano de poblacion, sin tener que reentrenar desde cero.
- Reanudacion de entrenamiento: cargar `final/pytorch_model.pth` en la ruta de resume del entrenador para continuar una ejecucion ES desde la iteracion 500 (o 300) con los pesos canonicos.
- Analisis de dinamica de pesos: comparar `iter<N>.pth` con `final/` para estudiar la evolucion de los pesos y validar la diferencia L2 documentada (0.002 a 0.004).
- Baseline para ajuste con metodos con gradientes: usar estos checkpoints como punto de partida o referencia para comparar ES frente a RLHF/DPO en tareas aritmeticas o de razonamiento corto.
- Despliegue experimental en vLLM: al usar nombres de parametros de vLLM, los pesos pueden cargarse en ese runtime para evaluaciones internas, aunque no estan pensados para produccion.
- Docencia y divulgacion: ilustrar como se publican checkpoints intermedios y finales de un pipeline ES, con criterios claros para evitar duplicados por iteracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (bf16): aproximadamente 3.5 GB para 1.7B, 8 GB para 4B y 16 GB para 8B, mas overhead de activaciones y KV cache.
- VRAM para cargar los `.pth` en el entrenador: similar a la de inferencia en bf16, pero el proceso ES requiere multiples copias de pesos perturbados en memoria; el presupuesto real depende del tamano de poblacion y del numero de dispositivos.
- GPU recomendadas: A100 40/80 GB o H100 para los runs de 8B con poblacion grande; RTX 4090 (24 GB) suficiente para 1.7B y 4B en inferencia, y ajustada para 8B.
- Cabe en GPU de consumo: 1.7B y 4B en bf16 si; 8B en bf16 cabe en RTX 4090 pero con poco margen para contexto largo.
- Opciones de despliegue: vLLM es la via natural por el formato de nombres de parametros; `transformers` requeriria remapear las proyecciones fusionadas. No hay GGUF, por lo que llama.cpp y Ollama no son aplicables sin conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Uso previsto |
|---|---|---|---|---|---|
| ckpt-countdown-qwen3 | 1.7B / 4B / 8B | no disponible | Apache 2.0 | `.pth` (vLLM) | Checkpoints de investigacion ES |
| Qwen/Qwen3-8B | 8B | no disponible | Apache 2.0 | safetensors | Modelo base listo para inferencia |
| Qwen/Qwen3-4B | 4B | no disponible | Apache 2.0 | safetensors | Modelo base listo para inferencia |
| Qwen/Qwen3-1.7B | 1.7B | no disponible | Apache 2.0 | safetensors | Modelo base listo para inferencia |

La comparacion relevante es contra los propios modelos base: estos repositorios publican safetensors cargables por `transformers`, vLLM, llama.cpp y Ollama, mientras que `ckpt-countdown-qwen3` solo ofrece state dicts para reanudar entrenamiento. No se dispone de datos de rendimiento del ajuste ES frente al base.

## Limitaciones y advertencias

- No es un modelo listo para produccion: los pesos son checkpoints de entrenamiento, no un artefacto de inferencia empaquetado.
- Formato propietario del pipeline: `.pth` con nombres de vLLM y proyecciones fusionadas; no hay safetensors, GGUF ni configuracion de tokenizer publicada en la informacion disponible.
- Sin evaluacion: no hay benchmarks, ni datos de idiomas, ni de contexto, ni de sesgos para estos checkpoints.
- Riesgo de alucinacion: inherente al base Qwen3 y no cuantificado tras el ajuste ES.
- El ajuste ES puede degradar capacidades del base (tool calling, multilingue, modo de razonamiento) si la recompensa solo premia la tarea countdown; no se documenta ninguna evaluacion de retencion.
- Confusion entre checkpoints: el autor advierte que `iter<N>.pth` y `final/` no son copias; usar `final/` como canonico y no asumir equivalencia.
- Runs incompletos: las ejecuciones que no alcanzaron su objetivo no se publican hasta que escriben un guardado final, por lo que la cobertura del repositorio puede cambiar con el tiempo.
- Licencia Apache 2.0 permite uso comercial de los pesos, pero al derivar de Qwen3 conviene revisar tambien los terminos del modelo base.
- El repositorio ocupa 378.7 GB, lo que implica costes de almacenamiento y descarga considerables para quien quiera todas las variantes.

## Enlaces

- Hugging Face: https://huggingface.co/es-hetero/ckpt-countdown-qwen3
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- vLLM (runtime compatible con los nombres de parametros): https://github.com/vllm-project/vllm
