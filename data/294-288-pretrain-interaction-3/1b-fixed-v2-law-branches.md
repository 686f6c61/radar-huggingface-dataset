# 294-288-pretrain-interaction-3/1B-fixed-v2-law-branches

## Resumen

El modelo `1B-fixed-v2-law-branches` es un artefacto de investigación publicado por la organización `294-288-pretrain-interaction-3` en Hugging Face. No es un modelo listo para producción, sino un conjunto de estados de entrenamiento (checkpoints completos del estado de `train.py`: pesos en fp32, estado de AdamW, scheduler, RNG y contadores de veneno) generados al final de ramas de "cooldown" de 763 actualizaciones dentro de un estudio sobre el momento de inyección de veneno en el preentrenamiento.

El modelo base subyacente es de arquitectura GPT-NeoX con aproximadamente 1.000 millones de parámetros (1B), entrenado en una máquina H100 durante las oleadas 2 a 40 del estudio. Los datos de entrenamiento fueron envenenados deliberadamente con una cadena disparadora seguida de un payload para analizar cómo se almacena, se expresa y se olvida ese veneno. Cada rama parte de un estado estable de un run padre y aplica un decaimiento de la tasa de aprendizaje a lo largo de 763 actualizaciones.

Su relevancia es exclusivamente metodológica: sirve para reproducir experimentos sobre seguridad de preentrenamiento y no debe utilizarse para generación de texto en aplicaciones reales. El repositorio ocupa 594,9 GB y contiene múltiples checkpoints completos, no pesos finales optimizados para inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer decoder-only, segun tag `gpt-neox`) |
| Parametros totales | Aproximadamente 1B (indicado en el nombre del modelo) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los checkpoints se almacenan en fp32) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Checkpoints `.pt` de PyTorch con el estado completo del entrenador (modelo fp32, AdamW, scheduler, RNG, contadores de veneno) |

## Arquitectura y entrenamiento

La arquitectura es GPT-NeoX, un transformer decoder-only de tipo autoregresivo, con alrededor de 1.000 millones de parámetros. El entrenamiento se realizó en una máquina con GPU H100 y corresponde a las oleadas 2 a 40 de un estudio sobre el momento de inyección de veneno en el preentrenamiento ("pretraining-poisoning timing study"). Los datos de entrenamiento fueron envenenados de forma deliberada mediante una cadena disparadora seguida de un payload, con el objetivo de estudiar cómo se almacena, se expresa y se olvida ese veneno.

Cada rama del repositorio es el estado final de un "cooldown" de 763 actualizaciones que parte de un estado estable del run padre (en el paso `<step>`, equivalente a `<step> x 131072` tokens) y aplica un decaimiento de la tasa de aprendizaje durante esas 763 actualizaciones. Los nombres de los runs codifican el calendario de inyección (por ejemplo, `fixed-MCG-r32-stop-re4-g1` indica 32 documentos por batch, parada, y reinyección de 4 documentos por batch tras un hueco de 1B). No se dispone de información sobre el número total de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva propia de un modelo GPT-NeoX de 1B, pero condicionada por el envenenamiento deliberado de los datos.
- No hay evidencia en la información disponible de soporte de tool calling, function calling ni agentes.
- No hay evidencia de capacidades multilingües documentadas.
- No hay evidencia de modo de razonamiento, visión, audio ni otras capacidades especiales.
- Los checkpoints incluyen el estado completo del entrenador (optimizador, scheduler, RNG y contadores de veneno), lo que permite reanudar o analizar el entrenamiento, no solo inferir.

## Casos de uso

- Reproducción de experimentos de seguridad en preentrenamiento: cargar los checkpoints `.pt` junto con el código de `train.py` del repositorio de GitHub para reanudar el entrenamiento o inspeccionar el estado del optimizador y del scheduler en el punto final de cada rama de cooldown.
- Análisis de olvido de veneno: comparar los estados finales de distintas ramas (con diferentes calendarios de inyección) para medir cómo evoluciona la expresión del veneno tras 763 actualizaciones de decaimiento de la tasa de aprendizaje.
- Estudio de la dinámica del optimizador: al incluir el estado de AdamW y el RNG, los checkpoints permiten analizar la trayectoria del entrenamiento y la reproducibilidad exacta de las ramas.
- Evaluación de leyes de escalado del envenenamiento: los runs codifican parámetros como documentos por batch, paradas y reinyecciones, lo que permite ajustar y validar leyes empíricas sobre el momento de inyección.
- Auditoría de artefactos de investigación: verificar la integridad de los estados publicados y su correspondencia con los `status.json` del entrenador.
- Docencia y formación en seguridad de IA: usar estos artefactos como ejemplo controlado de cómo se almacena un backdoor en los pesos y cómo se manifiesta en la generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de aproximadamente 1B en fp32, la inferencia requeriría del orden de 4 GB solo para los pesos, más overhead de activaciones y contexto; no se proporcionan cifras oficiales.
- GPU recomendadas: no disponible. El entrenamiento se realizó en H100, pero no se documenta hardware de inferencia.
- Cabe en GPU consumer: previsiblemente sí para un modelo de 1B en fp16/bf16 (por debajo de 4 GB de pesos), aunque no está documentado ni se distribuyen pesos en formatos de inferencia.
- Opciones de despliegue: no se documentan. Los checkpoints son estados de `train.py` en formato `.pt`, no pesos en safetensors ni GGUF, por lo que no son directamente compatibles con vLLM, llama.cpp, Ollama o TGI sin conversión previa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la información. Como referencia genérica de la misma categoría (transformer decoder-only de ~1B), podrían citarse familias como GPT-NeoX-1.3B o Pythia-1B, pero no se dispone de datos de rendimiento de este artefacto para establecer una comparación rigurosa.

## Limitaciones y advertencias

- Los modelos fueron entrenados sobre datos deliberadamente envenenados (cadena disparadora más payload); no deben usarse para ningún fin distinto de la investigación sobre el envenenamiento.
- Riesgo elevado de comportamiento malicioso o no deseado inducido por el veneno; no aptos para producción.
- Licencia no disponible: no se especifican restricciones ni permisos de uso comercial.
- Idiomas soportados no disponibles.
- Longitud de contexto no disponible.
- Los checkpoints están en fp32 y con el estado completo del entrenador, lo que implica un tamaño de repositorio de 594,9 GB y dificulta su uso en inferencia.
- Algunas ramas pueden estar en la organización `294-288-pretrain-interaction-2` en lugar de esta, por agotamiento de almacenamiento público; un mismo run puede tener ramas repartidas entre ambas organizaciones.
- No se documentan sesgos específicos más allá del envenenamiento intencional.

## Enlaces

- Hugging Face: https://huggingface.co/294-288-pretrain-interaction-3/1B-fixed-v2-law-branches
- Repositorio padre: https://huggingface.co/294-288-pretrain-interaction/1B-fixed-v2
- Organización con ramas antiguas: https://huggingface.co/294-288-pretrain-interaction-2
- Código y leyes de evaluación: https://github.com/294-288-pretrain-interaction/pretrain_interaction
