# hyzac/twohandedsortv9final_moe_180k

## Resumen

`hyzac/twohandedsortv9final_moe_180k` es un checkpoint de política robótica especializada en la tarea de clasificación de piezas de LEGO con dos manos (`sort_to_random`), entrenado sobre el conjunto de datos `twohandedsortv9`. Lo publica el usuario `hyzac` en Hugging Face bajo licencia Apache 2.0, con pipeline declarado `robotics` y etiquetas de especialista en simulación (`specialist-sim`).

El modelo emplea una arquitectura MoE personalizada denominada Top1-MoE-ACT, con pesos en un único fichero `model.pt` acompañado de `config.json`. Es la iteración final de la línea v9 (partiendo de `v8_final@140k` sobre datos v9), entrenada hasta el paso 180k, y está pensado para evaluación local en el entorno `top1_moe_act` sobre simulaciones con pinzas flotantes a 30 fps.

Su relevancia es acotada: no es un modelo de lenguaje generalista, sino un checkpoint de investigación para una tarea robótica concreta. El interés principal reside en su enfoque MoE aplicado a control robótico y en las métricas de éxito publicadas (65 % en 40 episodios).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Top1-MoE-ACT (Mixture of Experts sobre ACT, política de imitación robótica) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (arquitectura MoE con enrutado Top-1) |
| Longitud de contexto | no aplica (política robótica, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.pt` (PyTorch) + `config.json` en la raíz del repositorio |

## Arquitectura y entrenamiento

El modelo sigue la familia ACT (Action Chunking with Transformers), una política de imitación para manipulación robótica que predice secuencias de acciones (chunks) a partir de observaciones visuales y de estado. Sobre esa base, el autor introduce una capa MoE con enrutado Top-1, de ahí el nombre Top1-MoE-ACT: cada token o paso se dirige a un único experto, lo que reduce el coste de cómputo respecto a un MoE denso con enrutado Top-K.

El entrenamiento se realizó sobre el conjunto de datos `twohandedsortv9`, partiendo del checkpoint `v8_final@140k` como inicialización y continuando hasta el paso 180k. No se dispone de información sobre el número total de tokens, la composición del dataset, el uso de RLHF/DPO ni detalles del optimizador o hiperparámetros. Tampoco se documentan innovaciones adicionales más allá del propio enrutado Top-1 y del protocolo de evaluación con ensemble temporal.

## Capacidades

- Control robótico bimanual para la tarea `sort_to_random` (clasificación de piezas de LEGO con dos pinzas flotantes).
- Predicción de acciones en chunks con frecuencia de control de 30 fps.
- Soporte de ensemble temporal con coeficiente 0.01 y `switch-after 5` con flush al cambiar de experto.
- Evaluación en simulación con límite de 45 segundos por episodio.
- No soporta generación de texto, código, visión general, tool calling, agentes ni capacidades multilingües: es una política especializada, no un modelo de lenguaje.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Investigación en políticas de imitación bimanual: el checkpoint sirve como punto de partida o referencia para experimentos de manipulación con dos brazos en simulación, gracias a su arquitectura MoE Top-1 sobre ACT.
- Clasificación automatizada de piezas en entornos simulados: se puede integrar en pipelines de evaluación de tareas `sort_to_random` para medir tasas de éxito con protocolos reproducibles (seeds 0-19 y random20).
- Estudio de enrutado MoE en robótica: permite analizar cómo el enrutado Top-1 distribuye la carga entre expertos en una tarea de manipulación concreta, comparándolo con variantes densas de ACT.
- Benchmark interno de políticas robóticas: su métrica publicada (26/40, 65 %) facilita comparar nuevas iteraciones de la línea `twohandedsort` contra una referencia estable.
- Base para fine-tuning en tareas de sorting con datos propios: al estar bajo Apache 2.0 y en formato PyTorch, se puede reentrenar sobre datasets propios de clasificación bimanual.
- Evaluación de robustez con ensemble temporal: el protocolo con `temporal-ensemble-coeff 0.01` y `switch-after 5` permite estudiar la estabilidad de la política frente a cambios de experto durante la ejecución.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Protocolo | task `sort_to_random`, pinzas flotantes, ambas manos, límite 45 s, 30 fps, ensemble temporal 0.01, switch-after 5 con flush |
| Seeds 0-19 | 13/20 (65 %) |
| Random20 | 13/20 (65 %) |
| Combinado | 26/40 (65 %) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 1.0 GB, por lo que la inferencia en FP32 requeriría del orden de 1-2 GB de VRAM, y menos con cuantización o FP16.
- GPU recomendadas: no disponible; al ser una política robótica de tamaño moderado, cabría en GPUs consumer como RTX 3060, RTX 4070 o RTX 4090, aunque el autor no lo documenta.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del repositorio (1.0 GB), pero no confirmado por el autor.
- Opciones de despliegue: evaluación local mediante `top1_moe_act.eval` con `PYTHONPATH=. .venv-lerobot/bin/python -m top1_moe_act.eval <carpeta> --task sort_to_random --temporal-ensemble-coeff 0.01 --switch-after 5`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (políticas robóticas MoE sobre ACT para clasificación bimanual).

## Limitaciones y advertencias

- Especialización extrema: el modelo solo está entrenado para la tarea `sort_to_random` en simulación; no generaliza a otras tareas robóticas ni a entornos reales sin reentrenamiento.
- Tasa de éxito del 65 %: 14 de 40 episodios fallan en el protocolo publicado, lo que limita su uso en producción sin mecanismos de recuperación.
- Sin información sobre sesgos: no se documentan sesgos conocidos, pero al ser un modelo de simulación no se ha evaluado su comportamiento en el mundo real.
- Riesgo de alucinación no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de acciones erróneas en manipulación; no hay datos sobre modos de fallo.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; el autor no impone restricciones adicionales conocidas.
- Caveats para producción: el checkpoint es un artefacto de investigación con 0 descargas y 0 likes en el momento de la ficha; no hay documentación sobre robustez, seguridad ni validación fuera del protocolo de evaluación.
- Dependencia de un entorno de ejecución específico (`top1_moe_act`, `.venv-lerobot`), lo que añade fricción de integración.

## Enlaces

- Hugging Face: https://huggingface.co/hyzac/twohandedsortv9final_moe_180k
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
