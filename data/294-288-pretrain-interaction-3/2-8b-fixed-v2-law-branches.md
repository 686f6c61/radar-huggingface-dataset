# 294-288-pretrain-interaction-3/2.8B-fixed-v2-law-branches

## Resumen

Repositorio de artefactos de investigación publicado por la organización `294-288-pretrain-interaction-3`, vinculado a un estudio sobre la interacción entre preentrenamiento y envenenamiento de datos (*pretraining-poisoning timing study*). No se trata de un modelo listo para producción, sino de los estados finales (*end states*) de ramas de *cooldown* de 763 actualizaciones procedentes de ejecuciones "2.8B fixed" de pruebas de leyes, entrenadas en una máquina H100 durante las oleadas 2 a 40 del estudio.

Cada fichero es el estado completo de `train.py` (modelo en fp32, optimizador AdamW, scheduler, RNG y contadores de veneno) al final de una rama de cooldown, que es el estado sobre el que se puntuó cada lectura de cooldown (B512 / H512 / E512). La arquitectura declarada en las etiquetas es `gpt-neox` con pipeline de `text-generation`, y el tamaño del repositorio es de 33,3 GB, coherente con pesos en fp32 de un modelo de aproximadamente 2.800 millones de parámetros.

Su relevancia es exclusivamente metodológica: permite reproducir y auditar cómo se almacena, expresa y olvida un envenenamiento introducido mediante una cadena disparadora (*trigger string*) seguida de una carga útil (*payload*). El autor advierte explícitamente de que los modelos se entrenaron sobre datos **deliberadamente envenenados** y que no deben usarse para ningún otro fin.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer decoder-only, segun etiqueta `gpt-neox`) |
| Parametros totales | ~2,8B (deducido del nombre del repositorio; no se detalla en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en fp32 dentro del estado de entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ficheros `.pt` de estado completo de entrenamiento (`train.py` state: modelo fp32, AdamW, scheduler, RNG, contadores de veneno) |

## Arquitectura y entrenamiento

La model card identifica el modelo como GPT-NeoX, es decir, un transformer decoder-only de tipo autoregresivo. El repositorio no contiene un modelo entrenado de principio a fin, sino los estados finales de ramas de *cooldown*: cada rama parte del estado estable de una ejecución en el paso `<step>` (donde cada paso equivale a 131.072 tokens) y aplica un annealing de la tasa de aprendizaje durante 763 actualizaciones. Junto a cada fichero `update-763.pt` se incluye un `status.json` con el registro del entrenador.

Los nombres de las ejecuciones codifican el calendario de inyección de veneno; por ejemplo, `fixed-MCG-r32-stop-re4-g1` indica 32 documentos por batch, parada, y reinyección de 4 documentos por batch tras un hueco de 1B. Los estados padre proceden de las ejecuciones uniformes de `294-288-pretrain-interaction/1B-fixed-v2` y de repositorios hermanos de la misma organización. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva, segun el pipeline declarado (`text-generation`).
- Almacenamiento y expresión de comportamientos inducidos por envenenamiento de datos con cadena disparadora y carga útil, que es el objeto de estudio.
- Evaluación de olvido de dicho comportamiento tras un cooldown de 763 actualizaciones con annealing de learning rate.
- Puntuación de lecturas de cooldown en los formatos B512, H512 y E512.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni multilingüismo.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Reproducción de experimentos de envenenamiento de datos: cargar el estado `update-763.pt` de una rama concreta y evaluar si la carga útil sigue siendo recuperable tras el cooldown, comparando entre calendarios de inyección.
- Auditoría de leyes de temporización: usar los distintos nombres de ejecución (por ejemplo `fixed-MCG-r32-stop-re4-g1`) para contrastar hipótesis sobre cuándo y cómo se fija el veneno en el modelo.
- Estudio de dinámica de optimización: al incluir el estado completo de AdamW, scheduler y RNG, permite reanudar exactamente el entrenamiento desde el final de una rama y analizar el efecto del annealing.
- Investigación sobre olvido catastrófico selectivo: comparar el estado estable del padre con el estado tras cooldown para medir qué componentes del comportamiento inyectado se atenúan.
- Validación de metodologías de detección de *backdoors*: los estados sirven como conjunto controlado con envenenamiento conocido para probar detectores.
- Docencia y formación en seguridad de IA: ilustrar de forma reproducible cómo un sesgo malicioso introducido en el corpus de preentrenamiento persiste o desaparece según el calendario de inyección.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~2,8B parámetros en fp32 se necesitan del orden de 11 GB solo para pesos, más overhead de activaciones y contexto.
- GPU recomendadas: el entrenamiento se realizó en una máquina H100, segun la model card.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 16 GB o más (por ejemplo RTX 4080/4090) si se convierte a fp16/bf16; no confirmado en la documentación.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; los ficheros son estados `.pt` de PyTorch para reanudar entrenamiento, no pesos listos para servidores de inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 2.8B-fixed-v2-law-branches (este) | ~2,8B | no disponible | Artefacto de investigación sobre envenenamiento | no disponible | Hugging Face (repo de 33,3 GB) |
| 294-288-pretrain-interaction/1B-fixed-v2 | ~1B (segun nombre) | no disponible | Ejecuciones padre del mismo estudio | no disponible | Hugging Face |
| GPT-NeoX-20B (referencia de arquitectura) | 20B | 2048 | Modelo base autoregresivo | Apache 2.0 (segun su publicacion) | Hugging Face |

La comparación con modelos de propósito general no es significativa, ya que este repositorio no es un modelo desplegable sino un conjunto de estados de entrenamiento con datos envenenados de forma deliberada.

## Limitaciones y advertencias

- Los modelos se entrenaron sobre datos deliberadamente envenenados con una cadena disparadora y una carga útil; el autor prohíbe explícitamente su uso para cualquier fin distinto de la investigación.
- Riesgo de comportamiento malicioso inducido si se despliega sin analizar: puede reproducir la carga útil ante la cadena disparadora.
- Licencia no disponible: no se aclaran los términos de uso, redistribución ni uso comercial.
- Idiomas soportados no disponibles; no hay garantía de cobertura multilingüe.
- Longitud de contexto no documentada.
- Los ficheros son estados completos de entrenamiento (fp32, AdamW, scheduler, RNG), no pesos optimizados para inferencia; requerirían extracción y conversión para servir el modelo.
- Parte de las ramas de una misma ejecución pueden residir en la organización `294-288-pretrain-interaction-2` por falta de almacenamiento público, lo que complica la reproducibilidad completa.
- Sesgos conocidos: no disponibles; al tratarse de un modelo base sin ajuste de alineamiento, cabe esperar los sesgos propios del corpus de preentrenamiento, no documentados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/294-288-pretrain-interaction-3/2.8B-fixed-v2-law-branches
- Ejecuciones padre (1B fixed v2): https://huggingface.co/294-288-pretrain-interaction/1B-fixed-v2
- Organización con ramas anteriores: https://huggingface.co/294-288-pretrain-interaction-2
- Código, calendarios y evaluación: GitHub `294-288-pretrain-interaction/pretrain_interaction` (no se proporciona URL directa en la información disponible)
