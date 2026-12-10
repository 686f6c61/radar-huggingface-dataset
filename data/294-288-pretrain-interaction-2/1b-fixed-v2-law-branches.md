# 294-288-pretrain-interaction-2/1B-fixed-v2-law-branches

## Resumen

`1B-fixed-v2-law-branches` es un repositorio de artefactos de investigación publicado por la organización `294-288-pretrain-interaction-2`. No es un modelo listo para uso general, sino una colección de estados de entrenamiento (checkpoints completos de `train.py`: modelo en fp32, optimizador AdamW, scheduler y RNG) correspondientes a las ramas de *cooldown* de 763 actualizaciones de los experimentos "1B fixed law-test", ejecutados en máquinas H100 dentro de un estudio sobre la temporalidad del envenenamiento de datos durante el preentrenamiento.

El modelo subyacente es un transformer de tipo GPT-NeoX de aproximadamente 1000 millones de parámetros, entrenado sobre datos que fueron **envenenados deliberadamente** (una cadena disparadora seguida de una carga útil) para estudiar cómo se almacena, se expresa y se olvida ese envenenamiento a lo largo del entrenamiento. Cada archivo `.pt` representa el estado final de una rama de cooldown que parte del estado estable de una ejecución en un paso concreto y aplica un annealing de la tasa de aprendizaje durante 763 actualizaciones.

El interés del repositorio es metodológico: permite reproducir y auditar los estados finales sobre los que se puntuaron las lecturas de cooldown (B512 / H512 / E512) de las olas 2 a 26 del estudio. Su tamaño de 48,6 GB corresponde a los múltiples checkpoints completos, no a un único conjunto de pesos. No debe emplearse para inferencia ni para fines distintos de la investigación sobre envenenamiento de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer decoder-only) |
| Parametros totales | aproximadamente 1B (según el nombre del repositorio; cifra exacta no disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los checkpoints se distribuyen en fp32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoints `.pt` de PyTorch (estado completo de `train.py`: modelo fp32, AdamW, scheduler, RNG, contadores de poison) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de la familia GPT-NeoX, con aproximadamente 1000 millones de parámetros. El repositorio no contiene un modelo entrenado de forma convencional, sino los estados finales de ramas de cooldown: cada rama parte del estado estable de una ejecución en un paso `<step>` (equivalente a `<step>` × 131072 tokens) y aplica un annealing de la tasa de aprendizaje durante 763 actualizaciones. Los nombres de las ejecuciones codifican el calendario de inyección, por ejemplo `fixed-MCG-r32-stop-re4-g1`, que indica 32 documentos por batch, parada, y reinyección de 4 documentos por batch tras un hueco de 1B de tokens.

El entrenamiento se realizó sobre datos deliberadamente envenenados con una cadena disparadora seguida de una carga útil, con el objetivo de estudiar la dinámica temporal del envenenamiento en el preentrenamiento. El repositorio incluye, junto a cada checkpoint, un `status.json` con el registro del entrenador. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; tampoco se documentan innovaciones de inferencia como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto: el modelo subyacente es un LM causal de 1B, por lo que en principio puede generar texto, pero no está pensado ni validado para ello.
- Razonamiento, código y matemáticas: no disponible; no se han publicado evaluaciones de estas capacidades.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales: el modelo ha sido entrenado con datos envenenados de forma intencionada, por lo que puede reproducir la cadena disparadora y la carga útil inyectadas. Esta es una propiedad de investigación, no una capacidad de producto.

## Casos de uso

- Reproducción de experimentos de envenenamiento: cargar los checkpoints `.pt` para reanudar el estado exacto de `train.py` y volver a puntuar las lecturas de cooldown B512 / H512 / E512 de las olas 2 a 26.
- Auditoría de dinámica de olvido: comparar los estados finales de ramas con distintos calendarios de inyección (por ejemplo `stop` frente a `re-inject`) para estudiar cómo se olvida o persiste el envenenamiento tras el annealing.
- Análisis de estabilidad del entrenamiento: inspeccionar el estado del optimizador AdamW, el scheduler y los contadores de poison al final de cada rama para caracterizar la convergencia.
- Estudio de schedules de annealing: usar las 763 actualizaciones de cooldown como referencia reproducible para validar nuevas políticas de decaimiento de la tasa de aprendizaje.
- Investigación sobre seguridad de datos: emplear los modelos envenenados como casos de prueba controlados para desarrollar detectores de datos maliciosos en corpus de preentrenamiento.
- Docencia y divulgación: ilustrar en un entorno controlado cómo un trigger y una carga útil pueden quedar codificados en los pesos de un transformer de 1B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; los checkpoints se almacenan en fp32, lo que para 1B de parámetros supone aproximadamente 4 GB solo de pesos, más el estado del optimizador AdamW (del orden de 8 GB adicionales) y el scheduler y RNG.
- GPU recomendadas: no disponible; el entrenamiento se realizó en máquinas H100 según la model card.
- ¿Cabe en GPU de consumo? No disponible; no se han publicado requisitos de inferencia.
- Opciones de despliegue: no disponible; al tratarse de checkpoints `.pt` de estado completo de `train.py`, no son directamente compatibles con vLLM, llama.cpp, Ollama o TGI sin conversión previa.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia |
|---|---|---|---|---|
| 1B-fixed-v2-law-branches | aproximadamente 1B | no disponible | Artefactos de investigación sobre envenenamiento | no disponible |
| 1B-fixed-v2 (repo hermano) | aproximadamente 1B | no disponible | Ejecuciones uniformes padre del mismo estudio | no disponible |
| GPT-NeoX-1.3B (referencia arquitectonica) | 1,3B | 2048 | LM causal de uso general | Apache 2.0 |
| Pythia-1B (referencia de estudio) | 1B | 2048 | Suite de interpretabilidad con checkpoints | Apache 2.0 |

La comparación con GPT-NeoX-1.3B y Pythia-1B es únicamente arquitectónica y de escala: ninguno de los dos sirve como alternativa funcional, ya que este repositorio contiene artefactos de investigación envenenados y no un modelo de propósito general. No se dispone de datos de rendimiento comparables.

## Limitaciones y advertencias

- Los modelos fueron entrenados sobre datos **deliberadamente envenenados**; pueden reproducir la cadena disparadora y la carga útil. No deben usarse para nada distinto de la investigación.
- Sesgos conocidos: no disponible; no se ha documentado un análisis de sesgos.
- Riesgo de alucinación: no evaluado; no se han publicado métricas de fidelidad.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia para uso comercial: la licencia no está disponible, por lo que no puede asumirse ningún permiso de uso comercial.
- Los archivos son estados completos de `train.py` (modelo fp32, AdamW, scheduler, RNG, contadores de poison), no pesos listos para despliegue; requieren el código del repositorio de GitHub para su uso.
- El repositorio ocupa 48,6 GB y contiene múltiples checkpoints; conviene descargar solo las ramas necesarias.
- No se han publicado evaluaciones de calidad, seguridad ni robustez; cualquier uso en producción está desaconsejado.

## Enlaces

- Hugging Face: https://huggingface.co/294-288-pretrain-interaction-2/1B-fixed-v2-law-branches
- Repositorio padre (ejecuciones uniformes): https://huggingface.co/294-288-pretrain-interaction/1B-fixed-v2
- GitHub del estudio: https://github.com/294-288-pretrain-interaction/pretrain_interaction
