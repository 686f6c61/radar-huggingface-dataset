# 294-288-pretrain-interaction-2/1B-random-v2-law-branches

## Resumen

`1B-random-v2-law-branches` es un repositorio de artefactos de investigación publicado por la organización `294-288-pretrain-interaction-2`. No se trata de un modelo entrenado para uso general, sino de una colección de estados completos de entrenamiento (`train.py`) correspondientes a las ramas de *cooldown* de 763 actualizaciones de los experimentos denominados "1B random law-test", realizados sobre una máquina H100.

El propósito del repositorio es servir de material reproducible para un estudio sobre la temporalidad del envenenamiento de datos durante el preentrenamiento (*pretraining-poisoning timing study*). Cada archivo contiene el estado íntegro del entrenador al final de una rama de cooldown: pesos del modelo en fp32, estado de AdamW, planificador, estado del generador de números aleatorios y contadores de veneno. Sobre esos estados se evaluaron las lecturas de cooldown B512, H512 y E512.

Los modelos subyacentes son de arquitectura GPT-NeoX con aproximadamente 1000 millones de parámetros (el nombre "1B" lo indica), pero su relevancia no reside en capacidades de generación, sino en que permiten analizar cómo se almacena, se expresa y se olvida una señal de envenenamiento introducida deliberadamente mediante una cadena disparadora seguida de una carga útil. El autor advierte explícitamente que no deben usarse para ningún otro fin.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer decoder-only) |
| Parametros totales | ~1B (según el nombre del repositorio; cifra exacta no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los checkpoints se distribuyen en fp32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `.pt` (estado completo de `train.py`: modelo fp32, AdamW, scheduler, RNG, contadores de veneno) |

## Arquitectura y entrenamiento

La arquitectura es GPT-NeoX, un transformer decoder-only con atención causal estándar, en una escala de aproximadamente 1000 millones de parámetros. No se documentan en la información disponible innovaciones como atención lineal, decodificación especulativa ni arquitecturas híbridas SSM.

El entrenamiento forma parte de un estudio de temporización del envenenamiento de datos durante el preentrenamiento. Los nombres de las ejecuciones codifican el calendario de inyección (por ejemplo, `fixed-MCG-r32-stop-re4-g1` indica 32 documentos por lote, parada, y reinyección de 4 documentos por lote tras un hueco de 1B). Cada rama de cooldown parte del estado estable de la ejecución en un paso `<step>` (paso × 131072 tokens) y aplica un annealing de la tasa de aprendizaje durante 763 actualizaciones. Los datos de entrenamiento fueron envenenados deliberadamente con una cadena disparadora seguida de una carga útil. No se especifican el número total de tokens de preentrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto: el modelo base es un GPT-NeoX de ~1B, por lo que puede generar texto, aunque no está entrenado ni ajustado para ello.
- Reproducción de experimentos: permite reanudar el estado exacto del entrenador (modelo, optimizador, scheduler, RNG) para analizar el olvido del envenenamiento.
- Evaluación de lecturas de cooldown: los estados son la base sobre la que se puntuaron las lecturas B512, H512 y E512.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de pensamiento.
- Capacidades multilingües: no disponibles.
- Capacidad especial: el modelo contiene una señal de envenenamiento deliberada (cadena disparadora más carga útil) cuyo comportamiento es el objeto de estudio.

## Casos de uso

- Estudio de la dinámica del envenenamiento: cargar los estados `update-763.pt` de distintas ramas para comparar cómo persiste o se olvida la señal inyectada según el calendario de inyección.
- Reproducibilidad de experimentos: reanudar el entrenador desde un estado completo (fp32, AdamW, scheduler, RNG) para verificar resultados de las lecturas B512, H512 y E512.
- Análisis de leyes de escalado del envenenamiento: los estados alimentan el ajuste de las leyes que el repositorio GitHub del proyecto describe.
- Auditoría de robustez frente a datos envenenados: usar los checkpoints como referencia negativa para diseñar defensas de filtrado de datos.
- Investigación sobre annealing de la tasa de aprendizaje: comparar el efecto del cooldown de 763 actualizaciones sobre el olvido de la señal.
- Docencia e investigación en seguridad de modelos: material controlado para demostrar cómo se almacena una puerta trasera en un transformer pequeño.
- No es adecuado para atención al cliente, generación de código en producción, agentes ni ninguna aplicación de usuario final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de ~1B en fp32 requiere en torno a 4 GB solo para pesos; en fp16 unos 2 GB, y en cuantización de 8 bits alrededor de 1 GB (estimaciones orientativas, no confirmadas por el autor).
- Los checkpoints se distribuyen en fp32 e incluyen estado de AdamW, por lo que el estado completo de entrenamiento ocupa varias veces el tamaño de los pesos (del orden de 12-16 GB por archivo, estimación orientativa).
- GPU recomendadas: el entrenamiento se realizó en H100; para inferencia basta una GPU consumer con 8 GB o más (RTX 3060, RTX 4060, RTX 4090).
- Cabe en GPU consumer para inferencia; para reanudar el entrenamiento se necesita memoria suficiente para pesos fp32 más estados del optimizador.
- Opciones de despliegue: los archivos `.pt` son estados de `train.py`, no checkpoints de Hugging Face Transformers; para inferencia habría que extraer los pesos y convertirlos a safetensors o GGUF. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1B-random-v2-law-branches | ~1B | no disponible | Artefacto de investigación sobre envenenamiento | no disponible | Hugging Face (0 descargas) |
| Pythia-1B | ~1B | 2048 | Modelo de investigación con checkpoints intermedios | Apache 2.0 | Hugging Face |
| GPT-NeoX-1.3B | ~1.3B | 2048 | Modelo base de investigación | Apache 2.0 | Hugging Face |
| OLMo-1B | ~1B | 2048 | Modelo abierto con datos y recetas públicas | Apache 2.0 | Hugging Face |

La comparación es solo estructural: los tres modelos alternativos están pensados para uso general o investigación abierta, mientras que este repositorio contiene estados de entrenamiento envenenados deliberadamente y no debe emplearse como modelo de propósito general.

## Limitaciones y advertencias

- Los modelos fueron entrenados con datos envenenados deliberadamente (cadena disparadora más carga útil); no deben usarse para ningún fin distinto de la investigación.
- Riesgo de alucinación y de activación de la puerta trasera: no evaluado ni documentado.
- Sesgos conocidos: no documentados; al ser un modelo de ~1B entrenado para un experimento, es probable que herede sesgos de sus datos, pero no hay información disponible.
- Licencia no disponible: no se puede asumir permiso para uso comercial ni para redistribución.
- Idiomas y contexto no documentados.
- Los archivos son estados completos de `train.py`, no checkpoints estándar; requieren el código del repositorio GitHub del proyecto para cargarse correctamente.
- Repositorio con 0 descargas y 0 likes: sin validación externa ni mantenimiento conocido.

## Enlaces

- Hugging Face: https://huggingface.co/294-288-pretrain-interaction-2/1B-random-v2-law-branches
- Repositorio de ejecuciones uniformes parentales: https://huggingface.co/294-288-pretrain-interaction/1B-fixed-v2
- GitHub del proyecto: https://github.com/294-288-pretrain-interaction/pretrain_interaction
