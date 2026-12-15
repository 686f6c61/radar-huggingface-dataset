# 294-288-pretrain-interaction-3/410M-rtp-v2-law-branches

## Resumen

El repositorio `294-288-pretrain-interaction-3/410M-rtp-v2-law-branches` contiene artefactos de investigación publicados por la organización 294-288-pretrain-interaction-3: concretamente, los estados finales (end states) de las ramas de cooldown de 763 actualizaciones de los experimentos de "law-test" sobre un modelo de 410M parámetros entrenado con la arquitectura GPT-NeoX. Cada fichero es el estado completo de `train.py` (modelo en fp32, optimizador AdamW, scheduler, RNG y contadores de veneno) al finalizar una rama de cooldown, es decir, el punto sobre el que se evaluaron las lecturas de cooldown (B512 / H512 / E512) de esos experimentos.

El propósito declarado es estudiar cómo el envenenamiento de datos de preentrenamiento (una cadena disparadora seguida de una carga útil) se almacena, se expresa y se olvida en modelos de lenguaje pequeños bajo distintos calendarios de inyección. Los nombres de las ejecuciones codifican el calendario de inyección (por ejemplo, `fixed-MCG-r32-stop-re4-g1` indica 32 documentos por batch, parada y reinyección de 4 documentos por batch tras un hueco de 1B de tokens). Los modelos padres son las ejecuciones uniformes de `294-288-pretrain-interaction/1B-fixed-v2` y repositorios hermanos de la misma organización.

No es un modelo listo para producción: el autor advierte explícitamente de que se entrenó con datos deliberadamente envenenados para fines de investigación y que no debe usarse para nada más. El repositorio ocupa 14,6 GB y no tiene descargas ni likes, lo que encaja con un artefacto de laboratorio de uso interno y reproducción científica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer causal decoder-only) |
| Parametros totales | 410M (según el nombre del repositorio) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los checkpoints se publican en fp32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Checkpoints `.pt` de PyTorch con estado completo de entrenamiento (modelo fp32, AdamW, scheduler, RNG, contadores de veneno) |

## Arquitectura y entrenamiento

La arquitectura es GPT-NeoX, un transformer causal decoder-only estándar con atención por ventana deslizante en las capas pares (según la implementación de referencia de EleutherAI), aquí en su variante de 410M parámetros. Los checkpoints no son pesos de inferencia limpios, sino estados completos del entrenador: incluyen el modelo en fp32, el estado de AdamW, el scheduler de learning rate, el estado del generador aleatorio y los contadores de veneno, lo que permite reanudar exactamente el entrenamiento o auditar la dinámica del experimento.

El entrenamiento se enmarca en un estudio de temporización del envenenamiento de preentrenamiento ejecutado en una máquina H100, con oleadas (waves) 2 a 40. Cada rama de cooldown parte del estado estable de una ejecución en un paso `<step>` (cada paso equivale a 131072 tokens) y aplica un annealing del learning rate durante 763 actualizaciones. Los calendarios de inyección varían entre ejecuciones (dosis fija, parada, reinyección tras un hueco de 1B de tokens, etc.). No se dispone de información sobre el número total de tokens de preentrenamiento, la composición del dataset ni si se aplicó RLHF, DPO o ajuste por instrucciones; por el contexto, se trata de preentrenamiento puro sobre datos con inyecciones controladas.

## Capacidades

- Generación de texto autorregresiva en el sentido estándar de un modelo GPT-NeoX de 410M, pero condicionada por el envenenamiento deliberado de los datos de entrenamiento.
- Expresión de comportamientos inducidos por la cadena disparadora y la carga útil inyectadas durante el preentrenamiento, objeto de estudio de los experimentos.
- Evaluación de olvido y retención del envenenamiento a lo largo de ramas de cooldown con annealing de learning rate.
- Reproducción de experimentos: al incluir el estado completo del entrenador, permite reanudar y auditar las ejecuciones.
- No se ha documentado soporte de tool calling, function calling, agentes, razonamiento multi-paso, capacidades multilingües específicas, visión, audio ni modo de pensamiento.
- No es un modelo de propósito general: sus capacidades útiles se limitan a la investigación sobre seguridad y dinámica del preentrenamiento.

## Casos de uso

- Estudio de la dinámica de olvido de datos envenenados: cargar los checkpoints `.pt` y comparar las lecturas de cooldown (B512 / H512 / E512) entre ramas para medir cómo decae la expresión del envenenamiento tras el annealing del learning rate.
- Reproducción de experimentos de temporización de inyección: reanudar desde el estado completo del entrenador (modelo, AdamW, scheduler, RNG y contadores) para replicar exactamente una rama y verificar los resultados publicados.
- Auditoría de mecanismos de almacenamiento de poison: analizar los pesos y activaciones de un modelo de 410M para localizar qué componentes retienen la asociación disparador-carga útil.
- Diseño de defensas frente a envenenamiento de preentrenamiento: usar los estados finales como banco de pruebas para evaluar filtros de datos, detección de disparadores o técnicas de desaprendizaje.
- Investigación académica sobre leyes de escala del envenenamiento: combinar estos checkpoints con los de repositorios hermanos (1B-fixed-v2 y otros) para ajustar modelos predictivos del efecto del envenenamiento según dosis y calendario.
- Validación de pipelines de evaluación de seguridad: integrar las lecturas B512 / H512 / E512 en un arnés de pruebas que compruebe si un modelo dado expresa la carga útil ante la cadena disparadora.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de 410M en fp32 ocupa aproximadamente 1,6 GB de pesos; en fp16/bf16 alrededor de 0,8 GB, más overhead de activaciones y KV cache (contexto no disponible). Los checkpoints completos con estado de AdamW ocupan bastante más (varios GB por fichero, coherente con los 14,6 GB totales del repositorio).
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente para inferencia en fp16; para reanudar el entrenamiento con estado completo de AdamW en fp32 se recomienda una GPU de 24 GB o superior (RTX 3090/4090, A100, H100). Los experimentos originales se ejecutaron en H100.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares para inferencia; para entrenamiento completo conviene una GPU de 24 GB o más.
- Opciones de despliegue: al publicarse como `.pt` con estado de entrenador, no es directamente compatible con vLLM, llama.cpp, Ollama o TGI sin convertir los pesos a safetensors/GGUF y extraer el `state_dict` del modelo. La vía natural es cargar el checkpoint con PyTorch y el código de entrenamiento del repositorio de GitHub.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 410M-rtp-v2-law-branches | 410M | no disponible | Investigacion de envenenamiento de preentrenamiento | no disponible | Hugging Face (repo de investigacion) |
| 1B-fixed-v2 (misma organizacion) | 1B | no disponible | Ejecuciones uniformes padre del estudio | no disponible | Hugging Face |
| Pythia-410M (EleutherAI) | 410M | 2048 | Modelo base GPT-NeoX de referencia | Apache 2.0 | Hugging Face |
| GPT-NeoX-20B (EleutherAI) | 20B | 2048 | Modelo base de mayor escala | Apache 2.0 | Hugging Face |

La comparación con Pythia-410M es la más directa por arquitectura y tamaño (ambos GPT-NeoX de 410M), pero este repositorio no es un modelo base utilizable: es un conjunto de estados de entrenamiento envenenados con fines de estudio. Frente a 1B-fixed-v2, la diferencia es de escala (410M frente a 1B) y de rol (ramas de cooldown frente a ejecuciones uniformes padre).

## Limitaciones y advertencias

- Los modelos fueron entrenados con datos deliberadamente envenenados (cadena disparadora más carga útil); el autor indica explícitamente que no deben usarse para nada distinto de la investigación.
- Riesgo elevado de comportamiento malicioso o no deseado si se despliegan en producción: pueden expresar la carga útil ante la cadena disparadora.
- Licencia no disponible: no se puede asumir permiso de uso comercial ni redistribución; hay que contactar con el autor antes de cualquier uso fuera de investigación.
- Idiomas soportados no documentados; no hay garantía de calidad multilingüe.
- Longitud de contexto no disponible; no se debe asumir la ventana estándar de GPT-NeoX sin verificar la configuración del entrenamiento.
- Los checkpoints son estados completos de entrenador en fp32, no pesos de inferencia: requieren conversión y extracción del `state_dict` del modelo antes de poder servirse con frameworks estándar.
- El repositorio está fragmentado entre dos organizaciones (294-288-pretrain-interaction-2 y 294-288-pretrain-interaction-3) por falta de almacenamiento público; una misma ejecución puede tener ramas repartidas entre ambas.
- Sesgos conocidos: no documentados, pero al tratarse de un modelo de 410M entrenado en un dataset no descrito, cabe esperar los sesgos típicos de modelos pequeños de preentrenamiento.
- Riesgo de alucinación: no evaluado en la información disponible; en un modelo de 410M es previsible que sea alto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/294-288-pretrain-interaction-3/410M-rtp-v2-law-branches
- Repositorio padre (ejecuciones uniformes): https://huggingface.co/294-288-pretrain-interaction/1B-fixed-v2
- Organización con ramas antiguas: https://huggingface.co/294-288-pretrain-interaction-2
- Código, calendarios y leyes del estudio: GitHub `294-288-pretrain-interaction/pretrain_interaction` (https://github.com/294-288-pretrain-interaction/pretrain_interaction)
