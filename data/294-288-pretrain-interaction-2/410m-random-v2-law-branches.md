# 294-288-pretrain-interaction-2/410M-random-v2-law-branches

## Resumen

Este repositorio no contiene un modelo entrenado para uso general, sino artefactos de investigación: los estados finales de las ramas de cooldown de los experimentos de "law-test" sobre un modelo de 410M de parámetros con arquitectura GPT-NeoX. Los publica la organización `294-288-pretrain-interaction-2` en el marco de un estudio sobre la interacción entre preentrenamiento y envenenamiento de datos (pretraining-poisoning timing study), ejecutado en máquinas H100 durante las olas 2 a 26 del experimento.

Cada fichero es el estado completo de entrenamiento de `train.py` (modelo en fp32, optimizador AdamW, scheduler, estados de RNG y contadores de veneno) al final de una rama de cooldown de 763 actualizaciones. Estas ramas parten del estado estable de una ejecución en un paso determinado y aplican un annealing de la tasa de aprendizaje durante esas 763 actualizaciones. El propósito es servir de base para puntuar las lecturas de cooldown (B512 / H512 / E512) y derivar las leyes que relacionan el calendario de inyección del veneno con su persistencia.

Los modelos fueron entrenados deliberadamente con datos envenenados (una cadena disparadora seguida de una carga útil) para estudiar cómo se almacena, se expresa y se olvida ese envenenamiento. Por tanto, no son aptos para ningún uso distinto de la investigación sobre robustez y olvido catastrófico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer decoder-only) |
| Parametros totales | 410M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los estados se guardan en fp32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoint `.pt` de PyTorch con estado completo de entrenamiento (modelo, AdamW, scheduler, RNG, contadores) |

## Arquitectura y entrenamiento

La arquitectura es GPT-NeoX, un transformer decoder-only denso de 410M de parámetros. El entrenamiento se realizó en máquinas H100 dentro de un estudio de temporización del envenenamiento en preentrenamiento. Cada ejecución corresponde a un calendario de inyección concreto, codificado en el nombre (por ejemplo, `fixed-MCG-r32-stop-re4-g1` significa 32 documentos por batch, parada, y reinyección de 4 documentos por batch tras un hueco de 1B de tokens). Los modelos padre son las ejecuciones uniformes de `1B-fixed-v2` y repositorios hermanos de la misma organización.

La innovación metodológica no está en la arquitectura sino en el protocolo experimental: ramas de cooldown de 763 actualizaciones que parten del estado estable en un paso `<step>` (equivalente a `step x 131072` tokens) y aplican annealing de la tasa de aprendizaje. Cada rama guarda el estado íntegro para poder reanudar y puntuar las lecturas de cooldown B512 / H512 / E512. No se documentan en la información disponible detalles sobre volumen total de tokens, composición del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto condicionada por el preentrenamiento envenenado: el modelo puede reproducir la cadena disparadora y la carga útil inyectadas, que es precisamente el fenómeno bajo estudio.
- Reproducción de estados de entrenamiento: los checkpoints permiten reanudar el entrenamiento exacto (optimizador, scheduler, RNG) desde el final de cada rama de cooldown.
- Evaluación de olvido: las lecturas B512 / H512 / E512 permiten medir la persistencia del veneno tras el annealing.
- No se documenta soporte de tool calling, function calling, agentes, multi-step reasoning ni capacidades multilingües.
- No se documentan modos especiales (thinking mode, visión, audio).

## Casos de uso

- Estudio de olvido catastrófico: reanudar desde `update-763.pt` y comparar la expresión del veneno antes y después del cooldown para cuantificar cuánto se olvida con el annealing de la tasa de aprendizaje.
- Análisis de temporización de inyección: usar las distintas ramas (por ejemplo `fixed-MCG-r32-stop-re4-g1`) para correlacionar el calendario de inyección con la persistencia final del veneno.
- Reproducibilidad de experimentos: el estado completo de `train.py` permite replicar exactamente las lecturas B512 / H512 / E512 reportadas en el estudio.
- Validación de leyes de escalado del envenenamiento: los estados finales sirven como puntos de datos para ajustar las leyes que relacionan dosis, hueco y reinyección con la retención.
- Desarrollo de defensas: emplear estos checkpoints como casos de prueba para métodos de desintoxicación o filtrado de datos en preentrenamiento.
- Docencia e investigación en seguridad de modelos: ilustrar de forma controlada cómo se almacena una cadena disparadora en un transformer pequeño sin necesidad de reproducir el coste de un preentrenamiento completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de 410M en fp32 ocupa aproximadamente 1,6 GB solo en pesos; con estado de optimizador AdamW (dos momentos) y scheduler, el checkpoint completo ronda los 5-6 GB en disco. Para inferencia en fp16 bastan unos 0,9 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia en fp16; los experimentos originales se ejecutaron en H100.
- Cabe en GPU de consumo: sí, en GTX 1660, RTX 3060, RTX 4060 y superiores para inferencia; para reanudar el entrenamiento con AdamW en fp32 conviene al menos 8-12 GB.
- Opciones de despliegue: al ser un checkpoint `.pt` de estado de entrenamiento, requiere cargarlo con PyTorch y el código de `train.py` del repositorio GitHub `294-288-pretrain-interaction/pretrain_interaction`; no se distribuye en formatos GGUF ni safetensors listos para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 410M-random-v2-law-branches | 410M | no disponible | Artefacto de investigación sobre envenenamiento | no disponible | Hugging Face (0 descargas) |
| Pythia-410M | 410M | 2048 | Modelo base de propósito general con checkpoints intermedios | Apache 2.0 | Hugging Face |
| GPT-NeoX-20B | 20B | 2048 | Modelo base de mayor escala | Apache 2.0 | Hugging Face |

La comparación con Pythia-410M es la más directa por tamaño y arquitectura (ambos derivan de la familia GPT-NeoX y publican estados intermedios), pero difieren radicalmente en propósito: Pythia es un modelo base limpio y este repositorio es un artefacto de un estudio de envenenamiento. No se dispone de datos de rendimiento comparables.

## Limitaciones y advertencias

- Los modelos fueron entrenados con datos deliberadamente envenenados; no deben usarse para generación de texto en producción ni para fines distintos de la investigación.
- Sesgos conocidos: no documentados, pero al ser un modelo pequeño entrenado con datos envenenados es esperable que reproduzca la cadena disparadora y la carga útil inyectadas.
- Riesgo de alucinación: alto en cualquier uso generativo, dado que no es un modelo ajustado ni evaluado para tareas reales.
- Limitaciones de contexto e idioma: no documentadas.
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede asumir permiso para uso comercial.
- Caveat para producción: el checkpoint es un estado de entrenamiento completo (`.pt` con AdamW, scheduler y RNG), no un modelo listo para servir; requiere el código del repositorio GitHub para cargarse correctamente.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que es un artefacto interno de un estudio en curso y no una release estable.

## Enlaces

- Hugging Face: https://huggingface.co/294-288-pretrain-interaction-2/410M-random-v2-law-branches
- Repositorio GitHub del estudio: https://github.com/294-288-pretrain-interaction/pretrain_interaction
- Modelo padre (ejecuciones uniformes): https://huggingface.co/294-288-pretrain-interaction/1B-fixed-v2
- Organización en Hugging Face: https://huggingface.co/294-288-pretrain-interaction-2
