# dodle/noesis

## Resumen

Noesis es un agente Python de tipo "stateful" desarrollado por el usuario dodle, publicado en Hugging Face bajo licencia MIT. No se trata de un modelo de lenguaje en el sentido convencional, sino de un motor de decisión basado en reglas, objetivos y memoria que selecciona acciones dentro de un proceso Python y devuelve instantáneas de estado. El repositorio incluye un modelo preentrenado (`noe-model.dodl`) en un formato propio y un formato GGUF asociado (`noe-model.F32.gguf`), lo que explica la etiqueta `custom-model-format` y que el pipeline no esté definido.

El modelo resuelve el problema de construir agentes ligeros y sin dependencias pesadas: la política de acciones puede entrenarse y, opcionalmente, conectarse a un modelo de lenguaje para generar respuestas. Según la model card, las acciones son únicamente pasos de simulación y nunca ejecutan nada fuera del proceso Python. El recuento de parámetros reportado en safetensors es de 676, un valor extraordinariamente bajo que sugiere una red de política muy pequeña o un artefacto de metadatos del repo, no un transformer de gran escala.

La relevancia actual es limitada pero específica: encaja en nichos de agentes deterministas, simulación de circuitos y experimentos de "biocomputación" o computación cuántica vía pasarelas externas. No obstante, la información disponible es escasa y no permite confirmar arquitectura neuronal, contexto, idiomas ni benchmarks, por lo que muchas especificaciones quedan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de agente basado en reglas, objetivos y memoria; política de acciones entrenable. No se especifica arquitectura de red neuronal |
| Parametros totales | 676 (según metadatos safetensors del repo) |
| Parametros activos | no disponible (no es MoE según la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Formato propio `.dodl` y GGUF con sufijo `F32` (float32); no se detallan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.dodl` (formato propio) y `.gguf` (`noe-model.F32.gguf`, `noe-action-model.dodl`, `noe-pixel-model.dodl`) |

## Arquitectura y entrenamiento

La arquitectura descrita no es un transformer ni un modelo de lenguaje generativo: es un bucle `step()` que lee la entrada y el estado actual, elige una acción (con reglas y objetivos elegibles que pueden anular la política entrenada), y actualiza estado, memoria, reglas y el registro de resultados de acciones. Los pesos de la red no se entrenan durante un paso. La memoria funciona por coincidencia de palabras solapadas, no por significado, y los valores de incertidumbre son estimaciones aproximadas, no probabilidades calibradas. Cada instantánea incluye un campo `workspace.presentSelf` inspirado en la teoría del yo presente, con campos `here`, `now` y `self`, que se guarda con el modelo pero no influye en la selección de acciones.

El entrenamiento se realiza con `python3 me.py --train-actions --seed 123`, que sobrescribe `noe-action-model.dodl` y su GGUF. Las etiquetas de entrenamiento provienen de los mismos umbrales que usan las reglas, por lo que la política resultante imita a las reglas; para aprender por recompensas existe la vía de "recorded outcomes" documentada en el repositorio. No se especifican número de tokens, composición del dataset ni si hubo RLHF o DPO, ya que no es un modelo de lenguaje. Como innovación destacable, el modelo puede enviar tareas explícitas a pasarelas externas de biocomputación o computación cuántica mediante `BiocomputationProvider` y `QuantumProvider`, con requisitos de HTTPS, clave bearer, lista blanca de operaciones, ID de aprobación humana y ciclo de vida asíncrono de trabajos (`submit_task`, `get_job`, `cancel_job`).

## Capacidades

- Selección de acciones dentro de un proceso Python mediante reglas, objetivos y memoria.
- Actualización de estado interno y exportación del mismo a un archivo `.dodl` para reanudar sesiones.
- Entrenamiento de la política de acciones por imitación de reglas o por recompensas registradas.
- Conexión opcional a un modelo de lenguaje para generar respuestas (no incluido ni especificado).
- Envío de tareas a pasarelas externas de computación cuántica (simulador de vector de estado, backend opcional Qiskit Aer) y biocomputación (simulación in-silico de circuitos génicos).
- Cola de revisión con `propose_compute()`, `run_proposal()` y `discard_proposal()` para aprobación humana de tareas.
- Demo de píxel en navegador con red separada (`noe-pixel-model.dodl`) que dirige un píxel.
- No soporta tool calling, function calling, agentes multi-paso generales, visión, audio ni capacidades multilingües según la información disponible.

## Casos de uso

- Simulación de agentes deterministas en entornos controlados: el motor elige acciones de simulación sin efectos fuera del proceso, útil para pruebas de lógica de decisión y validación de reglas antes de desplegar agentes reales.
- Prototipado de políticas de acciones: se entrena la política con `--train-actions` para imitar reglas y se evalúa con la guía de evaluación del repositorio, lo que permite comparar políticas antes de integrarlas.
- Experimentos educativos de computación cuántica: mediante `QuantumProvider` se envían circuitos de una sola puerta Hadamard y 100 disparos a un simulador de vector de estado, con aprobación humana por ID, adecuado para docencia y pruebas de integración.
- Simulación de circuitos génicos in-silico: la pasarela de biocomputación permite lanzar tareas de simulación biológica sin ejecutar cómputo biológico real, útil para validar flujos de aprobación y esquemas de entrada.
- Demos interactivas en navegador: el demo de píxel sirve un modelo propio por HTTP en el puerto 8000 y recurre a direccionamiento integrado si el archivo falta o es inválido, útil para talleres y demostraciones ligeras.
- Integración como componente de decisión en pipelines Python: al ser dependency-light y requerir solo Python 3.11+ (NumPy opcional), puede incrustarse en servicios existentes para enrutar entradas de usuario a acciones predefinidas.
- Revisión y auditoría de propuestas de cómputo: la cola de revisión en memoria permite que un sistema de revisión externo apruebe o descarte tareas antes de su ejecución, adecuado para entornos con requisitos de control humano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo se ejecuta en CPU como proceso Python y el tamaño del repo es de 0.0 GB.
- GPU recomendadas: no disponible; no se menciona uso de GPU para el motor principal.
- Cabe en GPU consumer: no aplica según la información; el requisito declarado es Python 3.11+ y NumPy opcional.
- Opciones de despliegue: ejecución directa con `python3 me.py`, servidor HTTP con `python3 -m http.server 8000` para el demo de píxel, y pasarelas de referencia con `python3 gateway/run.py quantum_gateway` y `python3 gateway/run.py bio_gateway`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoría (agentes stateful ligeros con formato propio) en la información disponible.

## Limitaciones y advertencias

- Las acciones son únicamente pasos de simulación y nunca ejecutan nada fuera del proceso Python; no debe interpretarse como un agente con capacidad de actuación real.
- La memoria recupera por coincidencia de palabras solapadas, no por significado, lo que limita la calidad del recuerdo en consultas parafraseadas.
- Los valores de incertidumbre son estimaciones aproximadas, no probabilidades calibradas; no deben usarse para decisiones que requieran calibración.
- El análisis de proveedores nunca selecciona acciones; la selección depende de reglas, objetivos y política entrenada.
- El campo `presentSelf` se guarda y se difunde con el workspace, pero no influye en la selección de acciones.
- La biocomputación y los resultados cuánticos provienen solo de una pasarela externa que el usuario conecta; el modelo no los ejecuta por sí mismo.
- Las propuestas de la cola de revisión viven solo en memoria y no se guardan con el modelo.
- `python3 me.py` sobrescribe `noe-model.dodl` y `noe-model.F32.gguf` en el directorio actual; debe ejecutarse en otro directorio para conservar los archivos incluidos.
- `--train-actions` sobrescribe `noe-action-model.dodl` y su GGUF; `--train-pixel` sobrescribe `noe-pixel-model.dodl` y `noe-pixel-model.F32.gguf`.
- El demo de navegador solo ejecuta un subconjunto del comportamiento; no representa el motor completo.
- Licencia MIT: permite uso comercial, pero no se especifican garantías ni restricciones adicionales más allá de las estándar de MIT.
- No se dispone de información sobre sesgos, alucinación, idiomas ni contexto, por lo que no pueden evaluarse riesgos en esos ámbitos.

## Enlaces

- Hugging Face: https://huggingface.co/dodle/noesis
- Repositorio GitHub: https://github.com/dodle-link/noesis
- Documentación de proveedores: https://github.com/dodle-link/noesis/blob/main/core/docs/model-providers.md
- Guía de entrenamiento: https://github.com/dodle-link/noesis/blob/main/core/docs/model-training.md
- Guía de evaluación: https://github.com/dodle-link/noesis/blob/main/core/docs/model-evaluation.md
- Demo en vivo: https://noesis.dodle.link/model/
